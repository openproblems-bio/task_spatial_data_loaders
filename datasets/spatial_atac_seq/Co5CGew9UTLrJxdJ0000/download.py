"""Download Co5CGew9UTLrJxdJ0000 (spatial_atac_seq) and the files with the authors' ground truth.

Written by make_dataset_folders.py from paper_check.json. Nobody has run this file yet.
Needs:  pip install git+https://github.com/theislab/spatialdata-db-client   and   lamin login
"""

from pathlib import Path
from urllib.request import urlretrieve

import sddb

UID = "Co5CGew9UTLrJxdJ0000"

# file name -> URL of a file with ground truth from the authors
FILES = {
  # Fragments file for P21 brain (20 um), no labels
  'GSM6043256_P21_brain_20um_fragments.tsv.gz': 'ftp://ftp.ncbi.nlm.nih.gov/geo/samples/GSM6043nnn/GSM6043256/suppl/GSM6043256_P21_brain_20um_fragments.tsv.gz',
  # Spatial folder for P21 brain (image, positions), no labels
  'GSM6043256_P21_brain_spatial.tar.gz': 'ftp://ftp.ncbi.nlm.nih.gov/geo/samples/GSM6043nnn/GSM6043256/suppl/GSM6043256_P21_brain_spatial.tar.gz',
}

folder = Path(__file__).parent / "data"
folder.mkdir(exist_ok=True)

print("SpatialData-DB store ->", folder / f"{UID}.zarr")
sddb.Catalog(version="2026-11-26").dataset(UID).to_sdata(dest=folder)

for name, url in FILES.items():
  print(url, "->", folder / name)
  urlretrieve(url, folder / name)

# no direct file link was found for these, open the page and pick the files
print("By hand:", 'https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE171943')  # GEO series landing page
