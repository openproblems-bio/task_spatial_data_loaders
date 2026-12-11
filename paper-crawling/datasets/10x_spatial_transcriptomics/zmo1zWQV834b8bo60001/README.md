# zmo1zWQV834b8bo60001

10x_spatial_transcriptomics, human, skin of body, 1,071 observations, 292 MB

NCBI763

**Ground truth from the authors: could not tell.** The paper only shows tumor/leading-edge outlines in figures and otherwise uses unsupervised clusters, and I could not open the GEO deposit to check for an annotation file.

Checked by an AI agent on 9 December 2026, not by a person. Paper read: full text (https://pmc.ncbi.nlm.nih.gov/articles/PMC7391009).

## What the paper describes

- **spatial domains** (unclear): Tumor regions and the tumor leading edge are marked on H&E sections in figures (dotted lines), and unsupervised spot clusters were matched to these annotated tumor regions; who drew them and how is not stated in the text I read. Where: Figure 3A/3E and Figure S3D legends.
- **other** (authors, computational): Spot clusters from unsupervised clustering (ICA-based, resolution 0.8) interpreted via scRNA-seq-derived signature scores such as the TSK score; no manual per-spot labels. Where: STAR Methods, spatial transcriptomics analysis; Results, Figure 3.

## Where the files are

- GEO superseries for the study (raw and processed sequencing data), as cited in the paper; page itself could not be opened (browser check): <https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE144240>
- GEO subseries with the ST / Visium samples (28 samples); link seen on OmicsDI and STOmicsDB, page itself not opened: <https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE144239>
- STOmicsDB mirror of GSE144239 (dataset summary only): <https://db.cngb.org/stomics/datasets/STDS0000177>

## Before you use it

GEO pages (GSE144240, GSE144239) returned a reCAPTCHA browser check and the GEO FTP listing is blocked for the fetcher, so the supplementary file list is unverified; someone should look at GSE144239 by hand for spot-level metadata. My expectation from the paper is 'no': no pathologist is credited in the text I read, the analysis scripts are only available on request, and no segmentation exists for ST (segmentation in the paper is MIBI only). Which GSM / patient / replicate HEST ID NCBI763 maps to was not resolved (needs the HEST metadata table); the study has 12 legacy ST sections plus Visium from two further patients, and with 1071 spots this is plausibly a Visium-scale or dense section, not confirmed. Paper read via a summarising fetch covering chars 0-200000 of ~222000; the Key Resources / data availability part was seen, the last ~10% was not.

Quote from https://pmc.ncbi.nlm.nih.gov/articles/PMC7391009: "leading edge of tumor annotated (dotted lines)"
