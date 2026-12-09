"""Download JLtHOzeK2qetAwyD0000 (desi_msi) and the files with the authors' ground truth.

Written by make_dataset_folders.py from paper_check.json. Nobody has run this file yet.
Needs:  pip install git+https://github.com/theislab/spatialdata-db-client   and   lamin login
"""

from pathlib import Path
from urllib.request import urlretrieve

import sddb

UID = "JLtHOzeK2qetAwyD0000"

# file name -> URL of a file with ground truth from the authors
FILES = {
  # MetaboLights study metadata as JSON (protocols, publication, assay sheet names) - the page I actually read  URL built from a pattern, not seen on a page
  'MTBLS12204_study.json': 'https://www.ebi.ac.uk/metabolights/ws/studies/MTBLS12204',
}

folder = Path(__file__).parent / "data"
folder.mkdir(exist_ok=True)

print("SpatialData-DB store ->", folder / f"{UID}.zarr")
sddb.Catalog(version="2026-11-26").dataset(UID).to_sdata(dest=folder)

for name, url in FILES.items():
  print(url, "->", folder / name)
  urlretrieve(url, folder / name)

# no direct file link was found for these, open the page and pick the files
print("By hand:", 'https://www.ebi.ac.uk/metabolights/MTBLS12204')  # MetaboLights study landing page (AFADESI-MSI, positive and negative mode assays)
print("By hand:", 'ftp://ftp.ebi.ac.uk/pub/databases/metabolights/studies/public/MTBLS12204')  # FTP folder of the study, as named in the study metadata (not opened)
