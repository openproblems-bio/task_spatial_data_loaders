# PZR8nWGuNeE6I0fc0000

10x_xenium, human, kidney, 15,487 observations, 16 MB

Spatial analysis of kidney cells from AAV patients: PT2

**Ground truth from the authors: likely.** The paper annotates every Xenium cell into 32 populations and defines glomerular niches, but I found no file that is confirmed to contain these labels.

Checked by an AI agent on 9 December 2026, not by a person. Paper read: full text (https://rupress.org/jem/article/223/11/e20260506/283076/Epitope-diverse-autoantibodies-induce-neutrophil).

## What the paper describes

- **cell types** (unclear): Each Xenium cell (5,000-gene panel) was assigned to one of 32 cell populations; Methods describe Seurat Louvain clustering and figures show marker-gene plots, but the text I read does not say how clusters were named. Where: Results, Fig. 1 B and Fig. S1; Materials and methods, Xenium analysis.
- **segmentation** (pipeline or vendor): Cell boundaries from nuclear stain plus cytoplasmic/membrane immunostaining, i.e. the Xenium cell-segmentation staining workflow; no author-made or corrected segmentation is described. Where: Results (Fig. 1); Materials and methods, Xenium.
- **spatial domains** (authors, computational): Glomerular and peri-glomerular niches defined by HDBSCAN on coordinates of glomerular cells plus a radius rule, then clustered on pseudobulk expression; representative units were checked against H&E by clinical researchers. Where: Materials and methods, niche / glomerular unit analysis; Results Fig. 2.

## Where the files are

- Zenodo record with the spatial transcriptomics data, one zip per donor (HD1-4, PT1-8); contents of the zips not seen: <https://zenodo.org/records/18229261>
- Zip for this dataset's sample PT2 (8.5 MB): <https://zenodo.org/records/18229261/files/PT2.zip?download=1>
- Figshare dataset with donor-specific spatial maps (named in the data availability statement; page not readable for me): <https://doi.org/10.6084/m9.figshare.32725488>
- Authors' R code (Load Xenium.R, niche scanning, glomerular unit analysis, ...); archived at https://doi.org/10.5281/zenodo.18230533: <https://github.com/KeiNishim/MPA_Spatial>

## Before you use it

Weak 'likely'. The Zenodo record has no description and the zips are small (PT2.zip 8.5 MB), so they probably hold only a reduced Xenium output; the zip listing could not be opened. The published Load Xenium.R reads plain Xenium output folders (matrix, centroids, segmentation boundaries), loads no annotation file, and contains no cluster-to-cell-type mapping, so the 32 labels may not be public at all. How the labels were made (manual marker-based vs. automated) is not stated in the text I read. Segmentation is the vendor's and does not count. The Figshare 'spatial maps' may be images rather than per-cell tables; not checked (fetch failed). Worth asking the authors for the annotated Seurat object.

Quote from https://rupress.org/jem/article/223/11/e20260506/283076/Epitope-diverse-autoantibodies-induce-neutrophil: "Using a targeted 5,000-gene panel, individual cells were annotated"
