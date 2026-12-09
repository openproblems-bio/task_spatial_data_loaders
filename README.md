# Task 01: spatial data loaders

Loaders that bring datasets from [SpatialData-DB](https://spatialdata-db-web.pages.dev/) into Open Problems.

## Candidate datasets

**[candidates.md](candidates.md)**: up to 3 datasets per technology to build and test a loader on.
The same list with more columns is in `candidates.csv`.

A dataset is on the list if it has

- organism and tissue ontology terms,
- a licence that the catalog marks as redistributable (for GEO that is the policy of the repository, not a licence
  of the data),
- a DOI,
- no open review flag in SpatialData-DB,
- a table that is not empty.

Per technology we then take the most promising lead for ground truth first, then datasets whose paper was already
read (`paper_checks.csv`, from the branch `paper-check`), then the smallest download. One dataset per study.

| Lead | Meaning |
|---|---|
| author segmentation | The catalog says the authors deposited the masks. Ground truth only if people made or corrected them. |
| label columns, to check | The table has columns named like cell types or annotations. Ground truth only if people assigned or curated them. |
| none known | No masks from the authors and no such column. Needs annotations from the paper, or it has no ground truth. |

## Run it

```bash
pip install pandas git+https://github.com/theislab/spatialdata-db-client
python select_candidates.py
```

`obs_columns.csv` lists the column names of the tables of one dataset per study (scanned on 7 December 2026).
To redo the scan: `pip install zarr`, `lamin login`, then `python scan_obs_columns.py all`.

## Audits

The list above only gives leads. Whether a dataset has ground truth, and its licence and provenance, is decided by an
audit in the way of [openproblems-bio/datasets](https://github.com/openproblems-bio/datasets/tree/main/scripts/create_resources/audits):
`audits/<uid>.yaml`, in which every claim carries a quoted sentence and its URL. An annotation is ground truth when
its method is `manual` or `both`, whoever made it. Open Problems records datasets without ground truth too.

[`.claude/agents/dataset-auditor.md`](.claude/agents/dataset-auditor.md) is their brief with the changes that a
dataset without a loader needs: the catalog is where to look and not evidence, one label column is proposed as
`cell_type`, and the notes end with the catalog values that the sources contradict. It also has the command that
checks a file with their checker. Use one agent per dataset.
