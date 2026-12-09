"""Download XlUrKtR11PNEYeQz0000 (sbt_hyperion) and the files with the authors' ground truth.

Written by make_dataset_folders.py from paper_check.json. Nobody has run this file yet.
Needs:  pip install git+https://github.com/theislab/spatialdata-db-client   and   lamin login
"""

from pathlib import Path
from urllib.request import urlretrieve

import sddb

UID = "XlUrKtR11PNEYeQz0000"

# file name -> URL of a file with ground truth from the authors
FILES = {
  # SpatialExperiment of the Yale discovery IMC cohort (65 patients, ~1.33 M cells) with cell type columns manuscript_label, manuscript_core_label, core_annotations, simplified_annotations
  'imc_yale_discovery_for_deposit.rds': 'https://zenodo.org/records/21793755/files/imc_yale_discovery_for_deposit.rds?download=1',
  # Per-patient de-identified clinical metadata for the IMC cohorts
  'imc_clinical_metadata_for_deposit.csv': 'https://zenodo.org/records/21793755/files/imc_clinical_metadata_for_deposit.csv?download=1',
}

folder = Path(__file__).parent / "data"
folder.mkdir(exist_ok=True)

print("SpatialData-DB store ->", folder / f"{UID}.zarr")
sddb.Catalog(version="2026-11-26").dataset(UID).to_sdata(dest=folder)

for name, url in FILES.items():
  print(url, "->", folder / name)
  urlretrieve(url, folder / name)

# no direct file link was found for these, open the page and pick the files
print("By hand:", 'https://www.ebi.ac.uk/biostudies/bioimages/studies/S-BIAD3694')  # BioImage Archive study: per the paper, discovery-cohort multichannel images, segmentation masks and single-cell intensities (validation cohort: raw Hyperion text exports)
print("By hand:", 'https://github.com/megleila/AIN-spatial-analysis')  # Analysis code (IMC and Xenium workflows); README documents the deposited objects and annotation columns
