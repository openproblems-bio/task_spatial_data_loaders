"""Download vVWAK4Ji1A5Fpg360000 (merfish) and the files with the authors' ground truth.

Written by make_dataset_folders.py from paper_check.json. Nobody has run this file yet.
Needs:  pip install git+https://github.com/theislab/spatialdata-db-client   and   lamin login
"""

from pathlib import Path
from urllib.request import urlretrieve

import sddb

UID = "vVWAK4Ji1A5Fpg360000"

# file name -> URL of a file with ground truth from the authors
FILES = {
  # Same file, direct download built from the usual Zenodo pattern (3.9 GB, md5 f7d3ccf0459c91b014210b6e92567951)  URL built from a pattern, not seen on a page
  'merfish_adata.zip': 'https://zenodo.org/records/18011834/files/merfish_adata.zip?download=1',
}

folder = Path(__file__).parent / "data"
folder.mkdir(exist_ok=True)

print("SpatialData-DB store ->", folder / f"{UID}.zarr")
sddb.Catalog(version="2026-11-26").dataset(UID).to_sdata(dest=folder)

for name, url in FILES.items():
  print(url, "->", folder / name)
  urlretrieve(url, folder / name)

# no direct file link was found for these, open the page and pick the files
print("By hand:", 'https://zenodo.org/records/18011834')  # Zip with merfish_adata.h5ad (AnnData, all sections); obs has a per-cell cellType column, centroids x/y/z, section, batch, condition, ignoreCell
print("By hand:", 'https://github.com/Dulac-Lab/Brain-immune-interactions')  # Authors' MERFISH processing code (may show how segmentation and label transfer were run; not opened)
