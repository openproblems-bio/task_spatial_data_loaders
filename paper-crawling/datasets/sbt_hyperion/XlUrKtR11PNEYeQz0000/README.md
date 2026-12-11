# XlUrKtR11PNEYeQz0000

sbt_hyperion, human, kidney, 1,571 observations, 19 MB

Raw imaging mass cytometry data of human kidney biopsies with acute interstitial nephritis, acute tubular injury, and reference tissue, Discovery cohort Batch19, L114 kidney (reference)

**Ground truth from the authors: yes.** Author-named per-cell IMC cell types for the discovery cohort are downloadable from Zenodo, and the paper states the matching segmentation masks are in S-BIAD3694.

Checked by an AI agent on 9 December 2026, not by a person. Paper read: full text (https://www.nature.com/articles/s41467-026-77210-y).

## What the paper describes

- **cell types** (authors, computational): Per-cell IMC labels (about 50 detailed populations condensed to 18 core plus 2 mixed) from RPhenoGraph clustering and subclustering, named by the authors and checked against marker expression and position in the tissue. Where: Methods, IMC cell phenotyping; Supplementary Table 4.
- **segmentation** (authors, computational): Cell masks from Mesmer run through steinbock with kidney-tuned parameters and a 1 um expansion, benchmarked on 15 samples (mean F1 0.838); not manually drawn or corrected. Where: Methods, IMC segmentation; Supplementary Table 8.
- **other** (authors, manual): Sample-level pathology only: three renal pathologists adjudicated AIN/ATI diagnosis and a pathologist scored reference biopsies; cortex and medulla were ablated as separate, morphologically defined ROIs (no within-image region masks described). Where: Methods, cohort and pathology adjudication.

## Where the files are

- SpatialExperiment of the Yale discovery IMC cohort (65 patients, ~1.33 M cells) with cell type columns manuscript_label, manuscript_core_label, core_annotations, simplified_annotations: <https://zenodo.org/records/21793755/files/imc_yale_discovery_for_deposit.rds?download=1>
- Per-patient de-identified clinical metadata for the IMC cohorts: <https://zenodo.org/records/21793755/files/imc_clinical_metadata_for_deposit.csv?download=1>
- BioImage Archive study: per the paper, discovery-cohort multichannel images, segmentation masks and single-cell intensities (validation cohort: raw Hyperion text exports): <https://www.ebi.ac.uk/biostudies/bioimages/studies/S-BIAD3694>
- Analysis code (IMC and Xenium workflows); README documents the deposited objects and annotation columns: <https://github.com/megleila/AIN-spatial-analysis>

## Before you use it

The BioImage Archive page S-BIAD3694 could not be opened (fetch-service rate limit, two tries), so its file list is unverified; what it holds is taken from the paper's data availability statement. The paper cites Zenodo DOI 10.5281/zenodo.19899468, which resolved to record 21793755 (v2). Not checked: how Batch19/L114 maps to the de-identified patient IDs in the Zenodo object, and whether cell IDs there match the mask object IDs in BIA. Segmentation is tuned Mesmer output, not manual; cell types are cluster-based with author naming, no manual gating. The discovery .rds is 1.1 GB for the whole cohort, not per sample.

Quote from https://www.nature.com/articles/s41467-026-77210-y: "validated through marker expression patterns and spatial localization"
