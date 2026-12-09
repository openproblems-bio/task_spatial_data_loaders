# Task 01: spatial data loaders

Loaders that bring datasets from [SpatialData-DB](https://spatialdata-db-web.pages.dev/) into Open Problems.

## Candidate datasets

**[candidates.md](candidates.md)**: up to 3 datasets per technology to build and test a loader on.
The same list with more columns is in `candidates.csv`.

A dataset is on the list if it has

- organism and tissue ontology terms,
- a licence that allows redistribution,
- a DOI,
- no open review flag in SpatialData-DB,
- a table with at least 1,000 observations.

Per technology we then take the best known ground truth first, then the smallest download, one dataset per study.

| Ground truth | Meaning |
|---|---|
| author segmentation | The catalog says the authors deposited the masks. Passes the Open Problems ground-truth rule. |
| label columns, to check | The table has columns named like cell types or annotations. Someone has to check they come from the authors. |
| none known | No masks from the authors and no such column. Needs annotations from the paper, or it stays a format test. |

## Run it

```bash
pip install pandas git+https://github.com/theislab/spatialdata-db-client
python select_candidates.py
```

`obs_columns.csv` lists the column names of the tables of one dataset per study (scanned on 7 December 2026).
To redo the scan: `pip install zarr`, `lamin login`, then `python scan_obs_columns.py all`.
