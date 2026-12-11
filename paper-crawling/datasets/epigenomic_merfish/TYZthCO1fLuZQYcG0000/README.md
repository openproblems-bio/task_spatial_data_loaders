# TYZthCO1fLuZQYcG0000

epigenomic_merfish, mouse, cerebral cortex, 4,014 observations, 2 MB

Epigenomic MERFISH H3K27ac in mouse cortex, rep2

**Ground truth from the authors: yes.** The authors assigned cortical layers by hand and the per-cell layer ID for this replicate is in a downloadable cellinfo file on Zenodo.

Checked by an AI agent on 9 December 2026, not by a person. Paper read: full text (https://pmc.ncbi.nlm.nih.gov/articles/PMC9691621/).

## What the paper describes

- **spatial domains** (authors, manual): Cortical layer per cell: the authors identified the layers by hand by comparing the DAPI image with the Allen atlas, approximated the layer borders as concentric arcs and assigned each cell by its radial position. Where: Methods (STAR Methods, analysis of adult mouse cortex epigenomic MERFISH data, layer assignment); Figures 2B and 4B.
- **segmentation** (authors, computational): Nuclei were segmented by a watershed algorithm on the DAPI stain; no manual checking is described, and the deposit carries only a cell ID per decoded locus and cell centroids, not masks or outlines. Where: Methods (STAR Methods, image analysis / nuclei segmentation); Figure 4A shows the outlines.

## Where the files are

- Per-cell table for H3K27ac cortex replicate 2: cell ID, layer ID, cell centroid in global x and y (per the README): <https://zenodo.org/records/7075964/files/H3K27ac_cortex_rep2_cellinfo.xlsx?download=1>
- Decoded loci for H3K27ac cortex replicate 2: 3D position, barcode ID and cell ID of each spot (per the README): <https://zenodo.org/records/7075964/files/H3K27ac_cortex_rep2.xlsx?download=1>
- README describing every file of the deposit: <https://zenodo.org/records/7075964/files/README.txt?download=1>
- Zenodo landing page of the deposit (21 files): <https://zenodo.org/records/7075964>
- Analysis code named in the paper's data and code availability statement (not opened): <https://github.com/TianLuHarvard/Code>

## Before you use it

The ground truth is the cortical layer (spatial domain), NOT a segmentation: the current assumption 'author segmentation' is not backed by a file, since the deposit holds no masks or outlines (only cell IDs on spots and centroids), and the segmentation was an unchecked DAPI watershed. No cell types for this sample. Column names were not checked (data files not opened); the README's cellinfo entry has what looks like a copy-paste slip between H3K4me3 and H3K27ac, so check the headers. The quote was returned by the fetch tool's reader, not seen by me in raw page text; verify before reuse.

Quote from https://pmc.ncbi.nlm.nih.gov/articles/PMC9691621/: "manually identified by comparing the DAPI staining"
