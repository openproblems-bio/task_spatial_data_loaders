# m5HYxHT8r8u51W7N0000

slide_seq, human, lymph node, 19,034 observations, 13 MB

Cutaneous melanoma, lymph node metastasis Puck_220408_08 (Slide-seqV2; Spatially mapping T cell receptors and transcriptomes)

**Ground truth from the authors: could not tell.** The deposited labels are automated RCTD cell types, which do not count; region masks exist in the figures but I could establish neither how they were made nor whether they are deposited (SCP1348 file list is behind sign-in).

Checked by an AI agent on 9 December 2026, not by a person. Paper read: full text (https://pmc.ncbi.nlm.nih.gov/articles/PMC9745674).

## What the paper describes

- **cell types** (authors, computational): Per-bead cell types assigned by RCTD from a scRNA-seq reference (melanoma: re-clustered public scRNA-seq; T cell subtypes additionally mapped with cell2location); automated deconvolution, no manual per-bead annotation described. Where: STAR Methods (melanoma reference / C-SIDE sections); Figure 4 legend.
- **spatial domains** (unclear): Region masks separating tumor, TLS and adjacent non-neoplastic tissue, and two tumor lobes, are shown for melanoma arrays next to aligned H&E, but the text I read does not say how they were drawn. Where: Figure 4C-D and Figure 5A legends.

## Where the files are

- CELLxGENE h5ad of this puck (Puck_220408_08, 19034 beads) with RCTD cell type predictions: <https://datasets.cellxgene.cziscience.com/d799315c-05ca-4d3d-9a85-32647cfaed8a.h5ad>
- Broad Single Cell Portal study SCP1348 with all data used in the manuscript; file list not visible without sign-in: <https://singlecell.broadinstitute.org/single_cell/study/SCP1348/slide-tcr-seq-data>
- Code repo: figure notebook and R script for unsupervised clustering and RCTD; no region mask files listed: <https://github.com/soph-liu/Slide-TCR-seq>
- CELLxGENE collection landing page (19 datasets): <https://cellxgene.cziscience.com/collections/02b01703-bf1b-48de-b99a-23bef8cccc81>

## Label columns already in the SpatialData-DB table

`Cell_Type, Cell_Type_Max_Weight, cell_type_ontology_term_id, cell_type_1`: Yes: Cell_Type and Cell_Type_Max_Weight look like the RCTD assignment and its maximum-weight call described in the paper; cell_type_1 / cell_type_ontology_term_id are CELLxGENE-harmonised versions, so all are computational labels.

## Before you use it

If only author-made-or-checked labels count, the CELLxGENE file alone is a 'no'. The open question is the tumor/TLS/lobe region masks: check the figure notebook in the GitHub repo and the SCP1348 download tab (free sign-in) for mask files and whether they cover Puck_220408_08; this puck ID was not mentioned on any page I read. The paper gives two partly different accounts of the melanoma cell typing (RCTD vs cell2location for T cell subtypes). Paper read through a summarising fetch; the quote is as returned by that tool.

Quote from https://pmc.ncbi.nlm.nih.gov/articles/PMC9745674: "These subtypes were then mapped to the Slide-TCR-seq data using cell2location."
