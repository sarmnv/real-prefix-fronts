"""Measure direct and pushdown equality-boundary computation."""
from __future__ import annotations

import argparse
import json
import os
import time
from pathlib import Path

from fixed_profiles import integer_profiles, rational_profiles
from prefix_fronts.thresholds import equality_zone

PAPER_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_OUT = PAPER_ROOT / "out" / "boundary_methods.json"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--n", type=int, nargs="+", default=[16, 32, 64, 128])
    parser.add_argument("--pushdown-n", type=int, nargs="*", default=[16, 32])
    parser.add_argument("--all-profiles", action="store_true")
    parser.add_argument("--output", type=Path,
                        default=Path(os.environ.get("BOUNDARY_OUT", DEFAULT_OUT)))
    args = parser.parse_args()

    rows = []
    for n in args.n:
        profiles = {**integer_profiles(n), **rational_profiles(n)}
        if not args.all_profiles:
            profiles = {"uniform": profiles["uniform"]}
        for name, arrivals in profiles.items():
            for method in ("direct", "pushdown"):
                if method == "pushdown" and n not in args.pushdown_n:
                    continue
                started = time.monotonic()
                try:
                    zone = equality_zone(arrivals, with_witnesses=False,
                                         method=method)
                    row = {
                        "profile": name,
                        "n": n,
                        "method": method,
                        "wall_s": time.monotonic() - started,
                        "D_eq": str(zone["D_eq"]),
                        "C_max": zone["C_max"],
                    }
                    if method == "pushdown":
                        row["stats"] = zone.get("stats", {})
                except Exception as exc:
                    row = {
                        "profile": name,
                        "n": n,
                        "method": method,
                        "wall_s": time.monotonic() - started,
                        "error": f"{type(exc).__name__}: {exc}",
                    }
                rows.append(row)
                print(f"{method:8s} {name:10s} N={n:3d} "
                      f"{row['wall_s']:.4f}s", flush=True)
                args.output.parent.mkdir(parents=True, exist_ok=True)
                args.output.write_text(json.dumps(rows, indent=1, default=str))

    computed = {(r["profile"], r["n"], r["method"]): r for r in rows}
    for row in rows:
        if row["method"] != "pushdown" or "error" in row:
            continue
        direct = computed.get((row["profile"], row["n"], "direct"), {})
        row["agrees_with_direct"] = (
            direct.get("D_eq") == row["D_eq"]
            and direct.get("C_max") == row["C_max"]
        )
    args.output.write_text(json.dumps(rows, indent=1, default=str))


if __name__ == "__main__":
    main()
