"""Download X4IGZ26UahS6AmqN0000 (stomics_stereo_seq) and the files with the authors' ground truth.

Written by make_dataset_folders.py from paper_check.json. Nobody has run this file yet.
Needs:  pip install git+https://github.com/theislab/spatialdata-db-client   and   lamin login
"""

from pathlib import Path
from urllib.request import urlretrieve

import sddb

UID = "X4IGZ26UahS6AmqN0000"

# file name -> URL of a file with ground truth from the authors
FILES = {
  # Zenodo record, uterus archive; per paper the record holds only raw .tif images and raw GEF matrices (uterus slice 2 = chip 2ADIDF6D2), so probably no masks or labels inside
  'uterus.zip': 'https://zenodo.org/records/18463527/files/uterus.zip?download=1',
}

folder = Path(__file__).parent / "data"
folder.mkdir(exist_ok=True)

print("SpatialData-DB store ->", folder / f"{UID}.zarr")
sddb.Catalog(version="2026-11-26").dataset(UID).to_sdata(dest=folder)

for name, url in FILES.items():
  print(url, "->", folder / name)
  urlretrieve(url, folder / name)

# no direct file link was found for these, open the page and pick the files
print("By hand:", 'https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE333479')  # GEO series named in the paper's data availability; file list could not be read (NCBI served a browser check to the fetch tool)
print("By hand:", 'https://db.cngb.org/stomics/project/STT0000184')  # STOmics DB project STT0000184; paper says it holds raw and registered images, raw and tissue GEF, cell-bin or bin-50 matrices and annotation files (project page read, but its file table came back empty)
