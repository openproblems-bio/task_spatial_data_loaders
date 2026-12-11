# dc8g7zfZoCBV5LHn0000

sbt_hyperion, human, lymph node, 20,334 observations, 128 MB

Imaging Mass Cytometry dataset of lymph node tissue of patients undergoing curative-intent resection for non-small cell lung cancer (Patient18-5)

**Ground truth from the authors: could not tell.** No readable paper exists for this deposit and the Zenodo page does not say how segmentation was done or whether cell types or regions were annotated.

Checked by an AI agent on 9 December 2026, not by a person. Paper read: not accessible (https://zenodo.org/records/18265339).

## What the paper describes

Nothing.

## Where the files are

- steinbock pipeline output (contents not described on the page; by its name likely images, masks and per-cell tables): <https://zenodo.org/records/18265339/files/Steinbock_Result.zip?download=1>
- Authors' IMC analysis result object (contents not described on the page; may hold cell annotations): <https://zenodo.org/records/18265339/files/Xi_IMC_Analysis_Result.rds?download=1>
- README of the deposit (850 bytes, could not be read): <https://zenodo.org/records/18265339/files/README.txt?download=1>
- Raw IMC text exports: <https://zenodo.org/records/18265339/files/Raw_IMC_TXT.zip?download=1>

## Before you use it

The input DOI is the Zenodo deposit itself. It references Xi et al. 2026, 'Multimodal single-cell and spatial profiling ...', with no DOI, and no published article or preprint was found by search. The apparent source is a Boston University thesis (https://open.bu.edu/items/7eb29f45-8876-4e32-86ef-e444e2f43249) embargoed until 2028-06-15; only its abstract is readable (IMC on 36 lymph nodes from 11 patients; B cell follicle architecture and spatial niches analysed), with no methods. The README.txt could not be fetched (fetch-service rate limit, repeated tries). Reading the 850-byte README and inspecting Xi_IMC_Analysis_Result.rds (727 MB) would most likely settle whether named cell types exist; the segmentation is presumably steinbock (Mesmer or similar) output, which would be pipeline-made.
