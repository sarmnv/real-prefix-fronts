"""Classic prefix networks as upper-bound witnesses (paper Sec. V-D).

Each constructor returns a network in row-bitmask form. They serve as
sound witnesses for the certificate closure; their optimality is never
assumed.
"""
from __future__ import annotations

from prefix_fronts.cellmap.model import legalize


def ripple(n: int) -> list[int]:
    """Ripple-carry chain: minimum size, maximum delay."""
    return [(1 << x) | 1 for x in range(n)]


def brent_kung(n: int) -> list[int]:
    """Brent-Kung: balanced low-fanout network."""
    rows = [(1 << x) | 1 for x in range(n)]
    t = 2
    while t < n:
        for i in range(t - 1, n, t):
            rows[i] |= 1 << (i - t + 1)
        t <<= 1
    return legalize(rows)


def sklansky(n: int) -> list[int]:
    """Sklansky: minimum depth (uniform arrivals), high fanout."""
    rows = [(1 << x) | 1 for x in range(n)]
    for i in range(n):
        t, now, x = i, i, 1
        while t > 0:
            if t & 1:
                now -= x
                rows[i] |= 1 << now
            t >>= 1
            x <<= 1
    return legalize(rows)


def kogge_stone(n: int) -> list[int]:
    """Kogge-Stone: minimum depth (uniform arrivals), minimum fanout.

    Бит y в строке x -- интервал [y, x].  На шаге step операнд объединяется
    из позиции i-step, поэтому нижний конец нового интервала --
    max(0, i - 2*step + 1), а не i - step (иначе сеть невалидна в модели
    и legalize меняет топологию).  Без legalize: n*log2(n)-n+1 клеток,
    depth log2(n) -- ровно textbook-формулы.
    """
    rows = [(1 << x) | 1 for x in range(n)]
    step = 1
    while step < n:
        for i in range(step, n):
            y = max(0, i - 2 * step + 1)
            rows[i] |= 1 << y
        step <<= 1
    return rows


CONSTRUCTORS = {
    "ripple": ripple,
    "brent_kung": brent_kung,
    "sklansky": sklansky,
    "kogge_stone": kogge_stone,
}


def network(name: str, n: int) -> list[int]:
    return CONSTRUCTORS[name](n)
