# gDBpq5rITUNGchr50000

stomics_stereo_seq, mouse, brain, 65,992 observations, 56 MB

In vivo Spatial Perturb-Seq in the mouse brain: Mouse 3 (brain coronal hemisphere, WT, Injected)

**Ground truth from the authors: likely.** The authors named cell types by hand from cluster markers, but I found no deposited file with these labels; the GEO deposit appears to be GEF files only.

Checked by an AI agent on 9 December 2026, not by a person. Paper read: full text (https://pmc.ncbi.nlm.nih.gov/articles/PMC13035813/).

## What the paper describes

- **cell types** (authors, manual): Coarse brain cell types (neurons, oligodendrocytes, astrocytes, microglia, endothelial, choroid plexus, RBC) assigned by the authors to Seurat clusters from cluster marker genes plus canonical markers. Where: Methods, Stereo-seq data processing; Fig. 1c,g.
- **segmentation** (pipeline or vendor): Cell segmentation with DeepCell on the nuclear (ssDNA) stain image in the Stereo-seq workflow; no manual check or correction is described. Where: Methods, Stereo-seq data processing.
- **spatial domains** (authors, computational): BANKSY clusters (lambda 0.2) per chip, of which the authors picked the clusters corresponding to hippocampal CA1, CA3 and dentate gyrus neurons; no anatomical delineation by hand. Where: Methods, BANKSY clustering; Fig. 1i,j.

## Where the files are

- GEO series with raw and processed Stereo-seq data (per paper); file list could not be read (NCBI served a browser check to the fetch tool): <https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE274447>
- GEO supplementary archive; a third-party loader describes it as a tar of GEF files with no other supplementary files (URL built from the GEO pattern, not seen on GEO): <https://ftp.ncbi.nlm.nih.gov/geo/series/GSE274nnn/GSE274447/suppl/GSE274447_RAW.tar>
- Authors' R package and analysis code (Seurat-based); no annotated objects or label tables mentioned in the README; also archived at Zenodo DOI 10.5281/zenodo.17959756: <https://github.com/kimberle9/spatialperturbseq>

## Label columns already in the SpatialData-DB table

`cellTypeID`: Probably not: the paper's labels were made in Seurat after clustering, while cellTypeID is to my knowledge a default field of the cellbin GEF format, so it is unlikely to carry the authors' cell types; check in the file.

## Before you use it

GEO page (GSE274447 / GSM9659884) could not be read: NCBI returned a reCAPTCHA browser check to the fetch tool. That the deposit is a tar of GEF files with no extra tables comes from a third-party package page (spatialperturb.readthedocs.io) and from another paper that read the GEFs, not from GEO itself. nature.com could not be fetched; the paper was read on PMC (first ~100k of ~118k characters, which included methods and the data/code availability). Cell type labels are coarse (major classes only). The contents of the repo's inst/extdata folder and of the Source Data xlsx (31 KB, too small for per-cell labels) were not inspected.
