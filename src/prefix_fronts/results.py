"""Result types shared by front construction, storage, and plotting."""
from __future__ import annotations

import math
from dataclasses import dataclass, field
from fractions import Fraction


@dataclass
class FrontPoint:
    D: Fraction
    size: int | None
    certified: bool
    source: str
    status: str = ""
    witness: tuple[int, ...] | None = None
    mode: str = ""
    lower: int | None = None
    upper: int | None = None
    wall_s: float | None = None


@dataclass
class Front:
    profile: tuple[Fraction, ...]
    kind: str
    points: list[FrontPoint]
    thresholds: dict = field(default_factory=dict)
    info: dict = field(default_factory=dict)
    assumptions: dict = field(default_factory=dict)

    @property
    def complete(self) -> bool:
        return all(p.certified for p in self.points)

    def pareto(self) -> list[FrontPoint]:
        """Return certified strict improvements of the delay--size front."""
        out, best = [], math.inf
        for point in sorted(self.points, key=lambda p: p.D):
            if point.certified and point.size is not None and point.size < best:
                out.append(point)
                best = point.size
        return out


@dataclass
class ZoneMap:
    profile: tuple[Fraction, ...]
    d_min: Fraction
    d_eq: Fraction
    d_ripple: Fraction
    d_max: Fraction
    c_max: int
    f: Fraction
    delays: list[Fraction]
    labels: dict[Fraction, str]
    residual: list[Fraction] = field(default_factory=list)

    @property
    def complete(self) -> bool:
        """True when the outer bracket adds no unresolved candidates."""
        return not self.residual

    @property
    def equality_lattice(self) -> list[Fraction]:
        k = self.c_max - (len(self.profile) - 1)
        return [self.d_eq + j for j in range(k + 1)]

    def of_zone(self, zone: str) -> list[Fraction]:
        return [d for d in self.delays if self.labels[d] == zone]
