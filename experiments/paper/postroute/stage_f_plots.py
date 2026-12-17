#!/usr/bin/env python3
"""Этап F: фигуры (воспроизводимы -- чистая функция db/ + results.jsonl).

Фигуры в out/figures/:
  front_N<NN>_<profile>.png   -- structural exact-фронт (unit-delay):
                                 size vs D, зоны подписаны, референсы;
  pr_N<NN>_<profile>_<pdk>.png -- post-route area-delay: все точки фронта
                                 + референсы, Pareto-подсветка.

Запуск: .venv/bin/python experiments/postroute/stage_f_plots.py [--n 32]
"""
from __future__ import annotations

import argparse
import json
from fractions import Fraction as Fr
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

from config import DB, OUT
import profiles as P
from prefix_fronts.store import FrontStore, front_from_dict
from prefix_fronts.thresholds import d_eq, d_min, d_ripple
FIG = OUT / "figures"
# все классические сети -- крестики, поверх точек фронта (zorder в местах
# отрисовки); цвета различны и не пересекаются с зональными
REF_STYLE = {"ref:ripple": ("x", "#7f7f7f", "ripple"),
             "ref:brent_kung": ("x", "#1f77b4", "Brent-Kung"),
             "ref:sklansky": ("x", "#ff7f0e", "Sklansky"),
             # textbook Kogge-Stone: interval encoding y = max(0, i-2*step+1),
             # без legalize; size/depth = n*log2(n)-n+1 / log2(n)
             "ref:kogge_stone": ("x", "#8c564b", "Kogge-Stone")}


def load_rows():
    p = OUT / "stage_d_results.jsonl"
    if not p.is_file():
        return []
    # дедуп по (key, tag): параллельные/повторные прогоны могли дать дубли.
    # tag входит в ключ дедупа сознательно: референс может иметь тот же
    # digest, что и точка фронта (ripple == крайняя tail-точка) -- это
    # ОДНА сеть, но обе строки нужны (метрики точки + метка референса).
    seen = set()
    rows = []
    for l in p.read_text().splitlines():
        if not l.strip():
            continue
        r = json.loads(l)
        dk = (r.get("key"), r.get("tag"))
        if dk in seen:
            continue
        seen.add(dk)
        rows.append(r)
    return rows


def load_engineer():
    """Engineer-фронты (rand_q и др. certify=False) из out/engineer/."""
    eng = {}
    # engineer-дампы: exact предпочитается, иначе budget (LP-free режим)
    for f in sorted((OUT / "engineer").glob("*.json")):
        name, n, kind = f.stem.rsplit("_", 2)
        k = (name, int(n.lstrip("n")))
        if k in eng and kind != "exact":
            continue
        eng[k] = front_from_dict(json.loads(f.read_text()))
    return eng


def prefer_flow(rows: list[dict]) -> list[dict]:
    """Только строки финального flow (abc_dch).  Старые flow (yosys и пр.)
    не подменяют его при недостатке строк -- лучше нет фигуры, чем фигура
    по другому пайплайну."""
    return [r for r in rows if r.get("flow") == "abc_dch"
            or "|abc_dch|" in r.get("key", "")]


def zone_spans(a):
    dmn, deq, drip = d_min(a), d_eq(a), d_ripple(a)
    return [("deficiency", float(dmn), float(deq), "#ffd9d9"),
            ("equality", float(deq), float(drip), "#d9ffd9"),
            ("tail", float(drip), None, "#e8d9ff")]


def _grid(ax, axis="both"):
    """Основная сетка под графиком: светло-серая пунктирная, major-only."""
    ax.set_axisbelow(True)
    ax.grid(True, which="major", axis=axis, linestyle=":",
            linewidth=0.6, color="#b0b0b0", alpha=0.55)


def draw_front(ax, store, eng, name, n) -> bool:
    """Отрисовать структурный фронт на данную ось. True, если был фронт."""
    a = P.get(name, n)
    # engineer-дампы (rand_q) имеют приоритет: db не содержит их фронтов
    eng_front = eng.get((name, n))
    front = eng_front or store.get(a, "exact")
    if front is None:
        return False
    front_label = ("budget front (engineer estimates)"
                   if eng_front is not None else "exact front")
    # честная оговорка об open points: без size/witness -- не реализованы
    unres = sum(1 for p in front.points
                if p.size is None or not p.witness)
    if unres:
        front_label += (f"; {unres} point{'s' if unres > 1 else ''} "
                        f"unresolved")
    pts = [(float(Fr(str(p.D))), p.size, bool(p.certified))
           for p in front.points if p.size is not None]
    rows = [r for r in load_rows()
            if r["profile"] == name and r["n"] == n
            and r["tag"].startswith("ref:")]
    dmax = max([d for d, _, _ in pts]
               + [float(Fr(r["unit_D"])) for r in rows])
    smax = max([s for _, s, _ in pts] + [r["unit_size"] for r in rows])
    _grid(ax, axis="y")
    for zname, lo, hi, color in zone_spans(a):
        hi_eff = hi if hi is not None else dmax
        # нулевой ширины зону не подписываем (например, пустой tail,
        # когда dmax <= D_ripple)
        if hi_eff <= lo:
            continue
        ax.axvspan(lo, hi_eff, color=color, alpha=0.5)
        ax.text((lo + hi_eff) / 2, smax * 1.01, zname, ha="center",
                fontsize=8)
    ax.step([d for d, _, _ in pts], [s for _, s, _ in pts], where="post",
            color="black", linewidth=1.5, label=front_label)
    cert = [(d, s) for d, s, c in pts if c]
    uncert = [(d, s) for d, s, c in pts if not c]
    ax.plot([d for d, _ in cert], [s for _, s in cert], "k.",
            markersize=4)
    if uncert:
        # engineer-оценки без сертификата -- пустые маркеры
        ax.plot([d for d, _ in uncert], [s for _, s in uncert], "o",
                markerfacecolor="none", markeredgecolor="black",
                markersize=6, linestyle="none",
                label="candidate (uncertified)")
    seen_labels = set()
    for r in rows:
        mk, color, label = REF_STYLE[r["tag"]]
        if label in seen_labels:
            continue
        seen_labels.add(label)
        ax.plot(float(Fr(r["unit_D"])), r["unit_size"], mk, color=color,
                markersize=10, markeredgewidth=1.8, zorder=5,
                label=label)
    ax.set_xlabel("D (unit-delay)")
    ax.set_ylabel("size (cells)")
    ax.set_title(f"structural front: {name}, N={n}")
    ax.legend(fontsize=8, loc="lower left")
    ax.set_xlim(0, dmax * 1.05)
    ax.set_ylim(0, smax * 1.1)
    return True


def plot_front(store, eng, name, n) -> Path | None:
    fig, ax = plt.subplots(figsize=(8, 5))
    if not draw_front(ax, store, eng, name, n):
        plt.close(fig)
        return None
    fig.tight_layout()
    path = FIG / f"front_N{n:02d}_{name}.png"
    fig.savefig(path, dpi=150)
    plt.close(fig)
    return path


def pareto(rs):
    out = set()
    for r in rs:
        if r.get("pr_area") is None or r.get("pr_cp_delay") is None:
            continue
        dom = any(o is not r and o.get("pr_area") is not None
                  and o.get("pr_cp_delay") is not None
                  and ((o["pr_area"] < r["pr_area"]
                        and o["pr_cp_delay"] <= r["pr_cp_delay"])
                       or (o["pr_area"] <= r["pr_area"]
                           and o["pr_cp_delay"] < r["pr_cp_delay"]))
                  for o in rs)
        if not dom:
            out.add(r["key"])
    return out


def plot_pr(name, n, pdk) -> Path | None:
    # только полностью успешные строки финального flow: equiv_ok обязателен
    rs = prefer_flow([r for r in load_rows()
                      if r["profile"] == name and r["n"] == n
                      and r["pdk"] == pdk and r.get("map_ok")
                      and r.get("equiv_ok") is True
                      and r.get("pr_cp_delay") is not None])
    if len(rs) < 3:
        return None
    on = pareto(rs)
    fig, ax = plt.subplots(figsize=(8, 5))
    _grid(ax)
    front = [r for r in rs if r["kind"] == "front_point"]
    refs = [r for r in rs if r["kind"] == "reference"]
    on_front = [r for r in front if r["key"] in on]
    off_front = [r for r in front if r["key"] not in on]
    if on_front:
        ax.plot([r["pr_area"] for r in on_front],
                [r["pr_cp_delay"] for r in on_front],
                "o", color="#d62728", markersize=7,
                label="front point (post-route Pareto)")
    if off_front:
        ax.plot([r["pr_area"] for r in off_front],
                [r["pr_cp_delay"] for r in off_front],
                "o", color="#d62728", markersize=5, alpha=0.35,
                label="front point (dominated)")
    uncert = [r for r in front if not r.get("certified", True)]
    if uncert:
        ax.plot([r["pr_area"] for r in uncert],
                [r["pr_cp_delay"] for r in uncert],
                "o", markerfacecolor="none", markeredgecolor="#d62728",
                markersize=9, linestyle="none",
                label="candidate (uncertified)")
    for r in refs:
        mk, color, label = REF_STYLE[r["tag"]]
        ax.plot(r["pr_area"], r["pr_cp_delay"], mk, color=color,
                markersize=11, markeredgewidth=2.0, zorder=5,
                label=label)
    ax.set_xlabel(f"area (µm², {pdk})")
    ax.set_ylabel("critical path delay (ps)")
    ax.set_title(f"post-route: {name}, N={n}, {pdk}")
    ax.legend(fontsize=8)
    fig.tight_layout()
    path = FIG / f"pr_N{n:02d}_{name}_{pdk}.png"
    fig.savefig(path, dpi=150)
    plt.close(fig)
    return path


ZONE_STYLE = {"deficiency": ("#d62728", "deficiency"),
              "equality_lattice": ("#2ca02c", "equality lattice"),
              # тёмно-зелёный против светло-/средне-зелёного решётки
              "equality_intermediate": ("#0b6623", "equality intermediate"),
              # фиолетовый в тон структурной подложке tail; не синий
              # (#1f77b4 занят Brent-Kung, серый -- ripple)
              "tail": ("#9467bd", "tail")}


def load_selection() -> list[dict]:
    p = OUT / "stage_d_selection.json"
    return json.loads(p.read_text()) if p.is_file() else []


def plot_pr_zones(name, n, pdk, sel) -> Path | None:
    """Exact vs budget post-route: две панели, точки по зонам цветом.

    Метрики ищутся по digest свидетеля (сеть могла быть прогнана под
    другим тегом -- батч ключирует digest, а не tag).
    """
    rs = prefer_flow([r for r in load_rows()
                      if r["profile"] == name and r["n"] == n
                      and r["pdk"] == pdk and r.get("map_ok")
                      and r.get("equiv_ok") is True
                      and r.get("pr_cp_delay") is not None])
    if not rs:
        return None
    by_digest = {}
    for r in rs:
        by_digest.setdefault(r["digest"], r)
    refs = [r for r in rs if r["kind"] == "reference"]
    entries = [e for e in sel
               if e["profile"] == name and e["n"] == n
               and e["kind"] == "front_point"]
    if not entries:
        return None

    fig, axes = plt.subplots(1, 2, figsize=(13, 5.5),
                             sharex=True, sharey=True)
    # у профиля с engineer-дампом exact не считался вовсе -- иначе это
    # просто отсутствие post-route результатов на текущий момент
    fps = [e for e in sel if e["profile"] == name and e["n"] == n
           and e["kind"] == "front_point"]
    engineer_only = (any(e.get("front_kind") == "budget" for e in fps)
                     and not any(e.get("front_kind") == "exact" for e in fps))
    for ax, fk in zip(axes, ("exact", "budget")):
        es = [e for e in entries if e.get("front_kind", "exact") == fk]
        pts = [(e, by_digest[e["digest"]]) for e in es
               if e.get("digest") in by_digest]
        if not pts:
            if fk == "exact" and engineer_only:
                msg = ("Exact front not computed;\n"
                       "engineer budget only")
            else:
                msg = f"No {fk}-front points with post-route results yet"
            ax.text(0.5, 0.5, msg,
                    transform=ax.transAxes, ha="center", fontsize=11,
                    color="#888888")
            ax.set_title(f"{fk} front")
            ax.set_xlabel(f"area (µm², {pdk})")
            _grid(ax)
            continue
        for zone, (color, label) in ZONE_STYLE.items():
            zp = [(e, r) for e, r in pts if e["zone"] == zone]
            if not zp:
                continue
            uncert = [r for e, r in zp if not e.get("certified", True)]
            cert = [(e, r) for e, r in zp if e.get("certified", True)]
            if cert:
                ax.plot([r["pr_area"] for _, r in cert],
                        [r["pr_cp_delay"] for _, r in cert],
                        "o", color=color, markersize=7, linestyle="none",
                        label=label)
            if uncert:
                ax.plot([r["pr_area"] for r in uncert],
                        [r["pr_cp_delay"] for r in uncert],
                        "o", markerfacecolor="none", markeredgecolor=color,
                        markersize=9, linestyle="none",
                        label=label + " (uncertified)")
        seen_ref = set()
        for r in refs:
            mk, color, label = REF_STYLE[r["tag"]]
            if label in seen_ref:
                lbl = None
            else:
                lbl = label
                seen_ref.add(label)
            ax.plot(r["pr_area"], r["pr_cp_delay"], mk, color=color,
                    markersize=11, markeredgewidth=2.0, zorder=5,
                    linestyle="none", label=lbl)
        ax.set_title(f"{fk} front")
        ax.set_xlabel(f"area (µm², {pdk})")
        _grid(ax)
    axes[0].set_ylabel("critical path delay (ps)")
    h, l = axes[0].get_legend_handles_labels()
    for ax in axes[1:]:
        h2, l2 = ax.get_legend_handles_labels()
        for hi, li in zip(h2, l2):
            if li not in l:
                h.append(hi)
                l.append(li)
    fig.legend(h, l, fontsize=8, loc="upper center",
               bbox_to_anchor=(0.5, 0.945), ncols=4)
    fig.suptitle(f"post-route by zone: {name}, N={n}, {pdk}", y=0.985)
    fig.tight_layout(rect=(0, 0, 1, 0.88))
    path = FIG / f"przones_N{n:02d}_{name}_{pdk}.png"
    fig.savefig(path, dpi=150)
    plt.close(fig)
    return path


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--n", type=int, nargs="+", default=[16, 32, 64],
                    help="какие разрядности рисовать (полный набор)")
    args = ap.parse_args()
    FIG.mkdir(parents=True, exist_ok=True)
    store = FrontStore(DB)
    sel = load_selection()
    made = []
    for n in args.n:
        eng = load_engineer()
        for name in P.all_profiles(n):
            p = plot_front(store, eng, name, n)
            if p:
                made.append(p)
            for pdk in ("nangate45", "asap7"):
                p = plot_pr(name, n, pdk)
                if p:
                    made.append(p)
                p = plot_pr_zones(name, n, pdk, sel)
                if p:
                    made.append(p)
    print(f"{len(made)} figures -> {FIG}")
    for p in made:
        print(" ", p.name)


if __name__ == "__main__":
    main()
