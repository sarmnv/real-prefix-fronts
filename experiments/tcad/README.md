# TCAD experiment reproduction

These commands reproduce the experiments associated with the TCAD manuscript.
They are separate from normal package use. Structural experiments require only
the Python package. Post-route experiments additionally require external EDA
tools and PDKs.

All paths below are relative to the repository root. Generated outputs go to
`experiments/tcad/out/` or `experiments/tcad/postroute/out/` and are ignored by
Git. Use a new output directory for a clean reproduction instead of mixing new
and old records.

## Structural experiments

### Profiles

`structural/fixed_profiles.py` defines five integer families and nine real
families. Random seeds depend only on the family and width. The shared-fraction
families are `uniform_h`, `single_h`, `single_t`, `bell_h`, `rand_h`, `first_h`,
and `early_h`. The heterogeneous-fraction families are `randq` and `bellq`.

The article's structural smoke environment used Python 3.12.3 and HiGHS
1.16.0. Point queries have a 60-second soft limit. Exact real runs additionally
have a 420-second hard limit because an individual LP solve is atomic.

### Complete fronts

```bash
python -m pip install -e '.[plot]'
export PREFIX_FRONTS_DB="$PWD/db"
export QUADRANTS_OUT="$PWD/experiments/tcad/out"
python -u experiments/tcad/structural/quadrants_fixed.py 8 16 32 64
python -u experiments/tcad/structural/quadrants_fixed.py 128
```

For a small smoke run:

```bash
python -u experiments/tcad/structural/quadrants_fixed.py 8
```

The output is `QUADRANTS_OUT/quadrants_fixed.json`. Computed fronts are stored
under `PREFIX_FRONTS_DB`. Both locations can be redirected to separate temporary
directories. The TCAD zonal path explicitly sets `assume_lin_dp=True`.

A compact reference check is stored in `expected/single_h_n32.json`: 53 spectrum
points, 26 equality-lattice points, 25 intermediate points, one deficiency-band
point, one tail point, and 27 completed budget-front points.

### Pointwise general-method baseline

```bash
export LP_COMPARE_OUT="$PWD/experiments/tcad/out/lp_vs_lin_raw.json"
python -u experiments/tcad/structural/lp_vs_lin_raw.py 8 16
```

The per-point LP limit is 60 seconds and the Lin state budget is 3,000,000 calls.
The raw output records failed or resource-limited queries. Aggregates containing
such queries must not be described as complete-front running times.

## Post-route experiments

### External requirements

The physical flow uses the external `prefixgen_refactored` code and
OpenROAD-flow-scripts. Set:

```bash
export PREFIXGEN_ROOT=/path/to/prefixgen_refactored
export OPENROAD_ROOT=/path/to/OpenROAD-flow-scripts
```

Yosys, ABC, and OpenSTA must be available in `PATH`. The OpenROAD binary is
expected under `$OPENROAD_ROOT/tools/install/OpenROAD/bin/openroad`.
Nangate45 and ASAP7 setup must match the manuscript. The mapper is static and
does not receive the arrival profile. Per-input SDC constraints use 0.1 ns per
unit-delay tick and a 10 ns clock. No input driving cell or output load is set.

The post-route stages requiring prefixgen fail with an explicit configuration
message if these environment variables are absent. They are not included in CI.

### A. Profiles and constructors

```bash
export POSTROUTE_N="16 32 64"
python experiments/tcad/postroute/stage_a_profiles_constructors.py
```

For a quick local check without external tools:

```bash
POSTROUTE_N=8 python experiments/tcad/postroute/stage_a_profiles_constructors.py
```

### B. Front construction

Integer profiles:

```bash
python experiments/tcad/postroute/stage_b_fronts.py \
  --profiles uniform m05 d05 block spike_first latebit
```

PR-random exact front at N=16:

```bash
python experiments/tcad/postroute/stage_b_fronts.py \
  --profiles rand_q --n 16 --oracle
```

PR-random budget candidates at N=32, as used in the current article pipeline:

```bash
python experiments/tcad/postroute/stage_b_fronts.py \
  --profiles rand_q --engineer --n 32 \
  --no-refine --kinds budget --build-timeout 30
```

Engineer-mode deficiency values are explicitly uncertified candidates, not
optimal front points. Do not include PR-random at N=64 in the article set. Its
exclusion gives 34 profile–width–PDK cases.

### C. External-flow smoke test

```bash
python experiments/tcad/postroute/stage_c_smoke.py
```

This performs mapping, arrival-aware STA, and the full OpenROAD flow for one
network in both PDKs. It requires the external configuration above.

### D. Selection and physical evaluation

```bash
python experiments/tcad/postroute/stage_d_select.py --n 16 32 64
for i in $(seq 1 300); do
  python experiments/tcad/postroute/stage_d_batch.py --max-new-rows 30
  sleep 5
done
```

The batch is resumable and skips existing network/profile/PDK/flow/tick keys.
The loop above is only a driver. Inspect the output and stop when the selection
is complete rather than assuming that 300 iterations are necessary.

### E/F. Analysis and plots

```bash
python experiments/tcad/postroute/stage_e_analyze.py
python experiments/tcad/postroute/stage_f_plots.py
python experiments/tcad/postroute/profiles_plot.py
```

Final article-style figures:

```bash
python experiments/tcad/postroute/generate_postroute_pr_random.py
python experiments/tcad/postroute/generate_postroute_rampup.py
```

They are written to `postroute/out/figures/`. PDF output uses embedded TrueType
(Type 42) fonts. Pareto status is computed separately within each exact/budget
panel and always means nondomination within the evaluated set.

## External artifacts

The full front database, post-route metrics, netlists, logs, and additional
figures are external artifacts and are not stored in Git. A public release
archive and its checksums should accompany the article submission. Small
reference records for tests are under `tests/data/`, not in the computed `db/`.

## Verification status

The migrated code has been checked with structural N=8 smoke runs, post-route
profile/constructor preparation, and front construction without external EDA
tools. The complete post-route flow must be rerun in the configured external
environment before claiming end-to-end reproduction of the physical results.
