# gXkihJe3SqjZYBuw0000

spatial_cut_and_tag_rna_seq, mouse, brain, 6,299 observations, 344 MB

Spatial dynamics of brain development and neuroinflammation [Epigenomic_data], Mouse brain, H3K27me3, LPC lesion, 21 days post lesion, replicate 1 [GSM9249015]

**Ground truth from the authors: could not tell.** Only the bioRxiv preprint (via PMC) was readable and the GEO deposit page could not be opened, so neither the final data availability statement nor the file list is verified.

Checked by an AI agent on 9 December 2026, not by a person. Paper read: full text (https://pmc.ncbi.nlm.nih.gov/articles/PMC11291146).

## What the paper describes

- **cell types** (authors, computational): Per-pixel cell type composition for the LPC lesion samples from cell2location deconvolution / label transfer against public references; no manual curation described. Where: Methods, data analysis / integration with reference atlases (preprint version).
- **spatial domains** (authors, computational): Unsupervised RNA and chromatin clusters and SpatialGlue joint domains; lesion and anatomical regions were assigned by comparison with the Allen Brain Atlas, with no separate manual lesion-outlining step described. Where: Methods, clustering and SpatialGlue integration (preprint version).

## Where the files are

- GEO series (epigenomic data) holding this sample (GSM9249015); file list could NOT be read (GEO blocked the fetch): <https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE308599>
- Authors' web portal for browsing the data in tissue coordinates (named in the preprint); could not be opened: <https://spatial-omics.yale.edu/>
- Analysis code (Data_analysis, Data_preprocessing, Data_visualization); README mentions no annotation or metadata files: <https://github.com/di-0579/spatial_tri-omics>

## Before you use it

Leaning 'no' for the sequencing data: clusters, SpatialGlue domains and deconvolved cell types are all computational, and the unit is a 20 um pixel (no segmentation). A lesion-region label would be the interesting ground truth for this LPC 21 DPL H3K27me3 sample, but the preprint describes no manual lesion annotation. The Nature version (10.1038/s41586-025-09663-y) failed to load; the full text read is preprint v1 (PMC11291146), which gives no GEO accession. GEO returned a reCAPTCHA interstitial / rate limit on every attempt. Human-made ground truth in the paper exists only for CODEX (Cellpose segmentation, manually annotated clusters) on other sections; deposit and registration to this section not determined. Sibling RNA series is GSE308526.
