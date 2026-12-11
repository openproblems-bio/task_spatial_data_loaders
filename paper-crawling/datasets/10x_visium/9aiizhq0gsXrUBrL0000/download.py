"""Download 9aiizhq0gsXrUBrL0000 (10x_visium) and the files with the authors' ground truth.

Written by make_dataset_folders.py from paper_check.json. Nobody has run this file yet.
Needs:  pip install git+https://github.com/theislab/spatialdata-db-client   and   lamin login
"""

from pathlib import Path
from urllib.request import urlretrieve

import sddb

UID = "9aiizhq0gsXrUBrL0000"

# file name -> URL of a file with ground truth from the authors
FILES = {
  # CELLxGENE h5ad for Visium section Pla_HDBR9518710, with cell_type per spot (no region column seen in the metadata)
  '9aiizhq0gsXrUBrL0000_cellxgene.h5ad': 'https://datasets.cellxgene.cziscience.com/cb243037-4550-4fa4-91f6-f1f93af6d880.h5ad',
}

folder = Path(__file__).parent / "data"
folder.mkdir(exist_ok=True)

print("SpatialData-DB store ->", folder / f"{UID}.zarr")
sddb.Catalog(version="2026-11-26").dataset(UID).to_sdata(dest=folder)

for name, url in FILES.items():
  print(url, "->", folder / name)
  urlretrieve(url, folder / name)

# no direct file link was found for these, open the page and pick the files
print("By hand:", 'https://www.ebi.ac.uk/biostudies/arrayexpress/studies/E-MTAB-12698')  # ArrayExpress deposit of the Visium data (page could not be opened)
print("By hand:", 'https://github.com/ventolab/MFI')  # Authors' code repository (analysis notebooks; may contain region/microenvironment assignments, not opened)
print("By hand:", 'https://www.reproductivecellatlas.org/mfi.html')  # Authors' web portal for the maternal-fetal interface atlas (not opened)
print("By hand:", 'https://www.ebi.ac.uk/biostudies/bioimages/studies/S-BIAD615')  # BioImage Archive image datasets of the study (not opened)
