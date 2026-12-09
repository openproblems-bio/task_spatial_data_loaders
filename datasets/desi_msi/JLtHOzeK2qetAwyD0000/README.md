# JLtHOzeK2qetAwyD0000

desi_msi, human, pancreas, 11,009 observations, 9 MB

T2-pos (MTBLS12204, DESI-MSI)

**Ground truth from the authors: could not tell.** The linked paper is a review with no methods or data statement for this dataset, and the deposit metadata describes H&E and a pathologist-chosen Visium area but no region annotation of the MSI pixels; I could not see the file list.

Checked by an AI agent on 9 December 2026, not by a person. Paper read: full text (https://link.springer.com/10.1038/s41419-024-06930-0).

## What the paper describes

Nothing.

## Where the files are

- MetaboLights study landing page (AFADESI-MSI, positive and negative mode assays): <https://www.ebi.ac.uk/metabolights/MTBLS12204>
- MetaboLights study metadata as JSON (protocols, publication, assay sheet names) - the page I actually read: <https://www.ebi.ac.uk/metabolights/ws/studies/MTBLS12204>
- FTP folder of the study, as named in the study metadata (not opened): <ftp://ftp.ebi.ac.uk/pub/databases/metabolights/studies/public/MTBLS12204>

## Before you use it

Paper/dataset mismatch: DOI 10.1038/s41419-024-06930-0 is a review article (Wu et al., Cell Death Dis 2024, 'Emerging mechanisms and promising approaches in pancreatic cancer metabolism'); it never mentions DESI, MSI or MTBLS12204 in the parts I read (first 100k characters plus references and back matter; the middle ~200k characters were not read). MetaboLights reuses the review's title and abstract as study description, so the real primary paper is unknown. From the MetaboLights protocols: PDAC frozen sections, AFADESI-MSI on Q-Exactive, adjacent H&E sections scanned at 0.25 um/pixel, a pathologist picked a 6.5 x 6.5 mm area for 10x Visium, and OPLS-DA compared 'tissue regions' without saying how regions were defined. So adjacent-section H&E and a matched Visium dataset may exist, but no author annotation file is described. The file list was not enumerated in the API response and the web page was rate-limited by the fetch service. Disease should probably be pancreatic ductal adenocarcinoma, not 'unknown'.
