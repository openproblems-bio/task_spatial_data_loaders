"""Download rww0bsmGQHzHk65l0000 (spatial_atac_rna_seq) and the files with the authors' ground truth.

Written by make_dataset_folders.py from paper_check.json. Nobody has run this file yet.
Needs:  pip install git+https://github.com/theislab/spatialdata-db-client   and   lamin login
"""

from pathlib import Path
from urllib.request import urlretrieve

import sddb

UID = "rww0bsmGQHzHk65l0000"

# file name -> URL of a file with ground truth from the authors
FILES = {
  # Per-spot metadata table of that UCSC sub-dataset (cell_id + the three unnamed cluster columns); URL built from the Cell Browser pattern, not opened  URL built from a pattern, not seen on a page
  'brain-spatial-omics_p21_meta.tsv': 'https://cells.ucsc.edu/brain-spatial-omics/p21/meta.tsv',
}

folder = Path(__file__).parent / "data"
folder.mkdir(exist_ok=True)

print("SpatialData-DB store ->", folder / f"{UID}.zarr")
sddb.Catalog(version="2026-11-26").dataset(UID).to_sdata(dest=folder)

for name, url in FILES.items():
  print(url, "->", folder / name)
  urlretrieve(url, folder / name)

# no direct file link was found for these, open the page and pick the files
print("By hand:", 'https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE205052')  # GEO series (ATAC part) for this sample; file list could NOT be read (GEO blocked the fetch)
print("By hand:", 'https://brain-spatial-omics.cells.ucsc.edu')  # UCSC Cell Browser for the paper; sub-dataset 'Mouse P21 spatial RNA+ATAC' (brain-spatial-omics/p21, 2,373 spots = this dataset's n_obs) carries only unnamed clusters: RNA_clusters R0-R8, ATAC_clusters C0-C8, Joint_clusters J0-J8
print("By hand:", 'https://github.com/di-0579/Spatial_epigenome-transcriptome_co-sequencing')  # Analysis code (preprocessing, visualization); README mentions no annotation files
