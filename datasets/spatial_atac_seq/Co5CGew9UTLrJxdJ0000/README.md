# Co5CGew9UTLrJxdJ0000

spatial_atac_seq, mouse, brain, 2,500 observations, 114 MB

Spatial profiling of chromatin accessibility in mouse and human tissues, P21_brain [GSM6043256]

**Ground truth from the authors: no.** Labels in the paper come from unsupervised clustering plus automated label transfer, and the GEO sample has only a fragments file and a spatial folder.

Checked by an AI agent on 9 December 2026, not by a person. Paper read: full text (https://www.nature.com/articles/s41586-022-05094-1).

## What the paper describes

- **cell types** (pipeline or vendor): Unsupervised clustering of pixels, with cell identities added by integration/label transfer from scRNA-seq and scATAC-seq reference atlases. Where: Methods, data analysis / integration section.

## Where the files are

- Fragments file for P21 brain (20 um), no labels: <ftp://ftp.ncbi.nlm.nih.gov/geo/samples/GSM6043nnn/GSM6043256/suppl/GSM6043256_P21_brain_20um_fragments.tsv.gz>
- Spatial folder for P21 brain (image, positions), no labels: <ftp://ftp.ncbi.nlm.nih.gov/geo/samples/GSM6043nnn/GSM6043256/suppl/GSM6043256_P21_brain_spatial.tar.gz>
- GEO series landing page: <https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE171943>

## Before you use it

Paper was read through WebFetch (a stored copy, answered by a small model): the Methods were covered but the data availability statement was not returned, and the quote was relayed by that model, so check it against the page before reuse. On-tissue pixels were picked by hand from the microscope image (tissue mask, not cell segmentation). No nucleus segmentation is deposited. GEO series and sample records were read in GEO's text view (acc.cgi?...&form=text) because the HTML page returned a browser check to WebFetch.

Quote from https://www.nature.com/articles/s41586-022-05094-1: "Cell type identification and pseudo-scRNA-seq profiles were added through integration"
