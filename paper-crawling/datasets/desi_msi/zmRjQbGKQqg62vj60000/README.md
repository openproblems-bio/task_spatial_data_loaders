# zmRjQbGKQqg62vj60000

desi_msi, human, esophagus, 2,976 observations, 2 MB

LNTO30_8M_4 (MTBLS385, DESI-MSI)

**Ground truth from the authors: likely.** The paper describes histopathologist-made, co-registered tissue-type annotations, but I found no file carrying them: the MetaboLights file list I could see (partially) holds only imzML/ibd pairs and one Info.xlsx.

Checked by an AI agent on 9 December 2026, not by a person. Paper read: full text (https://spiral.imperial.ac.uk/bitstreams/06e72611-e551-4bcd-b5d9-f859477fa685/download).

## What the paper describes

- **spatial domains** (authors, manual): Two specialist histopathologists (third as tie-breaker) assessed H&E and anti-cytokeratin AE1/AE3 IHC sections of the lymph nodes and marked metastasis locations on the digital histology images; tissue classes used for the co-registered DESI images are LN parenchyma, LN connective tissue, carbon deposits, fat, micro-/macro-metastases, metastases with chemotherapy response, and primary tumour. Where: Methods, 'Histopathological assessment: reference test' and 'Data processing for spatial prediction of metastases'.
- **other** (authors, computational): Per-pixel classifier output (LDA with recursive maximum margin criterion) labelling pixels healthy / metastasis / glass / outlier; this is a prediction, not ground truth. Where: Methods, 'Data processing for spatial prediction of metastases'.

## Where the files are

- MetaboLights study landing page (imzML/ibd pairs per section plus an Info.xlsx; file list only seen as a truncated search snippet from OmicsDI): <https://www.ebi.ac.uk/metabolights/MTBLS385>
- Accepted manuscript PDF (Imperial Spiral repository): <https://spiral.imperial.ac.uk/bitstreams/06e72611-e551-4bcd-b5d9-f859477fa685/download>

## Before you use it

Read the accepted manuscript, not the AACR version of record (doi.org was rate-limited by the fetch service). The MetaboLights page and API for MTBLS385 could not be fetched (fetch-service rate limit on ebi.ac.uk, several tries); file names come from a truncated OmicsDI search snippet, so I could not confirm that LNTO30_8M_4 is listed, nor what Info.xlsx contains (it may hold per-sample metadata such as metastasis status - worth opening). The paper has no data availability statement or accession; co-registration details are in supplementary methods I did not see. The quote was relayed by the fetch tool's summariser; check against the PDF. Annotations are likely image-level overlays held by the authors (Takats lab, Imperial), not deposited per-pixel labels.

Quote from https://spiral.imperial.ac.uk/bitstreams/06e72611-e551-4bcd-b5d9-f859477fa685/download: "mapped onto the digital images"
