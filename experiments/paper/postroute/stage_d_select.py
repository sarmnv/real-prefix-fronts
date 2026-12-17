#!/usr/bin/env python3
"""Этап D-1 (полный фронт): каждая сертифицированная точка с свидетелем.

В отличие от точечной выборки (fastest/smallest/knee), мапим весь фронт:
по одной сети на каждую достижимую задержку (~20-60 точек на профиль),
плюс референсы ripple/BK/Sklansky/KS.  Точки без witness (оценочные из
решётки) пропускаются -- реализовать нечего.

Выход: out/stage_d_selection.json  (поле kind: front_point/reference,
tag: f"D={D}" / ref:<name>)
"""
from __future__ import annotations

import argparse
import json
from fractions import Fraction as Fr

from config import DB, OUT
from witness import witness_digest
import profiles as P
from prefix_fronts.cellmap.model import evaluate_rows
from prefix_fronts.constructors.classic import CONSTRUCTORS
from prefix_fronts.store import FrontStore, front_from_dict
from prefix_fronts.thresholds import d_eq, d_ripple


def zone_of(D: Fr, deq: Fr, drip: Fr, source: str = "") -> str:
    # таксономия статьи: deficiency band [.., D_eq), equality zone
    # I_eq = [D_eq, D_ripple] (lattice vs intermediate), strict tail
    # (D_ripple, D_max].  D_ripple -- ПОСЛЕДНЯЯ точка equality lattice,
    # не первая точка tail
    if D < deq:
        return "deficiency"
    if D <= drip:
        return ("equality_lattice" if (D - deq).denominator == 1
                else "equality_intermediate")
    return "tail"


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--n", type=int, nargs="+", default=[16, 32, 64],
                    help="для каких разрядностей собирать выборку; файл "
                         "перезаписывается ЦЕЛИКОМ -- указав подмножество, "
                         "вы ИСКЛЮЧИТЕ остальные из батча")
    args = ap.parse_args()
    store = FrontStore(DB)
    sel = []
    eng = {}
    eng_kind = {}
    # engineer-дампы: exact предпочитается, иначе budget (LP-free режим)
    for f in sorted((OUT / "engineer").glob("*.json")):
        name, n, kind = f.stem.rsplit("_", 2)
        k = (name, int(n.lstrip("n")))
        if k in eng and kind != "exact":
            continue
        eng[k] = front_from_dict(json.loads(f.read_text()))
        eng_kind[k] = kind

    for n in args.n:
        for name in P.all_profiles(n):
            a = P.get(name, n)
            engineer = (name, n) in eng
            front = eng.get((name, n)) or store.get(a, "exact")
            if front is None:
                continue
            deq, drip = d_eq(a), d_ripple(a)
            for p in front.points:
                if not (p.size is not None and p.witness):
                    continue
                # engineer-фронты (rand_q) -- неcertified оценки; берём их
                # только из engineer-дампов и явно помечаем certified=False
                if not p.certified and not engineer:
                    continue
                D = Fr(str(p.D))
                sel.append({
                    "profile": name, "n": n, "tag": f"D={D}",
                    "D": str(D), "size": p.size,
                    "zone": zone_of(D, deq, drip, p.source),
                    "source": p.source, "witness": p.witness,
                    "digest": witness_digest(p.witness, n),
                    "kind": "front_point",
                    # у engineer-дампов вид фронта -- из имени файла
                    # (exact/budget), а не жёстко "exact"
                    "front_kind": eng_kind.get((name, n), "exact"),
                    "certified": bool(p.certified),
                })
            # бюджетный фронт: для сравнения post-route trade-offs
            # exact vs budget (статья: budget Pareto -- основной объект)
            if not engineer:
                bfront = store.get(a, "budget")
                if bfront is not None:
                    for p in bfront.points:
                        if not (p.size is not None and p.witness):
                            continue
                        D = Fr(str(p.D))
                        sel.append({
                            "profile": name, "n": n, "tag": f"B={D}",
                            "D": str(D), "size": p.size,
                            "zone": zone_of(D, deq, drip, p.source),
                            "source": p.source, "witness": p.witness,
                            "digest": witness_digest(p.witness, n),
                            "kind": "front_point", "front_kind": "budget",
                            "certified": bool(p.certified),
                        })
            for cname, f in CONSTRUCTORS.items():
                rows = f(n)
                _, outputs, _ = evaluate_rows(rows, a)
                sel.append({
                    "profile": name, "n": n, "tag": f"ref:{cname}",
                    "D": str(max(outputs)),
                    "size": sum(r.bit_count() - 1 for r in rows),
                    "zone": zone_of(max(outputs), deq, drip,
                                    "classic_constructor"),
                    "source": "classic_constructor", "witness": rows,
                    "digest": witness_digest(rows, n),
                    "kind": "reference", "certified": True,
                })

    (OUT / "stage_d_selection.json").write_text(
        json.dumps(sel, indent=1, ensure_ascii=False))
    from collections import Counter
    c = Counter((e["profile"], e["n"]) for e in sel)
    print(f"selection: {len(sel)} entries")
    for k, v in sorted(c.items()):
        print(" ", k, v)


if __name__ == "__main__":
    main()
