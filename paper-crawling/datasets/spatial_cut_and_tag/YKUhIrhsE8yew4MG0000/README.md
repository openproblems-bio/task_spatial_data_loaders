# YKUhIrhsE8yew4MG0000

spatial_cut_and_tag, mouse, embryo, 2,500 observations, 89 MB

Spatial-Mux-seq: Multiplexed spatial mapping of chromatin features, transcriptome, and proteins at tissue scale, ME13_50um_2_H3K27me3_H3K27ac H3K27ac [GSM8189705]

**Ground truth from the authors: no.** Paper describes only numbered unsupervised clusters and automated label transfer, and the GEO sample has only fragments and a spatial folder.

Checked by an AI agent on 9 December 2026, not by a person. Paper read: full text (https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=11906265).

## What the paper describes

- **spatial domains** (pipeline or vendor): Unsupervised clustering per histone mark (19 H3K27me3 and 16 H3K27ac numbered clusters), which the text matches to organs such as heart by spatial pattern and adjacent H&E. Where: Results, E13 embryo 50 um benchmark (Fig. 1).
- **cell types** (pipeline or vendor): Cell types assigned by label transfer from a mouse embryo (E13.5) scRNA-seq atlas (Seurat / ArchR gene integration) and RCTD deconvolution. Where: Methods, data analysis; GitHub README.

## Where the files are

- H3K27ac fragments for ME13_50um_2 (this dataset's mark), no labels: <ftp://ftp.ncbi.nlm.nih.gov/geo/samples/GSM8189nnn/GSM8189705/suppl/GSM8189705_ME13_50um_2_H3K27ac.fragments.tsv.gz>
- H3K27me3 fragments, same section, no labels: <ftp://ftp.ncbi.nlm.nih.gov/geo/samples/GSM8189nnn/GSM8189705/suppl/GSM8189705_ME13_50um_2_H3K27me3.fragments.tsv.gz>
- Spatial folder (low-res image, scalefactors, tissue positions), no labels: <ftp://ftp.ncbi.nlm.nih.gov/geo/samples/GSM8189nnn/GSM8189705/suppl/GSM8189705_ME13_50um_2_spatial.tar.gz>
- GEO series landing page: <https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE263333>
- Processed h5ad and Seurat objects for Figs. 1-3 (contents not verified): <https://doi.org/10.6084/m9.figshare.30258697>
- Analysis code: <https://github.com/liranmao/Spatial_multi_omics>

## Before you use it

Read as the PMC author manuscript (PMC11906265, via WebFetch and NCBI E-utilities); nature.com could not be fetched. The GitHub README says processed h5ad/Seurat objects for Figs. 1-3 are on figshare (10.6084/m9.figshare.30258697); figshare could not be opened, so it is unknown whether they carry cluster or cell type columns, and any such columns would be unsupervised clusters or label-transfer/RCTD output. No segmentation (grid pixels). This sample is the second 50 um replicate (E13_50_um_2); the cluster numbers in the text are reported for the 50 um E13 benchmark, the paper uses replicate 2 for reproducibility. GEO series and sample records were read in GEO's text view (acc.cgi?...&form=text) because the HTML page returned a browser check to WebFetch.

Quote from https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=11906265: "Unsupervised clustering identified 19 clusters for H3K27me3"
