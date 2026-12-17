#!/usr/bin/env python3
"""Этап C (smoke): одна сеть end-to-end через mapping + STA + OpenROAD P&R.

Сеть: brent_kung N=32, профиль m05 (per-bit input delays, tick_ns=0.1).
PDK: nangate45 и asap7.  Проверяется: (1) конвертация rows->matrix
(valid_cascade), (2) mapping abc strash;dch;map + OpenSTA с per-bit arrivals,
(4) OpenROAD placement+routing flow_script=full (как в батче),
(5) парсинг метрик.  Проверяет именно финальный путь батча.

Идентичность результата: ключ записи в results.jsonl включает
(network, profile, n, pdk, flow, tick_ns) -- профиль является частью
идентичности timing-результата (gap netlist-кэша prefixgen, где ключ
без профиля, здесь обходится нашим слоём результатов).
"""
from __future__ import annotations

import importlib.util
import json
import os
import sys
import time
from fractions import Fraction as Fr
from pathlib import Path

import numpy as np

from config import OUT, external_roots

PREFIXGEN_ROOT, ORFS = external_roots()
PREFIXGEN_SRC = PREFIXGEN_ROOT / "src"
PREFIXGEN_EXP = PREFIXGEN_ROOT / "experiments"
sys.path.insert(0, str(PREFIXGEN_SRC))

import profiles as P  # noqa: E402
from prefix_fronts.constructors.classic import brent_kung  # noqa: E402
from prefixgen.core.cell_map import valid_cascade  # noqa: E402
from prefixgen.core.types import CellMap, PrefixOp  # noqa: E402
from prefixgen.map.base import MappingConfig  # noqa: E402
from prefixgen.map.netlist import Netlist  # noqa: E402
from prefixgen.map.pdk import (  # noqa: E402
    parse_liberty_time_unit, resolve_openroad_platform)
from prefixgen.map.physical import openroad_physical  # noqa: E402
from prefixgen.map.sdc import build_sdc  # noqa: E402

# тот же mapper, что и в основном батче (abc strash;dch;map + OpenSTA)
_spec = importlib.util.spec_from_file_location(
    "run_mapped_pilot",
    PREFIXGEN_EXP / "zd_search_arr" / "run_mapped_pilot.py")
rmp = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(rmp)

NET_DIR = OUT / "netlists"
PR_DIR = OUT / "pr_smoke"
TICK_NS = 0.1
ABC_SCRIPT = "strash; dch; map"
os.environ.setdefault(
    "PREFIXGEN_NANGATE45_LIB",
    str(ORFS / "flow" / "platforms" / "nangate45" / "lib"
        / "NangateOpenCellLibrary_typical.lib"))
os.environ.setdefault("PREFIXGEN_OPENROAD_ROOT", str(ORFS))
OPENROAD_BIN = str(ORFS / "tools" / "install" / "OpenROAD" / "bin" / "openroad")


def rows_to_matrix(rows: list[int], n: int) -> np.ndarray:
    m = np.zeros((n, n), dtype=np.uint8)
    for x, r in enumerate(rows):
        for y in range(x + 1):
            if (r >> y) & 1:
                m[x, y] = 1
    return m


def main() -> None:
    n = 32
    name = "brent_kung"
    profile_name = "m05"
    a = P.get(profile_name, n)
    rows = brent_kung(n)
    matrix = rows_to_matrix(rows, n)
    assert valid_cascade(matrix), "valid_cascade failed for brent_kung n=32"
    cm = CellMap(n, matrix)
    print(f"network {name} n={n}: cells={cm.cells} digest={cm.digest[:12]}",
          flush=True)

    input_delays_ns = [float(Fr(x) * Fr(1, 1)) * TICK_NS for x in a]
    results = []
    for pdk in ("nangate45", "asap7"):
        t0 = time.perf_counter()
        out_dir = NET_DIR / pdk
        out_dir.mkdir(parents=True, exist_ok=True)
        mapper = rmp.ABCStaMapper(ABC_SCRIPT, arrival_tick_ns=TICK_NS,
                                  timeout=300.0,
                                  cache_root=NET_DIR / 'abc')
        res = mapper.map(cm, PrefixOp("adder"),
                         MappingConfig(pdk=pdk, output_dir=str(out_dir),
                                       arrival_profile=tuple(float(x) for x in a)))
        map_dt = time.perf_counter() - t0
        if not res.is_ok:
            print(f"[{pdk}] MAP FAILED: {res.error}", flush=True)
            results.append({"pdk": pdk, "map_ok": False, "error": str(res.error)})
            continue
        netlist_path = Path(res.raw["netlist"])
        top = res.raw.get("top", "main")
        print(f"[{pdk}] map ok: delay_ps={res.delay_ps} "
              f"area_um2={res.area_um2} ({map_dt:.0f}s)", flush=True)

        from prefixgen.map.pdk import resolve_pdk
        override = str(resolve_pdk(pdk, flow="abc").liberty) if pdk == "nangate45" else None
        platform = resolve_openroad_platform(ORFS, pdk, override_lib=override)
        (PR_DIR / pdk).mkdir(parents=True, exist_ok=True)
        sdc = build_sdc(
            PR_DIR / pdk / "constraints.sdc",
            clock_period_ns=10.0,
            input_delays=input_delays_ns,
            time_unit_ns=parse_liberty_time_unit(platform.liberty),
        )
        net = Netlist(verilog=netlist_path, top=top,
                      library=str(platform.liberty), synthesizer="abc",
                      params={})
        pr_dir = PR_DIR / pdk
        pr_dir.mkdir(parents=True, exist_ok=True)
        t1 = time.perf_counter()
        phys = openroad_physical(
            net, sdc, platform,
            flow_script="full",
            openroad_bin=OPENROAD_BIN,
            clock_period_ns=10.0,
            utilization=0.3,
            timeout=900.0,
            output_dir=pr_dir,
            keep_temp=True,
        )
        pr_dt = time.perf_counter() - t1
        print(f"[{pdk}] P&R ok: area={phys['area']} "
              f"cp_delay={phys['critical_path_delay']} "
              f"slack={phys['worst_slack']} wl={phys['wirelength_um']} "
              f"buf={phys['buffer_count']} inv={phys['inverter_count']} "
              f"({pr_dt:.0f}s)", flush=True)
        results.append({
            "network": name, "profile": profile_name, "n": n, "pdk": pdk,
            "flow": "abc_dch+sta -> openroad_full", "tick_ns": TICK_NS,
            "digest": cm.digest,
            "map_ok": True,
            "map_delay_ps": res.delay_ps, "map_area_um2": res.area_um2,
            "map_s": round(map_dt, 1),
            "pr_area": phys["area"], "pr_cp_delay": phys["critical_path_delay"],
            "pr_worst_slack": phys["worst_slack"],
            "pr_wirelength_um": phys["wirelength_um"],
            "pr_buffer_count": phys["buffer_count"],
            "pr_inverter_count": phys["inverter_count"],
            "pr_s": round(pr_dt, 1),
        })

    with open(OUT / "stage_c_smoke.jsonl", "a") as f:
        for r in results:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    print("stage C smoke done")


if __name__ == "__main__":
    main()
