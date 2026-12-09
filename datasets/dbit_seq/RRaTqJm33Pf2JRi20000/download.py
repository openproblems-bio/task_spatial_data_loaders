"""Download RRaTqJm33Pf2JRi20000 (dbit_seq) and the files with the authors' ground truth.

Written by make_dataset_folders.py from paper_check.json. Nobody has run this file yet.
Needs:  pip install git+https://github.com/theislab/spatialdata-db-client   and   lamin login
"""

from pathlib import Path
from urllib.request import urlretrieve

import sddb

UID = "RRaTqJm33Pf2JRi20000"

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
print("By hand:", 'https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE207843')  # GEO series with raw and preprocessed xDBiT data for all samples (file list could not be read)
print("By hand:", 'https://github.com/jwrth/xDBiT_toolbox')  # xDBiT_toolbox repository: pipeline, analysis notebooks and figure source data of the paper (archived as Zenodo 10.5281/zenodo.7615402); no pancreas annotation file seen on the repo front page
