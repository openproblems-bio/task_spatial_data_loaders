# 9aiizhq0gsXrUBrL0000

10x_visium, human, decidua basalis, 1,216 observations, 25 MB

Pla_HDBR9518710 (Visium Spatial Gene Expression V1; Spatial multiomics map of trophoblast development in early pregnancy)

**Ground truth from the authors: likely.** The paper describes author-made tissue regions and manually annotated microenvironments on the Visium sections, but I found no downloadable file that carries them for this sample.

Checked by an AI agent on 9 December 2026, not by a person. Paper read: full text (https://www.nature.com/articles/s41586-023-05869-0).

## What the paper describes

- **spatial domains** (authors, computational): SpatialDE2 tissue segmentation of Visium spots, with clusters assigned by the authors to three regions (placenta; decidua and villi tips; myometrium) after visual inspection, guided by uSMC and decidual stromal cell locations. Where: Methods, Visium analysis part (near 'Location of cell types in Visium data').
- **spatial domains** (authors, manual): Trophoblast microenvironments ME1-ME5 defined from manual histological annotation of the tissue sections. Where: Results (trophoblast microenvironments); no Methods subsection with annotator or tool found.
- **cell types** (authors, computational): Per-spot cell state abundances from cell2location, with donor P13 snRNA-seq as reference. Where: Methods, section 'Location of cell types in Visium data'.

## Where the files are

- CELLxGENE h5ad for Visium section Pla_HDBR9518710, with cell_type per spot (no region column seen in the metadata): <https://datasets.cellxgene.cziscience.com/cb243037-4550-4fa4-91f6-f1f93af6d880.h5ad>
- ArrayExpress deposit of the Visium data (page could not be opened): <https://www.ebi.ac.uk/biostudies/arrayexpress/studies/E-MTAB-12698>
- Authors' code repository (analysis notebooks; may contain region/microenvironment assignments, not opened): <https://github.com/ventolab/MFI>
- Authors' web portal for the maternal-fetal interface atlas (not opened): <https://www.reproductivecellatlas.org/mfi.html>
- BioImage Archive image datasets of the study (not opened): <https://www.ebi.ac.uk/biostudies/bioimages/studies/S-BIAD615>

## Label columns already in the SpatialData-DB table

`cell_type_ontology_term_id, cell_type`: cell_type (e.g. extravillous trophoblast, syncytiotrophoblast cell, uterine smooth muscle cell, stromal cell, unknown) fits a per-spot summary of the cell2location mapping, i.e. computational cell types; it is not the region or microenvironment annotation the paper describes.

## Before you use it

The ArrayExpress page E-MTAB-12698 could not be opened (fetch service rate limit), so its file list is unchecked. I could not confirm that this section (Pla_HDBR9518710) is among the ones with SpatialDE2 regions or ME1-ME5 annotation. The last part of the Nature page (after character 200000, mostly references/extended data) was not read. Region and microenvironment labels would have to be looked for in the ventolab/MFI repository or requested from the authors. CELLxGENE h5ad has 4992 spots versus n_obs 1216 in the input.

Quote from https://www.nature.com/articles/s41586-023-05869-0: "was done upon visual inspection"
