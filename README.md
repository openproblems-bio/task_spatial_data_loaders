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

## Paper check (branch `paper-check`)

**[paper_check.md](paper_check.md)**: for every candidate, does the paper describe ground truth from the authors, and
where are the files? Each dataset has a folder `datasets/<technology>/<uid>/` with

- `README.md`: what the paper describes, where the files are, what to watch out for,
- `download.py`: downloads the SpatialData-DB store and the authors' files into `data/`,
- `paper_check.json`: the raw findings.

AI agents did the reading on 9 December 2026, following `paper_check_brief.md`. Nobody has checked their findings or
run a `download.py` yet. Treat "yes" and "likely" as leads. Many "could not tell" come from GEO pages the agents could not open.

`python make_dataset_folders.py` rewrites the READMEs, the download scripts and the overview from the JSON files.
