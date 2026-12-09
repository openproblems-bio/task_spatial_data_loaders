"""Download TRAi86FuUYnUSkiC0000 (spatial_cut_and_tag) and the files with the authors' ground truth.

Written by make_dataset_folders.py from paper_check.json. Nobody has run this file yet.
Needs:  pip install git+https://github.com/theislab/spatialdata-db-client   and   lamin login
"""

from pathlib import Path
from urllib.request import urlretrieve

import sddb

UID = "TRAi86FuUYnUSkiC0000"

# file name -> URL of a file with ground truth from the authors
FILES = {
  # Fragments file for OB 20 um H3K27me3, no labels
  'GSM5028441_OB_H3K27me3_20um.fragments.tsv.gz': 'ftp://ftp.ncbi.nlm.nih.gov/geo/samples/GSM5028nnn/GSM5028441/suppl/GSM5028441_OB_H3K27me3_20um.fragments.tsv.gz',
  # Spatial folder for this sample (image, positions), no labels
  'GSM5028441_spatial.tar.gz': 'ftp://ftp.ncbi.nlm.nih.gov/geo/samples/GSM5028nnn/GSM5028441/suppl/GSM5028441_spatial.tar.gz',
}

folder = Path(__file__).parent / "data"
folder.mkdir(exist_ok=True)

print("SpatialData-DB store ->", folder / f"{UID}.zarr")
sddb.Catalog(version="2026-11-26").dataset(UID).to_sdata(dest=folder)

for name, url in FILES.items():
  print(url, "->", folder / name)
  urlretrieve(url, folder / name)

# no direct file link was found for these, open the page and pick the files
print("By hand:", 'https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE165217')  # GEO series landing page
