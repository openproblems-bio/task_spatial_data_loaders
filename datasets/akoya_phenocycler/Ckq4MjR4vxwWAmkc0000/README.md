# Ckq4MjR4vxwWAmkc0000

akoya_phenocycler, mouse, brain, 127,232 observations, 727 MB

Spatial dynamics of mammalian brain development and neuroinflammation by multimodal tri-omics mapping (Codex_P2_S1)

**Ground truth from the authors: likely.** The paper describes Cellpose segmentation and manually named clusters for the CODEX data, but the Zenodo deposit holds only raw images and a code zip, no masks or labels.

Checked by an AI agent on 9 December 2026, not by a person. Paper read: full text (https://pmc.ncbi.nlm.nih.gov/articles/PMC11291146).

## What the paper describes

- **segmentation** (authors, computational): Whole-cell segmentation of the CODEX images with Cellpose (cyto model), run by the authors; no manual correction described. Where: Methods, CODEX data analysis (bioRxiv preprint version).
- **cell types** (authors, manual): Seurat clusters of per-cell protein intensities (arcsinh, RPCA integration, resolution 0.4) named by hand from marker expression, with cell types and regions assigned using the Allen Brain Atlas as reference. Where: Methods, CODEX data analysis (bioRxiv preprint version).

## Where the files are

- Raw CODEX image of this sample (595 MB); no masks or labels: <https://zenodo.org/records/17121652/files/Codex_P2_S1.qptiff?download=1>
- Zenodo record: 18 CODEX images (.qptiff/.tif), LPC5_saggital.tif and a zip of the code repository; no segmentation or annotation files listed: <https://zenodo.org/records/17121652>
- Analysis code repository linked from the Zenodo record and the paper (not opened): <https://github.com/di-0579/spatial_tri-omics>
- Authors' data browser for the study: <https://spatial-omics.yale.edu/>

## Before you use it

The input DOI is the Zenodo record itself; the paper is Zhang et al., Nature 2025 (10.1038/s41586-025-09663-y, PMID 41193846), whose page did not load, so methods were read from the bioRxiv preprint on PMC (10.1101/2024.07.28.605493) and may differ from the published version. The preprint's data availability names GEO/EGA without accessions and does not mention the CODEX deposit. Contents of spatial_tri-omics-v0.2.0.zip (300 kB, code release) and the GitHub repository could not be checked (fetch service rate limit, twice); they are too small to hold masks but could hold annotation tables. Whether P2_S1 specifically was segmented and annotated is not stated. The quote came through the fetch tool's reading of the page, check the wording before reuse.

Quote from https://pmc.ncbi.nlm.nih.gov/articles/PMC11291146: "manually annotated based on their highly expressed markers"
