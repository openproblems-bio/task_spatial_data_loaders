# TRAi86FuUYnUSkiC0000

spatial_cut_and_tag, mouse, olfactory bulb, 2,500 observations, 34 MB

Spatial-CUT&Tag: Spatially resolved chromatin modification profiling at the cellular level, OB_20um_H3K27me3 [GSM5028441]

**Ground truth from the authors: no.** The olfactory bulb sample only has unsupervised clusters loosely matched to layers in the text, and GEO holds only fragments and spatial files.

Checked by an AI agent on 9 December 2026, not by a person. Paper read: full text (https://pmc.ncbi.nlm.nih.gov/articles/PMC7612972).

## What the paper describes

- **spatial domains** (pipeline or vendor): Unsupervised clustering of the 20 um olfactory bulb pixels; the text relates two clusters (C1, C2) to the glomerular and granular layers, checked against Allen atlas in situ images. Where: Main text, olfactory bulb paragraph and Fig. 3.

## Where the files are

- Fragments file for OB 20 um H3K27me3, no labels: <ftp://ftp.ncbi.nlm.nih.gov/geo/samples/GSM5028nnn/GSM5028441/suppl/GSM5028441_OB_H3K27me3_20um.fragments.tsv.gz>
- Spatial folder for this sample (image, positions), no labels: <ftp://ftp.ncbi.nlm.nih.gov/geo/samples/GSM5028nnn/GSM5028441/suppl/GSM5028441_spatial.tar.gz>
- GEO series landing page: <https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE165217>

## Before you use it

Read as the PMC author manuscript through WebFetch (stored copy, answered by a small model, which also relayed the quote); the Supplemental Materials and Methods were not available, so detailed analysis methods were not read. The paper picks 20 um pixels holding a single nucleus from DAPI images, but describes no segmentation output and none is deposited. Label transfer from scRNA-seq was used for other samples (E11 embryo, brain), not this one. Code is on Zenodo (dyxmvp/spatial-CUT-Tag), not opened. GEO series and sample records were read in GEO's text view (acc.cgi?...&form=text) because the HTML page returned a browser check to WebFetch.

Quote from https://pmc.ncbi.nlm.nih.gov/articles/PMC7612972: "Unsupervised clustering analysis and spatial distribution of each cluster"
