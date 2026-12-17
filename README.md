# Real Prefix Fronts

`real-prefix-fronts` computes exact-delay and budget size–delay fronts of
parallel prefix networks with nonuniform real-valued input arrival times.
It recovers attaining networks, classifies delays into structural zones, and
keeps certification status and resource limits explicit.

The model assigns unit delay to every prefix cell. Arrival times are parsed as
exact rational numbers, so values such as `1/2` do not pass through binary
floating-point approximations.

![Zonal decomposition of exact-delay and budget fronts](experiments/paper/results/article_figures/equality_zone_real.png)

*The delay spectrum is decomposed into a deficiency band, an equality zone, and
a strict tail.*

## Paper

[Zonal Decomposition and Polynomial-Time Algorithms for Size–Delay Fronts of
Prefix Networks with Real Arrival Times](https://arxiv.org/abs/2612.23095) is
available on arXiv ([PDF](https://arxiv.org/pdf/2612.23095)). The paper has
been submitted to *IEEE Transactions on Computers (TC)*. Citation metadata is
available in [BibTeX](CITATION.bib).

## Installation

Python 3.11 or newer is required.

```bash
git clone https://github.com/sarmnv/real-prefix-fronts.git
cd real-prefix-fronts
python3 -m venv .venv
.venv/bin/pip install -e .
```

For development and optional features:

```bash
.venv/bin/pip install -e '.[test,plot,speed]'
.venv/bin/python -m pytest -q
```

The `plot` extra installs matplotlib. The `speed` extra installs numba for
accelerated search kernels. Pure-Python search remains available without it.

## Python quickstart

```python
from prefix_fronts import build_exact_front, parse_profile

profile = parse_profile("0, 0, 1/2, 2")
front = build_exact_front(profile, with_witnesses=True, timeout_s=60)

print("complete:", front.complete)
for point in front.points:
    print(point.D, point.size, point.certified, point.source)

pareto = front.pareto()  # certified strict delay--size improvements only
```

`build_exact_front` computes the minimum network size at every achievable
delay. `build_budget_front` computes the minimum size subject to a delay upper
bound. These objectives are not interchangeable: a budget-optimal network can
have actual delay strictly below its bound.

Both builders return a `Front` object. Every `FrontPoint` records its delay,
size, certification status, provenance, optional witness, and, for unresolved
points, any certified lower and upper bounds. A front with open points has
`complete=False`.

## Command-line interface

Classify a custom arrival profile:

```bash
prefix-fronts classify --arrivals "0, 0, 1/2, 2"
```

Build an exact-delay front with witnesses:

```bash
prefix-fronts exact \
  --arrivals "0, 0, 1/2, 2" \
  --output exact.json \
  --witnesses \
  --timeout-s 60
```

Build a budget front:

```bash
prefix-fronts budget \
  --arrivals "0, 0, 1/2, 2" \
  --output budget.json
```

Plot a stored front:

```bash
prefix-fronts plot exact.json --output exact.png
```

Use `prefix-fronts --help` and `prefix-fronts <command> --help` for all options.

## Certification and Lin-DP premise

The nonuniform integer Lin-DP exactness premise is **not accepted silently**.
The default is:

```python
build_budget_front(profile, assume_lin_dp=False)
```

The paper experiments use the premise explicitly:

```bash
prefix-fronts budget \
  --arrivals "0, 0, 1/2, 2" \
  --output budget.json \
  --assume-lin-dp
```

The same option is available in `build_exact_front` and `build_budget_front`.
The accepted premise is recorded in `front.assumptions` and in JSON output.
The legacy `trust_lin` argument remains available for compatibility.

General point certification combines verified LP lower bounds, independently
replayed witnesses, and complete finite fallback search when required. LP
solutions are numerical until their rational certificates have been checked.

For fast exploratory work, `--uncertified` or `certify=False` enables
explicitly uncertified engineering estimates. Such points are never silently
included in the certified Pareto front.

## Timeouts and incomplete results

`timeout_s` is a soft limit per point. An individual LP solve is atomic and can
exceed it. Resource exhaustion or timeout leaves a point open and never proves
infeasibility. Open points retain any verified bounds and incumbent witness.

Use `--no-oracle` or `allow_oracle=False` to prevent a builder from switching
to the general LP/search method. This is useful for a fast zonal-only run, but
can leave the front incomplete.

## Zones and thresholds

```python
from prefix_fronts import classify

zones = classify(profile)
print(zones.d_min, zones.d_eq, zones.d_ripple, zones.d_max)
print(zones.of_zone("deficiency"))
print(zones.of_zone("equality"))
print(zones.of_zone("intermediate"))
print(zones.of_zone("tail"))
```

The available zones are the deficiency band, equality lattice, intermediate
real delays within the equality interval, and strict tail. `zones.complete`
indicates whether the outer spectrum bracket contains unresolved candidates.

## JSON storage

```python
from prefix_fronts import read_front, write_front

write_front(front, "exact.json")
loaded = read_front("exact.json")
```

The versioned JSON format preserves certification status, assumptions, point
mode, provenance, witnesses, bounds, and measured running times.

`FrontStore("db")` provides a directory-backed cache keyed by canonical
rational profiles. The `db/` directory is a computed artifact and is ignored by
Git.

## Classical constructors and replay

```python
from prefix_fronts import evaluate_rows, ripple

rows = ripple(8)
size, output_levels, levels = evaluate_rows(rows, [0] * 8)
```

Ripple, Brent–Kung, Sklansky, and Kogge–Stone constructors are available.
`evaluate_rows` independently recomputes validity, size, and exact output
levels for a network represented by row bitmasks.

## Reproducing the paper experiments

The article-specific structural and post-route experiments are isolated under
`experiments/paper/`. They are not needed for normal package use and are not run
by the unit-test suite. See `experiments/paper/README.md` for the reproduction
commands and `experiments/paper/results/README.md` for the published raw results,
per-profile analysis, logs, figures, front database, and netlist archive.

## License

MIT
