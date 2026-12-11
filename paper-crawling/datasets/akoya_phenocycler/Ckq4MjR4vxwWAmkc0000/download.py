"""Download Ckq4MjR4vxwWAmkc0000 (akoya_phenocycler) and the files with the authors' ground truth.

Written by make_dataset_folders.py from paper_check.json. Nobody has run this file yet.
Needs:  pip install git+https://github.com/theislab/spatialdata-db-client   and   lamin login
"""

from pathlib import Path
from urllib.request import urlretrieve

import sddb

UID = "Ckq4MjR4vxwWAmkc0000"

# file name -> URL of a file with ground truth from the authors
FILES = {
  # Raw CODEX image of this sample (595 MB); no masks or labels  URL built from a pattern, not seen on a page
  'Codex_P2_S1.qptiff': 'https://zenodo.org/records/17121652/files/Codex_P2_S1.qptiff?download=1',
}

folder = Path(__file__).parent / "data"
folder.mkdir(exist_ok=True)

print("SpatialData-DB store ->", folder / f"{UID}.zarr")
sddb.Catalog(version="2026-11-26").dataset(UID).to_sdata(dest=folder)

for name, url in FILES.items():
  print(url, "->", folder / name)
  urlretrieve(url, folder / name)

# no direct file link was found for these, open the page and pick the files
print("By hand:", 'https://zenodo.org/records/17121652')  # Zenodo record: 18 CODEX images (.qptiff/.tif), LPC5_saggital.tif and a zip of the code repository; no segmentation or annotation files listed
print("By hand:", 'https://github.com/di-0579/spatial_tri-omics')  # Analysis code repository linked from the Zenodo record and the paper (not opened)
print("By hand:", 'https://spatial-omics.yale.edu/')  # Authors' data browser for the study
