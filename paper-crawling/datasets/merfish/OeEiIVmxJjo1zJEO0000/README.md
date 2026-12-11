# OeEiIVmxJjo1zJEO0000

merfish, human, liver, 34,066 observations, 12 MB

Healthy and fibrotic human liver MERFISH, AM061 (healthy), experiment 1

**Ground truth from the authors: yes.** The authors named MERFISH clusters by marker genes and the processed h5ad/CSV tables with per-cell metadata are downloadable from Zenodo.

Checked by an AI agent on 9 December 2026, not by a person. Paper read: full text (https://link.springer.com/10.1038/s41467-024-55325-4).

## What the paper describes

- **cell types** (authors, manual): MERFISH cells were clustered and the clusters named by the authors from established marker genes (hepatocyte zonal groups, macrophage and mesenchymal subsets, etc.); these MERFISH annotations were then used as the reference for the snRNA-seq labels. Where: Results (MERFISH cell atlas of healthy liver) and Methods (clustering / snRNA-seq integration).
- **segmentation** (authors, computational): 3D cell boundaries from Cellpose (v0.7.2) on a Na+/K+-ATPase membrane stain, refined with Baysor (v0.5.0); no manual curation is described and no boundary files were seen in the deposit. Where: Methods, MERFISH image analysis / cell segmentation.

## Where the files are

- AnnData of all healthy + fibrotic MERFISH cells (2.2 GB); expected to hold the per-cell cell type labels: <https://zenodo.org/records/10634153/files/adata_healthy_diseased_merfish.h5ad?download=1>
- AnnData of healthy MERFISH cells only (350 MB); AM061 is a healthy sample: <https://zenodo.org/records/10634153/files/adata_healthy_merfish.h5ad?download=1>
- Per-cell metadata table for healthy MERFISH cells (21 MB), same content as obs in CSV form: <https://zenodo.org/records/10634153/files/cell_properties_healthy_merfish.csv?download=1>
- Per-sample file for AM061 (1.1 GB CSV); content not described on the page, probably decoded transcripts: <https://zenodo.org/records/10634153/files/AM061_20211015.csv?download=1>
- README describing files and columns (could not be read through the fetch tool): <https://zenodo.org/records/10634153/files/README.md?download=1>
- Dryad deposit named in the paper's data availability statement (raw + processed MERFISH, processed snRNA-seq); not opened: <https://datadryad.org/stash/dataset/doi:10.5061/dryad.37pvmcvsg>

## Label columns already in the SpatialData-DB table

`Cell_Type_final, cell_type_ontology_term_id`: Cell_Type_final is consistent with the marker-based cluster names the paper describes, but I could not read the README or file headers to confirm the column name; cell_type_ontology_term_id is not mentioned in the paper and looks like it was added during curation.

## Before you use it

The quote was relayed by the fetch tool and should be checked against the page. The paper cites Dryad (doi:10.5061/dryad.37pvmcvsg), not Zenodo; the Zenodo record lists that Dryad DOI as its related identifier, so it is the same deposit. Segmentation is Cellpose + Baysor by the authors, not vendor software as the DB field says; no masks or polygons were seen in the file list, and it is purely computational. Zonation appears only through hepatocyte cluster names, no separate per-cell region label was found. nature.com and PubMed Central could not be fetched; the paper was read on link.springer.com.

Quote from https://link.springer.com/10.1038/s41467-024-55325-4: "Each cluster was defined by established markers, supporting our cluster assignment."
