"""Download vCiyyswLPfiZV1DE0000 (akoya_phenocycler) and the files with the authors' ground truth.

Written by make_dataset_folders.py from paper_check.json. Nobody has run this file yet.
Needs:  pip install git+https://github.com/theislab/spatialdata-db-client   and   lamin login
"""

from pathlib import Path
from urllib.request import urlretrieve

import sddb

UID = "vCiyyswLPfiZV1DE0000"

# file name -> URL of a file with ground truth from the authors
FILES = {
  # File list of the study (not opened: fetch service rate limit, twice)  URL built from a pattern, not seen on a page
  'spatialproteomics_biostudies_filelist_3.json': 'https://www.ebi.ac.uk/biostudies/files/S-BIAD2100/spatialproteomics_biostudies_filelist_3.json',
}

folder = Path(__file__).parent / "data"
folder.mkdir(exist_ok=True)

print("SpatialData-DB store ->", folder / f"{UID}.zarr")
sddb.Catalog(version="2026-11-26").dataset(UID).to_sdata(dest=folder)

for name, url in FILES.items():
  print(url, "->", folder / name)
  urlretrieve(url, folder / name)

# no direct file link was found for these, open the page and pick the files
print("By hand:", 'https://www.ebi.ac.uk/biostudies/BioImages/studies/S-BIAD2100')  # BioImage Archive study S-BIAD2100: Phenocycler images of TMAs and whole slides stored as zarr (xarray / spatialproteomics objects); file list not inspected
print("By hand:", 'https://www.ebi.ac.uk/biostudies/api/v1/studies/S-BIAD2100')  # Study metadata via BioStudies API (names the file list spatialproteomics_biostudies_filelist_3.json)
print("By hand:", 'https://github.com/sagar87/spatialproteomics')  # spatialproteomics code (analysis toolbox the zarr objects are made with)
