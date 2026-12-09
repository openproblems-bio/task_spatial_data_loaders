# qiNYqWzFkvOOrbYT0000

akoya_phenocycler, human, bone marrow, 95,273 observations, 1,045 MB

Acute Myeloid Leukemia (AML) and Negative Staging Marrow (NSM) CODEX Images, AML2_183_Scan1

**Ground truth from the authors: yes.** The authors deposited a Mesmer segmentation mask for exactly this sample plus a Seurat object with per-cell labels and manually named neighborhoods, both downloadable from the same figshare collection.

Checked by an AI agent on 9 December 2026, not by a person. Paper read: full text (https://pmc.ncbi.nlm.nih.gov/articles/PMC10979999).

## What the paper describes

- **segmentation** (authors, computational): Whole-cell masks from Mesmer with DAPI as nuclear channel and a merged CD45 + Vimentin + NaK-ATPase membrane channel; run by the authors, no manual correction described. Where: Methods, CODEX cell segmentation; figshare record 25127579 description.
- **cell types** (authors, computational): AML/NSM cells got their labels by RPCA label transfer (Seurat v4) from the manually annotated normal bone marrow atlas, not by manual annotation; NPM1-mutant blasts were called with a QuPath classifier. Where: Methods, reference mapping of AML and NSM CODEX samples; figshare record 25127657 description.
- **spatial domains** (authors, computational): Cellular neighborhoods from k-means on nearest-neighbor cell type windows, computed separately for AML diagnostic, post-therapy and NSM samples and named manually. Where: Methods, neighborhood analysis; figshare record 25127657 description.

## Where the files are

- Mesmer whole-cell segmentation mask for this sample: <https://ndownloader.figshare.com/files/44360006>
- Seurat object of all AML/NSM cells with reference-mapped cell labels and neighborhood annotations in metadata (226 MB): <https://ndownloader.figshare.com/files/44363981>
- Raw CODEX image of this sample: <https://ndownloader.figshare.com/files/44359775>
- Marker list for the 54-plex panel: <https://ndownloader.figshare.com/files/44359796>
- Figshare+ record with the AML/NSM segmentation masks (8 files): <https://plus.figshare.com/articles/dataset/Acute_Myeloid_Leukemia_AML_and_Negative_Staging_Marrow_NSM_CODEX_Segmentation_Masks/25127579>
- Figshare+ record with the processed Seurat objects (NBM atlas, AML/NSM reference map, manual MSC object): <https://plus.figshare.com/articles/dataset/Processed_CODEX_Data_Seurat_Objects_/25127657>
- Figshare+ collection for the paper (7 records, incl. H&E images of the same samples): <https://doi.org/10.25452/figshare.plus.c.7174914>

## Before you use it

The 'yes' rests on the author-run segmentation and the manually named neighborhoods. Cell type labels for the AML/NSM samples are NOT manual: they are label transfer from the normal bone marrow atlas (which is manually annotated; that atlas is a separate set of samples, figshare 25122311 / 25127495 / Normal_Bone_Marrow_CODEX_Atlas_Seurat_v2.rds), so they are weak as cell type ground truth. Segmentation is unedited Mesmer output. The Cell article page was not read (redirect to Elsevier, not followed); methods come from the bioRxiv preprint on PMC (10.1101/2024.03.14.585083), which lists HuBMAP rather than figshare for CODEX data, so the figshare link to the paper comes from the collection title only. The Seurat object covers all 8 samples and must be subset to AML2_183; column names and the mapping of Seurat cell IDs to mask label IDs were not checked. File lists were read through the figshare API (api.figshare.com/v2/articles/<id>). The quote came through the fetch tool's reading of the page, check the wording before reuse.

Quote from https://pmc.ncbi.nlm.nih.gov/articles/PMC10979999: "automated label transfer using RPCA in Seurat v4"
