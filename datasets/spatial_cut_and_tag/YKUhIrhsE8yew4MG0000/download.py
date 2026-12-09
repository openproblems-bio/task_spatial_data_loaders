"""Download YKUhIrhsE8yew4MG0000 (spatial_cut_and_tag) and the files with the authors' ground truth.

Written by make_dataset_folders.py from paper_check.json. Nobody has run this file yet.
Needs:  pip install git+https://github.com/theislab/spatialdata-db-client   and   lamin login
"""

from pathlib import Path
from urllib.request import urlretrieve

import sddb

UID = "YKUhIrhsE8yew4MG0000"

# file name -> URL of a file with ground truth from the authors
FILES = {
  # H3K27ac fragments for ME13_50um_2 (this dataset's mark), no labels
  'GSM8189705_ME13_50um_2_H3K27ac.fragments.tsv.gz': 'ftp://ftp.ncbi.nlm.nih.gov/geo/samples/GSM8189nnn/GSM8189705/suppl/GSM8189705_ME13_50um_2_H3K27ac.fragments.tsv.gz',
  # H3K27me3 fragments, same section, no labels
  'GSM8189705_ME13_50um_2_H3K27me3.fragments.tsv.gz': 'ftp://ftp.ncbi.nlm.nih.gov/geo/samples/GSM8189nnn/GSM8189705/suppl/GSM8189705_ME13_50um_2_H3K27me3.fragments.tsv.gz',
  # Spatial folder (low-res image, scalefactors, tissue positions), no labels
  'GSM8189705_ME13_50um_2_spatial.tar.gz': 'ftp://ftp.ncbi.nlm.nih.gov/geo/samples/GSM8189nnn/GSM8189705/suppl/GSM8189705_ME13_50um_2_spatial.tar.gz',
}

folder = Path(__file__).parent / "data"
folder.mkdir(exist_ok=True)

print("SpatialData-DB store ->", folder / f"{UID}.zarr")
sddb.Catalog(version="2026-11-26").dataset(UID).to_sdata(dest=folder)

for name, url in FILES.items():
  print(url, "->", folder / name)
  urlretrieve(url, folder / name)

# no direct file link was found for these, open the page and pick the files
print("By hand:", 'https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE263333')  # GEO series landing page
print("By hand:", 'https://doi.org/10.6084/m9.figshare.30258697')  # Processed h5ad and Seurat objects for Figs. 1-3 (contents not verified)
print("By hand:", 'https://github.com/liranmao/Spatial_multi_omics')  # Analysis code
