# GiaMKqkgAlZ9VdGZ0000

slide_seq, human, liver, 2,958 observations, 3 MB

HTAPP-364-SMP-1321 Slide-seq (Slide-seqV2; HTAN/HTAPP Broad - Spatio-molecular dissection of the breast cancer metastatic microenvironment)

**Ground truth from the authors: likely.** The paper describes pathologist H&E region annotations mapped onto the spatial observations, and SCP2702 lists region-like labels, but I could not confirm (sign-in wall, no file inspection) that a file carries them for this specific puck; the cell types are automated label transfer only.

Checked by an AI agent on 9 December 2026, not by a person. Paper read: full text (https://pmc.ncbi.nlm.nih.gov/articles/PMC11564109).

## What the paper describes

- **spatial domains** (authors, manual): A pathologist reviewed the H&E serial sections and annotated tumor and other histological regions; after semi-manual alignment each spatial observation received the label of the region it overlapped. Where: Methods, H&E histopathology annotation and spatial registration sections (second half of the PMC full text).
- **cell types** (authors, computational): Per-bead cell types transferred from the matching sc/snRNA-seq reference with RCTD and with TACCO optimal transport (compositional and max-category labels); automated label transfer, no per-bead manual check described. Where: Methods, cell type annotation of spatial data with TACCO; Results on label transfer.

## Where the files are

- CELLxGENE h5ad of this Slide-seqV2 puck (HTAPP-364-SMP-1321, 2958 beads) with RCTD/OT cell type columns: <https://datasets.cellxgene.cziscience.com/0dc10486-eca5-48af-8301-f61d9112c848.h5ad>
- Broad Single Cell Portal study SCP2702: per-sample registered data bundles (after registration and annotation) and slide_seq.h5ad; page lists cell type, compartment and region-like labels (e.g. Tumor_1, Fibrosis_1); sign-in required to download: <https://singlecell.broadinstitute.org/single_cell/study/SCP2702>
- CELLxGENE collection landing page: <https://cellxgene.cziscience.com/collections/a96133de-e951-4e2d-ace6-59db8b3bfb1d>
- Analysis code (HTAPP MBC pipelines): <https://github.com/klarman-cell-observatory/HTAPP-Pipelines/tree/master/HTAPP_MBC>
- HTAN publication page for this paper (raw data via Synapse / dbGaP phs002371): <https://humantumoratlas.org/publications/htapp_mbc_klughammer_2024>

## Label columns already in the SpatialData-DB table

`RCTD_cell_type, OT_cell_type, cell_type_ontology_term_id, cell_type`: Yes: RCTD_cell_type and OT_cell_type correspond to the two label-transfer methods in the paper (RCTD and TACCO-OT, OT being the one used downstream); cell_type / cell_type_ontology_term_id are the CELLxGENE-harmonised version, so all four are computational, not manual, labels.

## Before you use it

None of the listed label columns is a histopathology region column; whether the CELLxGENE h5ad also holds the pathologist region label was not checked (no download). The region annotation most probably sits in the registered bundle / slide_seq.h5ad on SCP2702, which needs a (free) Single Cell Portal sign-in. Not verified that sample HTAPP-364-SMP-1321 had a usable aligned H&E; beads outside the H&E area were removed by the authors. The paper was read via a summarising fetch in two chunks (chars 0-200000 of ~213000), the quote is as returned by that tool. nature.com itself was not reachable.

Quote from https://pmc.ncbi.nlm.nih.gov/articles/PMC11564109: "observations were annotated according to the histopathological annotation that they overlapped"
