# JSIZpv0JEJiRm7oC0001

vizgen_merscope, human, middle temporal gyrus, 5,732 observations, 2 MB

SEA-AD middle temporal gyrus MERFISH, donor H21.33.006, section H21.33.006.Cx28.MTG.02.007.1.01.09.03

**Ground truth from the authors: likely.** The paper states MERFISH cells carry subclass/supertype labels mapped from the authors' curated taxonomy and that the tables are in a public S3 bucket, but I could not see the bucket's file list and the labels are label transfer, not manual.

Checked by an AI agent on 9 December 2026, not by a person. Paper read: full text (https://pmc.ncbi.nlm.nih.gov/articles/PMC11614693).

## What the paper describes

- **cell types** (authors, computational): Each MERFISH cell was mapped to the SEA-AD MTG taxonomy (subclass and supertype) built from the authors' snRNA-seq reference; the mapping algorithm for MERFISH was not found in the text I could read. Where: Results, spatial transcriptomics section; Extended Data Fig. 7.
- **segmentation** (pipeline or vendor): Vizgen post-processing tool (v0.0.5): Cellpose cyto2 on DAPI+PolyT fused with Cellpose nuclei on DAPI ('harmonize'), on one z-plane; no manual correction described. Where: Methods, 'Spatial transcriptomics data collection'.
- **spatial domains** (unclear): Cortical layers are drawn in the MERFISH figures (Fig. 5c), but I found no description of how layers were assigned to cells. Where: Fig. 5c legend only; not found in Methods.

## Where the files are

- SEA-AD spatial transcriptomics S3 bucket index (MERFISH cell-by-gene tables with coordinates; the listing is rendered by script and showed no entries in my fetch): <https://sea-ad-spatial-transcriptomics.s3.amazonaws.com/index.html>
- AWS Open Data registry entry listing the bucket sea-ad-spatial-transcriptomics (public, no account needed): <https://registry.opendata.aws/allen-sea-ad-atlas/>
- SEA-AD 'Our Data' page linking the MERFISH data on AWS: <https://brain-map.org/consortia/sea-ad/our-data>
- Cell ID conversion table between ABC Atlas and SEA-AD single cell and MERFISH datasets (MTG and A9): <https://allen-brain-map-cms-802451596237-us-west-2.s3.amazonaws.com/SEA-AD/sea-ad.csv>
- Code for annotation, analyses and figures: <https://github.com/AllenInstitute/SEA-AD_2024>

## Label columns already in the SpatialData-DB table

`seaad_class, seaad_subclass, Layer_annotation`: seaad_class and seaad_subclass fit the taxonomy mapping the paper describes; Layer_annotation could not be traced to any method in the text I read.

## Before you use it

Doubt on eligibility: the cell types are computational label transfer from snRNA-seq (authors' curated taxonomy), with no manual check described per MERFISH cell; decide whether that counts. Segmentation is pipeline Cellpose and does not count. Layer_annotation origin is unknown (may be in the supplementary methods or the GitHub repo, neither read). nature.com and doi.org were not fetchable, so the PMC copy was read in chunks through a summarising tool; the MERFISH mapping method may sit in a part I did not get, and no verbatim quote is given. The old portal URL in the input redirects to https://brain-map.org/consortia/sea-ad. A community forum post reports trouble matching cells between the MTG MERFISH h5ad and the per-section files.
