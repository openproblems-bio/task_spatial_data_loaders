# RgEgSrqBIZlWg02V0001

bruker_cosmx, human, lung, 1,254 observations, 6 MB

Ectopic expression of MUC5B in the respiratory bronchiole initiates ER stress in the IPF lung: SUBJECT13 [Block_1_FOV_6] (lung tissue FFPE, Control, GT)

**Ground truth from the authors: could not tell.** The paper describes only reference-guided clustering, vendor segmentation and computed niches (leans 'no'), but the GEO deposit could not be opened to check for an annotation file.

Checked by an AI agent on 9 December 2026, not by a person. Paper read: full text (https://academic.oup.com/ajrcmb/article/74/5/632/8438694).

## What the paper describes

- **cell types** (authors, computational): 19 per-cell types from semi-supervised clustering against a published 10x IPF/control single-cell reference; the text read does not describe manual review, renaming or merging of clusters. Where: Abstract and Methods (spatial transcriptomics analysis).
- **segmentation** (pipeline or vendor): Cell segmentation by the NanoString/CosMx CellPose-based algorithm, with no manual correction described. Where: Methods (CosMx processing).
- **spatial domains** (authors, computational): Niches from mclust on cell-neighbourhood composition, used to pick airway-rich FOVs (11 of 43); a lung pathologist chose which FOVs to image on H&E but no per-cell or per-region pathologist labels are described. Where: Methods (FOV selection, niche analysis).

## Where the files are

- GEO series landing page named in the paper's data availability statement (file list could NOT be read, see notes): <https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE282639>

## Before you use it

GEO (GSE282639 and GSM8647889) returned a captcha page or a fetch-service rate limit on every try, so the deposit file list was not seen; the paper gives the accession GSE282639 but the URL itself is taken from the input, not from a fetched page. Only the first 100,000 characters of the article page were read (methods and data availability were inside that part; an online supplement with fuller methods may exist and was not read). Analysis code is available on request only, no repository. Study has 43 FOVs from 13 control and 15 IPF subjects; this dataset is one control FOV (SUBJECT13, Block_1_FOV_6). If the 19 cell type labels are in the GEO metadata they are reference-guided cluster labels, not manually curated ones.

Quote from https://academic.oup.com/ajrcmb/article/74/5/632/8438694: "identified 19 cell types via semi-supervised clustering"
