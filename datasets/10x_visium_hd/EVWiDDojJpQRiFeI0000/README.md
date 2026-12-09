# EVWiDDojJpQRiFeI0000

10x_visium_hd, human, kidney, 175,742 observations, 52 MB

Visium HD spatial transcriptomics (GSM9467251)

**Ground truth from the authors: could not tell.** The paper describes author-named per-bin cell types (cluster based), but the GEO deposit page could not be opened, so it is unknown whether a file with these labels exists.

Checked by an AI agent on 9 December 2026, not by a person. Paper read: full text (https://www.nature.com/articles/s41392-026-02653-0).

## What the paper describes

- **cell types** (authors, computational): 8 um bins from four T2D biopsies were Harmony-integrated and clustered, and the authors named the predominant cell type per bin from cluster marker genes plus the cluster's spatial location; proximal tubule bins (high CUBN) were further split into healthy and injured (HAVCR1, VIM, VCAM1, PROM1 up, near immune infiltrates). Where: Materials and methods, 'Validation of highly concordant genes in spatial transcriptomics data'.

## Where the files are

- GEO series landing page for the VisiumHD data (file list could NOT be read, page returned a browser check): <https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE317226>
- Supplementary Tables s1-s9 of the paper (content not opened; not confirmed to hold per-bin labels): <https://static-content.springer.com/esm/art%3A10.1038%2Fs41392-026-02653-0/MediaObjects/41392_2026_2653_MOESM2_ESM.xlsx>

## Before you use it

Deposit not read: www.ncbi.nlm.nih.gov GEO pages (GSE317226, GSM9467251) returned a reCAPTCHA browser check or a fetch-service rate limit on every try. Going by the paper alone this would be 'likely': labels exist but no file with them was found. The paper's data availability statement only names GSE317226 for VisiumHD; the Zenodo Seurat object it lists (10.5281/zenodo.8029990) is listed separately from the VisiumHD data and appears to belong to the single-cell/multiome part, not checked. No code availability statement was seen. No segmentation and no pathologist region annotation are described; the analysis is on 8 um bins (Space Ranger 3.1.1, Seurat v5), and the labels are marker-based cluster names focused on proximal tubule states, so they are weak ground truth. Four individuals were profiled; which one GSM9467251 is could not be checked. The paper is also in PMC as PMC13096240 (seen in search results only).

Quote from https://www.nature.com/articles/s41392-026-02653-0: "used to annotate the predominant cell type in each spot"
