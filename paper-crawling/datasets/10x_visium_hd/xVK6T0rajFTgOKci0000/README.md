# xVK6T0rajFTgOKci0000

10x_visium_hd, human, bone element, 13,627 observations, 9 MB

Visium HD spatial transcriptomics (GSM9556004)

**Ground truth from the authors: could not tell.** The paper describes no author cell types, segmentation or region annotation (only an unsupervised k-means tumor/normal split), but the GEO deposit page could not be opened, so the file list is unverified.

Checked by an AI agent on 9 December 2026, not by a person. Paper read: full text (https://www.alexslemonade.org/sites/default/files/images/alsf1/downloads/s41591-026-04340-7.pdf).

## What the paper describes

- **other** (authors, computational): 8 um bins were split into tumor versus normal by k-means with k=2 on expression; no cell types, no segmentation, no pathologist region annotation is described. Where: Methods, 'EWS::FLI1 transcriptome analysis' > 'Spatial transcriptomics'; limitation noted in Discussion.

## Where the files are

- GEO series landing page for the Visium HD data (file list could NOT be read, page returned a browser check): <https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE322640>

## Before you use it

Deposit not read: www.ncbi.nlm.nih.gov GEO pages (GSE322640, GSM9556004) returned a reCAPTCHA browser check or a fetch-service rate limit on every try; the NCBI FTP listing was blocked by robots rules. Paper read from a PDF copy hosted by a funder site, not from nature.com (also in PMC as PMC13321597, seen in search results only). From the paper alone this looks like a 'no': a clinical trial paper, Visium HD on five pre/post treatment pairs analysed on 8 um bins with Seurat/Harmony and gene-set scores; the k=2 k-means split is unsupervised, the authors say it did not work for all samples, and no code availability statement or processed-object deposit is given. Methods say regions were identified before sectioning, without saying by whom. Which patient/time point GSM9556004 is could not be checked.

Quote from https://www.alexslemonade.org/sites/default/files/images/alsf1/downloads/s41591-026-04340-7.pdf: "separated into tumor and normal using k-means setting at 2"
