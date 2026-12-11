"""Download PZR8nWGuNeE6I0fc0000 (10x_xenium) and the files with the authors' ground truth.

Written by make_dataset_folders.py from paper_check.json. Nobody has run this file yet.
Needs:  pip install git+https://github.com/theislab/spatialdata-db-client   and   lamin login
"""

from pathlib import Path
from urllib.request import urlretrieve

import sddb

UID = "PZR8nWGuNeE6I0fc0000"

# file name -> URL of a file with ground truth from the authors
FILES = {
  # Zip for this dataset's sample PT2 (8.5 MB)
  'PT2.zip': 'https://zenodo.org/records/18229261/files/PT2.zip?download=1',
}

folder = Path(__file__).parent / "data"
folder.mkdir(exist_ok=True)

print("SpatialData-DB store ->", folder / f"{UID}.zarr")
sddb.Catalog(version="2026-11-26").dataset(UID).to_sdata(dest=folder)

for name, url in FILES.items():
  print(url, "->", folder / name)
  urlretrieve(url, folder / name)

# no direct file link was found for these, open the page and pick the files
print("By hand:", 'https://zenodo.org/records/18229261')  # Zenodo record with the spatial transcriptomics data, one zip per donor (HD1-4, PT1-8); contents of the zips not seen
print("By hand:", 'https://doi.org/10.6084/m9.figshare.32725488')  # Figshare dataset with donor-specific spatial maps (named in the data availability statement; page not readable for me)
print("By hand:", 'https://github.com/KeiNishim/MPA_Spatial')  # Authors' R code (Load Xenium.R, niche scanning, glomerular unit analysis, ...); archived at https://doi.org/10.5281/zenodo.18230533
