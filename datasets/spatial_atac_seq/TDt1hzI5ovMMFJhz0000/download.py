"""Download TDt1hzI5ovMMFJhz0000 (spatial_atac_seq) and the files with the authors' ground truth.

Written by make_dataset_folders.py from paper_check.json. Nobody has run this file yet.
Needs:  pip install git+https://github.com/theislab/spatialdata-db-client   and   lamin login
"""

from pathlib import Path
from urllib.request import urlretrieve

import sddb

UID = "TDt1hzI5ovMMFJhz0000"

# file name -> URL of a file with ground truth from the authors
FILES = {
  # Fragments file for D01147 (BCC, immunocompetent, cohort 1), no labels
  'GSM9193777_D01147_fragments.tsv.gz': 'ftp://ftp.ncbi.nlm.nih.gov/geo/samples/GSM9193nnn/GSM9193777/suppl/GSM9193777_D01147_fragments.tsv.gz',
  # Spatial zip for D01147 (run metadata.json, scalefactors, tissue images, tissue positions list), no labels
  'GSM9193777_D01147_spatial.zip': 'ftp://ftp.ncbi.nlm.nih.gov/geo/samples/GSM9193nnn/GSM9193777/suppl/GSM9193777_D01147_spatial.zip',
}

folder = Path(__file__).parent / "data"
folder.mkdir(exist_ok=True)

print("SpatialData-DB store ->", folder / f"{UID}.zarr")
sddb.Catalog(version="2026-11-26").dataset(UID).to_sdata(dest=folder)

for name, url in FILES.items():
  print(url, "->", folder / name)
  urlretrieve(url, folder / name)

# no direct file link was found for these, open the page and pick the files
print("By hand:", 'https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE306129')  # GEO series landing page
print("By hand:", 'https://gitlab.com/railab/spatial-biology-reveals-macrophage-dysfunction-in-immunosuppressed-non-melanoma-skin-cancer')  # Authors' analysis code repository (file tree not readable through WebFetch)
