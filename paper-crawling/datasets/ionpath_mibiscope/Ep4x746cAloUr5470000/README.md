# Ep4x746cAloUr5470000

ionpath_mibiscope, human, uterus, 1,013 observations, 14 MB

MIBI data from the uterus of a 23.2-year-old unknown female [HBM979.KDPM.382]

**Ground truth from the authors: likely.** The Nature paper describes manual tissue-feature annotation, a retrained segmentation and curated cell types, and they are deposited cohort-wide on FigShare, but I could not confirm which FigShare FOV corresponds to this HuBMAP dataset nor see the HuBMAP file list.

Checked by an AI agent on 9 December 2026, not by a person. Paper read: full text (https://pmc.ncbi.nlm.nih.gov/articles/PMC10356615).

## What the paper describes

- **segmentation** (authors, computational): Whole-cell masks from Mesmer adapted and retrained on about 93,000 cells manually annotated in DeepCell Label, with post-processing (radial expansion inside gland and cell-column masks, removal of small objects). Where: Methods, cell segmentation section.
- **cell types** (authors, computational): FlowSOM clustering on 19 lineage markers into 100 clusters, grouped by the authors into 21 populations with manual checks against lineage markers; some populations (Treg, mast, Mac2b, placental macrophages) set by thresholds. Where: Methods, cell phenotyping section.
- **spatial domains** (authors, manual): Arteries, glands, vessels and decidua boundaries drawn by hand in ImageJ together with a perinatal pathologist; arteries also staged by a blinded reviewer. Where: Methods, section 'Feature annotation'.

## Where the files are

- FigShare deposit for the whole cohort: denoised MIBI images per FOV, labeled feature masks (arteries, vessels, glands), segmentation masks per FOV, single-cell table with FlowSOM cluster and cell type, cell phenotype map overlays, code: <https://figshare.com/articles/dataset/A_spatially_resolved_timeline_of_the_human_maternal-fetal_interface/16663465>
- HuBMAP dataset page for HBM979.KDPM.382 (MIBI images of this sample; file list not visible in the fetched page): <https://portal.hubmapconsortium.org/browse/dataset/c9ee2a8e5b5acb7aa8812347d463767d>
- Globus file manager location of the HuBMAP dataset directory: <https://app.globus.org/file-manager?origin_id=af603d86-eab9-4eec-bb1d-9d26556741bb&origin_path=%2Fc9ee2a8e5b5acb7aa8812347d463767d%2F>
- Dryad deposit: H&E tissue block images with annotations (not the MIBI labels): <https://datadryad.org/dataset/doi:10.5061/dryad.v15dv41zp>

## Before you use it

Paper found via the HuBMAP record's collections (Greenbaum et al., Nature 2023, doi 10.1038/s41586-023-06298-9; HuBMAP collection DOI 10.35079/hbm585.qpdv.454); the input doi is the dataset DOI. The HuBMAP record (group Stanford RTI, 37 antibodies, 800 um FOV, ROI 'decidua') is described as decidua basalis / maternal-fetal interface although the title says uterus. Neither the paper nor the HuBMAP record states how HBM IDs map to the FOV/patient IDs used in the FigShare files, so the labels cannot be attached to this sample without a mapping from the authors or a match on image content. The HuBMAP portal page rendered only its header and the entity API response was truncated before any file list, so whether the HuBMAP directory itself holds segmentation masks is unknown; the paper places masks and the cell table on FigShare only. FigShare file names and direct URLs were not visible in the fetched page (DOI 10.6084/m9.figshare.16663465). The quote was returned by the page-reading tool and should be re-checked against the PMC text before reuse.

Quote from https://pmc.ncbi.nlm.nih.gov/articles/PMC10356615: "Large tissue features were manually annotated in collaboration with a perinatal pathologist."
