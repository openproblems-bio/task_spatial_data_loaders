"""Which SpatialData-DB datasets carry annotations in their tables?

Reads only the column names of every table (zarr metadata, no data is downloaded), for one dataset per study.
Needs a LaminHub login (`lamin login`), like every access to the stores.

Run:  python scan_obs_columns.py [max studies per technology | all]     (default 5)
Writes obs_columns.csv: one row per table, with all column names and the ones that look like annotations.
"""

import re
import sys
from concurrent.futures import ThreadPoolExecutor

import pandas as pd
import sddb
import zarr
from sddb.remote import storage_options

# column names that look like labels from the authors; review the hits, a name is only a hint
LABEL = re.compile(r"cell.?type|annot|lineage|domain|niche|cluster|leiden|louvain|label|class|pheno|patho", re.I)


def obs_columns(url):
  """Table name -> obs column names of one store, without the columns that only link the table to its cells."""
  root = zarr.open_group(url, mode="r", storage_options=storage_options(url) or None)
  if "tables" not in root:
    return {}
  # a column named like an element of the store (e.g. `cell_labels`) holds the ids of that element, not labels
  link = {"region", "instance_id"}
  for kind in ("labels", "shapes"):
    if kind in root:
      link |= {name for name, _ in root[kind].members()}
  return {
    name: [column for column in table["obs"].attrs["column-order"] if column not in link]
    for name, table in root["tables"].groups()
  }


def scan(row):
  try:
    tables = obs_columns(row.zarr_url)
  except Exception as error:  # one unreadable store must not stop the scan
    return [{"uid": row.uid, "error": f"{type(error).__name__}: {error}"[:200]}]
  return [
    {"uid": row.uid, "table": name, "columns": "|".join(columns), "label_like": "|".join(c for c in columns if LABEL.search(c))}
    for name, columns in tables.items()
  ] or [{"uid": row.uid, "error": "no tables"}]


if __name__ == "__main__":
  limit = sys.argv[1] if len(sys.argv) > 1 else "5"
  catalog = sddb.Catalog().query().to_df()
  catalog["datasets_in_study"] = catalog.groupby("study_id").uid.transform("size")
  # one dataset per study, the smallest: the columns are the authors' and rarely differ within a study
  sample = catalog.sort_values("size_bytes").drop_duplicates("study_id")
  if limit != "all":
    sample = sample.groupby("technology").head(int(limit))
  print(f">> Reading the table columns of {len(sample)} datasets, one per study", flush=True)

  with ThreadPoolExecutor(max_workers=8) as pool:
    rows = [row for rows in pool.map(scan, sample.itertuples()) for row in rows]
  keep = ["uid", "study_id", "technology", "modality", "segmentation_source", "datasets_in_study", "title"]
  result = sample[keep].merge(pd.DataFrame(rows), on="uid")
  result.to_csv("obs_columns.csv", index=False)

  ok = result[result.get("columns").notna()] if "columns" in result else result.iloc[:0]
  print(f">> {ok.uid.nunique()} read, {result.uid.nunique() - ok.uid.nunique()} failed. Wrote obs_columns.csv")
  if len(ok):
    hits = ok[ok.label_like != ""]
    summary = pd.DataFrame({"studies": ok.groupby("technology").uid.nunique(), "with_label_like_columns": hits.groupby("technology").uid.nunique()})
    print(summary.fillna(0).astype(int).sort_values("studies", ascending=False).to_string())
    print("\n>> Most frequent label-like columns:")
    print(hits.label_like.str.split("|").explode().value_counts().head(25).to_string())
  if "error" in result and result.error.notna().any():
    print("\n>> First errors:")
    print(result.error.dropna().head(3).to_string(index=False))
