# Published paper artifacts

These files are the result snapshot for
[arXiv:2612.23095](https://arxiv.org/abs/2612.23095). The reproduction scripts
are one level above this directory; generated outputs remain separate under
`experiments/paper/out/` and `experiments/paper/postroute/out/`.

## Contents

- `structural/`: raw front-computation timings, pointwise LP/Lin-DP records,
  zone cardinalities, boundary timings, and heterogeneous-fraction recomputation
  checks.
- `postroute/stage_d_results.jsonl`: raw mapping, equivalence, and post-route
  records, including equivalence-log tails.
- `postroute/stage_e_analysis.json` and `stage_e_report.md`: per-profile analysis
  and Pareto status within each evaluated set.
- `postroute/figures/`: arrival-profile plots, structural fronts, exact/budget
  post-route figures, and the two article-style post-route figures.
- `article_figures/`: the five figures used in the arXiv article.
- `fronts_db.tar.gz`: the front database, including witnesses and certification
  metadata.
- `netlists.tar.gz`: mapped Verilog netlists and their manifests.
- `environment.json`: recorded software and flow parameters.
- `SHA256SUMS`: checksums of the published snapshot.

The roughly 1 GB of intermediate OpenROAD databases, routed layouts, SPEF files,
and reports is not included. The raw metrics, netlists, equivalence-log tails,
and batch logs needed to inspect the reported results are included.

## Rebuild the structural tables without recomputation

From the repository root:

```bash
PYTHONPATH=src python experiments/paper/structural/summarize_structural.py \
  --input-dir experiments/paper/results/structural \
  --output experiments/paper/out/structural_tables.md
```

The summarizer reads the JSON records only. To produce new measurements, use the
drivers documented in `experiments/paper/README.md` and point `--input-dir` at
the new output directory.

## Rebuild the post-route analysis and figures without EDA tools

Work on a copy so that the published snapshot is not overwritten:

```bash
mkdir -p experiments/paper/out/published_postroute
cp -a experiments/paper/results/postroute/. \
  experiments/paper/out/published_postroute/
tar -xzf experiments/paper/results/fronts_db.tar.gz \
  -C experiments/paper/out

export POSTROUTE_OUT="$PWD/experiments/paper/out/published_postroute"
export PREFIX_FRONTS_DB="$PWD/experiments/paper/out/db"
PYTHONPATH=src python experiments/paper/postroute/stage_e_analyze.py
PYTHONPATH=src python experiments/paper/postroute/stage_f_plots.py --n 16 32 64
PYTHONPATH=src python experiments/paper/postroute/profiles_plot.py --n 16 32 64
PYTHONPATH=src python experiments/paper/postroute/generate_postroute_pr_random.py
PYTHONPATH=src python experiments/paper/postroute/generate_postroute_rampup.py
```

These steps require the Python plotting dependencies, but not Yosys, OpenROAD,
or a PDK. The output is written below `POSTROUTE_OUT`.

## Interpretation and known limitations

- A front with `complete=false` or a nonzero `open` count is incomplete. An open
  point is not evidence of infeasibility.
- Resource-limited pointwise LP queries are retained in the raw records. They
  must not be presented as completed-front timings.
- PR-random budget points at `N=32` are explicitly uncertified engineering
  candidates. PR-random at `N=64` is excluded from the article's evaluated set,
  even though exploratory files for that width may occur in the raw snapshot.
- `stage_c_smoke.jsonl` preserves historical smoke rows. Only rows with flow
  `abc_dch+sta -> openroad_full` describe the final smoke flow.
- The analysis uses successful `abc_dch` rows with `map_ok=true`,
  `equiv_ok=true`, and a post-route critical-path delay. Pareto statements are
  always within the evaluated set, not claims of global physical optimality.
- The exact clean revisions of the external `prefixgen_refactored` and
  OpenROAD-flow-scripts working trees used for every historical run could not be
  reconstructed during packaging. See `environment.json` for the distinction
  between versions recorded in logs and versions queried at packaging time.
