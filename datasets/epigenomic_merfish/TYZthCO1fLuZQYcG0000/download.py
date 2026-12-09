"""Download TYZthCO1fLuZQYcG0000 (epigenomic_merfish) and the files with the authors' ground truth.

Written by make_dataset_folders.py from paper_check.json. Nobody has run this file yet.
Needs:  pip install git+https://github.com/theislab/spatialdata-db-client   and   lamin login
"""

from pathlib import Path
from urllib.request import urlretrieve

import sddb

UID = "TYZthCO1fLuZQYcG0000"

# file name -> URL of a file with ground truth from the authors
FILES = {
  # Per-cell table for H3K27ac cortex replicate 2: cell ID, layer ID, cell centroid in global x and y (per the README)
  'H3K27ac_cortex_rep2_cellinfo.xlsx': 'https://zenodo.org/records/7075964/files/H3K27ac_cortex_rep2_cellinfo.xlsx?download=1',
  # Decoded loci for H3K27ac cortex replicate 2: 3D position, barcode ID and cell ID of each spot (per the README)
  'H3K27ac_cortex_rep2.xlsx': 'https://zenodo.org/records/7075964/files/H3K27ac_cortex_rep2.xlsx?download=1',
  # README describing every file of the deposit
  'README.txt': 'https://zenodo.org/records/7075964/files/README.txt?download=1',
}

folder = Path(__file__).parent / "data"
folder.mkdir(exist_ok=True)

print("SpatialData-DB store ->", folder / f"{UID}.zarr")
sddb.Catalog(version="2026-11-26").dataset(UID).to_sdata(dest=folder)

for name, url in FILES.items():
  print(url, "->", folder / name)
  urlretrieve(url, folder / name)

# no direct file link was found for these, open the page and pick the files
print("By hand:", 'https://zenodo.org/records/7075964')  # Zenodo landing page of the deposit (21 files)
print("By hand:", 'https://github.com/TianLuHarvard/Code')  # Analysis code named in the paper's data and code availability statement (not opened)
