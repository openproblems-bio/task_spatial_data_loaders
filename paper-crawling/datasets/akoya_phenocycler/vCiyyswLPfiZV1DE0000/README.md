# vCiyyswLPfiZV1DE0000

akoya_phenocycler, human, lymph node, 8,856 observations, 73 MB

Spatial profiling of reactive lymph nodes and various B cell Non-Hodgkins lymphomas (BNHL), TMA core LN_2_1

**Ground truth from the authors: likely.** Paper and deposit description give author-run Cellpose segmentation, threshold-based cell types with manual threshold checks and named neighborhoods, but I could not open the file list to confirm that the LN_2_1 zarr holds these layers.

Checked by an AI agent on 9 December 2026, not by a person. Paper read: full text (https://www.huber.embl.de/pub/pdf/MeyerBender-biorxiv-2025.pdf).

## What the paper describes

- **segmentation** (authors, computational): Cell masks for the TMA cores from Cellpose (cyto3) on the DAPI channel, filtered by area (50-300 px) and expanded by 2 px; run by the authors, no manual correction described. Where: Methods (segmentation of TMAs); repeated in the BioImage Archive study description.
- **cell types** (authors, computational): Major cell types from per-marker quantile thresholds and highest-marker assignment, with the thresholds checked by eye against the images and adjusted by the authors (Sup. Table 3). Where: Methods (cell type prediction / thresholding); BioImage Archive study description.
- **spatial domains** (authors, computational): Cellular neighborhoods from cell type composition within a 25 um radius, k-means with k=7, clusters named manually by the authors. Where: Methods (neighborhood analysis); BioImage Archive study description.

## Where the files are

- BioImage Archive study S-BIAD2100: Phenocycler images of TMAs and whole slides stored as zarr (xarray / spatialproteomics objects); file list not inspected: <https://www.ebi.ac.uk/biostudies/BioImages/studies/S-BIAD2100>
- Study metadata via BioStudies API (names the file list spatialproteomics_biostudies_filelist_3.json): <https://www.ebi.ac.uk/biostudies/api/v1/studies/S-BIAD2100>
- File list of the study (not opened: fetch service rate limit, twice): <https://www.ebi.ac.uk/biostudies/files/S-BIAD2100/spatialproteomics_biostudies_filelist_3.json>
- spatialproteomics code (analysis toolbox the zarr objects are made with): <https://github.com/sagar87/spatialproteomics>

## Before you use it

Paper read as the PDF copy on the Huber group site (bioRxiv DOI page did not load); the quote came through the fetch tool's reading of that PDF, check the wording before reuse. The rendered BioStudies page showed only 'Loading...', so study details come from the BioStudies API JSON (URL built by pattern). File list could not be opened (rate limit of the fetch service, not the site), so per-core contents of the zarr (segmentation, cell type labels, neighborhoods) are unconfirmed; spatialproteomics objects normally carry segmentation and labels and the input already records a depositor segmentation with 8856 cells. The paper PDF has no data availability statement naming the accession; the link runs from the deposit to the paper. Segmentation is plain Cellpose output, cell types are gating-style thresholds, not manual per-cell labels. Paper is a software preprint, data from 132 patients.

Quote from https://www.huber.embl.de/pub/pdf/MeyerBender-biorxiv-2025.pdf: "manually cross-checked the images with the cell type predictions"
