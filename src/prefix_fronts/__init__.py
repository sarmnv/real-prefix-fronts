"""Exact-delay and budget fronts of parallel prefix networks.

The package uses exact rational arithmetic for proof-carrying values.
Numerical LP bounds are verified independently. A timeout or an open point
is never reported as infeasibility.
"""
from .build import (
    build_budget_front,
    build_exact_front,
    equality_front,
    refine_front,
    tail_front,
)
from .cellmap.model import F, evaluate_rows, network_delay, parse_profile
from .classify import achievable_delays, classify, witness
from .constructors import brent_kung, kogge_stone, network, ripple, sklansky
from .plot import plot_front
from .queries import (
    budget_pareto_front,
    budget_pareto_front_zone,
    certified_budget_point,
    certified_point,
    certified_point_dmin,
    exact_tail_front,
    zone_for,
)
from .results import Front, FrontPoint, ZoneMap
from .store import FrontStore, is_integer_profile, read_front, write_front
from .thresholds import (
    c_max,
    d_eq,
    d_max,
    d_min,
    d_ripple,
    e_min,
    equality_zone,
    snir_f,
)

__version__ = "0.1.0"

__all__ = [
    "F", "parse_profile", "evaluate_rows", "network_delay",
    "d_min", "d_max", "e_min", "d_ripple", "snir_f", "c_max", "d_eq",
    "equality_zone", "achievable_delays", "classify", "witness", "ZoneMap",
    "certified_point", "certified_budget_point", "certified_point_dmin",
    "budget_pareto_front", "budget_pareto_front_zone", "exact_tail_front",
    "zone_for", "equality_front", "tail_front", "refine_front",
    "build_exact_front", "build_budget_front", "Front", "FrontPoint",
    "FrontStore", "is_integer_profile", "read_front", "write_front",
    "plot_front", "ripple",
    "brent_kung", "sklansky", "kogge_stone", "network",
]
