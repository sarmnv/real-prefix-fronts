# Paper experiment reproduction

These commands reproduce the experiments associated with
[arXiv:2612.23095](https://arxiv.org/abs/2612.23095). They are separate from
normal package use. Structural experiments require only the Python package.
Post-route experiments additionally require external EDA tools and PDKs.

All paths below are relative to the repository root. New outputs go to
`experiments/paper/out/` or `experiments/paper/postroute/out/` and are ignored
by Git. The published result snapshot is in `results/`; see
[`results/README.md`](results/README.md) for its inventory and interpretation.

## Setup

```bash
python -m pip install -e '.[plot,speed]'
python -m pip install -r experiments/paper/requirements.txt
```

The article's structural environment used Python 3.12.3 and HiGHS 1.16.0.
Point queries have a 60-second soft limit. Exact real runs additionally have a
420-second hard limit because an individual LP solve is atomic.

## Structural experiments

### Profiles

`structural/fixed_profiles.py` defines five integer families and nine real
families. Random seeds depend only on the family and width. The shared-fraction
families are `uniform_h`, `single_h`, `single_t`, `bell_h`, `rand_h`, `first_h`,
and `early_h`. The heterogeneous-fraction families are `randq` and `bellq`.

### Complete fronts, zone cardinalities, and heterogeneous-fraction stress runs

```bash
export PREFIX_FRONTS_DB="$PWD/db"
export QUADRANTS_OUT="$PWD/experiments/paper/out"
python -u experiments/paper/structural/quadrants_fixed.py 8 16 32 64
python -u experiments/paper/structural/quadrants_fixed.py 128
```

For a small smoke run:

```bash
python -u experiments/paper/structural/quadrants_fixed.py 8
```

The output is `QUADRANTS_OUT/quadrants_fixed.json`. Computed fronts are stored
under `PREFIX_FRONTS_DB`. Both locations can be redirected to separate output
directories. The paper's zonal path explicitly sets `assume_lin_dp=True`.
Unresolved points remain in the JSON with `complete=false` and a nonzero `open`
count; they are not completed-front results.

A compact reference check is stored in `expected/single_h_n32.json`: 53 spectrum
points, 26 equality-lattice points, 25 intermediate points, one deficiency-band
point, one tail point, and 27 completed budget-front points.

### Equality-boundary methods

The article's uniform-profile comparison uses direct computation at
`N=16,32,64,128` and pushdown computation at `N=16,32`:

```bash
python -u experiments/paper/structural/boundary_methods.py \
  --n 16 32 64 128 --pushdown-n 16 32 \
  --output experiments/paper/out/boundary_methods.json
```

Pushdown at `N=32` is substantially slower than direct computation. For a quick
check of both implementations and their agreement:

```bash
python -u experiments/paper/structural/boundary_methods.py \
  --n 8 --pushdown-n 8 \
  --output experiments/paper/out/boundary_smoke.json
```

Add `--all-profiles` to run the complete profile set. Use `--pushdown-n` with no
values to skip pushdown runs.

### Zone-wise spectrum and budget cardinalities

```bash
python -u experiments/paper/structural/spectrum_fronts.py \
  --n 32 --output experiments/paper/out/spectrum_fronts.json
```

The default profile list reproduces the article's N=32 table. Use `--profiles`
to select other families, including `randq`.

### Pointwise general-method baseline

```bash
export LP_COMPARE_OUT="$PWD/experiments/paper/out/lp_vs_lin_raw.json"
python -u experiments/paper/structural/lp_vs_lin_raw.py 8 16
```

The per-point LP limit is 60 seconds and the Lin state budget is 3,000,000 calls.
The raw output records failed or resource-limited queries. Aggregates containing
such queries must not be described as complete-front running times.

### Lin-DP point scaling

The article's `head`, N=32 deficiency-band measurements are reproduced by:

```bash
python -u experiments/paper/structural/lin_point_scaling.py \
  --profile head --n 32 --max-calls 3000000 \
  --output experiments/paper/out/lin_point_scaling.json
```

Use `--from-delay` and `--to-delay` to restrict the query range.

### Independent AP1 witness replay

```bash
python experiments/paper/structural/ap1_witness.py
```

This reconstructs the two AP1 witnesses cited by the Lin-DP implementation and
checks their depths independently. Set `AP1_WITNESS_OUT` to redirect the JSON.

### Render tables from raw JSON

Without repeating any measurements:

```bash
PYTHONPATH=src python experiments/paper/structural/summarize_structural.py \
  --input-dir experiments/paper/results/structural \
  --output experiments/paper/out/structural_tables.md
```

Point `--input-dir` at a new measurement directory to summarize a fresh run.
The published snapshot contains both current records and the original legacy
JSON schemas; the summarizer accepts both.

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
The exact clean external revisions used for every historical run could not be
recovered during packaging; see `results/environment.json` before attempting a
bit-for-bit comparison.

### A. Profiles and constructors

```bash
export POSTROUTE_N="16 32 64"
python experiments/paper/postroute/stage_a_profiles_constructors.py
```

For a quick local check without external tools:

```bash
POSTROUTE_N=8 python experiments/paper/postroute/stage_a_profiles_constructors.py
```

### B. Front construction

Integer profiles:

```bash
python experiments/paper/postroute/stage_b_fronts.py \
  --profiles uniform m05 d05 block spike_first latebit
```

PR-random exact front at N=16:

```bash
python experiments/paper/postroute/stage_b_fronts.py \
  --profiles rand_q --n 16 --oracle
```

PR-random budget candidates at N=32, as used in the current article pipeline:

```bash
python experiments/paper/postroute/stage_b_fronts.py \
  --profiles rand_q --engineer --n 32 \
  --no-refine --kinds budget --build-timeout 30
```

Engineer-mode deficiency values are explicitly uncertified candidates, not
optimal front points. Do not include PR-random at N=64 in the article set. Its
exclusion gives 34 profile–width–PDK cases.

### C. External-flow smoke test

```bash
python experiments/paper/postroute/stage_c_smoke.py
```

This performs mapping, arrival-aware STA, and the full OpenROAD flow for one
network in both PDKs. It requires the external configuration above.

### D. Selection and physical evaluation

```bash
python experiments/paper/postroute/stage_d_select.py --n 16 32 64
for i in $(seq 1 300); do
  python experiments/paper/postroute/stage_d_batch.py --max-new-rows 30
  sleep 5
done
```

The batch is resumable and skips existing network/profile/PDK/flow/tick keys.
The loop above is only a driver. Inspect the output and stop when the selection
is complete rather than assuming that 300 iterations are necessary.

### E/F. Analysis and plots

```bash
python experiments/paper/postroute/stage_e_analyze.py
python experiments/paper/postroute/stage_f_plots.py --n 16 32 64
python experiments/paper/postroute/profiles_plot.py --n 16 32 64
```

Final article-style figures:

```bash
python experiments/paper/postroute/generate_postroute_pr_random.py
python experiments/paper/postroute/generate_postroute_rampup.py
```

They are written to `postroute/out/figures/`. PDF output uses embedded TrueType
(Type 42) fonts. Pareto status is computed separately within each exact/budget
panel and always means nondomination within the evaluated set.

`POSTROUTE_OUT` redirects both input records and generated figures. To rebuild
the analysis from the published JSON without EDA tools, follow
[`results/README.md`](results/README.md); do not overwrite the published
snapshot in place.

## Published artifacts

`results/` contains the full structural JSON records, post-route metrics,
per-profile analysis, equivalence-log tails, batch logs, arrival-profile plots,
all additional exact/budget figures, and the article figures. The front database
and mapped netlists are included as compressed archives. `SHA256SUMS` covers the
published snapshot.

Intermediate OpenROAD databases and routed layouts are not stored in Git. Small
reference records for unit tests remain under `tests/data/`, separate from the
published front database.

## Verification status

The structural drivers have N=8 smoke runs. The package test suite passes with
78 tests and one optional-test skip. Recomputed post-route analysis matches the
published JSON and report byte for byte; all 130 regenerated PNG figures have
identical pixels. The complete physical flow must still be rerun in a configured
external environment before claiming independent end-to-end reproduction of the
published physical results.
