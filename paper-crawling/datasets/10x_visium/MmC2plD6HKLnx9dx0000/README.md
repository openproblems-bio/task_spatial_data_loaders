# MmC2plD6HKLnx9dx0000

10x_visium, human, inguinal part of abdomen, 1,310 observations, 20 MB

Visium spatial - body_inguinal_A_a (Visium Spatial Gene Expression V1; Multi-scale spatial mapping of cell populations across anatomical sites in healthy human skin and basal cell carcinoma)

**Ground truth from the authors: no.** The only spot-level labels described are cell2location deconvolution output; the main text and the CELLxGENE record show no manual cell type, segmentation or region annotation for the Visium sections.

Checked by an AI agent on 9 December 2026, not by a person. Paper read: full text (https://pmc.ncbi.nlm.nih.gov/articles/PMC10786309).

## What the paper describes

- **cell types** (authors, computational): Per-spot cell type composition estimated with cell2location, using the authors' annotated scRNA-seq as reference; no manual annotation of Visium spots or regions is described in the main text. Where: Results, section 'Mapping of Skin Cell Populations Using Global ST and Targeted ISS' (method details are in the SI Appendix, not read).

## Where the files are

- CELLxGENE h5ad for this Visium section (body_inguinal_A_a), with cell_type per spot: <https://datasets.cellxgene.cziscience.com/535fbf7c-ed43-48d7-8c93-f9c4ebabf34e.h5ad>
- Authors' Spatial Skin Atlas portal: per-sample Visium h5ad downloads and viewer with cell2location predictions: <https://spatial-skin-atlas.cellgeni.sanger.ac.uk>
- Portal h5ad for sample body_inguinal1a (WSSKNKCLsp10446623), probably the same section; contents not confirmed: <https://cellgeni.cog.sanger.ac.uk/spatial-skin-atlas/download/WSSKNKCLsp10446623.h5ad>
- ArrayExpress deposit of raw and processed Visium data (page could not be opened): <https://www.ebi.ac.uk/biostudies/arrayexpress/studies/E-MTAB-13084>

## Label columns already in the SpatialData-DB table

`cell_type_ontology_term_id, cell_type`: cell_type holds 8 broad labels (e.g. fibroblast, basal cell of epidermis, pericyte, unknown) that fit a per-spot summary of the cell2location result, i.e. computational, not manual; how one label per spot was chosen is not stated in what I read.

## Before you use it

SI Appendix (detailed methods) was not read, and the ArrayExpress page E-MTAB-13084 could not be opened (fetch service rate limit), so a manual annotation file hidden there cannot be fully excluded. The match body_inguinal_A_a = portal sample body_inguinal1a (WSSKNKCLsp10446623) is my guess from the names. CELLxGENE h5ad has 4992 spots (all spots, in-tissue and not) versus n_obs 1310 in the input. The doi.org link to PNAS failed, so the PMC copy was read.

Quote from https://pmc.ncbi.nlm.nih.gov/articles/PMC10786309: "a published algorithm, cell2location"
