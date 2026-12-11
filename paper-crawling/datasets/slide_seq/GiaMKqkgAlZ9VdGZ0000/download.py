"""Download GiaMKqkgAlZ9VdGZ0000 (slide_seq) and the files with the authors' ground truth.

Written by make_dataset_folders.py from paper_check.json. Nobody has run this file yet.
Needs:  pip install git+https://github.com/theislab/spatialdata-db-client   and   lamin login
"""

from pathlib import Path
from urllib.request import urlretrieve

import sddb

UID = "GiaMKqkgAlZ9VdGZ0000"

# file name -> URL of a file with ground truth from the authors
FILES = {
  # CELLxGENE h5ad of this Slide-seqV2 puck (HTAPP-364-SMP-1321, 2958 beads) with RCTD/OT cell type columns
  'HTAPP-364-SMP-1321_slide_seq_cellxgene.h5ad': 'https://datasets.cellxgene.cziscience.com/0dc10486-eca5-48af-8301-f61d9112c848.h5ad',
}

folder = Path(__file__).parent / "data"
folder.mkdir(exist_ok=True)

print("SpatialData-DB store ->", folder / f"{UID}.zarr")
sddb.Catalog(version="2026-11-26").dataset(UID).to_sdata(dest=folder)

for name, url in FILES.items():
  print(url, "->", folder / name)
  urlretrieve(url, folder / name)

# no direct file link was found for these, open the page and pick the files
print("By hand:", 'https://singlecell.broadinstitute.org/single_cell/study/SCP2702')  # Broad Single Cell Portal study SCP2702: per-sample registered data bundles (after registration and annotation) and slide_seq.h5ad; page lists cell type, compartment and region-like labels (e.g. Tumor_1, Fibrosis_1); sign-in required to download
print("By hand:", 'https://cellxgene.cziscience.com/collections/a96133de-e951-4e2d-ace6-59db8b3bfb1d')  # CELLxGENE collection landing page
print("By hand:", 'https://github.com/klarman-cell-observatory/HTAPP-Pipelines/tree/master/HTAPP_MBC')  # Analysis code (HTAPP MBC pipelines)
print("By hand:", 'https://humantumoratlas.org/publications/htapp_mbc_klughammer_2024')  # HTAN publication page for this paper (raw data via Synapse / dbGaP phs002371)
