"""Download zouT5YzLMw0ZjMU80000 (10x_xenium) and the files with the authors' ground truth.

Written by make_dataset_folders.py from paper_check.json. Nobody has run this file yet.
Needs:  pip install git+https://github.com/theislab/spatialdata-db-client   and   lamin login
"""

from pathlib import Path
from urllib.request import urlretrieve

import sddb

UID = "zouT5YzLMw0ZjMU80000"

# file name -> URL of a file with ground truth from the authors
FILES = {
  # Processed AnnData of the infection time course Xenium samples (day 6/8/30/90), with raw counts and metadata incl. the manually assigned cell types per the GEO processing description  URL built from a pattern, not seen on a page
  'GSE280895_timecourse.h5ad': 'https://ftp.ncbi.nlm.nih.gov/geo/series/GSE280nnn/GSE280895/suppl/GSE280895_timecourse.h5ad',
}

folder = Path(__file__).parent / "data"
folder.mkdir(exist_ok=True)

print("SpatialData-DB store ->", folder / f"{UID}.zarr")
sddb.Catalog(version="2026-11-26").dataset(UID).to_sdata(dest=folder)

for name, url in FILES.items():
  print(url, "->", folder / name)
  urlretrieve(url, folder / name)

# no direct file link was found for these, open the page and pick the files
print("By hand:", 'https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE280895')  # GEO series landing page (Xenium and MERSCOPE); also holds GSE280895_RAW.tar and h5ad files for human, perturb, tgfb, uninfected
print("By hand:", 'https://kb.yeolab.com/dataset/1137/')  # Mirror page of the GEO record that I could actually read: sample list, processing steps, supplementary file names
print("By hand:", 'https://github.com/Goldrathlab/Spatial-TRM-paper')  # Authors' code: preprocessing, segmentation and all spatial analysis
