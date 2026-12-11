# Task 01: spatial data loaders

Bring the samples of [SpatialData-DB](https://spatialdata-db-web.pages.dev/) into Open Problems.
Started at the BioHackathon 2026 (7 to 11 December). State of 11 December 2026. Open work is in the issues.

## Status

A sample passes six steps on its way to Open Problems. [`overview/overview.csv`](overview/overview.csv) has one
row per sample and one column per step.

| Step | What it means | Samples | Lives in |
|---|---|---|---|
| 1. Metadata | Organism and tissue ontology terms are known | 15,509 of 16,564 | `overview/` |
| 2. Format | The technology fits the Open Problems format with one table per modality (`table_rna`, `table_prot`) | 14,219 (9,270 before the format change) | fork, branch [`spatial-modality-tables`](https://github.com/theislab/datasets/tree/spatial-modality-tables) |
| 3. Loaded | A loader wrote the sample, the output passes the format check and `check_store` | 3 (2 Xenium, 1 MIBI) | fork, branch [`spatialdata-db-loaders`](https://github.com/theislab/datasets/tree/spatialdata-db-loaders) |
| 4. Audit | Licence, source, who made each item and how, each with a quote and a URL | 1 test run (Xenium) | `audits/` |
| 5. Processing | Normalise, PCA, neighbours | 0 | not started, skip for proteomics |
| 6. Workflow, publish | Nextflow workflow, launch script, build | 0 | not started |

Step 2 is counted by technology, not tested per sample. The format change is not merged to `openproblems-bio/datasets` yet.

Bio annotations as ground truth for tasks (cell types, segmentations, domains etc made or checked by people) is needed per benchmark task, not
for every sample. They are partially included in SDDB, but author annotations from supplements are often skipped. A first evaluation of how many datasets contain annotations was started on a subset of 57 samples. Leads are in `candidates/`, a first estimate is in `paper-crawling/`.

## Where to find what

| Where | What |
|---|---|
| `overview/` | `build_overview.py` writes `overview.csv` from the catalog |
| `audits/` | One file per audited sample, in the format of [openproblems-bio/datasets](https://github.com/openproblems-bio/datasets/tree/main/scripts/create_resources/audits). The brief for the agent that writes one: [`.claude/agents/dataset-auditor.md`](.claude/agents/dataset-auditor.md) |
| `candidates/` | A starter set of up to 3 samples per technology to build and test on (`candidates.md`). Not the set to publish |
| `paper-crawling/` | Work in progress, separate from the audit: agents read the paper of each candidate for ground truth from the authors. Result per sample: `paper_check.md`. The `download.py` files were not yet run. Target is a download script per sample to version how to retrieve + join the annotations. |
| [`theislab/datasets`](https://github.com/theislab/datasets) | Fork of `openproblems-bio/datasets`. `spatial-modality-tables`: the format change. `spatialdata-db-loaders`: the Xenium and MIBI loaders, on top of it. Run one: `viash run src/loaders/spatial/<spatialdata_db or mibi>/config.vsh.yaml -- --uid <uid> --output out.zarr`, after `lamin login`. The arguments are described in each `config.vsh.yaml` |

## Run

```bash
pip install pandas git+https://github.com/theislab/spatialdata-db-client
python overview/build_overview.py                    # the overview, no login needed
cd candidates && python select_candidates.py         # the candidates
```

`candidates/obs_columns.csv` lists the table columns of one sample per study (scanned on 7 December 2026). To redo
the scan: `pip install zarr`, `lamin login`, then `python scan_obs_columns.py all` in `candidates/`.
