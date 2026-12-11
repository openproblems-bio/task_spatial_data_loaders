# z9wPq9VTILUFNl830000

stomics_stereo_seq, human, prefrontal cortex, 72,490 observations, 92 MB

Stereo-seq on human prefrontal cortex from six AD and six normal samples: Human brian prefrontal cortex BA10, AD sample5 (Brain, Human brain cells)

**Ground truth from the authors: likely.** The authors named cell types and cortical layers from clusters with markers, but the deposit seems to hold only cellbin and tissue GEF files and I found no file with these labels.

Checked by an AI agent on 9 December 2026, not by a person. Paper read: full text (https://pmc.ncbi.nlm.nih.gov/articles/PMC11711495/).

## What the paper describes

- **cell types** (authors, manual): Seven major brain cell types per segmented nucleus, assigned by the authors to Leiden clusters (Scanpy, after Harmony) from marker genes following Mathys et al., and checked against H&E sections. Where: Methods, cell-bin clustering and annotation; Supplementary Data 4.
- **spatial domains** (authors, computational): Cortical layers I-VI and white matter per pseudo-spot (bin110, about 55 um) from unsupervised spatially constrained clustering in Stereopy, then named by the authors with Maynard et al. layer markers and checked against adjacent H&E; no pathologist delineation. Where: Methods, layer identification; Fig. 1; Supplementary Data 2.
- **segmentation** (pipeline or vendor): Nucleus segmentation with the DeepCell model in Stereopy on the nucleic acid stain image; no manual check or correction is described. Where: Methods, Stereo-seq data processing.

## Where the files are

- GEO series named in the data availability; file list could not be read on GEO itself (NCBI served a browser check to the fetch tool): <https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE269906>
- STOmics DB mirror of the GEO files: 24 files, in the 10 rows I saw two per sample (cellbin.gef and tissue.gef), incl. GSM8330064_B02008C6.cellbin.gef (83 MB) and .tissue.gef (340 MB); no label files seen: <https://db.cngb.org/stomics/datasets/STDS0000318/data>
- Cell-bin GEF for this sample on the CNGB FTP mirror (pipeline segmentation and counts, no author labels expected); URL as reported for the STOmics data page, not verified: <https://ftp.cngb.org/pub/SciRAID/stomics/STDS0000318/stomics/STSP0010544/GSM8330064/GSM8330064_B02008C6.cellbin.gef>
- Authors' analysis code (about 70 scripts and notebooks, incl. layer annotation and cell annotation scripts); no h5ad or label tables in the file list: <https://zenodo.org/records/14048103>

## Label columns already in the SpatialData-DB table

`cellTypeID`: Probably not: the paper's cell types were made in Scanpy after clustering and are not in the deposited files I saw; cellTypeID is to my knowledge a default field of the cellbin GEF format, so check whether it holds anything but a placeholder.

## Before you use it

GEO page (GSE269906 / GSM8330064) could not be read: NCBI returned a reCAPTCHA browser check to the fetch tool; the file list is from the STOmics DB mirror (10 of 24 rows seen). Labels would have to be regenerated with the authors' code (Zenodo 14048103, GitHub Wonderangela123/AD-Stereo-Seq-Project, the latter not readable) or requested from the authors. Layer labels are cluster-derived, and the authors themselves say reactive astrocytes in severe AD may have been mistaken for layer I. A search snippet of a later paper by other authors (DIRAC, Nature Methods 2026, 10.1038/s41592-026-03282-9) mentions a neuropathologist's manual layer and white matter delineation on H&E for this dataset; I could not open that paper, and it would be third-party, not from the dataset authors. Segmentation is pipeline output. nature.com was not fetchable, so the paper was read on PMC.
