"""Download cRsFPkqWN4WlnQsG0000 (vizgen_merscope) and the files with the authors' ground truth.

Written by make_dataset_folders.py from paper_check.json. Nobody has run this file yet.
Needs:  pip install git+https://github.com/theislab/spatialdata-db-client   and   lamin login
"""

from pathlib import Path
from urllib.request import urlretrieve

import sddb

UID = "cRsFPkqWN4WlnQsG0000"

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
print("By hand:", 'https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE333737')  # GEO series; the paper says processed AnnData objects and cell-type annotations are in this submission (file list not seen)
print("By hand:", 'https://github.com/lkim29meneses/Merscope_HumanPancreas_NBs')  # GitHub repo named in the data availability statement for AnnData objects, annotations, gene panel and notebooks (repo page not opened)
print("By hand:", 'https://ftp.ncbi.nlm.nih.gov/geo/series/GSE333nnn/GSE333737/suppl/')  # GEO supplementary file folder for the series (built from the GEO path pattern, not opened)
