"""Render Markdown tables from the published structural JSON records."""
from __future__ import annotations

import argparse
import json
import statistics
from pathlib import Path

PAPER_ROOT = Path(__file__).resolve().parents[1]
PROFILE_ORDER = [
    "uniform", "head", "bell", "late", "rand", "uniform_h", "single_h",
    "single_t", "bell_h", "rand_h", "first_h", "early_h", "bellq",
]
QUADRANTS = {
    "бюджет×integer": ("Budget", "Integer"),
    "точный×integer": ("Exact", "Integer"),
    "бюджет×rational": ("Budget", "Real"),
    "точный×rational": ("Exact", "Real"),
}


def read_json(directory: Path, name: str):
    path = directory / name
    return json.loads(path.read_text()) if path.is_file() else None


def approximate(value: float) -> str:
    if value >= 10:
        return str(round(value))
    if value >= 1:
        return f"{value:.1f}"
    return f"{value:.2g}"


def seconds(value: float) -> str:
    if value < 0.01:
        return "<0.01"
    return approximate(value)


def spectrum_table(data) -> list[str]:
    if not data:
        return []
    lines = [
        "## Zone-wise spectrum and budget-front cardinalities",
        "",
        "| Profile | Spectrum | Deficiency | Equality zone | Strict tail | Budget | Open |",
        "|---|---:|---:|---:|---:|---:|---:|",
    ]
    if isinstance(data, dict):
        for name in PROFILE_ORDER:
            zones = data.get(name)
            if zones is None:
                continue
            spectrum = sum(zones[z][0] for z in zones)
            budget = sum(zones[z][1] for z in zones)
            opened = sum(zones[z][2] for z in zones)
            equality = zones["equality"][0] + zones["intermediate"][0]
            lines.append(
                f"| `{name}` | {spectrum} | {zones['deficiency'][0]} | "
                f"{equality} | {zones['tail'][0]} | {budget} | {opened} |"
            )
    else:
        for row in data:
            lines.append(
                f"| `{row['profile']}` | {row['spectrum']} | "
                f"{row['deficiency']} | {row['equality_zone']} | "
                f"{row['tail']} | {row['budget']} | {row['open']} |"
            )
    lines.append("")
    return lines


def quadrant_table(rows) -> list[str]:
    if not rows:
        return []
    shared_real = {"uniform_h", "single_h", "single_t", "bell_h", "rand_h",
                   "first_h", "early_h"}
    lines = [
        "## Complete-front running times",
        "",
        "Median and maximum over completed fronts in five integer families or "
        "seven shared-fraction real families. Times are in seconds.",
        "",
        "| Front | Profile | N=8 | N=16 | N=32 | N=64 | N=128 |",
        "|---|---|---:|---:|---:|---:|---:|",
    ]
    for quadrant, (front, profile) in QUADRANTS.items():
        cells = []
        for n in (8, 16, 32, 64, 128):
            times = [
                row["wall_s"] for row in rows
                if row["quadrant"] == quadrant and row["n"] == n
                and row.get("complete") and row.get("wall_s") is not None
                and (profile == "Integer" or row["profile"] in shared_real)
            ]
            if not times:
                cells.append("—")
            elif max(times) < 0.01:
                cells.append("<0.01")
            else:
                cells.append(
                    f"{approximate(statistics.median(times))}"
                    f"–{approximate(max(times))}"
                )
        lines.append(f"| {front} | {profile} | " + " | ".join(cells) + " |")
    lines.append("")
    return lines


def stress_table(rows) -> list[str]:
    if not rows:
        return []
    selected = [r for r in rows if r["quadrant"] == "бюджет×rational"
                and r["profile"] in {"randq", "bellq"}]
    if not selected:
        return []
    lines = [
        "## Heterogeneous-fraction budget-front stress runs",
        "",
        "Parentheses give unresolved deficiency-band points.",
        "",
        "| Profile | N=8 | N=16 | N=32 | N=64 | N=128 |",
        "|---|---:|---:|---:|---:|---:|",
    ]
    for profile in ("randq", "bellq"):
        cells = []
        for n in (8, 16, 32, 64, 128):
            row = next((r for r in selected if r["profile"] == profile and r["n"] == n), None)
            if row is None:
                cells.append("—")
            else:
                suffix = f" ({row['open']})" if row.get("open") else ""
                cells.append(f"{row['wall_s']:.2f}{suffix}")
        lines.append(f"| `{profile}` | " + " | ".join(cells) + " |")
    lines.append("")
    return lines


def pointwise_table(rows) -> list[str]:
    if not rows:
        return []
    lines = [
        "## Pointwise baseline",
        "",
        "Median accumulated time per profile, in seconds. "
        "An asterisk marks aggregates containing resource-limited LP queries.",
        "",
        "| Front × profile | N | Lin-DP | LP | LP-limited profiles |",
        "|---|---:|---:|---:|---:|",
    ]
    for quadrant, (front, profile) in QUADRANTS.items():
        expected = 5 if profile == "Integer" else 7
        for n in (8, 16):
            selected = [r for r in rows if r["quadrant"] == quadrant and r["n"] == n]
            if not selected:
                continue
            lin = ("—" if front == "Exact" else
                   seconds(statistics.median(r["lin_s"] for r in selected)))
            limited = sum(r["lp_fail"] > 0 for r in selected)
            if len(selected) < expected and front == "Exact" and profile == "Real":
                lp = "not reported"
            else:
                lp = seconds(statistics.median(r["lp_s"] for r in selected))
            suffix = " *" if limited else ""
            lines.append(
                f"| {front} × {profile} | {n} | {lin} | {lp}{suffix} | "
                f"{limited}/{len(selected)} |"
            )
    lines.append("")
    return lines


def boundary_table(rows) -> list[str]:
    if not rows:
        return []
    lines = [
        "## Equality-boundary computation",
        "",
        "| Profile | N | Direct, s | Pushdown, s | Agree |",
        "|---|---:|---:|---:|---|",
    ]
    for profile in sorted({r["profile"] for r in rows}):
        for n in sorted({r["n"] for r in rows if r["profile"] == profile}):
            selected = [r for r in rows if r["profile"] == profile and r["n"] == n]
            values = {}
            for method in ("direct", "pushdown"):
                row = next((r for r in selected if r["method"] == method), None)
                values[method] = "—" if row is None or "error" in row else f"{row['wall_s']:.4f}"
            pushdown = next((r for r in selected if r["method"] == "pushdown"), None)
            agreement = "—" if pushdown is None else str(pushdown.get("agrees_with_direct"))
            lines.append(
                f"| `{profile}` | {n} | {values['direct']} | "
                f"{values['pushdown']} | {agreement} |"
            )
    lines.append("")
    return lines


def lin_table(data) -> list[str]:
    if not data:
        return []
    lines = [
        "## Lin-DP point scaling",
        "",
        f"Profile `{data['profile']}`, N={data['n']}.",
        "",
        "| D | Time, s | Cost | Resolved |",
        "|---:|---:|---:|---|",
    ]
    for point in data["points"]:
        resolved = point.get("resolved", point.get("cost") != "None")
        cost = point.get("cost", "—")
        lines.append(
            f"| {point['D']} | {point['time_s']:.4f} | {cost} | {resolved} |"
        )
    lines.append("")
    return lines


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input-dir", type=Path,
                        default=PAPER_ROOT / "results" / "structural")
    parser.add_argument("--output", type=Path,
                        default=PAPER_ROOT / "out" / "structural_tables.md")
    args = parser.parse_args()

    lines = ["# Structural experiment tables", ""]
    for renderer, filename in (
        (boundary_table, "boundary_methods.json"),
        (spectrum_table, "spectrum_fronts.json"),
        (spectrum_table, "spectrum32_front_zones.json"),
        (pointwise_table, "lp_vs_lin_raw.json"),
        (quadrant_table, "quadrants_fixed.json"),
        (stress_table, "quadrants_fixed.json"),
        (lin_table, "lin_point_scaling.json"),
        (lin_table, "lin32_head_budget.json"),
    ):
        data = read_json(args.input_dir, filename)
        if data is not None:
            lines.extend(renderer(data))
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text("\n".join(lines))
    print(args.output)


if __name__ == "__main__":
    main()
