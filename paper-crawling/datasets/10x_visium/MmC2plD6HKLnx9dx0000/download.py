"""Download MmC2plD6HKLnx9dx0000 (10x_visium) and the files with the authors' ground truth.

Written by make_dataset_folders.py from paper_check.json. Nobody has run this file yet.
Needs:  pip install git+https://github.com/theislab/spatialdata-db-client   and   lamin login
"""

from pathlib import Path
from urllib.request import urlretrieve

import sddb

UID = "MmC2plD6HKLnx9dx0000"

# file name -> URL of a file with ground truth from the authors
FILES = {
  # CELLxGENE h5ad for this Visium section (body_inguinal_A_a), with cell_type per spot
  'MmC2plD6HKLnx9dx0000_cellxgene.h5ad': 'https://datasets.cellxgene.cziscience.com/535fbf7c-ed43-48d7-8c93-f9c4ebabf34e.h5ad',
  # Portal h5ad for sample body_inguinal1a (WSSKNKCLsp10446623), probably the same section; contents not confirmed  URL built from a pattern, not seen on a page
  'WSSKNKCLsp10446623.h5ad': 'https://cellgeni.cog.sanger.ac.uk/spatial-skin-atlas/download/WSSKNKCLsp10446623.h5ad',
}

folder = Path(__file__).parent / "data"
folder.mkdir(exist_ok=True)

print("SpatialData-DB store ->", folder / f"{UID}.zarr")
sddb.Catalog(version="2026-11-26").dataset(UID).to_sdata(dest=folder)

for name, url in FILES.items():
  print(url, "->", folder / name)
  urlretrieve(url, folder / name)

# no direct file link was found for these, open the page and pick the files
print("By hand:", 'https://spatial-skin-atlas.cellgeni.sanger.ac.uk')  # Authors' Spatial Skin Atlas portal: per-sample Visium h5ad downloads and viewer with cell2location predictions
print("By hand:", 'https://www.ebi.ac.uk/biostudies/arrayexpress/studies/E-MTAB-13084')  # ArrayExpress deposit of raw and processed Visium data (page could not be opened)
