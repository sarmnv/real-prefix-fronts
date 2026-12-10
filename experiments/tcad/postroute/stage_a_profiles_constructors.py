#!/usr/bin/env python3
"""Этап A: профили + sanity-регрессия конструкторов (in-model, unit-delay).

Выходы (все -- в папке postroute/out/):
  stage_a_profiles.json      -- канонические профили, пороги, флаги
  stage_a_constructors.json  -- in-model размер/глубина конструкторов
  stage_a_report.md          -- человекочитаемый отчёт

Sanity-конструкторы: ripple/BK/Sklansky/Kogge-Stone обязаны
воспроизводить классические формулы в модели CellMap.  KS: бит y строки
x -- интервал [y,x]; нижний конец нового интервала на шаге step --
max(0, i-2*step+1) (операнд читается из позиции i-step); старая
кодировка i-step давала невалидную сеть, которую legalize перестраивал.
Исправлено по рецензии 2026-12-08: textbook KS в модели существует
(49 клеток/depth 4 при N=16, 129/5 при N=32, 321/6 при N=64).
"""
from __future__ import annotations

import json
import time
from fractions import Fraction as Fr

from config import OUT
import profiles as P
from prefix_fronts import thresholds as T  # noqa: E402
from prefix_fronts.cellmap.model import check_validity, evaluate_rows  # noqa: E402
from prefix_fronts.constructors.classic import CONSTRUCTORS  # noqa: E402

OUT.mkdir(parents=True, exist_ok=True)

SIZES = tuple(int(x) for x in __import__("os").environ.get(
    "POSTROUTE_N", "32 64").split())


def constructor_stats(n: int) -> dict:
    a = (Fr(0),) * n
    rows_out = {}
    for name, f in CONSTRUCTORS.items():
        rows = f(n)
        ok, msg = check_validity(rows, n)
        if not ok:
            rows_out[name] = {"valid": False, "error": msg}
            continue
        cost, outputs, _ = evaluate_rows(rows, a)
        rows_out[name] = {
            "valid": True,
            "cells": cost,
            "unit_delay": str(max(outputs)),
        }
    log2n = n.bit_length() - 1
    rows_out["_expected_classic"] = {
        "ripple": {"cells": n - 1, "unit_delay": n - 1},
        "brent_kung": {"cells": 2 * n - 2 - log2n, "unit_delay": 2 * log2n - 2},
        "sklansky": {"cells": (n // 2) * log2n, "unit_delay": log2n},
        "kogge_stone": {"cells": n * log2n - n + 1, "unit_delay": log2n},
    }
    return rows_out


def main() -> None:
    prof_out = {}
    for n in SIZES:
        for name, a in P.all_profiles(n).items():
            key = f"{name}/n{n}"
            t0 = time.perf_counter()
            prof_out[key] = {
                "name": name,
                "n": n,
                "profile": [str(x) for x in a],
                "integer_profile": all(x.denominator == 1 for x in a),
                "thresholds": {
                    "d_min": str(T.d_min(a)),
                    "d_eq": str(T.d_eq(a)) if hasattr(T, "d_eq") else None,
                    "d_ripple": str(T.d_ripple(a)),
                    "d_max": str(T.d_max(a)),
                    "f": str(T.snir_f(a)),
                },
            }
            print(f"  {key}: {time.perf_counter() - t0:.3f}s", flush=True)

    cons_out = {f"n{n}": constructor_stats(n) for n in SIZES}

    (OUT / "stage_a_profiles.json").write_text(
        json.dumps(prof_out, indent=1, ensure_ascii=False))
    (OUT / "stage_a_constructors.json").write_text(
        json.dumps(cons_out, indent=1, ensure_ascii=False))

    lines = ["# Этап A: профили и sanity конструкторов", ""]
    lines.append("## Профили и пороги")
    lines.append("")
    lines.append("| профиль | N | integer | d_min | d_eq | d_ripple | d_max |")
    lines.append("|---|---|---|---|---|---|---|")
    for key, d in prof_out.items():
        th = d["thresholds"]
        lines.append(
            f"| {d['name']} | {d['n']} | {d['integer_profile']} | "
            f"{th['d_min']} | {th['d_eq']} | {th['d_ripple']} | {th['d_max']} |")
    lines.append("")
    lines.append("## Конструкторы (in-model, unit-delay, uniform arrivals)")
    for n in SIZES:
        lines.append("")
        lines.append(f"### N={n}")
        lines.append("")
        lines.append("| сеть | клетки | unit-delay | классика (клетки/depth) | статус |")
        lines.append("|---|---|---|---|---|")
        c = cons_out[f"n{n}"]
        exp = c["_expected_classic"]
        for name in ("ripple", "brent_kung", "sklansky", "kogge_stone"):
            got, want = c[name], exp[name]
            status = "OK" if (got["cells"], got["unit_delay"]) == (
                want["cells"], str(want["unit_delay"])) else "MISMATCH"
            lines.append(
                f"| {name} | {got['cells']} | {got['unit_delay']} | "
                f"{want['cells']}/{want['unit_delay']} | {status} |")

    (OUT / "stage_a_report.md").write_text("\n".join(lines) + "\n")
    print("stage A done ->", OUT)


if __name__ == "__main__":
    main()
