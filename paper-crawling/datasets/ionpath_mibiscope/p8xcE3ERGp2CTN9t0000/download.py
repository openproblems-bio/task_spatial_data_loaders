"""Download p8xcE3ERGp2CTN9t0000 (ionpath_mibiscope) and the files with the authors' ground truth.

Written by make_dataset_folders.py from paper_check.json. Nobody has run this file yet.
Needs:  pip install git+https://github.com/theislab/spatialdata-db-client   and   lamin login
"""

from pathlib import Path
from urllib.request import urlretrieve

import sddb

UID = "p8xcE3ERGp2CTN9t0000"

# file name -> URL of a file with ground truth from the authors
FILES = {
}

folder = Path(__file__).parent / "data"
folder.mkdir(exist_ok=True)

print("SpatialData-DB store ->", folder / f"{UID}.zarr")
sddb.Catalog(version="2026-11-26").dataset(UID).to_sdata(dest=folder)

for name, url in FILES.items():
  print(url, "->", folder / name)
  urlretrieve(url, folder / name)

# no direct file link was found for these, open the page and pick the files
print("By hand:", 'https://data.mendeley.com/datasets/d87vg86zd8/3')  # Mendeley Data deposit (v3): single-channel MIBI TIFFs per patient, area masks, segmentation masks, single-cell table with marker expression plus FlowSOM and manual cell assignments, analysis code
