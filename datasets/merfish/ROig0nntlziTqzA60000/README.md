# ROig0nntlziTqzA60000

merfish, mouse, brain, 4,775 observations, 2 MB

Whole mouse brain MERFISH, Zhuang-ABCA-2 (Zhang et al. 2023), section Zhuang-ABCA-2.003

**Ground truth from the authors: yes.** Author-provided per-cell cell types and CCF region assignments are in the ABC Atlas metadata tables, though both come from computational label transfer and registration rather than manual annotation.

Checked by an AI agent on 9 December 2026, not by a person. Paper read: full text (https://link.springer.com/10.1038/s41586-023-06808-9).

## What the paper describes

- **cell types** (authors, computational): MERFISH cells were integrated with the companion whole-brain scRNA-seq taxonomy (CCA-based) and given subclass and cluster labels by k-nearest-neighbour label transfer with confidence cutoffs (0.8 subclass, 0.5 cluster); in the ABC release the labels are mapped to the WMB taxonomy (class, subclass, supertype, cluster). Where: Methods, integration of MERFISH and scRNA-seq data / cell type classification.
- **spatial domains** (authors, computational): Each cell is registered to the Allen CCFv3 and so gets a brain-region parcellation; registration used DAPI-to-Nissl alignment with hand-matched landmark slices, then a 3D refinement on cell types with known locations. Where: Methods, registration to the Allen CCF.
- **segmentation** (authors, computational): Cellpose 2.0 on DAPI and polyA signal with a human-in-the-loop model trained on about 100 fields of view that the authors corrected by hand; masks were not seen in the ABC Atlas release. Where: Methods, cell segmentation.

## Where the files are

- ABC Atlas description page for Zhuang-ABCA-2 with S3 locations of expression matrices, cell metadata (incl. label-transferred cell types) and CCF coordinates: <https://alleninstitute.github.io/abc_atlas_access/descriptions/Zhuang-ABCA-2.html>
- Cell metadata directory (cell_metadata and cell_metadata_with_cluster_annotation tables); S3 prefix shown on the page, HTTPS form built by me: <https://allen-brain-cell-atlas.s3.us-west-2.amazonaws.com/index.html#metadata/Zhuang-ABCA-2/20241115/>
- CCF coordinates per cell (x_ccf, y_ccf, z_ccf, parcellation_index); S3 prefix shown on the page, HTTPS form built by me: <https://allen-brain-cell-atlas.s3.us-west-2.amazonaws.com/index.html#metadata/Zhuang-ABCA-2-CCF/20230830/>
- Allen-CCF-2020 parcellation term tables needed to turn parcellation_index into division/structure/substructure names: <https://alleninstitute.github.io/abc_atlas_access/descriptions/Allen-CCF-2020.html>
- Tutorial notebook showing which tables to join for cell types and CCF regions: <https://alleninstitute.github.io/abc_atlas_access/notebooks/zhuang_merfish_tutorial.html>
- Brain Image Library deposit with raw and processed MERFISH data (the place to look for segmentation output; not opened): <https://doi.org/10.35077/act-bag>

## Before you use it

The DB entry has no label columns because the labels live in separate ABC metadata tables that must be joined by cell label / cluster_alias (cell types) and parcellation_index (regions). Cell types are label-transferred and regions come from atlas registration with some manual landmark matching; the paper itself warns of alignment errors, and only about 1.1 of 1.2 million cells have CCF coordinates. Whether this meets 'made or checked by people' is a judgement call. Segmentation is the authors' own Cellpose 2.0 model, not vendor software as the DB field says; the only human-curated part (about 100 corrected fields of view) was not found as a file. Exact file names inside the S3 prefixes were not seen. The quote was relayed by the fetch tool and should be checked. nature.com and PMC could not be fetched; read on link.springer.com.

Quote from https://link.springer.com/10.1038/s41586-023-06808-9: "We classified the MERFISH cells using k-nearest neighbour classification."
