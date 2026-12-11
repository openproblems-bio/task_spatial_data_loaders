"""Download z9wPq9VTILUFNl830000 (stomics_stereo_seq) and the files with the authors' ground truth.

Written by make_dataset_folders.py from paper_check.json. Nobody has run this file yet.
Needs:  pip install git+https://github.com/theislab/spatialdata-db-client   and   lamin login
"""

from pathlib import Path
from urllib.request import urlretrieve

import sddb

UID = "z9wPq9VTILUFNl830000"

# file name -> URL of a file with ground truth from the authors
FILES = {
  # Cell-bin GEF for this sample on the CNGB FTP mirror (pipeline segmentation and counts, no author labels expected); URL as reported for the STOmics data page, not verified  URL built from a pattern, not seen on a page
  'GSM8330064_B02008C6.cellbin.gef': 'https://ftp.cngb.org/pub/SciRAID/stomics/STDS0000318/stomics/STSP0010544/GSM8330064/GSM8330064_B02008C6.cellbin.gef',
}

folder = Path(__file__).parent / "data"
folder.mkdir(exist_ok=True)

print("SpatialData-DB store ->", folder / f"{UID}.zarr")
sddb.Catalog(version="2026-11-26").dataset(UID).to_sdata(dest=folder)

for name, url in FILES.items():
  print(url, "->", folder / name)
  urlretrieve(url, folder / name)

# no direct file link was found for these, open the page and pick the files
print("By hand:", 'https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE269906')  # GEO series named in the data availability; file list could not be read on GEO itself (NCBI served a browser check to the fetch tool)
print("By hand:", 'https://db.cngb.org/stomics/datasets/STDS0000318/data')  # STOmics DB mirror of the GEO files: 24 files, in the 10 rows I saw two per sample (cellbin.gef and tissue.gef), incl. GSM8330064_B02008C6.cellbin.gef (83 MB) and .tissue.gef (340 MB); no label files seen
print("By hand:", 'https://zenodo.org/records/14048103')  # Authors' analysis code (about 70 scripts and notebooks, incl. layer annotation and cell annotation scripts); no h5ad or label tables in the file list
