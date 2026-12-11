"""Download uiSagi0zmkO3Nzmd0000 (10x_visium) and the files with the authors' ground truth.

Written by make_dataset_folders.py from paper_check.json. Nobody has run this file yet.
Needs:  pip install git+https://github.com/theislab/spatialdata-db-client   and   lamin login
"""

from pathlib import Path
from urllib.request import urlretrieve

import sddb

UID = "uiSagi0zmkO3Nzmd0000"

# file name -> URL of a file with ground truth from the authors
FILES = {
  # CELLxGENE h5ad for Visium section 'Human 12W heart D1', with annotation and cell_type per spot
  'uiSagi0zmkO3Nzmd0000_cellxgene.h5ad': 'https://datasets.cellxgene.cziscience.com/5ee78aea-0712-455d-a70f-e0f19b90c25e.h5ad',
}

folder = Path(__file__).parent / "data"
folder.mkdir(exist_ok=True)

print("SpatialData-DB store ->", folder / f"{UID}.zarr")
sddb.Catalog(version="2026-11-26").dataset(UID).to_sdata(dest=folder)

for name, url in FILES.items():
  print(url, "->", folder / name)
  urlretrieve(url, folder / name)

# no direct file link was found for these, open the page and pick the files
print("By hand:", 'https://cellxgene.cziscience.com/collections/5d2077ea-7b49-45c8-b4cb-64790b698591')  # CELLxGENE collection landing page (links to ArrayExpress raw data E-MTAB-13456, E-MTAB-13447, E-MTAB-13453, E-MTAB-13461)
print("By hand:", 'https://spatialtranscriptomics-uom.bmh.manchester.ac.uk/')  # Authors' spatial transcriptomics viewer app (not opened)
