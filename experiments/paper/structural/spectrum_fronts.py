"""Compute zone-wise spectrum and completed budget-front cardinalities."""
from __future__ import annotations

import argparse
import json
import os
from pathlib import Path

from fixed_profiles import integer_profiles, rational_profiles
from prefix_fronts.build import build_budget_front
from prefix_fronts.classify import classify

PAPER_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_OUT = PAPER_ROOT / "out" / "spectrum_fronts.json"
ARTICLE_PROFILES = [
    "uniform", "head", "bell", "late", "rand", "uniform_h", "single_h",
    "single_t", "bell_h", "rand_h", "first_h", "early_h", "bellq",
]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--n", type=int, default=32)
    parser.add_argument("--profiles", nargs="+", default=ARTICLE_PROFILES)
    parser.add_argument("--output", type=Path,
                        default=Path(os.environ.get("SPECTRUM_OUT", DEFAULT_OUT)))
    args = parser.parse_args()

    available = {**integer_profiles(args.n), **rational_profiles(args.n)}
    rows = []
    for name in args.profiles:
        arrivals = available[name]
        zones = classify(arrivals)
        front = build_budget_front(
            arrivals, assume_lin_dp=True, allow_oracle=False, timeout_s=60,
        )
        counts = {
            zone: len(zones.of_zone(zone))
            for zone in ("deficiency", "equality", "intermediate", "tail")
        }
        row = {
            "profile": name,
            "n": args.n,
            "spectrum": len(zones.delays),
            **counts,
            "equality_zone": counts["equality"] + counts["intermediate"],
            "budget": sum(point.certified for point in front.points),
            "open": sum(not point.certified for point in front.points),
            "complete": zones.complete and front.complete,
        }
        rows.append(row)
        print(row, flush=True)
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(rows, indent=1))


if __name__ == "__main__":
    main()
