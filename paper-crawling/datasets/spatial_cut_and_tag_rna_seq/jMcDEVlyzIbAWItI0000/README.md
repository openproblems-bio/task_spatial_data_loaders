# jMcDEVlyzIbAWItI0000

spatial_cut_and_tag_rna_seq, mouse, brain, 2,387 observations, 83 MB

Spatial epigenome-transcriptome co-profiling of mammalian tissues, MouseBrain_20um_H3K27ac [GSM6204621]

**Ground truth from the authors: could not tell.** Paper was read and describes only unsupervised clusters and automated label transfer, but the GEO deposit page could not be opened, so the file list is unverified.

Checked by an AI agent on 9 December 2026, not by a person. Paper read: full text (https://www.nature.com/articles/s41586-023-05795-1).

## What the paper describes

- **cell types** (authors, computational): Per-pixel cell type labels from Seurat label transfer of reference scRNA-seq atlases; the dominant type is assigned to each 20 um pixel (no manual curation described). Where: Methods, 'Integrative data analysis and cell type identification'.
- **spatial domains** (authors, computational): Unsupervised RNA / histone-mark (CUT&Tag) clusters per pixel (Seurat, Signac, ArchR), matched to anatomy by comparison with Nissl-stained sections. Where: Methods, clustering and 'Correlation analysis'.

## Where the files are

- GEO series (CUT&Tag part) holding this sample (GSM6204621); page could NOT be read (GEO blocked the fetch): <https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE205051>
- UCSC Cell Browser for the paper; sub-dataset 'Mouse P22 spatial RNA+H3K27ac' (9,370 spots) has only unnamed columns RNA_clusters R0-R12 and H3K27ac_clusters C0-C11; it does not match this sample's 2,387 pixels: <https://brain-spatial-omics.cells.ucsc.edu>

## Before you use it

Leaning 'no': all annotation in the paper is computational; no segmentation (20 um pixels), no manual region annotation file found. GEO returned a reCAPTCHA interstitial / rate limit on every attempt, so GSE205051 was not checked; the paper cites the SuperSeries GSE205055. The UCSC H3K27ac sub-dataset is a different, 100x100-pixel section from this 50x50 one.

Quote from https://www.nature.com/articles/s41586-023-05795-1: "if more than one cell type was presented in one pixel"
