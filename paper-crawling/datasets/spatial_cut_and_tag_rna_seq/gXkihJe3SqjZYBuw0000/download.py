"""Download gXkihJe3SqjZYBuw0000 (spatial_cut_and_tag_rna_seq) and the files with the authors' ground truth.

Written by make_dataset_folders.py from paper_check.json. Nobody has run this file yet.
Needs:  pip install git+https://github.com/theislab/spatialdata-db-client   and   lamin login
"""

from pathlib import Path
from urllib.request import urlretrieve

import sddb

UID = "gXkihJe3SqjZYBuw0000"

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
print("By hand:", 'https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE308599')  # GEO series (epigenomic data) holding this sample (GSM9249015); file list could NOT be read (GEO blocked the fetch)
print("By hand:", 'https://spatial-omics.yale.edu/')  # Authors' web portal for browsing the data in tissue coordinates (named in the preprint); could not be opened
print("By hand:", 'https://github.com/di-0579/spatial_tri-omics')  # Analysis code (Data_analysis, Data_preprocessing, Data_visualization); README mentions no annotation or metadata files
