"""Download OeEiIVmxJjo1zJEO0000 (merfish) and the files with the authors' ground truth.

Written by make_dataset_folders.py from paper_check.json. Nobody has run this file yet.
Needs:  pip install git+https://github.com/theislab/spatialdata-db-client   and   lamin login
"""

from pathlib import Path
from urllib.request import urlretrieve

import sddb

UID = "OeEiIVmxJjo1zJEO0000"

# file name -> URL of a file with ground truth from the authors
FILES = {
  # AnnData of all healthy + fibrotic MERFISH cells (2.2 GB); expected to hold the per-cell cell type labels
  'adata_healthy_diseased_merfish.h5ad': 'https://zenodo.org/records/10634153/files/adata_healthy_diseased_merfish.h5ad?download=1',
  # AnnData of healthy MERFISH cells only (350 MB); AM061 is a healthy sample
  'adata_healthy_merfish.h5ad': 'https://zenodo.org/records/10634153/files/adata_healthy_merfish.h5ad?download=1',
  # Per-cell metadata table for healthy MERFISH cells (21 MB), same content as obs in CSV form
  'cell_properties_healthy_merfish.csv': 'https://zenodo.org/records/10634153/files/cell_properties_healthy_merfish.csv?download=1',
  # Per-sample file for AM061 (1.1 GB CSV); content not described on the page, probably decoded transcripts
  'AM061_20211015.csv': 'https://zenodo.org/records/10634153/files/AM061_20211015.csv?download=1',
  # README describing files and columns (could not be read through the fetch tool)
  'README.md': 'https://zenodo.org/records/10634153/files/README.md?download=1',
}

folder = Path(__file__).parent / "data"
folder.mkdir(exist_ok=True)

print("SpatialData-DB store ->", folder / f"{UID}.zarr")
sddb.Catalog(version="2026-11-26").dataset(UID).to_sdata(dest=folder)

for name, url in FILES.items():
  print(url, "->", folder / name)
  urlretrieve(url, folder / name)

# no direct file link was found for these, open the page and pick the files
print("By hand:", 'https://datadryad.org/stash/dataset/doi:10.5061/dryad.37pvmcvsg')  # Dryad deposit named in the paper's data availability statement (raw + processed MERFISH, processed snRNA-seq); not opened
