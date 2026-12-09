"""Download ioQhXja5QrtHGNyY0000 (desi_msi) and the files with the authors' ground truth.

Written by make_dataset_folders.py from paper_check.json. Nobody has run this file yet.
Needs:  pip install git+https://github.com/theislab/spatialdata-db-client   and   lamin login
"""

from pathlib import Path
from urllib.request import urlretrieve

import sddb

UID = "ioQhXja5QrtHGNyY0000"

# file name -> URL of a file with ground truth from the authors
FILES = {
  # HuBMAP entity API record for the dataset (JSON metadata: nanoDESI MSI, Purdue TTD, public, protocol DOIs)  URL built from a pattern, not seen on a page
  'HBM624.RNHQ.685_entity.json': 'https://entity.api.hubmapconsortium.org/entities/0678e3fbd4a0d199070da525283a4fbb',
}

folder = Path(__file__).parent / "data"
folder.mkdir(exist_ok=True)

print("SpatialData-DB store ->", folder / f"{UID}.zarr")
sddb.Catalog(version="2026-11-26").dataset(UID).to_sdata(dest=folder)

for name, url in FILES.items():
  print(url, "->", folder / name)
  urlretrieve(url, folder / name)

# no direct file link was found for these, open the page and pick the files
print("By hand:", 'https://portal.hubmapconsortium.org/browse/dataset/0678e3fbd4a0d199070da525283a4fbb')  # HuBMAP portal dataset page (rendered by JavaScript; only title metadata was readable)
print("By hand:", 'https://www.protocols.io/view/nano-desi-mass-spectrometry-imaging-kidney-charact-36wgq459kvk5/v1')  # protocols.io protocol: nano-DESI MSI for kidney characterisation (Laskin group, tissue from Vanderbilt TMC)
