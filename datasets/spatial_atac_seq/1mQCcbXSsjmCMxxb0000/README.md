# 1mQCcbXSsjmCMxxb0000

spatial_atac_seq, mouse, brain, 2,500 observations, 59 MB

Spatial profiling of chromatin accessibility in formalin-fixed paraffin-embedded tissues, FFPE_ATAC_Mouse_brain_50um_S4_replicate_1 [GSM8831026]

**Ground truth from the authors: no.** Paper only has unnamed unsupervised clusters and automated scRNA-seq label transfer, and GEO holds only fragments and spatial files.

Checked by an AI agent on 9 December 2026, not by a person. Paper read: full text (https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12217551/fullTextXML).

## What the paper describes

- **spatial domains** (pipeline or vendor): Unsupervised ArchR clustering of pixels (6-8 unnamed numbered clusters); the text only remarks that some clusters coincide with cerebellum or cortex. Where: Results, mouse brain section (Fig. 2a); Methods 'Data preprocessing'.
- **cell types** (pipeline or vendor): Per-pixel cell type scores by Seurat label transfer (FindTransferAnchors/TransferData) from the mousebrain.org scRNA-seq atlas onto the gene score matrix. Where: Methods, 'Chromatin dynamics analysis and cell type identification'; Fig. 2e,f.

## Where the files are

- Fragments file for this sample (FFPE mouse brain S4 replicate 1), no labels: <ftp://ftp.ncbi.nlm.nih.gov/geo/samples/GSM8831nnn/GSM8831026/suppl/GSM8831026_FFPE_S4_1.fragments.tsv.gz>
- Spatial folder for this sample (tissue image, positions), no labels: <ftp://ftp.ncbi.nlm.nih.gov/geo/samples/GSM8831nnn/GSM8831026/suppl/GSM8831026_FFPE_S4_1_spatial.tar.gz>
- GEO series landing page: <https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE278007>
- Analysis code (pixel-on-tissue script and pipeline); code only as far as the paper says: <https://github.com/PengfeiGuo0123/Spatial-FFPE-ATAC-seq>

## Before you use it

No segmentation (50 um grid pixels). No cluster or label-transfer table is deposited; the GitHub/Zenodo (10.5281/zenodo.15425611) code record was not opened, the paper describes it as the analysis pipeline. nature.com article page could not be fetched; full text read from Europe PMC (open access). GEO series and sample records were read in GEO's text view (acc.cgi?...&form=text) because the HTML page returned a browser check to WebFetch.

Quote from https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12217551/fullTextXML: "We next sought to identify cell types by using unsupervised clustering"
