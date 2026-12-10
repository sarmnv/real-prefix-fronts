#!/usr/bin/env python3
from __future__ import annotations

import json
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
matplotlib.rcParams["pdf.fonttype"] = 42
matplotlib.rcParams["ps.fonttype"] = 42
import matplotlib.pyplot as plt

from config import OUT as POSTROUTE_OUT

ROOT = POSTROUTE_OUT
OUT = ROOT / "figures" / "postroute_rampup_n64_nangate45"
OUT.parent.mkdir(parents=True, exist_ok=True)
ZONE_STYLE = {
    "equality_lattice": ("#159947", "o", "equality lattice"),
    "tail": ("#9467bd", "^", "strict tail"),
}
REF_STYLE = {
    "ref:ripple": ("#795548", "ripple"),
    "ref:brent_kung": ("#000000", "Brent–Kung"),
}


def nondominated(points):
    result = set()
    for p in points:
        dominated = any(
            q["digest"] != p["digest"]
            and ((q["area"] < p["area"] and q["delay"] <= p["delay"])
                 or (q["area"] <= p["area"] and q["delay"] < p["delay"]))
            for q in points)
        if not dominated:
            result.add(p["digest"])
    return result


rows = [json.loads(line) for line in (ROOT / "stage_d_results.jsonl").read_text().splitlines() if line.strip()]
rows = [r for r in rows if r["profile"] == "m05" and r["n"] == 64
        and r["pdk"] == "nangate45" and r.get("flow") == "abc_dch"
        and r.get("map_ok") and r.get("equiv_ok") is True
        and r.get("pr_cp_delay") is not None]
by_digest = {}
for r in rows:
    by_digest.setdefault(r["digest"], r)
refs = {r["tag"]: r for r in rows if r["kind"] == "reference"}
selection = [e for e in json.loads((ROOT / "stage_d_selection.json").read_text())
             if e["profile"] == "m05" and e["n"] == 64 and e["kind"] == "front_point"]
assert len(selection) == 93 and len(refs) == 4

fig, axes = plt.subplots(1, 2, figsize=(12.4, 4.6), sharex=False, sharey=False)
for ax, kind, title in zip(axes, ("exact", "budget"),
                           ("Exact-delay front", "Budget front")):
    entries = [e for e in selection if e.get("front_kind") == kind]
    pts = []
    seen = set()
    for e in entries:
        if e["digest"] in seen:
            continue
        seen.add(e["digest"])
        r = by_digest[e["digest"]]
        pts.append({"digest": e["digest"], "zone": e["zone"],
                    "area": r["pr_area"], "delay": r["pr_cp_delay"]})
    ref_pts = [{"digest": r["digest"], "area": r["pr_area"],
                "delay": r["pr_cp_delay"], "zone": "reference"}
               for r in refs.values()]
    nd = nondominated(pts + ref_pts)

    for zone, (color, marker, label) in ZONE_STYLE.items():
        zone_pts = [p for p in pts if p["zone"] == zone]
        for on in (False, True):
            sub = [p for p in zone_pts if (p["digest"] in nd) == on]
            if not sub:
                continue
            ax.plot([p["area"] for p in sub], [p["delay"] for p in sub],
                    marker, linestyle="none", markersize=6.3,
                    markerfacecolor=color,
                    markeredgecolor="black" if on else color,
                    markeredgewidth=0.8 if on else 0.55,
                    alpha=1.0 if on else 0.50,
                    label=label if on else None, zorder=3 if on else 2)

    for tag, (color, label) in REF_STYLE.items():
        r = refs[tag]
        ax.plot(r["pr_area"], r["pr_cp_delay"], "o", color=color,
                markersize=7.2, markerfacecolor=color,
                markeredgecolor="black", markeredgewidth=0.8,
                alpha=1.0, linestyle="none", label=label, zorder=5)

    ax.set_title(title, fontsize=11)
    ax.set_xlabel("Post-route area (µm²)", fontsize=9)
    ax.margins(x=0.07, y=0.10)
    ax.grid(True, linestyle=":", linewidth=0.5, color="#b0b0b0", alpha=0.55)
    ax.set_axisbelow(True)
    ax.tick_params(labelsize=8)

axes[0].set_ylabel("Critical-path delay (ps)", fontsize=9)
handles, labels = axes[0].get_legend_handles_labels()
for handle, label in zip(*axes[1].get_legend_handles_labels()):
    if label not in labels:
        handles.append(handle)
        labels.append(label)
fig.legend(handles, labels, loc="upper center", bbox_to_anchor=(0.5, 0.995),
           ncols=4, frameon=False, fontsize=8.5)
fig.tight_layout(rect=(0, 0, 1, 0.90))
fig.savefig(OUT.with_suffix(".pdf"))
fig.savefig(OUT.with_suffix(".png"), dpi=220)
plt.close(fig)
print(OUT.with_suffix(".pdf"))
