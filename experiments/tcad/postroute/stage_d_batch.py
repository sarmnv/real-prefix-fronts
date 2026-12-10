#!/usr/bin/env python3
"""Этап D-2: батч mapping + STA + OpenROAD P&R по выборке stage_d_select.

Каждая запать результата ключируется полной идентичностью:
(network digest, profile, n, pdk, flow, tick_ns) -- профиль является
частью идентичности timing-результата.

Идемпотентно: существующие ключи в results.jsonl пропускаются
(можно перезапускать после обрыва).

Reference-строки (ripple/BK/Sklansky/KS): если сеть референса совпадает
digest'ом с уже прогнанной точкой фронта (типично ripple == крайняя
tail-точка D=n-1 у целочисленных профилей), прогон не делается, но в
results дублируется alias-строка с tag/kind референса -- иначе референс
невидим для stage_e/stage_f.

    ulimit -v 4194304 && .venv/bin/python -u experiments/postroute/stage_d_batch.py \
        [--limit K] [--pdk nangate45 asap7]
"""
from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
import tempfile
import time
from fractions import Fraction as Fr
from pathlib import Path

import numpy as np

from config import OUT, external_roots
from witness import witness_digest

PREFIXGEN_ROOT, ORFS = external_roots()
PREFIXGEN_SRC = PREFIXGEN_ROOT / "src"
PREFIXGEN_EXP = PREFIXGEN_ROOT / "experiments"
sys.path.insert(0, str(PREFIXGEN_SRC))

import importlib.util  # noqa: E402

import profiles as P  # noqa: E402
from prefixgen.core.types import PrefixOp  # noqa: E402
from prefixgen.map.base import MappingConfig  # noqa: E402
from prefixgen.map.netlist import Netlist  # noqa: E402
from prefixgen.map.pdk import (  # noqa: E402
    parse_liberty_time_unit, resolve_openroad_platform)
from prefixgen.map.physical import openroad_physical  # noqa: E402
from prefixgen.map.sdc import build_sdc  # noqa: E402

# ABCStaMapper: abc (strash; dch; map) + OpenSTA с per-bit SDC.
# Yosys generic synthesis НЕ используем: он оптимизирует логику и
# схлопывает различные сети фронта в одинаковые нетлисты.
_spec = importlib.util.spec_from_file_location(
    "run_mapped_pilot", PREFIXGEN_EXP / "zd_search_arr" / "run_mapped_pilot.py")
rmp = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(rmp)

RESULTS = OUT / "stage_d_results.jsonl"
TICK_NS = 0.1
FLOW = "abc_dch"
ABC_SCRIPT = "strash; dch; map"
OPENROAD_BIN = str(ORFS / "tools" / "install" / "OpenROAD" / "bin" / "openroad")
os.environ.setdefault(
    "PREFIXGEN_NANGATE45_LIB",
    str(ORFS / "flow" / "platforms" / "nangate45" / "lib"
        / "NangateOpenCellLibrary_typical.lib"))
os.environ.setdefault("PREFIXGEN_OPENROAD_ROOT", str(ORFS))


def rows_to_matrix(rows, n):
    m = np.zeros((n, n), dtype=np.uint8)
    for x, r in enumerate(rows):
        for y in range(x + 1):
            if (r >> y) & 1:
                m[x, y] = 1
    return m


def golden_adder(n: int, path: Path) -> Path:
    """Поведенческий золотой сумматор (скалярные порты a_i/b_i/sum_i)."""
    ports = ([f"a_{i}" for i in range(n)] + [f"b_{i}" for i in range(n)]
             + [f"sum_{i}" for i in range(n)] + ["cout"])
    lines = [f"module gold_N{n}({', '.join(ports)});"]
    lines += [f"  input a_{i}, b_{i};" for i in range(n)]
    lines += [f"  output sum_{i};" for i in range(n)]
    lines.append("  output cout;")
    lines.append(f"  wire [{n}:0] tmp;")
    lines.append(
        f"  assign tmp = {{{', '.join(f'a_{i}' for i in range(n - 1, -1, -1))}}}"
        f" + {{{', '.join(f'b_{i}' for i in range(n - 1, -1, -1))}}};")
    lines.append("  assign cout = tmp[%d];" % n)
    lines += [f"  assign sum_{i} = tmp[{i}];" for i in range(n)]
    lines.append("endmodule")
    path.write_text("\n".join(lines) + "\n")
    return path


def comb_liberty(lib: Path, dst: Path) -> Path:
    """Отфильтрованная liberty: только комбинационные ячейки с function.

    Полная liberty не читается yosys (у FF/CLKGATE нет function) --
    read_liberty падает; -lib/blackbox не даёт функций для equiv.
    Кэшируется в out/, фильтр детерминирован.
    """
    if dst.is_file():
        return dst
    import re
    text = open(lib).read()
    text = re.sub(r"/\*.*?\*/", "", text, flags=re.S)
    text = re.sub(r"//[^\n]*", "", text)
    m = re.search(r"(library\s*\([^)]*\)\s*\{)", text)
    head, rest = text[: m.end()], text[m.end():]
    cells, others, cur, depth = [], [], [], 1
    for ch in rest:
        cur.append(ch)
        if ch == "{":
            depth += 1
        elif ch == "}":
            depth -= 1
            if depth == 1:
                blk = "".join(cur)
                cur = []
                (cells if re.match(r"\s*cell\s*\(", blk)
                 else others).append(blk)
    kept = [c for c in cells
            if ("function" in c and "latch" not in c
                and "statetable" not in c and not re.search(r"\bff\s*\(", c))]
    dst.parent.mkdir(parents=True, exist_ok=True)
    dst.write_text(head + "\n".join(others) + "\n".join(kept) + "\n}\n")
    return dst


def verify_equiv(yosys_bin: str, comb_lib: Path, gold: Path,
                 netlist: Path, top: str, timeout: float = 180.0) -> dict:
    """yosys equivalence: золотая модель против mapped netlist с liberty.

    Из mapped.v снимается атрибут (* top *) (иначе yosys удаляет золотую
    модуль как unused при prep).
    """
    import re
    text = netlist.read_text()
    # (* top *) мешает prep (золото удаляется как unused)
    text = re.sub(r"\(\* top\s*=\s*1\s*\*\)\n", "", text)
    # abc пишет escaped-порты \a[0]/\s[i] -> скалярные a_0/sum_i
    # (детерминированный rename всех escaped bit-идентификаторов)
    text = re.sub(r"\\([A-Za-z_][A-Za-z0-9_]*)\[(\d+)\]",
                  lambda m: f"{m.group(1) if m.group(1) != 's' else 'sum'}_"
                            f"{m.group(2)}", text)
    with tempfile.TemporaryDirectory() as td:
        gate = Path(td) / "gate.v"
        gate.write_text(text)
        script = (
            f"read_liberty {comb_lib}\n"
            f"read_verilog {gold} {gate}\n"
            "hierarchy -check\n"
            "prep\n"
            "flatten\n"
            f"equiv_make {gold.stem} {top} equiv\n"
            "equiv_simple\n"
            "equiv_status -assert\n"
        )
        try:
            r = subprocess.run([yosys_bin, "-p", script],
                               capture_output=True, text=True,
                               timeout=timeout)
            ok = r.returncode == 0
            tail = (r.stdout + r.stderr)[-400:]
            return {"equiv_ok": ok, "equiv_log_tail": tail}
        except subprocess.TimeoutExpired:
            return {"equiv_ok": False, "equiv_log_tail": "timeout"}


def load_done() -> set[str]:
    """Завершёнными считаются ТОЛЬКО полностью успешные записи; ошибочные
    (map_ok=False, pr_error, equiv_ok=False) повторяются при перезапуске."""
    done = set()
    if RESULTS.is_file():
        for line in RESULTS.read_text().splitlines():
            if not line.strip():
                continue
            r = json.loads(line)
            if (r.get("map_ok") and r.get("equiv_ok") is True
                    and "pr_error" not in r
                    and r.get("pr_cp_delay") is not None):
                done.add(r["key"])
    return done


def load_success_rows() -> dict[str, dict]:
    """key -> первая полностью успешная строка (донор для alias-строк
    референсов при digest-коллизии с точкой фронта)."""
    rows: dict[str, dict] = {}
    if RESULTS.is_file():
        for line in RESULTS.read_text().splitlines():
            if not line.strip():
                continue
            r = json.loads(line)
            if (r.get("map_ok") and r.get("equiv_ok") is True
                    and "pr_error" not in r
                    and r.get("pr_cp_delay") is not None
                    and r["key"] not in rows):
                rows[r["key"]] = r
    return rows


def load_ref_keys() -> set[str]:
    """Ключи, по которым уже есть настоящая (не alias) строка референса."""
    keys = set()
    if RESULTS.is_file():
        for line in RESULTS.read_text().splitlines():
            if not line.strip():
                continue
            r = json.loads(line)
            if r.get("kind") == "reference":
                keys.add(r["key"])
    return keys


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--limit", type=int, default=None)
    ap.add_argument("--max-new-rows", type=int, default=None,
                    help="выход после K новых строк (для чанкованных "
                         "перезапусков против утечек памяти)")
    ap.add_argument("--pdk", nargs="+", default=["nangate45", "asap7"])
    ap.add_argument("--only-profile", nargs="+", default=None)
    ap.add_argument("--only-n", nargs="+", type=int, default=None)
    ap.add_argument("--only-zone", nargs="+", default=None,
                    help="например: tail -- прогнать только точки зоны")
    args = ap.parse_args()

    sel = json.loads((OUT / "stage_d_selection.json").read_text())
    done = load_done()
    donors = load_success_rows()
    ref_keys = load_ref_keys()
    alias_written: set[str] = set()
    mapper = rmp.ABCStaMapper(ABC_SCRIPT, arrival_tick_ns=TICK_NS,
                              timeout=300.0,
                              cache_root=OUT / "netlists" / "abc")
    # Согласованность corner: OpenROAD читает ТУ ЖЕ liberty, что и ABC
    # (для nangate45 OpenROAD по умолчанию брал бы свой bundled
    # Nangate45_typ.lib; asap7 и так сходится на merged full RVT TT).
    from prefixgen.map.pdk import resolve_pdk
    platforms = {}
    for p in args.pdk:
        override = str(resolve_pdk(p, flow="abc").liberty) if p == "nangate45" \
            else None
        platforms[p] = resolve_openroad_platform(ORFS, p, override_lib=override)
    written = 0

    with open(RESULTS, "a", buffering=1) as out:
        for item in sel:
            if not item.get("witness"):
                continue
            if args.only_profile and item["profile"] not in args.only_profile:
                continue
            if args.only_n and item["n"] not in args.only_n:
                continue
            if args.only_zone and item.get("zone") not in args.only_zone:
                continue
            n = item["n"]
            a = P.get(item["profile"], n)
            digest = witness_digest(item["witness"], n)
            for pdk in args.pdk:
                key = (f"{digest}|{item['profile']}|{n}|{pdk}|"
                       f"{FLOW}|full|{TICK_NS}")
                if key in done:
                    # референс, чья сеть уже прогнана под другим тегом
                    # (digest-коллизия, напр. ripple == точка D=n-1):
                    # дублируем метрики alias-строкой, чтобы stage_e/stage_f
                    # видели референс.  Не считается new row (вычислений нет).
                    if (item["kind"] == "reference" and key not in ref_keys
                            and key not in alias_written
                            and key in donors):
                        d = donors[key]
                        alias = dict(d)
                        alias.update(tag=item["tag"], kind="reference",
                                     unit_D=item["D"], unit_size=item["size"],
                                     zone=item["zone"], certified=True,
                                     alias_of=d.get("tag"))
                        out.write(json.dumps(alias, ensure_ascii=False) + "\n")
                        alias_written.add(key)
                        print(f"alias {item['profile']}/n{n}/{item['tag']}/"
                              f"{pdk} <- {d.get('tag')}", flush=True)
                    continue
                t0 = time.perf_counter()
                row = {
                    "key": key, "tag": item["tag"], "profile": item["profile"],
                    "n": n, "pdk": pdk, "unit_D": item["D"],
                    "unit_size": item["size"], "digest": digest,
                    "zone": item["zone"], "kind": item["kind"], "flow": FLOW,
                    "certified": item.get("certified", True),
                }
                res = mapper.map(
                    cm, PrefixOp("adder"),
                    MappingConfig(
                        pdk=pdk, timeout=300.0,
                        output_dir=str(OUT / "netlists" / pdk),
                        # исходный профиль в единицах unit-delay; масштаб
                        # TICK_NS применяется один раз внутри ABCStaMapper
                        # (arrival_tick_ns) -- двойного scaling не должно быть
                        arrival_profile=tuple(float(x) for x in a)))
                if not res.is_ok:
                    row.update(map_ok=False, error=str(res.error))
                    out.write(json.dumps(row, ensure_ascii=False) + "\n")
                    continue
                netlist_path = Path(res.raw["netlist"])
                top = res.raw.get("top", "main")
                row.update(map_ok=True, map_delay_ps=res.delay_ps,
                           map_area_um2=res.area_um2)
                try:
                    with tempfile.TemporaryDirectory() as td:
                        gold = golden_adder(n, Path(td) / f"gold_N{n}.v")
                        comb = comb_liberty(
                            Path(platforms[pdk].liberty),
                            OUT / "comb_libs" / f"{pdk}_comb.lib")
                        row.update(verify_equiv("yosys", comb, gold,
                                                netlist_path, top))

                    platform = platforms[pdk]
                    pr_dir = OUT / "pr" / item["profile"] / f"n{n}" / item["tag"] / pdk
                    pr_dir.mkdir(parents=True, exist_ok=True)
                    sdc = build_sdc(
                        pr_dir / "constraints.sdc",
                        clock_period_ns=10.0,
                        input_delays=[float(x) * TICK_NS for x in a],
                        time_unit_ns=parse_liberty_time_unit(platform.liberty))
                    phys = openroad_physical(
                        Netlist(verilog=netlist_path, top=top,
                                library=str(platform.liberty),
                                synthesizer="abc", params={}),
                        sdc, platform, flow_script="full",
                        openroad_bin=OPENROAD_BIN, clock_period_ns=10.0,
                        utilization=0.3, timeout=900.0,
                        output_dir=pr_dir, keep_temp=True)
                    row.update(
                        pr_area=phys["area"],
                        pr_cp_delay=phys["critical_path_delay"],
                        # slack в liberty-единицах -> нормализация в ns
                        # (nangate45: ns; asap7: ps -> делим на 1000)
                        pr_worst_slack_ns=(phys["worst_slack"] *
                                           parse_liberty_time_unit(
                                               platform.liberty)
                                           if phys["worst_slack"] is not None
                                           else None),
                        pr_wirelength_um=phys["wirelength_um"],
                        pr_buffer_count=phys["buffer_count"],
                        pr_inverter_count=phys["inverter_count"])
                except Exception as exc:  # noqa: BLE001
                    row.update(pr_error=f"{type(exc).__name__}: {exc}")
                row.update(wall_s=round(time.perf_counter() - t0, 1))
                out.write(json.dumps(row, ensure_ascii=False) + "\n")
                written += 1
                print(f"[{written}] {item['profile']}/n{n}/{item['tag']}/{pdk} "
                      f"ok map={res.delay_ps:.0f}ps "
                      f"pr={row.get('pr_cp_delay')}",
                      flush=True)
                if args.limit and written >= args.limit:
                    print("limit reached")
                    return
                if args.max_new_rows and written >= args.max_new_rows:
                    print(f"max-new-rows {args.max_new_rows} reached")
                    return
    print(f"batch done, new rows: {written}")


if __name__ == "__main__":
    main()
