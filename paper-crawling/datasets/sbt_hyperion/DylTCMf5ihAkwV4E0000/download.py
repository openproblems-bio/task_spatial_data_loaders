"""Download DylTCMf5ihAkwV4E0000 (sbt_hyperion) and the files with the authors' ground truth.

Written by make_dataset_folders.py from paper_check.json. Nobody has run this file yet.
Needs:  pip install git+https://github.com/theislab/spatialdata-db-client   and   lamin login
"""

from pathlib import Path
from urllib.request import urlretrieve

import sddb

UID = "DylTCMf5ihAkwV4E0000"

# file name -> URL of a file with ground truth from the authors
FILES = {
  # Single archive with both cohorts (UOPCohort, STACohort): Dataframes, Metadata (zone outputs), Steinbock (raw data and segmentation output), Tumormasks, and analysis Rmd scripts
  'OSCC-IMC-Einhaus2023.zip': 'https://zenodo.org/records/8169946/files/OSCC-IMC-Einhaus2023.zip?download=1',
  # Supplemental tables and figures (PDF)
  'OSCC-IMC-SupplementalMaterial.pdf': 'https://zenodo.org/records/8169946/files/OSCC-IMC-SupplementalMaterial.pdf?download=1',
}

folder = Path(__file__).parent / "data"
folder.mkdir(exist_ok=True)

print("SpatialData-DB store ->", folder / f"{UID}.zarr")
sddb.Catalog(version="2026-11-26").dataset(UID).to_sdata(dest=folder)

for name, url in FILES.items():
  print(url, "->", folder / name)
  urlretrieve(url, folder / name)
