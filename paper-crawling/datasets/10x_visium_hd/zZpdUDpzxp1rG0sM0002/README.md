# zZpdUDpzxp1rG0sM0002

10x_visium_hd, human, lymph node, 20,644 observations, 61 MB

Visium HD spatial transcriptomics (GSM9025384)

**Ground truth from the authors: could not tell.** The paper only describes marker-based naming of unsupervised clusters for Visium HD, and the GEO deposit page could not be opened to check for a label file.

Checked by an AI agent on 9 December 2026, not by a person. Paper read: full text (https://pmc.ncbi.nlm.nih.gov/articles/PMC12623973/).

## What the paper describes

- **cell types** (authors, computational): Unsupervised clustering of the Visium HD bins in Seurat, with clusters read as broad cell types from marker genes (e.g. KRT19 cancer cells, CD3E T cells, PROX1 lymphatic endothelial cells); no segmentation and no manual or pathologist region annotation is described. Where: Results, Visium HD section on LEC remodeling; Methods, Visium HD analysis (Seurat 5.2.0).

## Where the files are

- GEO series landing page for the Visium HD data (file list could NOT be read, page returned a browser check): <https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE298872>
- Authors' analysis code repository (file listing and README could not be read): <https://gitlab.utu.fi/akitak/lymphatics-in-cancer>

## Before you use it

Deposit not read: www.ncbi.nlm.nih.gov GEO pages (GSE298872, GSM9025384) returned a reCAPTCHA browser check or a fetch-service rate limit on every try; the NCBI FTP listing and the raw GitLab README were blocked by robots rules. Going by the paper alone this is between 'likely' and 'no': broad cluster-level cell type names exist for the Visium HD data, but no label file was found and the paper's data availability statement only names GSE298872 for Visium HD. Visium HD was run on non-metastatic and metastatic lymph nodes from two patients; which node GSM9025384 is could not be checked. PROX1 validation used 8 um bins. The paper's detailed LEC subset annotation comes from scRNA-seq (GSE248214), not from this spatial dataset, and the authors state that not all LEC subsets were detectable in Visium HD.

Quote from https://pmc.ncbi.nlm.nih.gov/articles/PMC12623973/: "Unbiased clustering using UMAP identified several cell types"
