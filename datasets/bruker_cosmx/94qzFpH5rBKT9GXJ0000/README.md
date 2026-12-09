# 94qzFpH5rBKT9GXJ0000

bruker_cosmx, human, lung, 1,040 observations, 2 MB

In situ single-cell profiling sheds light on IFI27 localisation during SARS-CoV-2 infection: COVID-19_TMA_A_9,Case_4,FOV_8 (lung, rapid autopsy lung)

**Ground truth from the authors: could not tell.** The paper's only labels are automated consensus cell types and vendor segmentation (leans 'no'), but the GEO deposit could not be opened, so whether a cell type file is deposited is unknown.

Checked by an AI agent on 9 December 2026, not by a person. Paper read: full text (https://pmc.ncbi.nlm.nih.gov/articles/PMC10884333).

## What the paper describes

- **cell types** (authors, computational): Per-cell labels (about 25-28 categories, ~71% of cells labelled) from a majority vote over four automated methods (Azimuth with the HLCA lung reference, CelliD, singscore, AUCell), plus a marker-based re-labelling of macrophage subtypes; no manual review is described in the main text. Where: Main text of the letter (PMC version) and Figure 1 legend; details are deferred to the supplementary Appendix pp 3-7, which was not read.
- **segmentation** (pipeline or vendor): Cell segmentation supplied by NanoString with the CosMx SMI output; the authors only filtered low-quality cells and FOVs. Where: Main text, paragraph describing the dataset (112 FOVs across 60 cores).
- **other** (authors, computational): Per-cell viral-region groups (positive / adjacent / gap / negative) from distance to thresholded RNAscope SARS-CoV-2 signal aligned to the CosMx images; a computed distance bin, not a pathologist region annotation. Where: Main text and Figure 1 legend; Appendix pp 3-7.

## Where the files are

- GEO series landing page for the CosMx deposit (file list could NOT be read, see notes): <https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE253474>

## Before you use it

GEO (GSE253474 and GSM8021277) returned a browser-check/captcha page or a fetch-service rate limit on every try; NCBI FTP and E-utilities are blocked by robots rules, so the deposit file list was not seen. The PMC page shows no data availability statement and no accession; the GEO link was seen only on the OmicsDI mirror page (https://www.omicsdi.org/dataset/geo/GSE253474), which has no file list. The supplementary Appendix (methods detail for cell typing) was not read, so a manual check of labels cannot be ruled out. Cell typing as described is reference/marker-based and automated, which by the Open Problems rule would probably not count. Paper text is inconsistent on the number of cell type categories (25 vs 28) and on core counts.

Quote from https://pmc.ncbi.nlm.nih.gov/articles/PMC10884333: "cell segmentation provided by NanoString Technologies"
