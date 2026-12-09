"""Pick up to 3 candidate datasets per technology from the SpatialData-DB catalog.

Run:  python select_candidates.py
Reads the catalog (no login needed), obs_columns.csv (written by scan_obs_columns.py) and paper_checks.csv
(the datasets whose paper was read, from the branch paper-check).
Writes candidates.csv and candidates.md.
"""

import re

import pandas as pd
import sddb

RELEASE = "2026-11-26"  # catalog release, pinned so the list is reproducible
PER_TECHNOLOGY = 3

catalog = sddb.Catalog(version=RELEASE).query().to_df()

# 1. Keep datasets that Open Problems could take and that we can describe.
keep = (
  catalog.organism_id.notna()  # Open Problems needs ontology terms
  & catalog.tissue_id.notna()
  & catalog.license_redistributable.fillna(False)
  & ~catalog.license_unknown.fillna(True)
  & catalog.doi.notna()  # a paper: the reference, and where author annotations are described
  & catalog.review_status.isna()  # not flagged by the SpatialData-DB curators
  & (catalog.n_obs > 0)  # a table that is not empty
  & (catalog.n_features > 0)
)
datasets = catalog[keep].copy()

# 2. What ground truth from the authors do we know of?
#    The catalog knows about segmentations. The scan lists the column names of the tables, for one dataset per study.
#    Names like "cell_type" are a hint, not proof: a person has to check that the labels come from the authors.
#    Clusters (leiden, ...) are left out on purpose, they come from a pipeline.
LABEL = re.compile("cell.?type|annot|domain|niche|class", re.I)


def label_names(columns):
  return ", ".join(name for name in columns.split("|") if LABEL.search(name))


scan = pd.read_csv("obs_columns.csv").dropna(subset=["columns"])
scan["labels"] = scan["columns"].apply(label_names)
label_columns = scan[scan.labels != ""].groupby("uid").labels.agg(", ".join)
datasets["label_columns"] = datasets.uid.map(label_columns)

datasets["ground_truth"] = "none known"
datasets.loc[datasets.label_columns.notna(), "ground_truth"] = "label columns, to check"
datasets.loc[datasets.segmentation_source == "depositor", "ground_truth"] = "author segmentation"

# 3. Per technology: best lead for ground truth first, then datasets whose paper was already read, then the smallest
#    download. One dataset per study.
rank = {"author segmentation": 0, "label columns, to check": 1, "none known": 2}
datasets["rank"] = datasets.ground_truth.map(rank)
datasets["unchecked"] = ~datasets.uid.isin(pd.read_csv("paper_checks.csv").uid)
candidates = (
  datasets.sort_values(["technology", "rank", "unchecked", "size_bytes"])
  .drop_duplicates(["technology", "study_id"])
  .groupby("technology")
  .head(PER_TECHNOLOGY)
)

candidates["size_mb"] = (candidates.size_bytes / 1e6).round().astype(int)
columns = [
  "technology", "uid", "ground_truth", "label_columns", "organism", "tissue", "disease",
  "n_obs", "n_features", "size_mb", "license", "doi", "study_id", "title",
]
candidates = candidates[columns]
candidates.to_csv("candidates.csv", index=False)

# 4. The same as a table to read on GitHub, with how many datasets passed step 1 per technology.
with open("candidates.md", "w") as f:
  f.write(f"# Candidate datasets per technology\n\nCatalog release {RELEASE}. Written by `select_candidates.py`.\n")
  for technology, rows in candidates.groupby("technology"):
    n_all = (catalog.technology == technology).sum()
    n_kept = (datasets.technology == technology).sum()
    f.write(f"\n## {technology}\n\n{n_kept} of {n_all} datasets pass the filters.\n\n")
    f.write("| uid | ground truth | organism | tissue | disease | n_obs | MB | doi |\n|---|---|---|---|---|---|---|---|\n")
    for r in rows.itertuples():
      labels = f" (`{r.label_columns}`)" if isinstance(r.label_columns, str) else ""
      f.write(
        f"| `{r.uid}` | {r.ground_truth}{labels} | {r.organism} | {r.tissue} | {r.disease} "
        f"| {r.n_obs:,} | {r.size_mb:,} | [{r.doi}](https://doi.org/{r.doi}) |\n"
      )

missing = sorted(set(catalog.technology) - set(candidates.technology))
print(f"{len(candidates)} candidates for {candidates.technology.nunique()} technologies")
print("no dataset passes the filters for:", ", ".join(missing) or "none")
