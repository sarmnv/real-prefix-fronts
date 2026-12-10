#!/usr/bin/env python3
"""Картинки входных профилей: по одной на (профиль, разрядность).

Файл out/figures/profile_N<n>_<name>.png -- столбики приходов a_i в
единицах unit-delay (ось справа -- нс при TICK_NS=0.1).  Для статьи/
презентации: по названию m05/d05 ничего не понятно, профиль надо
показывать явно.

Запуск: .venv/bin/python experiments/postroute/profiles_plot.py [--n 16 32 64]
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parent))

import profiles as P  # noqa: E402

OUT = Path(__file__).resolve().parent / "out"
FIG = OUT / "figures"
TICK_NS = 0.1

# читаемое описание для подписи (формула из profiles.py)
BLURB = {
    "uniform": "все приходы в нуле (однородный вход)",
    "m05": "рампа вверх: поздние СТАРШИЕ входы (a_i = i//2)",
    "d05": "рампа вниз: поздние МЛАДШИЕ входы (зеркало m05)",
    "block": "поздний средний блок (середина входов)",
    "spike_first": "поздний самый младший вход (зеркало latebit)",
    "rand_q": "случайные неоднородные приходы (U[0, 2N/3), 1e-4)",
    "latebit": "поздний самый старший вход (sanity case)",
}


def plot_profile(name: str, n: int) -> Path:
    fig, ax = plt.subplots(figsize=(7.2, 4.2))
    a = [float(x) for x in P.get(name, n)]
    ax.bar(range(n), a, color="#1f77b4", width=0.9)
    ax.set_xlabel("номер входа i  (0 = младший)")
    ax.set_title(f"N = {n}")
    ax.set_xlim(-1, n)
    ax.set_axisbelow(True)
    ax.grid(True, which="major", axis="y", linestyle=":",
            linewidth=0.6, color="#b0b0b0", alpha=0.55)
    axr = ax.twinx()
    amax = max(a) if max(a) > 0 else 1.0
    axr.set_ylim(0, amax * 1.1 * TICK_NS / 1.0)
    ax.set_ylim(0, amax * 1.1)
    ax.set_ylabel("приход a_i, unit-delay")
    axr.set_ylabel("приход, нс (1 unit = 0.1 нс)")
    fig.suptitle(f"профиль {name}: {BLURB.get(name, '')}")
    fig.tight_layout(rect=(0, 0, 1, 0.93))
    path = FIG / f"profile_N{n}_{name}.png"
    fig.savefig(path, dpi=150)
    plt.close(fig)
    return path


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--n", type=int, nargs="+", default=[16, 32, 64])
    args = ap.parse_args()
    FIG.mkdir(parents=True, exist_ok=True)
    names = list(dict.fromkeys(
        list(P.all_profiles(min(args.n))) + list(P.all_profiles(max(args.n)))))
    names = [nm for nm in names if nm in P.all_profiles(min(args.n))]
    made = []
    for nm in names:
        for n in args.n:
            made.append(plot_profile(nm, n))
    print(f"{len(made)} figures -> {FIG}")
    for p in made:
        print(" ", p.name)


if __name__ == "__main__":
    main()
