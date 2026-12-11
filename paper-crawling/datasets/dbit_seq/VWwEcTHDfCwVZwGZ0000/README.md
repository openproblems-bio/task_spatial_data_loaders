# VWwEcTHDfCwVZwGZ0000

dbit_seq, mouse, lung, 1,576 observations, 4 MB

Mapping embryonic mouse lung development using enhanced spatial transcriptomics, E12_lung2 [GSM9742819]

**Ground truth from the authors: could not tell.** The paper describes author-named, marker-based cell type labels per pixel for the lung sections, but the GEO deposit page could not be opened, so no file with the labels was found; from the paper alone this would be 'likely'.

Checked by an AI agent on 9 December 2026, not by a person. Paper read: full text (https://pmc.ncbi.nlm.nih.gov/articles/PMC12697356/).

## What the paper describes

- **cell types** (authors, computational): DBiT-seq pixels of E11.5-E13.5 lung sections were integrated with published scRNA-seq references, Louvain-clustered, and the joint clusters were named by the authors from canonical marker genes, so each pixel carries its cluster's cell type; CARD deconvolution and FISH on adjacent sections served as checks. Where: Results (cell-type mapping of lung sections) and Methods (integration and clustering); bioRxiv preprint version.

## Where the files are

- GEO series for the lung DBiT-seq samples (file list could not be read; unknown whether per-pixel labels are deposited): <https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE331261>

## Before you use it

Read the bioRxiv preprint (10.1101/2025.11.22.688293, PMC12697356), not the Advanced Science version: doi.org/10.1002/advs.77678 and the Wiley page failed to load. The preprint text available had no data or code availability statement, no accession and no repository link, so GSE331261 is linked to the paper only through the matching title on OmicsDI. GEO pages (GSE331261, GSM9742819) returned a browser check / fetch-service rate limit on every try. Labels are cluster-level (pixels inherit the cluster name), no manual per-pixel review is described, and CARD showed mixed cell types in some pixels. No segmentation and no manually drawn regions. Whether the labels for this specific sample (E12_lung2) are in a deposited file needs a look at the GEO supplementary files. The quote was relayed by the fetch tool, check it against the paper before reuse.

Quote from https://pmc.ncbi.nlm.nih.gov/articles/PMC12697356/: "annotated according to canonical marker genes"
