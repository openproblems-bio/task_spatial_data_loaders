# L3xMBRpoz7UtZUfg0000

spatial_cite_seq, human, liver, 2,280 observations, 0 MB

Spatial Glyco-Codes Define Human Liver Pathology and Progression, non-tumor background, non-tumor 2 [GSM9775944]

**Ground truth from the authors: could not tell.** The preprint mentions protein-based cell type annotation but gives no detail and no data availability statement, and the GEO deposit could not be opened.

Checked by an AI agent on 9 December 2026, not by a person. Paper read: full text (https://www.biorxiv.org/content/10.64898/2026.07.08.737217v1.full).

## What the paper describes

- **cell types** (unclear): The preprint says the co-sequenced proteins were used to annotate canonical cell types on the DBiT-GPT pixels, on top of unsupervised clusters computed per section and per modality; the procedure and who did it are not described. Where: Results, DBiT-GPT section on the 16 liver specimens (no methods detail found in the text I was given).
- **spatial domains** (unclear): Tissue regions (e.g. HCC subtypes, cirrhotic nodules) were mapped using H&E of adjacent sections and cluster-derived 'glyco-codes'; it is not stated that a pathologist drew them or that they exist as per-pixel labels. Where: Results, DBiT-GPT section.

## Where the files are

- GEO series of the study, 32 samples GSM9775937 to GSM9775968 (page could not be read, file list unknown): <https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE333851>
- Zenodo record of the same study with one CODEX TMA image (CODEX_TMA_LV961.qptiff, 33.9 GB); a different assay and sample, no annotation files: <https://zenodo.org/records/20144919>

## Before you use it

GEO pages (GSE333851, GSM9775944) returned only a browser-check page or were rate limited by the fetch service; the series metadata I have comes from the OmicsDI mirror (https://www.omicsdi.org/ws/dataset/geo/GSE333851.xml), which lists no file names. The bioRxiv full text as read has no data or code availability statement and does not cite GSE333851; the link paper-deposit rests on the identical title. DBiT-GPT was run on 16 whole FFPE blocks (incl. 4 matched non-tumor regions) at 50 um pixels, so there is no segmentation by design. Preprint only (v1, July 2026), not peer reviewed. If labels exist they would be per-pixel cluster/cell-type calls in a GEO supplementary file; someone must check the GSM file list by hand. The quote was returned by the fetch tool's reader, not seen by me in raw page text.

Quote from https://www.biorxiv.org/content/10.64898/2026.07.08.737217v1.full: "Spatial co-sequenced proteins further facilitated canonical cell-type annotation."
