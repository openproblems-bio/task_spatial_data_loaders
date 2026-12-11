# uiSagi0zmkO3Nzmd0000

10x_visium, human, outflow tract myocardium, 1,983 observations, 23 MB

Human 12W heart D1 (Visium Spatial Gene Expression V1; A cell atlas of the developing human outflow tract of the heart and its adult aortic valve derivatives)

**Ground truth from the authors: likely.** The h5ad carries named per-spot labels and the authors say they checked spot assignments with markers and H&E, but the labels come from clustering/cell2location and I could not confirm what the 'annotation' column holds or that it was curated by hand.

Checked by an AI agent on 9 December 2026, not by a person. Paper read: full text (https://www.biorxiv.org/content/10.1101/2023.04.05.535627.full.pdf).

## What the paper describes

- **cell types** (authors, computational): Spots were Leiden-clustered and deconvolved with cell2location against the authors' snRNA-seq reference, giving broad classes (cardiac, endothelial, mesenchymal, neural, immune) that the authors checked against marker genes and H&E. Where: Materials and methods, section 'Spatial Transcriptomics'.

## Where the files are

- CELLxGENE h5ad for Visium section 'Human 12W heart D1', with annotation and cell_type per spot: <https://datasets.cellxgene.cziscience.com/5ee78aea-0712-455d-a70f-e0f19b90c25e.h5ad>
- CELLxGENE collection landing page (links to ArrayExpress raw data E-MTAB-13456, E-MTAB-13447, E-MTAB-13453, E-MTAB-13461): <https://cellxgene.cziscience.com/collections/5d2077ea-7b49-45c8-b4cb-64790b698591>
- Authors' spatial transcriptomics viewer app (not opened): <https://spatialtranscriptomics-uom.bmh.manchester.ac.uk/>

## Label columns already in the SpatialData-DB table

`annotation, cell_type_ontology_term_id, cell_type`: cell_type (cardiac muscle cell, cardiac mesenchymal cell, endothelial cell, neural cell, hematopoietic cell, unknown) matches the five broad classes in the paper; the content of 'annotation' was not visible to me and is probably the authors' original label behind cell_type.

## Before you use it

The eLife pages (reviewed preprint v1 and version of record) were blocked by a JavaScript challenge, so I read the bioRxiv full text of the same paper; wording may differ from eLife v1. Labels are very coarse (5 classes) and are deconvolution/cluster derived, so under a strict reading of 'automated output does not count' this is a 'no' - a person should look at the 'annotation' column before accepting. Which ArrayExpress accession holds the Visium data was not checked (accessions are in the paper's Table S1; EBI pages were rate limited). CELLxGENE h5ad has 4992 spots versus n_obs 1983 in the input.

Quote from https://www.biorxiv.org/content/10.1101/2023.04.05.535627.full.pdf: "cell2location (v. 0.1.3) was used to deconvolute the spots"
