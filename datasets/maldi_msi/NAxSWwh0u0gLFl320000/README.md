# NAxSWwh0u0gLFl320000

maldi_msi, mouse, brain, 1,701 observations, 6 MB

test_POS (MTBLS487, MALDI-MSI)

**Ground truth from the authors: no.** This is a software paper (massPix) whose test data is a raw mouse cerebellum MSI scan; regions are only shown via an H&E figure and unsupervised PCA/k-means, with no author-made pixel labels deposited.

Checked by an AI agent on 9 December 2026, not by a person. Paper read: full text (https://link.springer.com/article/10.1007/s11306-017-1252-5).

## What the paper describes

Nothing.

## Where the files are

- MetaboLights study with the massPix test data (test_POS.imzML + .ibd, mouse cerebellum, positive mode); raw spectra only: <https://www.ebi.ac.uk/metabolights/MTBLS487>
- massPix R package repo; README describes test_POS as two files (imzML + ibd) and outputs such as k-means Cluster.csv, no region labels: <https://github.com/hallz/massPix>

## Before you use it

Tissue is cerebellum specifically (input says brain). The paper names three cerebellar regions (white matter, granular layer, molecular layer) from an adjacent H&E section in Fig. 2a, but only as a visual comparison to k-means clusters. The MetaboLights page itself did not render (JavaScript app) and the MetaboLights API was rate-limited by the fetch service, so the file list was not seen directly; deposit contents are taken from the paper and the GitHub README (read via raw.githubusercontent.com/hallz/massPix/master/README.md). Quote was relayed by the fetch tool.

Quote from https://link.springer.com/article/10.1007/s11306-017-1252-5: "15 micron tissue sections of wild type mouse cerebellum"
