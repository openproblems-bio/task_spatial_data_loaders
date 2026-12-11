# c8PTWfIe5ohyWGD50000

spatial_cite_seq, human, spleen, 2,494 observations, 2 MB

High-plex protein and whole transcriptome co-mapping at cellular resolution with spatial CITE-seq, Human_spleen [GSM6578063]

**Ground truth from the authors: could not tell.** The paper gives no author ground truth for human spleen, but the GEO deposit could not be opened, so the file list is unchecked.

Checked by an AI agent on 9 December 2026, not by a person. Paper read: full text (https://pmc.ncbi.nlm.nih.gov/articles/PMC10567548).

## What the paper describes

- **other** (authors, computational): For human spleen the paper shows only unsupervised clustering of the 25 um pixels on protein and on RNA (Extended Data Fig. 5a), with no cluster names, no cell types, no region annotation and no segmentation. Where: Main text (one sentence on spleen and thymus) and legend of Extended Data Fig. 5.

## Where the files are

- GEO series named in the data availability statement (page could not be read, file list unknown): <https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE213264>
- R scripts of the paper, named in the code availability statement (not opened, fetch was rate limited): <https://github.com/edicliuyang/Hiplex_proteome>
- High-resolution microscope images, figshare DOI 10.6084/m9.figshare.20723680 named in the data availability statement (not opened; URL built from the DOI): <https://doi.org/10.6084/m9.figshare.20723680>

## Before you use it

Leans strongly to 'no': named clusters in the paper belong to human tonsil and mouse spleen, not human spleen. GEO pages (GSE213264, GSM6578063) returned only a browser-check page to the fetch service, twice; a person should look at the GSM supplementary files once to confirm there is no label file. Pixels are a microfluidic grid, so no segmentation exists by design. The quote was returned by the fetch tool's reader, not seen by me in raw page text.

Quote from https://pmc.ncbi.nlm.nih.gov/articles/PMC10567548: "spatial clustering (based protein) and spatial clustering (based on RNA)"
