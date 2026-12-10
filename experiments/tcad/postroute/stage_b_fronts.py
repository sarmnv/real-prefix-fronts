#!/usr/bin/env python3
"""Этап B: exact+budget фронты N=32/64 для профилей postroute.

Пишет в db/ (FrontStore, сертифицированные записи) и в out/:
  fronts_summary.jsonl -- построчно: профиль, вид, точки, open, complete, время

Integer-профили (m05/d05/block/spike_first/latebit) -- теоремный путь,
секунды.  rand_q -- рациональный, дефект/промежуточные через LP-оракул
с пер-точечным таймаутом; незакрытое остаётся open с сертифицированной
скобкой (честный статус, не претензия на complete).
"""
from __future__ import annotations

import argparse
import json
import time

from config import DB, OUT
import profiles as P
from prefix_fronts.store import FrontStore


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--n", type=int, nargs="+", default=[16, 32, 64])
    ap.add_argument("--build-timeout", type=float, default=60.0)
    ap.add_argument("--refine-timeout", type=float, default=600.0)
    ap.add_argument("--profiles", nargs="+", default=None,
                    help="подмножество имён профилей (по умолчанию все)")
    ap.add_argument("--kinds", nargs="+", default=["exact", "budget"],
                    choices=["exact", "budget"],
                    help="какие виды фронтов строить")
    ap.add_argument("--no-refine", action="store_true")
    ap.add_argument("--oracle", action="store_true",
                    help="разрешить общий LP/search при незакрытых точках")
    ap.add_argument("--engineer", action="store_true",
                    help="certify=False; НЕ писать в db, дамп в out/engineer; "
                         "LP НЕ вызывается никогда (жёстко)")
    ap.add_argument("--use-cache", action="store_true",
                    help="не пересобирать: взять готовое из db "
                         "(get_or_build). ПО УМОЛЧАНИЮ фронты строятся "
                         "СО СВИДЕТЕЛЯМИ и перезаписывают db -- выборка/P&R "
                         "требуют witness у каждой точки, в т.ч. tail")
    ap.add_argument("--lin-max-calls", type=int, default=None,
                    help="бюджет состояний Lin-ДП (по умолчанию 3M; точки, "
                         "капнувшие при 3M (lin_capped), досчитываются "
                         "бОльшим бюджетом -- теоремный путь, без LP)")
    args = ap.parse_args()
    lin_kw = ({"lin_max_calls": args.lin_max_calls}
              if args.lin_max_calls else {})

    store = FrontStore(DB)
    OUT.mkdir(parents=True, exist_ok=True)
    log = open(OUT / "fronts_summary.jsonl", "a", buffering=1)

    for n in args.n:
        for name, a in P.all_profiles(n).items():
            if args.profiles and name not in args.profiles:
                continue
            for kind in args.kinds:
                t0 = time.perf_counter()
                try:
                    if args.engineer:
                        from prefix_fronts.build import (build_budget_front,
                                                  build_exact_front)
                        builder = (build_exact_front if kind == "exact"
                                   else build_budget_front)
                        # Engineer mode never invokes LP/search and marks
                        # its values as uncertified.
                        front = builder(a, timeout_s=args.build_timeout,
                                        certify=False, with_witnesses=True,
                                        allow_oracle=False, **lin_kw)
                    elif args.use_cache:
                        front = store.get_or_build(
                            a, kind, timeout_s=args.build_timeout,
                            assume_lin_dp=True, allow_oracle=args.oracle)
                    else:
                        from prefix_fronts.build import (build_budget_front,
                                                  build_exact_front)
                        builder = (build_exact_front if kind == "exact"
                                   else build_budget_front)
                        front = builder(a, timeout_s=args.build_timeout,
                                        with_witnesses=True,
                                        assume_lin_dp=True,
                                        allow_oracle=args.oracle, **lin_kw)
                        store.put(front, overwrite=True)
                    op = sum(1 for p in front.points if not p.certified)
                    closed = 0
                    if op and not args.no_refine and not args.engineer:
                        front, closed = store.refine(
                            a, kind, timeout_s=args.refine_timeout)
                        op = sum(1 for p in front.points if not p.certified)
                except Exception as exc:  # noqa: BLE001
                    log.write(json.dumps({
                        "profile": name, "n": n, "kind": kind,
                        "error": f"{type(exc).__name__}: {exc}",
                    }, ensure_ascii=False) + "\n")
                    print(f"[{name}/n{n}/{kind}] ERROR {exc}", flush=True)
                    continue
                dt = time.perf_counter() - t0
                row = {
                    "profile": name, "n": n, "kind": kind,
                    "points": len(front.points), "open": op,
                    "refined_closed": closed, "complete": front.complete,
                    "wall_s": round(dt, 1),
                    "sources": sorted({p.source for p in front.points}),
                }
                if args.engineer:
                    from prefix_fronts.store import _front_to_json
                    row["engineer"] = True
                    ed = OUT / "engineer"
                    ed.mkdir(parents=True, exist_ok=True)
                    (ed / f"{name}_n{n}_{kind}.json").write_text(
                        json.dumps(_front_to_json(front), indent=1))
                log.write(json.dumps(row, ensure_ascii=False) + "\n")
                print(f"[{name}/n{n}/{kind}] pts={len(front.points)} "
                      f"open={op} complete={front.complete} {dt:.0f}s",
                      flush=True)
    log.close()


if __name__ == "__main__":
    main()
