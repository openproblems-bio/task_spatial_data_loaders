# z9Qmmi30TNgKHSfH0000

spatial_atac_rna_seq, mouse, brain, 7,122 observations, 121 MB

Spatial dynamics of brain development and neuroinflammation [Epigenomic_data], Mouse brain, postnatal day 2, replicate 3 [GSM9248996]

**Ground truth from the authors: could not tell.** Only the bioRxiv preprint (via PMC) was readable and the GEO deposit page could not be opened, so neither the final data availability statement nor the file list is verified.

Checked by an AI agent on 9 December 2026, not by a person. Paper read: full text (https://pmc.ncbi.nlm.nih.gov/articles/PMC11291146).

## What the paper describes

- **cell types** (authors, computational): Per-pixel cell types from label transfer of public scRNA-seq/scATAC-seq references (cell2location only for the LPC samples); no manual curation described for the sequencing data. Where: Methods, data analysis / integration with reference atlases (preprint version).
- **spatial domains** (authors, computational): Unsupervised RNA clusters (Seurat + Harmony), ATAC clusters (Signac) and joint spatial domains from SpatialGlue; regions were named by comparison with the Allen Brain Atlas. Where: Methods, clustering and SpatialGlue integration (preprint version).

## Where the files are

- GEO series (epigenomic data) holding this sample (GSM9248996); file list could NOT be read (GEO blocked the fetch): <https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE308599>
- Authors' web portal for browsing the data in tissue coordinates (named in the preprint); could not be opened: <https://spatial-omics.yale.edu/>
- Analysis code (Data_analysis, Data_preprocessing, Data_visualization); README mentions no annotation or metadata files: <https://github.com/di-0579/spatial_tri-omics>

## Before you use it

Leaning 'no' for the sequencing data: clusters, SpatialGlue domains and label-transferred cell types are all computational, and the unit is a 20 um pixel (no segmentation). The Nature version (10.1038/s41586-025-09663-y) failed to load (client error / rate limit); the full text read is preprint v1 (PMC11291146), whose data statement only says data 'will be deposited' in GEO, with no accession. GEO returned a reCAPTCHA interstitial / rate limit on every attempt. The paper does contain human-made ground truth, but for a different technology: CODEX images on adjacent sections were segmented with Cellpose and their clusters manually annotated by marker expression; whether those CODEX labels/masks are deposited, and how they register to this DBiT section, was not determined. Sibling RNA series is GSE308526.
