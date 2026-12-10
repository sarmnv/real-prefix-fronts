#!/usr/bin/env python3
"""Этап E: анализ post-route результатов (только abc_dch/full, equiv_ok).

Правила (по рецензии):
  - только строки flow=abc_dch с map_ok=True, equiv_ok=True, pr_cp_delay;
  - согласие ранжирований -- tie-aware Kendall tau-b;
  - ADP -- сравнение ранжирований по произведению (D*size), не лексикограф;
  - BK: основной результат -- список доминаторов; относительные выигрыши
    считаются только по доминаторам, отдельно по area и delay (%);
  - Pareto-статус формулируется "within the evaluated set".

Выход: out/stage_e_analysis.json + out/stage_e_report.md
"""
from __future__ import annotations

import json
from collections import defaultdict
from fractions import Fraction as Fr
from pathlib import Path

OUT = Path(__file__).resolve().parent / "out"


def pareto_status(rows, xk, yk):
    status = {}
    for r in rows:
        dom = any(
            o is not r
            and ((o[xk] < r[xk] and o[yk] <= r[yk])
                 or (o[xk] <= r[xk] and o[yk] < r[yk]))
            for o in rows)
        status[r["key"]] = not dom
    return status


def kendall_tau_b(keys_a, keys_b, val_a, val_b):
    """tau-b: пары (concordant - discordant) / sqrt((P-Q-T)(P-Q-U)),
    ties в обоих ranking'ах не учитываются ни в P, ни в Q."""
    pos = {k: i for i, k in enumerate(keys_b)}
    pairs = [(val_a[k], val_b[k]) for k in keys_a if k in pos]
    n = len(pairs)
    if n < 2:
        return 1.0
    conc = disc = ta = tb = 0
    for i in range(n):
        for j in range(i + 1, n):
            da = pairs[i][0] - pairs[j][0]
            db = pairs[i][1] - pairs[j][1]
            if da == 0 and db == 0:
                continue
            if da == 0:
                ta += 1
                continue
            if db == 0:
                tb += 1
                continue
            if (da > 0) == (db > 0):
                conc += 1
            else:
                disc += 1
    denom = ((conc + disc + ta) * (conc + disc + tb)) ** 0.5
    return (conc - disc) / denom if denom else 1.0


def dedup_nets(rs: list[dict]) -> list[dict]:
    """Одна сеть = один digest.  При коллизии tag (ripple == точка D=n-1,
    alias-строки) оставляем одну строку, предпочитая референс -- чтобы
    имя ripple/BK не пропадало из списков Pareto."""
    by: dict[str, dict] = {}
    for r in rs:
        d = r["digest"]
        if (d not in by or (r["kind"] == "reference"
                            and by[d]["kind"] != "reference")):
            by[d] = r
    return list(by.values())


def main() -> None:
    rows = []
    seen = set()
    for l in (OUT / "stage_d_results.jsonl").read_text().splitlines():
        if not l.strip():
            continue
        r = json.loads(l)
        # дедуп: повторные прогоны. tag входит в ключ сознательно:
        # референс с digest коллизии (ripple == крайняя tail-точка) -- одна
        # сеть с точкой фронта, но строка референса нужна для анализа BK/refs
        dk = (r.get("key"), r.get("tag"))
        if dk in seen:
            continue
        seen.add(dk)
        rows.append(r)
    # жёсткий фильтр: abc_dch/full, успешный map, пройденная equiv, есть
    # post-route delay
    rows = [r for r in rows
            if (r.get("flow") == "abc_dch" or "|abc_dch|" in r.get("key", ""))
            and r.get("map_ok") and r.get("equiv_ok") is True
            and r.get("pr_cp_delay") is not None]
    groups = defaultdict(list)
    for r in rows:
        groups[(r["profile"], r["n"], r["pdk"])].append(r)

    analysis = {}
    report = ["# Этап E: post-route анализ (abc_dch/full, verified)", ""]
    for (prof, n, pdk), rs in sorted(groups.items()):
        if len(rs) < 4:
            continue
        unit_adp = {r["key"]: float(Fr(r["unit_D"])) * r["unit_size"]
                    for r in rs}
        pr_adp = {r["key"]: r["pr_cp_delay"] * r["pr_area"] for r in rs}
        unit_d = {r["key"]: float(Fr(r["unit_D"])) for r in rs}
        pr_d = {r["key"]: r["pr_cp_delay"] for r in rs}

        rank_unit_d = sorted(unit_d, key=unit_d.get)
        rank_pr_d = sorted(pr_d, key=pr_d.get)
        rank_unit_adp = sorted(unit_adp, key=unit_adp.get)
        rank_pr_adp = sorted(pr_adp, key=pr_adp.get)
        tau_d = kendall_tau_b(rank_unit_d, rank_pr_d, unit_d, pr_d)
        tau_adp = kendall_tau_b(rank_unit_adp, rank_pr_adp, unit_adp, pr_adp)

        unit_size = {r["key"]: r["unit_size"] for r in rs}
        unit_status = pareto_status(
            [{"key": k, "unit_size": v, "unit_D_f": unit_d[k]}
             for k, v in unit_size.items()],
            "unit_size", "unit_D_f")
        pr_status = pareto_status(
            [{"key": r["key"], "pr_area": r["pr_area"],
              "pr_cp_delay": r["pr_cp_delay"]} for r in rs],
            "pr_area", "pr_cp_delay")

        ent = {
            # уникальные сети (digest), не строки: alias-строки
            # референсов не дублируются
            "networks": len({r["digest"] for r in rs}),
            # engineer-оценки без сертификата: участвуют в метриках, но
            # называются candidates, не optimal front points
            "uncertified_candidates": sorted(
                r["tag"] for r in rs if not r.get("certified", True)),
            "pareto_pr_within_set": sorted(
                r["tag"] for r in dedup_nets(rs) if pr_status[r["key"]]),
            "pareto_unit_within_set": sorted(
                r["tag"] for r in dedup_nets(rs) if unit_status[r["key"]]),
            "kendall_tau_b_delay": round(tau_d, 3),
            "kendall_tau_b_adp": round(tau_adp, 3),
        }
        bk = next((r for r in rs if r["tag"] == "ref:brent_kung"), None)
        if bk:
            dominators = [r for r in dedup_nets(rs)
                          if (r["pr_area"] < bk["pr_area"]
                              and r["pr_cp_delay"] <= bk["pr_cp_delay"])
                          or (r["pr_area"] <= bk["pr_area"]
                              and r["pr_cp_delay"] < bk["pr_cp_delay"])]
            ent["bk"] = {
                "on_pr_pareto": pr_status[bk["key"]],
                "dominated_by": sorted(r["tag"] for r in dominators),
                "gains_by_dominator": {
                    r["tag"]: {
                        "area_pct": round(100 * (bk["pr_area"] - r["pr_area"])
                                          / bk["pr_area"], 1),
                        "delay_pct": round(
                            100 * (bk["pr_cp_delay"] - r["pr_cp_delay"])
                            / bk["pr_cp_delay"], 1),
                    } for r in dominators},
            }
        rip = next((r for r in rs if r["tag"] == "ref:ripple"), None)
        if rip:
            ent["ripple"] = {
                "pr_area": rip["pr_area"], "pr_delay": rip["pr_cp_delay"],
                "on_pr_pareto_within_set": pr_status[rip["key"]],
                "on_unit_pareto": unit_status[rip["key"]],
            }
        analysis[f"{prof}/n{n}/{pdk}"] = ent

        report.append(f"## {prof} N={n} {pdk}")
        report.append("")
        report.append(f"- сетей: {ent['networks']}; "
                      f"uncertified candidates: "
                      f"{len(ent['uncertified_candidates'])}")
        report.append(f"- tau-b(delay)={ent['kendall_tau_b_delay']}; "
                      f"tau-b(ADP)={ent['kendall_tau_b_adp']}")
        report.append(f"- post-route Pareto (within evaluated set): "
                      f"{', '.join(ent['pareto_pr_within_set'])}")
        report.append(f"- unit Pareto: {', '.join(ent['pareto_unit_within_set'])}")
        if "bk" in ent:
            b = ent["bk"]
            report.append(f"- BK: pr_pareto={b['on_pr_pareto']}; "
                          f"доминаторы: {b['dominated_by']}")
            for tag, g in sorted(b["gains_by_dominator"].items()):
                report.append(
                    f"    vs {tag}: area {g['area_pct']}%, delay {g['delay_pct']}%")
        if "ripple" in ent:
            rp = ent["ripple"]
            report.append(
                f"- ripple: pr_area={rp['pr_area']} pr_delay={rp['pr_delay']} "
                f"pr_pareto={rp['on_pr_pareto_within_set']} "
                f"unit_pareto={rp['on_unit_pareto']}")
        report.append("")

    (OUT / "stage_e_analysis.json").write_text(
        json.dumps(analysis, indent=1, ensure_ascii=False))
    (OUT / "stage_e_report.md").write_text("\n".join(report))
    print(f"analysis: {len(analysis)} groups -> {OUT / 'stage_e_report.md'}")


if __name__ == "__main__":
    main()
