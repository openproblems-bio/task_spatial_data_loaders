# pOtGEPkDlhQvWtsN0000

spatial_atac_rna_seq, mouse, brain, 2,498 observations, 232 MB

Spatial epigenome-transcriptome co-profiling, mouse brain MouseBrain_20um_repATAC [GSM6753041]

**Ground truth from the authors: could not tell.** Paper was read and describes only unsupervised clusters and automated label transfer, but the GEO deposit page could not be opened, so the file list is unverified.

Checked by an AI agent on 9 December 2026, not by a person. Paper read: full text (https://www.nature.com/articles/s41586-023-05795-1).

## What the paper describes

- **cell types** (authors, computational): Per-pixel cell type labels from Seurat label transfer of reference scRNA-seq/scATAC-seq atlases; the dominant type is assigned to each 20 um pixel (no manual curation described). Where: Methods, 'Integrative data analysis and cell type identification'.
- **spatial domains** (authors, computational): Unsupervised RNA / ATAC clusters per pixel (Seurat, Signac, ArchR), matched to anatomy by comparison with Nissl-stained sections. Where: Methods, clustering and 'Correlation analysis'.

## Where the files are

- GEO series holding this replicate sample (GSM6753041); page could NOT be read (GEO blocked the fetch): <https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE218593>
- UCSC Cell Browser for the paper; mouse sub-datasets carry only unnamed RNA/ATAC cluster columns, and none has this sample's spot count (2,498): <https://brain-spatial-omics.cells.ucsc.edu>

## Before you use it

Leaning 'no': all annotation in the paper is computational; no segmentation (20 um pixels), no manual region annotation file found. GEO returned a reCAPTCHA interstitial / rate limit on every attempt, so GSE218593 was not checked. This is a replicate ('repATAC', 50x50 pixels); the UCSC browser sub-datasets (p21: 2,373 spots; p22-atac: 9,215 spots) do not match its 2,498 pixels, so even the unnamed cluster tables there are probably for other sections.

Quote from https://www.nature.com/articles/s41586-023-05795-1: "if more than one cell type was presented in one pixel"
