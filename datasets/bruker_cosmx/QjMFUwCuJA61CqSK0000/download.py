"""Download QjMFUwCuJA61CqSK0000 (bruker_cosmx) and the files with the authors' ground truth.

Written by make_dataset_folders.py from paper_check.json. Nobody has run this file yet.
Needs:  pip install git+https://github.com/theislab/spatialdata-db-client   and   lamin login
"""

from pathlib import Path
from urllib.request import urlretrieve

import sddb

UID = "QjMFUwCuJA61CqSK0000"

# file name -> URL of a file with ground truth from the authors
FILES = {
  # GEO archive of the per-sample CosMx files; name seen on the OmicsDI mirror, URL built from the GEO pattern, contents not verified (unknown whether cell type labels are inside)  URL built from a pattern, not seen on a page
  'GSE281488_RAW.tar': 'https://www.ncbi.nlm.nih.gov/geo/download/?acc=GSE281488&format=file',
}

folder = Path(__file__).parent / "data"
folder.mkdir(exist_ok=True)

print("SpatialData-DB store ->", folder / f"{UID}.zarr")
sddb.Catalog(version="2026-11-26").dataset(UID).to_sdata(dest=folder)

for name, url in FILES.items():
  print(url, "->", folder / name)
  urlretrieve(url, folder / name)

# no direct file link was found for these, open the page and pick the files
print("By hand:", 'https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE281488')  # GEO series landing page for the CosMx deposit (brain metastasis + 8 primary TNBC); file list could NOT be read, see notes
print("By hand:", 'https://github.com/labPiccolo/Caire_2026')  # Authors' code repository named in the key resources table; not opened, unknown whether it holds annotation tables
