"""Download LD62daPfK5KDJauS0000 (vizgen_merscope) and the files with the authors' ground truth.

Written by make_dataset_folders.py from paper_check.json. Nobody has run this file yet.
Needs:  pip install git+https://github.com/theislab/spatialdata-db-client   and   lamin login
"""

from pathlib import Path
from urllib.request import urlretrieve

import sddb

UID = "LD62daPfK5KDJauS0000"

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
print("By hand:", 'https://zenodo.org/records/10655724')  # Zenodo record with MERSCOPE raw data of mouse E9.5 and E15.5 (two zip files, 17.6 GB and 789.5 MB; one named E15.5_MERSCOPE.zip)
print("By hand:", 'https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE247450')  # GEO series page (could not be opened; file list unknown)
