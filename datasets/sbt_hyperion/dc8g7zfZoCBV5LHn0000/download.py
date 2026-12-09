"""Download dc8g7zfZoCBV5LHn0000 (sbt_hyperion) and the files with the authors' ground truth.

Written by make_dataset_folders.py from paper_check.json. Nobody has run this file yet.
Needs:  pip install git+https://github.com/theislab/spatialdata-db-client   and   lamin login
"""

from pathlib import Path
from urllib.request import urlretrieve

import sddb

UID = "dc8g7zfZoCBV5LHn0000"

# file name -> URL of a file with ground truth from the authors
FILES = {
  # steinbock pipeline output (contents not described on the page; by its name likely images, masks and per-cell tables)
  'Steinbock_Result.zip': 'https://zenodo.org/records/18265339/files/Steinbock_Result.zip?download=1',
  # Authors' IMC analysis result object (contents not described on the page; may hold cell annotations)
  'Xi_IMC_Analysis_Result.rds': 'https://zenodo.org/records/18265339/files/Xi_IMC_Analysis_Result.rds?download=1',
  # README of the deposit (850 bytes, could not be read)
  'README.txt': 'https://zenodo.org/records/18265339/files/README.txt?download=1',
  # Raw IMC text exports
  'Raw_IMC_TXT.zip': 'https://zenodo.org/records/18265339/files/Raw_IMC_TXT.zip?download=1',
}

folder = Path(__file__).parent / "data"
folder.mkdir(exist_ok=True)

print("SpatialData-DB store ->", folder / f"{UID}.zarr")
sddb.Catalog(version="2026-11-26").dataset(UID).to_sdata(dest=folder)

for name, url in FILES.items():
  print(url, "->", folder / name)
  urlretrieve(url, folder / name)
