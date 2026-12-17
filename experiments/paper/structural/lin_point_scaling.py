"""Measure pointwise Lin-DP budget queries across the deficiency band."""
from __future__ import annotations

import argparse
import json
import os
import time
from pathlib import Path

from fixed_profiles import integer_profiles, rational_profiles
from prefix_fronts.cellmap.model import evaluate_rows
from prefix_fronts.constructors.real_lin import lin_candidate
from prefix_fronts.thresholds import d_eq, d_min

PAPER_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_OUT = PAPER_ROOT / "out" / "lin_point_scaling.json"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--profile", default="head")
    parser.add_argument("--n", type=int, default=32)
    parser.add_argument("--from-delay", type=int)
    parser.add_argument("--to-delay", type=int)
    parser.add_argument("--max-calls", type=int, default=3_000_000)
    parser.add_argument("--output", type=Path,
                        default=Path(os.environ.get("LIN_SCALING_OUT", DEFAULT_OUT)))
    args = parser.parse_args()

    profiles = {**integer_profiles(args.n), **rational_profiles(args.n)}
    arrivals = profiles[args.profile]
    first = args.from_delay if args.from_delay is not None else int(d_min(arrivals))
    last = args.to_delay if args.to_delay is not None else int(d_eq(arrivals)) - 1
    points = []
    for delay in range(first, last + 1):
        started = time.monotonic()
        candidate = lin_candidate(arrivals, delay, exact=False,
                                  max_calls=args.max_calls)
        elapsed = time.monotonic() - started
        point = {"D": delay, "time_s": elapsed,
                 "resolved": candidate is not None}
        if candidate is not None:
            cost, rows, *_ = candidate
            replay_cost, outputs, _ = evaluate_rows(list(rows), arrivals)
            if replay_cost != cost or max(outputs) > delay:
                raise RuntimeError(f"witness replay failed at D={delay}")
            point["cost"] = cost
            point["actual_delay"] = str(max(outputs))
        points.append(point)
        print(point, flush=True)
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps({
            "profile": args.profile,
            "n": args.n,
            "kind": "budget",
            "max_calls": args.max_calls,
            "points": points,
        }, indent=1))


if __name__ == "__main__":
    main()
