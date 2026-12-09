# p8xcE3ERGp2CTN9t0000

ionpath_mibiscope, human, breast, 1,141 observations, 5 MB

Risom et al., Cell 2022, "Transition to invasive breast cancer is associated with progressive changes in the structure and composition of tumor stroma" (pt1064)

**Ground truth from the authors: yes.** The paper describes author-curated cell types (FlowSOM plus manual grouping, pathologist review and manual gating check) and Mesmer masks, and states that the single-cell table and masks sit in the Mendeley deposit, whose landing page lists annotated single-cell data.

Checked by an AI agent on 9 December 2026, not by a person. Paper read: full text (https://pmc.ncbi.nlm.nih.gov/articles/8792442).

## What the paper describes

- **cell types** (authors, computational): Iterative FlowSOM clustering (100 clusters grouped by the authors into five lineages, then subclustered into immune, tumor and fibroblast subsets), with rare clusters reviewed on image overlays with a pathologist, neutrophils set by an MPO threshold, and the result checked against manual gating in Cytobank. Where: STAR Methods, cell phenotyping / FlowSOM clustering section; Figure S3 for the manual gating comparison.
- **segmentation** (authors, computational): Whole-cell masks from Mesmer (the lab's own deep learning model) run with two parameter sets (stroma and epithelium) that were merged; no manual correction of the masks is described. Where: STAR Methods, cell segmentation section.
- **spatial domains** (authors, computational): Epithelium, stroma, duct and myoepithelium area masks derived by thresholding, smoothing, expanding and eroding ECAD/PanCK signal; algorithmic, not hand-drawn (the pathologist only marked DCIS regions on H&E to guide imaging). Where: STAR Methods, region mask generation section.

## Where the files are

- Mendeley Data deposit (v3): single-channel MIBI TIFFs per patient, area masks, segmentation masks, single-cell table with marker expression plus FlowSOM and manual cell assignments, analysis code: <https://data.mendeley.com/datasets/d87vg86zd8/3>

## Before you use it

The Mendeley file list did not render in the fetched page (only a 'Download All' button), so individual file names and the presence of patient pt1064 were not verified; file contents are as stated in the paper's data availability / key resources table. The quote was returned by the page-reading tool and should be re-checked against the PMC text before reuse. Segmentation is plain Mesmer output with author-tuned parameters and no manual correction, so it is weak as segmentation ground truth; the cell type labels are the stronger asset. The current SpatialData-DB table has no label columns, so the cell-type table has to be joined from the deposit. The paper DOI is 10.1016/j.cell.2021.12.023 (the input doi is the dataset DOI). Licence on the paper is CC BY-NC-ND; check the Mendeley licence before redistribution.

Quote from https://pmc.ncbi.nlm.nih.gov/articles/8792442: "All segmentation masks are publicly available with the raw images on Mendeley"
