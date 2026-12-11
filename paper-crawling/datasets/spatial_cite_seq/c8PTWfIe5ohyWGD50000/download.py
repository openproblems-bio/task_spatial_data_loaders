"""Download c8PTWfIe5ohyWGD50000 (spatial_cite_seq) and the files with the authors' ground truth.

Written by make_dataset_folders.py from paper_check.json. Nobody has run this file yet.
Needs:  pip install git+https://github.com/theislab/spatialdata-db-client   and   lamin login
"""

from pathlib import Path
from urllib.request import urlretrieve

import sddb

UID = "c8PTWfIe5ohyWGD50000"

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
print("By hand:", 'https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE213264')  # GEO series named in the data availability statement (page could not be read, file list unknown)
print("By hand:", 'https://github.com/edicliuyang/Hiplex_proteome')  # R scripts of the paper, named in the code availability statement (not opened, fetch was rate limited)
print("By hand:", 'https://doi.org/10.6084/m9.figshare.20723680')  # High-resolution microscope images, figshare DOI 10.6084/m9.figshare.20723680 named in the data availability statement (not opened; URL built from the DOI)
