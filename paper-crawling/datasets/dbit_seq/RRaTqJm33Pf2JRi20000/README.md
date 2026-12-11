# RRaTqJm33Pf2JRi20000

dbit_seq, mouse, pancreas, 1,214 observations, 2 MB

Spatial Transcriptomics Using Multiplexed Deterministic Barcoding in Tissue, Pancreas, mouse 1, replicate 1 [GSM6934374]

**Ground truth from the authors: could not tell.** The paper gives no annotation for the pancreas sections (they were dropped for low UMI/gene counts), but the GEO deposit page could not be opened, so per the brief the verdict stays 'could not tell'; from the paper alone it would be 'no'.

Checked by an AI agent on 9 December 2026, not by a person. Paper read: full text (https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10024691/).

## What the paper describes

Nothing.

## Where the files are

- GEO series with raw and preprocessed xDBiT data for all samples (file list could not be read): <https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE207843>
- xDBiT_toolbox repository: pipeline, analysis notebooks and figure source data of the paper (archived as Zenodo 10.5281/zenodo.7615402); no pancreas annotation file seen on the repo front page: <https://github.com/jwrth/xDBiT_toolbox>

## Before you use it

GEO pages (GSE207843, GSM6934374) returned a browser check / fetch-service rate limit on every try and the GEO FTP listing is blocked by robots.txt, so the file list is unverified. nature.com was not reachable; the PMC copy was read instead. Paper content: pancreas samples had low UMI and gene counts (authors blame RNase in acinar cells) and were left out of all downstream analysis. No cell or nucleus segmentation for any organ (DAPI used only for background removal and registration). Other organs in the same series have marker-based named Leiden clusters; kidney additionally has cell2location deconvolution and MEFISTO factors read as regions, none of that applies to pancreas. The quote was relayed by the fetch tool, check it against the paper before reuse.

Quote from https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10024691/: "excluded from further analysis"
