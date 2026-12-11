"""Download 1mQCcbXSsjmCMxxb0000 (spatial_atac_seq) and the files with the authors' ground truth.

Written by make_dataset_folders.py from paper_check.json. Nobody has run this file yet.
Needs:  pip install git+https://github.com/theislab/spatialdata-db-client   and   lamin login
"""

from pathlib import Path
from urllib.request import urlretrieve

import sddb

UID = "1mQCcbXSsjmCMxxb0000"

# file name -> URL of a file with ground truth from the authors
FILES = {
  # Fragments file for this sample (FFPE mouse brain S4 replicate 1), no labels
  'GSM8831026_FFPE_S4_1.fragments.tsv.gz': 'ftp://ftp.ncbi.nlm.nih.gov/geo/samples/GSM8831nnn/GSM8831026/suppl/GSM8831026_FFPE_S4_1.fragments.tsv.gz',
  # Spatial folder for this sample (tissue image, positions), no labels
  'GSM8831026_FFPE_S4_1_spatial.tar.gz': 'ftp://ftp.ncbi.nlm.nih.gov/geo/samples/GSM8831nnn/GSM8831026/suppl/GSM8831026_FFPE_S4_1_spatial.tar.gz',
}

folder = Path(__file__).parent / "data"
folder.mkdir(exist_ok=True)

print("SpatialData-DB store ->", folder / f"{UID}.zarr")
sddb.Catalog(version="2026-11-26").dataset(UID).to_sdata(dest=folder)

for name, url in FILES.items():
  print(url, "->", folder / name)
  urlretrieve(url, folder / name)

# no direct file link was found for these, open the page and pick the files
print("By hand:", 'https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE278007')  # GEO series landing page
print("By hand:", 'https://github.com/PengfeiGuo0123/Spatial-FFPE-ATAC-seq')  # Analysis code (pixel-on-tissue script and pipeline); code only as far as the paper says
