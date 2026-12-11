"""Download EVWiDDojJpQRiFeI0000 (10x_visium_hd) and the files with the authors' ground truth.

Written by make_dataset_folders.py from paper_check.json. Nobody has run this file yet.
Needs:  pip install git+https://github.com/theislab/spatialdata-db-client   and   lamin login
"""

from pathlib import Path
from urllib.request import urlretrieve

import sddb

UID = "EVWiDDojJpQRiFeI0000"

# file name -> URL of a file with ground truth from the authors
FILES = {
  # Supplementary Tables s1-s9 of the paper (content not opened; not confirmed to hold per-bin labels)
  '41392_2026_2653_MOESM2_ESM.xlsx': 'https://static-content.springer.com/esm/art%3A10.1038%2Fs41392-026-02653-0/MediaObjects/41392_2026_2653_MOESM2_ESM.xlsx',
}

folder = Path(__file__).parent / "data"
folder.mkdir(exist_ok=True)

print("SpatialData-DB store ->", folder / f"{UID}.zarr")
sddb.Catalog(version="2026-11-26").dataset(UID).to_sdata(dest=folder)

for name, url in FILES.items():
  print(url, "->", folder / name)
  urlretrieve(url, folder / name)

# no direct file link was found for these, open the page and pick the files
print("By hand:", 'https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE317226')  # GEO series landing page for the VisiumHD data (file list could NOT be read, page returned a browser check)
