"""Download NAxSWwh0u0gLFl320000 (maldi_msi) and the files with the authors' ground truth.

Written by make_dataset_folders.py from paper_check.json. Nobody has run this file yet.
Needs:  pip install git+https://github.com/theislab/spatialdata-db-client   and   lamin login
"""

from pathlib import Path
from urllib.request import urlretrieve

import sddb

UID = "NAxSWwh0u0gLFl320000"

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
print("By hand:", 'https://www.ebi.ac.uk/metabolights/MTBLS487')  # MetaboLights study with the massPix test data (test_POS.imzML + .ibd, mouse cerebellum, positive mode); raw spectra only
print("By hand:", 'https://github.com/hallz/massPix')  # massPix R package repo; README describes test_POS as two files (imzML + ibd) and outputs such as k-means Cluster.csv, no region labels
