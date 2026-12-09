"""Download JSIZpv0JEJiRm7oC0001 (vizgen_merscope) and the files with the authors' ground truth.

Written by make_dataset_folders.py from paper_check.json. Nobody has run this file yet.
Needs:  pip install git+https://github.com/theislab/spatialdata-db-client   and   lamin login
"""

from pathlib import Path
from urllib.request import urlretrieve

import sddb

UID = "JSIZpv0JEJiRm7oC0001"

# file name -> URL of a file with ground truth from the authors
FILES = {
  # Cell ID conversion table between ABC Atlas and SEA-AD single cell and MERFISH datasets (MTG and A9)
  'sea-ad.csv': 'https://allen-brain-map-cms-802451596237-us-west-2.s3.amazonaws.com/SEA-AD/sea-ad.csv',
}

folder = Path(__file__).parent / "data"
folder.mkdir(exist_ok=True)

print("SpatialData-DB store ->", folder / f"{UID}.zarr")
sddb.Catalog(version="2026-11-26").dataset(UID).to_sdata(dest=folder)

for name, url in FILES.items():
  print(url, "->", folder / name)
  urlretrieve(url, folder / name)

# no direct file link was found for these, open the page and pick the files
print("By hand:", 'https://sea-ad-spatial-transcriptomics.s3.amazonaws.com/index.html')  # SEA-AD spatial transcriptomics S3 bucket index (MERFISH cell-by-gene tables with coordinates; the listing is rendered by script and showed no entries in my fetch)
print("By hand:", 'https://registry.opendata.aws/allen-sea-ad-atlas/')  # AWS Open Data registry entry listing the bucket sea-ad-spatial-transcriptomics (public, no account needed)
print("By hand:", 'https://brain-map.org/consortia/sea-ad/our-data')  # SEA-AD 'Our Data' page linking the MERFISH data on AWS
print("By hand:", 'https://github.com/AllenInstitute/SEA-AD_2024')  # Code for annotation, analyses and figures
