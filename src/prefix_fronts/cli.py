"""Command-line interface for prefix-front construction and inspection."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from . import __version__
from .build import build_budget_front, build_exact_front
from .classify import classify
from .plot import plot_front
from .store import read_front, write_front
from .cellmap.model import parse_profile


def _write_json(data, path) -> None:
    text = json.dumps(data, indent=1) + "\n"
    if path is None:
        print(text, end="")
    else:
        output = Path(path)
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(text)


def _zone_record(zone) -> dict:
    return {
        "profile": [str(x) for x in zone.profile],
        "complete": zone.complete,
        "thresholds": {
            "d_min": str(zone.d_min),
            "d_eq": str(zone.d_eq),
            "d_ripple": str(zone.d_ripple),
            "d_max": str(zone.d_max),
            "c_max": zone.c_max,
            "f": str(zone.f),
        },
        "counts": {
            name: len(zone.of_zone(name))
            for name in ("deficiency", "equality", "intermediate", "tail")
        },
        "delays": [
            {"D": str(delay), "zone": zone.labels[delay]}
            for delay in zone.delays
        ],
        "residual": [str(delay) for delay in zone.residual],
    }


def _add_build_arguments(subparser, kind: str) -> None:
    subparser.add_argument(
        "--arrivals", required=True,
        help="comma-separated arrival times, for example 0, 0, 1/2, 2")
    subparser.add_argument("--output", required=True, help="output JSON file")
    subparser.add_argument(
        "--timeout-s", type=float, default=None,
        help="soft per-point wall-clock limit in seconds")
    subparser.add_argument(
        "--witnesses", action="store_true",
        help="recover and store attaining networks")
    subparser.add_argument(
        "--assume-lin-dp", action="store_true",
        help="accept the nonuniform integer Lin-DP exactness premise")
    subparser.add_argument(
        "--no-oracle", action="store_true",
        help="leave points open instead of using general LP/search")
    subparser.add_argument(
        "--uncertified", action="store_true",
        help="allow explicitly uncertified engineering estimates")
    subparser.add_argument(
        "--lin-max-calls", type=int, default=3_000_000,
        help="maximum Lin-DP state calls per point")
    subparser.set_defaults(kind=kind)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="prefix-fronts",
        description="Compute exact-delay and budget fronts of prefix networks.")
    parser.add_argument("--version", action="version", version=__version__)
    subparsers = parser.add_subparsers(dest="command", required=True)

    classify_parser = subparsers.add_parser(
        "classify", help="compute thresholds and classify achievable delays")
    classify_parser.add_argument("--arrivals", required=True)
    classify_parser.add_argument("--output", help="optional output JSON file")

    for kind in ("exact", "budget"):
        subparser = subparsers.add_parser(
            kind, help=f"build the {kind} front")
        _add_build_arguments(subparser, kind)

    plot_parser = subparsers.add_parser(
        "plot", help="plot a stored front JSON record")
    plot_parser.add_argument("record", help="input front JSON file")
    plot_parser.add_argument("--output", required=True, help="output image")
    return parser


def main(argv=None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.command == "classify":
        zone = classify(parse_profile(args.arrivals))
        _write_json(_zone_record(zone), args.output)
        return 0

    if args.command == "plot":
        plot_front(read_front(args.record), path=args.output)
        return 0

    profile = parse_profile(args.arrivals)
    if args.uncertified and args.assume_lin_dp:
        parser.error("--uncertified and --assume-lin-dp are mutually exclusive")
    kwargs = {
        "timeout_s": args.timeout_s,
        "with_witnesses": args.witnesses,
        "assume_lin_dp": args.assume_lin_dp,
        "certify": not args.uncertified,
        "lin_max_calls": args.lin_max_calls,
    }
    if args.kind == "exact":
        front = build_exact_front(
            profile, allow_oracle=False if args.no_oracle else None, **kwargs)
    else:
        front = build_budget_front(
            profile, allow_oracle=not args.no_oracle, **kwargs)
    output = write_front(front, args.output)
    summary = {
        "kind": front.kind,
        "output": str(output),
        "complete": front.complete,
        "points": len(front.points),
        "open": sum(not point.certified for point in front.points),
        "assumptions": front.assumptions,
    }
    print(json.dumps(summary))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
