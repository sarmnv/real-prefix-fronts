#!/usr/bin/env python3
from __future__ import annotations

from fractions import Fraction as Fr

import matplotlib
matplotlib.use("Agg")
matplotlib.rcParams["pdf.fonttype"] = 42
matplotlib.rcParams["ps.fonttype"] = 42
import matplotlib.pyplot as plt

from config import DB, OUT
import profiles as P
from prefix_fronts.store import FrontStore
from prefix_fronts.thresholds import d_eq, d_ripple
from stage_d_select import witness_digest, zone_of
ZONE_STYLE = {
    "deficiency": ("#d62728", "s", "deficiency"),
    "equality_lattice": ("#159947", "o", "equality lattice"),
    "equality_intermediate": ("#0072b2", "D", "equality intermediate"),
    "tail": ("#9467bd", "^", "strict tail"),
}
REF_STYLE = {
    "ref:ripple": ("#795548", "ripple"),
    "ref:brent_kung": ("#000000", "Brent–Kung"),
    "ref:sklansky": ("#e69f00", "Sklansky"),
}


def load_pdk(pdk):
    rows = []
    for line in (OUT / "stage_d_results.jsonl").read_text().splitlines():
        if not line.strip():
            continue
        import json
        r = json.loads(line)
        if (r["profile"] == "rand_q" and r["n"] == 16 and r["pdk"] == pdk
                and r.get("flow") == "abc_dch" and r.get("map_ok")
                and r.get("equiv_ok") is True and r.get("pr_cp_delay") is not None):
            rows.append(r)
    by_digest = {}
    for r in rows:
        by_digest.setdefault(r["digest"], r)
    refs = {r["tag"]: r for r in rows if r["kind"] == "reference"}
    return by_digest, refs


def front_points(front, arrivals, n):
    deq, drip = d_eq(arrivals), d_ripple(arrivals)
    out = []
    for p in front.points:
        if p.size is None or not p.witness:
            continue
        d = Fr(str(p.D))
        out.append({
            "D": d,
            "zone": zone_of(d, deq, drip, p.source),
            "digest": witness_digest(p.witness, n),
            "certified": bool(p.certified),
        })
    return out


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


def draw_panel(ax, entries, refs, by_digest, x_range, y_range, title, marks):
    pts = []
    for e in entries:
        r = by_digest[e["digest"]]
        pts.append({**e, "area": r["pr_area"], "delay": r["pr_cp_delay"]})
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

    for letter in sorted(marks):
        r = by_digest[witness_lookup[letter]]
        ax.annotate(letter, (r["pr_area"], r["pr_cp_delay"]),
                    textcoords="offset points", xytext=(4, 4), fontsize=8,
                    fontweight="bold", zorder=6)

    ax.set_xlim(*x_range)
    ax.set_ylim(*y_range)
    ax.set_title(title, fontsize=10)
    ax.set_xlabel("Post-route area (µm²)", fontsize=9)
    ax.grid(True, linestyle=":", linewidth=0.5, color="#b0b0b0", alpha=0.55)
    ax.set_axisbelow(True)
    ax.tick_params(labelsize=8)


arrivals = tuple(P.get("rand_q", 16))
store = FrontStore(DB)
fronts = {kind: front_points(store.get(arrivals, kind), arrivals, 16)
          for kind in ("exact", "budget")}
assert len(fronts["exact"]) == 47 and len(fronts["budget"]) == 13
witness_lookup = {
    "L": next(e["digest"] for e in fronts["exact"] if e["D"] == Fr(81971, 5000)),
    "I": next(e["digest"] for e in fronts["exact"] if e["D"] == Fr(85457, 5000)),
    "T": next(e["digest"] for e in fronts["exact"] if e["D"] == Fr(115457, 5000)),
}

fig, axes = plt.subplots(2, 2, figsize=(12.4, 8.4))
settings = [
    ("nangate45", "(a) Nangate45", (110, 205), (1260, 1530), {"L", "I"}),
    ("asap7", "(b) ASAP7", (10.5, 18), (1220, 1430), {"L", "I", "T"}),
]
for row, (pdk, label, xr, yr, marks) in enumerate(settings):
    by_digest, refs = load_pdk(pdk)
    for col, kind in enumerate(("exact", "budget")):
        title = f"{label} — {'exact-delay front' if kind == 'exact' else 'budget front'}"
        draw_panel(axes[row, col], fronts[kind], refs, by_digest, xr, yr,
                   title, marks if kind == "exact" else set())
    axes[row, 0].set_ylabel("Critical-path delay (ps)", fontsize=9)

handles, labels = axes[0, 0].get_legend_handles_labels()
for ax in axes.flat[1:]:
    for handle, label in zip(*ax.get_legend_handles_labels()):
        if label not in labels:
            handles.append(handle)
            labels.append(label)
fig.legend(handles, labels, loc="upper center", bbox_to_anchor=(0.5, 0.995),
           ncols=7, frameon=False, fontsize=8.3, handlelength=1.4,
           columnspacing=1.2)
fig.tight_layout(rect=(0, 0, 1, 0.93))
base = OUT / "figures" / "postroute_pr_random_n16_both_pdks"
base.parent.mkdir(parents=True, exist_ok=True)
fig.savefig(base.with_suffix(".pdf"))
fig.savefig(base.with_suffix(".png"), dpi=220)
plt.close(fig)
print(base.with_suffix(".pdf"))
