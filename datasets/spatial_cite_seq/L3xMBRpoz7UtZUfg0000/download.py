"""Download L3xMBRpoz7UtZUfg0000 (spatial_cite_seq) and the files with the authors' ground truth.

Written by make_dataset_folders.py from paper_check.json. Nobody has run this file yet.
Needs:  pip install git+https://github.com/theislab/spatialdata-db-client   and   lamin login
"""

from pathlib import Path
from urllib.request import urlretrieve

import sddb

UID = "L3xMBRpoz7UtZUfg0000"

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
print("By hand:", 'https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE333851')  # GEO series of the study, 32 samples GSM9775937 to GSM9775968 (page could not be read, file list unknown)
print("By hand:", 'https://zenodo.org/records/20144919')  # Zenodo record of the same study with one CODEX TMA image (CODEX_TMA_LV961.qptiff, 33.9 GB); a different assay and sample, no annotation files
