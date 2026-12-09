# zouT5YzLMw0ZjMU80000

10x_xenium, mouse, small intestine, 198,887 observations, 61 MB

Tissue-resident memory CD8 T Cell Diversity is Spatiotemporally Imprinted: Mouse_SI_day8_rep2_Xenium (FFPE block, C57BL/6, day 8 after infection)

**Ground truth from the authors: yes.** Authors assigned cell types manually (after an automated first pass) and the GEO series ships processed h5ad files that, per its processing description, carry these labels.

Checked by an AI agent on 9 December 2026, not by a person. Paper read: full text (https://pmc.ncbi.nlm.nih.gov/articles/PMC11903307).

## What the paper describes

- **cell types** (authors, manual): Per-cell labels in a class > type > subtype hierarchy: first pass with Celltypist and GeneFormer, then refined by hand using marker gene expression. Where: Methods, Xenium data processing / cell type annotation.
- **segmentation** (authors, computational): Nuclei segmented with a Cellpose model fine-tuned by the authors on max-projected DAPI, then cell boundaries predicted by Baysor from transcripts with the nuclei as prior (not the Xenium onboard segmentation). Where: Methods, Xenium segmentation.
- **spatial domains** (authors, computational): Continuous crypt-villus and epithelial-distance axes per cell (Cellpose villus segmentation on WGA plus distance measures); muscularis / crypt / villus-top regions come from gates drawn by hand on these axes. Where: Methods, crypt-villus axis and IMAP gating; Results Fig. 1.

## Where the files are

- Processed AnnData of the infection time course Xenium samples (day 6/8/30/90), with raw counts and metadata incl. the manually assigned cell types per the GEO processing description: <https://ftp.ncbi.nlm.nih.gov/geo/series/GSE280nnn/GSE280895/suppl/GSE280895_timecourse.h5ad>
- GEO series landing page (Xenium and MERSCOPE); also holds GSE280895_RAW.tar and h5ad files for human, perturb, tgfb, uninfected: <https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE280895>
- Mirror page of the GEO record that I could actually read: sample list, processing steps, supplementary file names: <https://kb.yeolab.com/dataset/1137/>
- Authors' code: preprocessing, segmentation and all spatial analysis: <https://github.com/Goldrathlab/Spatial-TRM-paper>

## Label columns already in the SpatialData-DB table

`Class`: 'Class' fits the top level of the class > type > subtype hierarchy the paper describes, but the paper text I read does not give literal column names, so the match is by meaning only.

## Before you use it

The GEO pages themselves (GSE280895, GSM8607203) could not be read (browser-check page / fetch limit); file names and processing steps come from the kb.yeolab.com mirror, and I did not see file sizes or which h5ad contains GSM8607203 (day 8 rep 2 -> presumably the timecourse file; check). The h5ad URL is built from the GEO pattern. Not confirmed whether Baysor cell polygons are deposited (contents of GSE280895_RAW.tar not seen); the DB entry says segmentation_source 'vendor', which conflicts with the paper's Cellpose+Baysor segmentation, so the cells in the h5ad may not match a vendor-segmented table one-to-one. The GitHub repo page could not be read (fetch limit); its URL is from the paper.

Quote from https://pmc.ncbi.nlm.nih.gov/articles/PMC11903307: "further manual refinement based on the expression of cell type marker genes"
