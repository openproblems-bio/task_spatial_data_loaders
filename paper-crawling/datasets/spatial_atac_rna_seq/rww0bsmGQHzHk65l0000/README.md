# rww0bsmGQHzHk65l0000

spatial_atac_rna_seq, mouse, brain, 2,373 observations, 171 MB

Spatial epigenome-transcriptome co-profiling of mammalian tissues, MouseBrain_20um [GSM6204623]

**Ground truth from the authors: could not tell.** Paper was read and describes only unsupervised clusters and automated label transfer, but the GEO deposit page could not be opened, so the file list is unverified.

Checked by an AI agent on 9 December 2026, not by a person. Paper read: full text (https://www.nature.com/articles/s41586-023-05795-1).

## What the paper describes

- **cell types** (authors, computational): Per-pixel cell type labels from Seurat label transfer of reference scRNA-seq/scATAC-seq atlases; the dominant type is assigned to each 20 um pixel (no manual curation described). Where: Methods, 'Integrative data analysis and cell type identification'.
- **spatial domains** (authors, computational): Unsupervised RNA / ATAC / joint clusters per pixel (Seurat, Signac, ArchR), matched to anatomy by comparison with Nissl-stained sections; the hemisphere was also divided into seven tissue regions from RNA clusters plus anatomical annotation for a correlation analysis. Where: Methods, 'Data analysis' / clustering and 'Correlation analysis'.

## Where the files are

- GEO series (ATAC part) for this sample; file list could NOT be read (GEO blocked the fetch): <https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE205052>
- UCSC Cell Browser for the paper; sub-dataset 'Mouse P21 spatial RNA+ATAC' (brain-spatial-omics/p21, 2,373 spots = this dataset's n_obs) carries only unnamed clusters: RNA_clusters R0-R8, ATAC_clusters C0-C8, Joint_clusters J0-J8: <https://brain-spatial-omics.cells.ucsc.edu>
- Per-spot metadata table of that UCSC sub-dataset (cell_id + the three unnamed cluster columns); URL built from the Cell Browser pattern, not opened: <https://cells.ucsc.edu/brain-spatial-omics/p21/meta.tsv>
- Analysis code (preprocessing, visualization); README mentions no annotation files: <https://github.com/di-0579/Spatial_epigenome-transcriptome_co-sequencing>

## Before you use it

Leaning 'no': everything found is computational (numbered clusters, label transfer); no manual cell types, no segmentation (unit is a 20 um pixel holding roughly 1-3 cells), no pathologist/region annotation file. GEO (www.ncbi.nlm.nih.gov) returned a reCAPTCHA interstitial / fetch-service rate limit on every attempt, so GSE205052 supplementary files were not checked; the paper cites the SuperSeries GSE205055. The UCSC p21 sub-dataset matches this sample by spot count only (2,373); identity not otherwise confirmed. UCSC labels the sample P21, paper says P22.

Quote from https://www.nature.com/articles/s41586-023-05795-1: "if more than one cell type was presented in one pixel"
