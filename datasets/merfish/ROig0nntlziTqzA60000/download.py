"""Download ROig0nntlziTqzA60000 (merfish) and the files with the authors' ground truth.

Written by make_dataset_folders.py from paper_check.json. Nobody has run this file yet.
Needs:  pip install git+https://github.com/theislab/spatialdata-db-client   and   lamin login
"""

from pathlib import Path
from urllib.request import urlretrieve

import sddb

UID = "ROig0nntlziTqzA60000"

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
print("By hand:", 'https://alleninstitute.github.io/abc_atlas_access/descriptions/Zhuang-ABCA-2.html')  # ABC Atlas description page for Zhuang-ABCA-2 with S3 locations of expression matrices, cell metadata (incl. label-transferred cell types) and CCF coordinates
print("By hand:", 'https://allen-brain-cell-atlas.s3.us-west-2.amazonaws.com/index.html#metadata/Zhuang-ABCA-2/20241115/')  # Cell metadata directory (cell_metadata and cell_metadata_with_cluster_annotation tables); S3 prefix shown on the page, HTTPS form built by me
print("By hand:", 'https://allen-brain-cell-atlas.s3.us-west-2.amazonaws.com/index.html#metadata/Zhuang-ABCA-2-CCF/20230830/')  # CCF coordinates per cell (x_ccf, y_ccf, z_ccf, parcellation_index); S3 prefix shown on the page, HTTPS form built by me
print("By hand:", 'https://alleninstitute.github.io/abc_atlas_access/descriptions/Allen-CCF-2020.html')  # Allen-CCF-2020 parcellation term tables needed to turn parcellation_index into division/structure/substructure names
print("By hand:", 'https://alleninstitute.github.io/abc_atlas_access/notebooks/zhuang_merfish_tutorial.html')  # Tutorial notebook showing which tables to join for cell types and CCF regions
print("By hand:", 'https://doi.org/10.35077/act-bag')  # Brain Image Library deposit with raw and processed MERFISH data (the place to look for segmentation output; not opened)
