# QjMFUwCuJA61CqSK0000

bruker_cosmx, human, breast, 16,430 observations, 9 MB

In situ single-cell profiling of a brain metastasis from a HER2+ Breast Cancer Patient and 8 primary tumors from TNBC patients.: TNBC4 (primary TNBC, Primary Breast cancer, ER-negative, PR-negative, HER2-negative)

**Ground truth from the authors: likely.** The paper describes manually refined per-cell type labels for the 8 primary TNBC CosMx samples, but no file containing them was found because the GEO deposit and the GitHub repo could not be opened.

Checked by an AI agent on 9 December 2026, not by a person. Paper read: full text (https://www.sciencedirect.com/science/article/pii/S009286742600276X).

## What the paper describes

- **cell types** (authors, computational): Per-cell labels from supervised InSituType (insitutypeML) against scRNA-seq reference profiles (normal mammary gland plus four TNBC samples for the primary TNBC slides), using spatial context, cell morphology and PanCK/CD45 immunofluorescence, then manually refined by the authors with known marker genes; breast cancer cells were further split into MTM-High / MTM-Low with a custom profile matrix. Where: STAR Methods, CosMx spatial transcriptomics analysis (cell typing).
- **segmentation** (pipeline or vendor): Cell polygons from the default segmentation of the AtoMx Spatial Informatics Platform, exported with the transcript matrix and cell metadata; no manual correction described. Where: STAR Methods, CosMx data processing.

## Where the files are

- GEO series landing page for the CosMx deposit (brain metastasis + 8 primary TNBC); file list could NOT be read, see notes: <https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE281488>
- GEO archive of the per-sample CosMx files; name seen on the OmicsDI mirror, URL built from the GEO pattern, contents not verified (unknown whether cell type labels are inside): <https://www.ncbi.nlm.nih.gov/geo/download/?acc=GSE281488&format=file>
- Authors' code repository named in the key resources table; not opened, unknown whether it holds annotation tables: <https://github.com/labPiccolo/Caire_2026>

## Before you use it

Paper: Caire et al., 'A 3D morphogenetic blueprint for metastatic outgrowth in breast cancer', Cell 189(12), 2026, open access CC BY. GEO (GSE281488 and GSM9285242) returned a captcha page or a fetch-service rate limit on every try, and GitHub was rate-limited twice, so neither file list was seen; the verdict rests on the paper alone. The data availability text read cites GEO GSE281492 (probably the SuperSeries that contains GSE281488; not confirmed). Segmentation is AtoMx default, so it does not count; the AtoMx metadata export normally has no author cell type column, so the labels may only exist in an object the authors did not deposit. No pathologist region annotation of the CosMx slides is described. The human TNBC set has 999,262 cells after filtering across 8 patients; this dataset is TNBC4 only. Supplementary Table S1 (mmc1.xlsx) holds signatures and GSEA results, not per-cell annotations.

Quote from https://www.sciencedirect.com/science/article/pii/S009286742600276X: "The cell type labels provided by insitutypeML were then manually refined"
