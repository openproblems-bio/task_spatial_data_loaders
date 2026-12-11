# vVWAK4Ji1A5Fpg360000

merfish, mouse, hypothalamus, 4,559 observations, 2 MB

Murine hypothalamus MERFISH in health and sickness states, MERFISH_PICm03-02 section 13 (PIC)

**Ground truth from the authors: yes.** The Zenodo h5ad carries a per-cell cellType label from the authors, but it comes from label transfer, so whether it counts as 'made or checked by people' needs a human decision.

Checked by an AI agent on 9 December 2026, not by a person. Paper read: full text (https://www.biorxiv.org/content/10.64898/2025.12.06.692770v1.full).

## What the paper describes

- **cell types** (authors, computational): Per-cell cell type labels assigned by label transfer from the same lab's earlier hypothalamus annotations, plus deep-learning integration with the Allen Brain Atlas and a P65 hypothalamus snRNA-seq atlas; no manual checking is described in the text I could read. Where: Results (MERFISH section); the HTML full text has no Methods section.

## Where the files are

- Zip with merfish_adata.h5ad (AnnData, all sections); obs has a per-cell cellType column, centroids x/y/z, section, batch, condition, ignoreCell: <https://zenodo.org/records/18011834>
- Same file, direct download built from the usual Zenodo pattern (3.9 GB, md5 f7d3ccf0459c91b014210b6e92567951): <https://zenodo.org/records/18011834/files/merfish_adata.zip?download=1>
- Authors' MERFISH processing code (may show how segmentation and label transfer were run; not opened): <https://github.com/Dulac-Lab/Brain-immune-interactions>

## Label columns already in the SpatialData-DB table

`celltype`: The Zenodo description lists an obs column 'cellType', which fits the SpatialData-DB column 'celltype' (case differs) and the label-transfer cell types described in the paper.

## Before you use it

Weak 'yes': labels are label-transferred (automated) from the lab's own earlier annotations; I found no statement of manual curation. The bioRxiv HTML had no Methods section (ends at 'Supporting information'), so segmentation method is unknown and the DB's 'vendor' segmentation source could not be checked. No segmentation masks/boundaries and no brain-region labels are in the deposit description (centroids only). The paper's data statement points to a Dryad link marked not-for-publication, not to Zenodo, and the Zenodo page links no paper; the match rests on the description. The doi.org link itself could not be fetched; the bioRxiv URL was built from the DOI. An 'ignoreCell' flag exists and should probably be applied.
