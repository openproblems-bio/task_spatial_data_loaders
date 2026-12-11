# cRsFPkqWN4WlnQsG0000

vizgen_merscope, human, pancreas, 5,690 observations, 2 MB

MERFISH spatial transcriptomic profiling of extracellular matrix and vascular-associated populations in the adult human pancreas: RHIP156 (Adult human pancreas FFPE tissue, non-diabetic)

**Ground truth from the authors: likely.** The preprint describes author-named cell types and hand-drawn islet outlines and says annotated AnnData objects are in GEO and GitHub, but neither file list could be opened to confirm the file.

Checked by an AI agent on 9 December 2026, not by a person. Paper read: full text (https://www.biorxiv.org/content/10.64898/2026.06.30.733275v1.full).

## What the paper describes

- **cell types** (authors, computational): Cells got broad labels (endocrine, exocrine, vascular, stromal, immune; endocrine via transferred labels), then mesenchymal and endothelial cells were re-clustered with Leiden and the clusters were named by the authors from the top marker genes. Where: Methods, MERFISH cell type annotation / reclustering of mesenchymal and endothelial cells.
- **spatial domains** (authors, manual): Islet boundaries were outlined by hand in MERSCOPE Visualizer using four criteria (endocrine transcripts, DAPI, endocrine-labelled cells, at least three endocrine cells); 2,387 ND and 1,311 T2D islets. Where: Methods, manual islet annotation; geometries cited as supplementary tables (Methods say S8-S9, Results say S7).
- **segmentation** (pipeline or vendor): Cell segmentation with Cellpose v2.0 inside the MERSCOPE analysis workflow on nuclear and membrane stains; no manual correction described. Where: Methods, MERFISH image processing / segmentation.

## Where the files are

- GEO series; the paper says processed AnnData objects and cell-type annotations are in this submission (file list not seen): <https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE333737>
- GitHub repo named in the data availability statement for AnnData objects, annotations, gene panel and notebooks (repo page not opened): <https://github.com/lkim29meneses/Merscope_HumanPancreas_NBs>
- GEO supplementary file folder for the series (built from the GEO path pattern, not opened): <https://ftp.ncbi.nlm.nih.gov/geo/series/GSE333nnn/GSE333737/suppl/>

## Label columns already in the SpatialData-DB table

`merged_cell_type, specific_cell_type, merged_cell_type_refined, cell_type_final`: Plausible but not confirmed: the paper describes a broad labelling step plus a refined reclustering step, which fits merged/specific/refined/final columns, but the preprint text does not use these column names.

## Before you use it

GEO pages (GSE333737, GSM9771971) returned a fetch rate limit and then a browser check, GEO FTP is blocked by robots, and GitHub was rate limited by the fetch service; so the deposit file list is unverified. Paper was read through a summarising fetch tool, so no verbatim quote is given. Broad endocrine labels come from label transfer (computational); only the vascular/stromal subtypes are marker-named by the authors. Islet outlines are supplementary tables of the preprint, not confirmed in GEO. Segmentation is pipeline Cellpose and does not count. Check that the sample RHIP156 has islet outlines.
