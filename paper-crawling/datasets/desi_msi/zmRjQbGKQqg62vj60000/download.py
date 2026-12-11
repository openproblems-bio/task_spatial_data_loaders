"""Download zmRjQbGKQqg62vj60000 (desi_msi) and the files with the authors' ground truth.

Written by make_dataset_folders.py from paper_check.json. Nobody has run this file yet.
Needs:  pip install git+https://github.com/theislab/spatialdata-db-client   and   lamin login
"""

from pathlib import Path
from urllib.request import urlretrieve

import sddb

UID = "zmRjQbGKQqg62vj60000"

# file name -> URL of a file with ground truth from the authors
FILES = {
  # Accepted manuscript PDF (Imperial Spiral repository)
  'AbbassiGhadi2016_accepted.pdf': 'https://spiral.imperial.ac.uk/bitstreams/06e72611-e551-4bcd-b5d9-f859477fa685/download',
}

folder = Path(__file__).parent / "data"
folder.mkdir(exist_ok=True)

print("SpatialData-DB store ->", folder / f"{UID}.zarr")
sddb.Catalog(version="2026-11-26").dataset(UID).to_sdata(dest=folder)

for name, url in FILES.items():
  print(url, "->", folder / name)
  urlretrieve(url, folder / name)

# no direct file link was found for these, open the page and pick the files
print("By hand:", 'https://www.ebi.ac.uk/metabolights/MTBLS385')  # MetaboLights study landing page (imzML/ibd pairs per section plus an Info.xlsx; file list only seen as a truncated search snippet from OmicsDI)
