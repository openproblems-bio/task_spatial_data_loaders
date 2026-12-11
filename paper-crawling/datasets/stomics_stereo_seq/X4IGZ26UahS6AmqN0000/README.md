# X4IGZ26UahS6AmqN0000

stomics_stereo_seq, mouse, uterus, 13,325 observations, 39 MB

A unified spatial transcriptome profiling of ten mouse organs: uterus slice2; ssDNA staining; chip size 1*1; Stereo-seq Transcriptomics Set V1.2.

**Ground truth from the authors: likely.** The paper describes manually inspected and corrected CellBin segmentation plus cell2location cell type labels, but I could not open the GEO file list and found no named file that carries the masks or labels.

Checked by an AI agent on 9 December 2026, not by a person. Paper read: full text (https://www.nature.com/articles/s41597-026-07752-9).

## What the paper describes

- **segmentation** (authors, manual): Cell segmentation from the ssDNA image with the CellBin package (v2), with the output then inspected and corrected by hand; only run on sections with good enough image quality (uterus slice 2 is shown at cell-bin level in Fig. 2d of the preprint). Where: Methods, image processing / cell segmentation (CellBin).
- **cell types** (authors, computational): Per-cell (cell-bin) cell type labels from reference-based cell2location (STOmics SDAS implementation) with public scRNA-seq references (MCA 3.0, Tabula Muris Senis); only checked afterwards via cross-section consistency and canonical marker patterns, not manually assigned. Where: Methods, cell type annotation; Technical Validation.

## Where the files are

- GEO series named in the paper's data availability; file list could not be read (NCBI served a browser check to the fetch tool): <https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE333479>
- STOmics DB project STT0000184; paper says it holds raw and registered images, raw and tissue GEF, cell-bin or bin-50 matrices and annotation files (project page read, but its file table came back empty): <https://db.cngb.org/stomics/project/STT0000184>
- Zenodo record, uterus archive; per paper the record holds only raw .tif images and raw GEF matrices (uterus slice 2 = chip 2ADIDF6D2), so probably no masks or labels inside: <https://zenodo.org/records/18463527/files/uterus.zip?download=1>

## Label columns already in the SpatialData-DB table

`cellTypeID`: Not confirmed: the paper names no annotation columns or files, and cellTypeID is to my knowledge a default field of the Stereo-seq cellbin GEF format that can be empty, so it has to be checked in the file whether it holds the cell2location labels.

## Before you use it

GEO page (GSE333479 / GSM9765786) could not be read: NCBI returned a reCAPTCHA browser check to the fetch tool, so the deposit file list is unverified. The quote comes from the bioRxiv preprint full text (10.64898/2026.04.08.715765); the published Scientific Data text says the same in other words. Cell types are deconvolution output, not manual labels, so on their own they are weak ground truth; the manually corrected segmentation is the stronger claim, but it is not clear whether masks are deposited or only the resulting cell-bin matrix. Zenodo covers raw images and raw GEF only. STOmics DB statistics say 21 sections, the paper says 23.

Quote from https://www.biorxiv.org/content/10.64898/2026.04.08.715765v1.full: "further subjected to manual inspection and correction"
