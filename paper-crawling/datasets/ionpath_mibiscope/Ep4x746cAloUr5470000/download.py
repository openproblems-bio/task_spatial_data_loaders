"""Download Ep4x746cAloUr5470000 (ionpath_mibiscope) and the files with the authors' ground truth.

Written by make_dataset_folders.py from paper_check.json. Nobody has run this file yet.
Needs:  pip install git+https://github.com/theislab/spatialdata-db-client   and   lamin login
"""

from pathlib import Path
from urllib.request import urlretrieve

import sddb

UID = "Ep4x746cAloUr5470000"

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
print("By hand:", 'https://figshare.com/articles/dataset/A_spatially_resolved_timeline_of_the_human_maternal-fetal_interface/16663465')  # FigShare deposit for the whole cohort: denoised MIBI images per FOV, labeled feature masks (arteries, vessels, glands), segmentation masks per FOV, single-cell table with FlowSOM cluster and cell type, cell phenotype map overlays, code
print("By hand:", 'https://portal.hubmapconsortium.org/browse/dataset/c9ee2a8e5b5acb7aa8812347d463767d')  # HuBMAP dataset page for HBM979.KDPM.382 (MIBI images of this sample; file list not visible in the fetched page)
print("By hand:", 'https://app.globus.org/file-manager?origin_id=af603d86-eab9-4eec-bb1d-9d26556741bb&origin_path=%2Fc9ee2a8e5b5acb7aa8812347d463767d%2F')  # Globus file manager location of the HuBMAP dataset directory
print("By hand:", 'https://datadryad.org/dataset/doi:10.5061/dryad.v15dv41zp')  # Dryad deposit: H&E tissue block images with annotations (not the MIBI labels)
