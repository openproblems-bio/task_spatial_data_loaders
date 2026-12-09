"""Download qiNYqWzFkvOOrbYT0000 (akoya_phenocycler) and the files with the authors' ground truth.

Written by make_dataset_folders.py from paper_check.json. Nobody has run this file yet.
Needs:  pip install git+https://github.com/theislab/spatialdata-db-client   and   lamin login
"""

from pathlib import Path
from urllib.request import urlretrieve

import sddb

UID = "qiNYqWzFkvOOrbYT0000"

# file name -> URL of a file with ground truth from the authors
FILES = {
  # Mesmer whole-cell segmentation mask for this sample
  'AML2_183_Scan1_segmentation_cell.tif': 'https://ndownloader.figshare.com/files/44360006',
  # Seurat object of all AML/NSM cells with reference-mapped cell labels and neighborhood annotations in metadata (226 MB)
  'AML_NSM_RefMap_Seurat_v2.rds': 'https://ndownloader.figshare.com/files/44363981',
  # Raw CODEX image of this sample
  'AML2_183_Scan1.qptiff': 'https://ndownloader.figshare.com/files/44359775',
  # Marker list for the 54-plex panel
  'MarkerList.txt': 'https://ndownloader.figshare.com/files/44359796',
}

folder = Path(__file__).parent / "data"
folder.mkdir(exist_ok=True)

print("SpatialData-DB store ->", folder / f"{UID}.zarr")
sddb.Catalog(version="2026-11-26").dataset(UID).to_sdata(dest=folder)

for name, url in FILES.items():
  print(url, "->", folder / name)
  urlretrieve(url, folder / name)

# no direct file link was found for these, open the page and pick the files
print("By hand:", 'https://plus.figshare.com/articles/dataset/Acute_Myeloid_Leukemia_AML_and_Negative_Staging_Marrow_NSM_CODEX_Segmentation_Masks/25127579')  # Figshare+ record with the AML/NSM segmentation masks (8 files)
print("By hand:", 'https://plus.figshare.com/articles/dataset/Processed_CODEX_Data_Seurat_Objects_/25127657')  # Figshare+ record with the processed Seurat objects (NBM atlas, AML/NSM reference map, manual MSC object)
print("By hand:", 'https://doi.org/10.25452/figshare.plus.c.7174914')  # Figshare+ collection for the paper (7 records, incl. H&E images of the same samples)
