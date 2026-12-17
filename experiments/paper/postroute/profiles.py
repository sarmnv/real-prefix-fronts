"""Профили эксперимента Post-Route Analysis Across Arrival-Profile Families.

Пять основных профилей + вырожденный sanity-case latebit.  Все
определения -- явные формулы от N, сиды фиксированы на (имя, N).
Каноническое представление -- tuple[Fraction], как в db/.

Профили:
  m05        a_i = i//2          -- растущая рампа: поздние старшие входы
  d05        a_i = (N-1-i)//2   -- зеркало m05: поздние младшие входы
  block      0^{N/3} h^{N/3} 0^{N/3}, h = max(5, N//4)
                                 -- поздний средний блок (высота растёт с N)
  spike_first (max(6, N-2), 0, ..., 0)
                                 -- поздний первый вход (зеркало latebit)
  rand_q     u ~ U[0, 2N/3), округление до 1e-4
                                 -- heterogeneous real-valued fractions
  latebit    (0, ..., 0, max(6, N-2)) -- sanity case (ожидается collapse)
"""
from __future__ import annotations

import random
from fractions import Fraction as Fr

SPIKE = lambda n: max(6, n - 2)


def m05(n: int) -> tuple[Fr, ...]:
    return tuple(Fr(v // 2) for v in range(n))


def d05(n: int) -> tuple[Fr, ...]:
    return tuple(Fr((n - 1 - v) // 2) for v in range(n))


def block(n: int) -> tuple[Fr, ...]:
    h = max(5, n // 4)
    return tuple(
        Fr(x)
        for x in [0] * (n // 3) + [h] * (n // 3) + [0] * (n - 2 * (n // 3))
    )


def spike_first(n: int) -> tuple[Fr, ...]:
    return (Fr(SPIKE(n)),) + (Fr(0),) * (n - 1)


def latebit(n: int) -> tuple[Fr, ...]:
    return (Fr(0),) * (n - 1) + (Fr(SPIKE(n)),)


def rand_q(n: int) -> tuple[Fr, ...]:
    rng = random.Random(3000 + n)
    return tuple(
        Fr(round(rng.uniform(0, 2 * n / 3) * 10 ** 4), 10 ** 4)
        for _ in range(n)
    )


PROFILES = {
    "uniform": lambda n: (Fr(0),) * n,
    "m05": m05,
    "d05": d05,
    "block": block,
    "spike_first": spike_first,
    "rand_q": rand_q,
    "latebit": latebit,
}

MAIN = ["uniform", "m05", "d05", "block", "spike_first", "rand_q"]


def get(name: str, n: int) -> tuple[Fr, ...]:
    return PROFILES[name](n)


def all_profiles(n: int, include_sanity: bool = True) -> dict[str, tuple[Fr, ...]]:
    names = MAIN + (["latebit"] if include_sanity else [])
    return {name: PROFILES[name](n) for name in names}
