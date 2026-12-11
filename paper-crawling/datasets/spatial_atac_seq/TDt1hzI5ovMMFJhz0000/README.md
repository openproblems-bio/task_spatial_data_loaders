# TDt1hzI5ovMMFJhz0000

spatial_atac_seq, human, skin of body, 2,500 observations, 256 MB

Spatial biology reveals macrophage dysfunction in immunosuppressed non-melanoma skin cancer [spatial_ATAC], D01147_BCC_IC_Cohort 1 [GSM9193777]

**Ground truth from the authors: likely.** The authors named the 12 cohort-1 spEP clusters from marker accessibility, but GEO has only fragments and spatial files and no per-tixel label file was found.

Checked by an AI agent on 9 December 2026, not by a person. Paper read: full text (https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13637808).

## What the paper describes

- **cell types** (authors, computational): Unsupervised ArchR clustering gave 12 spatial epigenetic (spEP) clusters for cohort 1, which the authors named from marker gene accessibility scores and spatial pattern (5 tumor and 7 microenvironment clusters, e.g. two macrophage and two fibroblast clusters). Where: Results, 'Spatial ATAC sequencing reveals epigenetic regulation...' (Fig. 6A,B); STAR Methods, spatial ATAC analysis.
- **cell types** (pipeline or vendor): Cell identities transferred to tixels from the Xenium reference with Seurat FindTransferAnchors and ArchR gene integration. Where: STAR Methods, 'Integration of Xenium and spatial-ATAC-seq'.
- **spatial domains** (authors, manual): A pathologist re-reviewed each sample to confirm diagnosis and mark tumoral and peritumoral areas of interest before sectioning; this is described as sample selection, not as a per-tixel annotation. Where: STAR Methods, 'Spatial-ATAC-seq'.

## Where the files are

- Fragments file for D01147 (BCC, immunocompetent, cohort 1), no labels: <ftp://ftp.ncbi.nlm.nih.gov/geo/samples/GSM9193nnn/GSM9193777/suppl/GSM9193777_D01147_fragments.tsv.gz>
- Spatial zip for D01147 (run metadata.json, scalefactors, tissue images, tissue positions list), no labels: <ftp://ftp.ncbi.nlm.nih.gov/geo/samples/GSM9193nnn/GSM9193777/suppl/GSM9193777_D01147_spatial.zip>
- GEO series landing page: <https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE306129>
- Authors' analysis code repository (file tree not readable through WebFetch): <https://gitlab.com/railab/spatial-biology-reveals-macrophage-dysfunction-in-immunosuppressed-non-melanoma-skin-cancer>

## Before you use it

Read as the NIH author manuscript (PMC13637808) via NCBI E-utilities; cell.com and the PMC HTML page could not be fetched. The published title differs slightly from the GEO title ('altered macrophage states'). The named clusters are marker-based names on unsupervised clusters, not manual per-tixel labels; no segmentation (tixels). The GitLab repo contents and its Zenodo archive were not readable, so a label table there cannot be excluded. Raw reads are not in GEO (patient privacy); the matching Xenium data are a separate series, GSE306130. GEO series and sample records were read in GEO's text view (acc.cgi?...&form=text) because the HTML page returned a browser check to WebFetch.

Quote from https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13637808: "identified 5 distinct tumor clusters and 7 distinct TME clusters"
