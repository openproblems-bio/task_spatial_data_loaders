"""Download zmo1zWQV834b8bo60001 (10x_spatial_transcriptomics) and the files with the authors' ground truth.

Written by make_dataset_folders.py from paper_check.json. Nobody has run this file yet.
Needs:  pip install git+https://github.com/theislab/spatialdata-db-client   and   lamin login
"""

from pathlib import Path
from urllib.request import urlretrieve

import sddb

UID = "zmo1zWQV834b8bo60001"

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
print("By hand:", 'https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE144240')  # GEO superseries for the study (raw and processed sequencing data), as cited in the paper; page itself could not be opened (browser check)
print("By hand:", 'https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE144239')  # GEO subseries with the ST / Visium samples (28 samples); link seen on OmicsDI and STOmicsDB, page itself not opened
print("By hand:", 'https://db.cngb.org/stomics/datasets/STDS0000177')  # STOmicsDB mirror of GSE144239 (dataset summary only)
