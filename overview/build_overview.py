"""One row per sample of SpatialData-DB, one column per step towards Open Problems that it fulfils.

Run:  python overview/build_overview.py     (from the root of this repository, no login needed)
Writes overview/overview.csv and prints the number of samples per step.
"""

from pathlib import Path

import pandas as pd
import sddb

RELEASE = "2026-11-26"  # catalog release, pinned so the table is reproducible

# Technologies that the format with one table per modality takes (theislab/datasets, branch spatial-modality-tables).
# Counted by technology: whether each sample converts cleanly is not tested.
TABLE_RNA = [
  "10x_visium", "10x_xenium", "vizgen_merscope", "10x_spatial_transcriptomics", "merfish", "bruker_cosmx",
  "stomics_stereo_seq", "dbit_seq", "slide_seq", "10x_atera",
]
TABLE_PROT = ["ionpath_mibiscope", "sbt_hyperion", "akoya_phenocycler", "spatial_cite_seq"]

# Samples that a loader wrote and whose output passed the format check of Open Problems and `check_store`.
LOADED = ["NHyd5DFysygNrkdu0000", "yK9Rl1ep5qT08cW90000", "YeTYlDozrUtWkCmu0000"]  # Xenium, Xenium, MIBI

root = Path(__file__).parent.parent
catalog = sddb.Catalog(version=RELEASE).query().to_df()

overview = catalog[["uid", "technology", "organism", "tissue"]].copy()
overview["metadata"] = catalog.organism_id.notna() & catalog.tissue_id.notna()  # ontology terms known
overview["format"] = overview.metadata & catalog.technology.isin(TABLE_RNA + TABLE_PROT)
overview["loaded"] = catalog.uid.isin(LOADED)
overview["audit"] = catalog.uid.isin([f.stem for f in (root / "audits").glob("*.yaml")])
# Processing and publishing: no sample yet. Add a column when the first one gets there.

overview.sort_values(["technology", "uid"]).to_csv(root / "overview" / "overview.csv", index=False)

steps = ["metadata", "format", "loaded", "audit"]
print(f"{len(overview):,} samples")
print(overview[steps].sum().to_string())
print("\nformat before the change (table_rna only):", (overview.metadata & catalog.technology.isin(TABLE_RNA)).sum())
print("\nper technology:")
print(overview.groupby("technology")[steps].sum().assign(samples=overview.technology.value_counts()).sort_values("samples", ascending=False).to_string())
