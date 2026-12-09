"""Download gDBpq5rITUNGchr50000 (stomics_stereo_seq) and the files with the authors' ground truth.

Written by make_dataset_folders.py from paper_check.json. Nobody has run this file yet.
Needs:  pip install git+https://github.com/theislab/spatialdata-db-client   and   lamin login
"""

from pathlib import Path
from urllib.request import urlretrieve

import sddb

UID = "gDBpq5rITUNGchr50000"

# file name -> URL of a file with ground truth from the authors
FILES = {
  # GEO supplementary archive; a third-party loader describes it as a tar of GEF files with no other supplementary files (URL built from the GEO pattern, not seen on GEO)  URL built from a pattern, not seen on a page
  'GSE274447_RAW.tar': 'https://ftp.ncbi.nlm.nih.gov/geo/series/GSE274nnn/GSE274447/suppl/GSE274447_RAW.tar',
}

folder = Path(__file__).parent / "data"
folder.mkdir(exist_ok=True)

print("SpatialData-DB store ->", folder / f"{UID}.zarr")
sddb.Catalog(version="2026-11-26").dataset(UID).to_sdata(dest=folder)

for name, url in FILES.items():
  print(url, "->", folder / name)
  urlretrieve(url, folder / name)

# no direct file link was found for these, open the page and pick the files
print("By hand:", 'https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE274447')  # GEO series with raw and processed Stereo-seq data (per paper); file list could not be read (NCBI served a browser check to the fetch tool)
print("By hand:", 'https://github.com/kimberle9/spatialperturbseq')  # Authors' R package and analysis code (Seurat-based); no annotated objects or label tables mentioned in the README; also archived at Zenodo DOI 10.5281/zenodo.17959756
