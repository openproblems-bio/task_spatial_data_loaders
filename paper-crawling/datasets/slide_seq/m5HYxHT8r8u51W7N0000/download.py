"""Download m5HYxHT8r8u51W7N0000 (slide_seq) and the files with the authors' ground truth.

Written by make_dataset_folders.py from paper_check.json. Nobody has run this file yet.
Needs:  pip install git+https://github.com/theislab/spatialdata-db-client   and   lamin login
"""

from pathlib import Path
from urllib.request import urlretrieve

import sddb

UID = "m5HYxHT8r8u51W7N0000"

# file name -> URL of a file with ground truth from the authors
FILES = {
  # CELLxGENE h5ad of this puck (Puck_220408_08, 19034 beads) with RCTD cell type predictions
  'Puck_220408_08_cellxgene.h5ad': 'https://datasets.cellxgene.cziscience.com/d799315c-05ca-4d3d-9a85-32647cfaed8a.h5ad',
}

folder = Path(__file__).parent / "data"
folder.mkdir(exist_ok=True)

print("SpatialData-DB store ->", folder / f"{UID}.zarr")
sddb.Catalog(version="2026-11-26").dataset(UID).to_sdata(dest=folder)

for name, url in FILES.items():
  print(url, "->", folder / name)
  urlretrieve(url, folder / name)

# no direct file link was found for these, open the page and pick the files
print("By hand:", 'https://singlecell.broadinstitute.org/single_cell/study/SCP1348/slide-tcr-seq-data')  # Broad Single Cell Portal study SCP1348 with all data used in the manuscript; file list not visible without sign-in
print("By hand:", 'https://github.com/soph-liu/Slide-TCR-seq')  # Code repo: figure notebook and R script for unsupervised clustering and RCTD; no region mask files listed
print("By hand:", 'https://cellxgene.cziscience.com/collections/02b01703-bf1b-48de-b99a-23bef8cccc81')  # CELLxGENE collection landing page (19 datasets)
