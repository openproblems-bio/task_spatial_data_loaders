# Paper check: does this dataset have ground truth from its authors?

You get a JSON file with 1 to 3 spatial omics datasets of one technology. For EACH dataset, read its paper and its
data deposit, and write one JSON file with what you found. Work on every dataset in your input file.

## Why

Open Problems only accepts a benchmark dataset if it has at least one of these FROM THE AUTHORS:
- cell types (per cell, spot or bin)
- a cell or nucleus segmentation (masks or outlines; circles do not count)
- spatial domains / region annotations (e.g. pathologist annotations, tissue layers)
"From the authors" means made or checked by people. Output of an automated pipeline or the instrument
(e.g. Xenium onboard segmentation, unsupervised Leiden clusters with no names) does not count.

## Input fields

- `doi`, `pmid`: the paper. `dataset_url`, `study_id`, `canonical_key`: the deposit (GEO, Zenodo, CELLxGENE, BioImage Archive, ...).
- `label_columns`: column names already found in the dataset's table in SpatialData-DB that look like labels (may be null).
- `ground_truth`: what we assumed so far from metadata alone.

## What to do per dataset

1. Open the paper (https://doi.org/<doi>; if paywalled try PubMed Central via the pmid, or bioRxiv). Read the methods
   and the data/code availability statement.
2. Open the deposit page (dataset_url, or build the obvious landing page from study_id, e.g. GEO accession page,
   zenodo.org/records/<id>, cellxgene collection). Look at the file list.
3. Decide: is there ground truth from the authors FOR THIS DATASET'S SAMPLE AND TECHNOLOGY, and where can the files be downloaded?
   If `label_columns` is set, say whether those columns match what the paper describes.
4. Write the JSON file.

## Hard rules

- Never invent anything. If you could not open the paper or the deposit, say so in `paper_read` / `notes` and set verdict "could not tell".
- Only list a URL you actually saw on a page you fetched (`"url_seen": true`). If you built a URL from a known pattern
  (e.g. a GEO supplementary file path), set `"url_seen": false`.
- At most ONE verbatim quote per dataset (`evidence_quote`), at most 12 words, copied exactly. Everything else in your own words.
- Do not download data files. Do not run code. Only read web pages and write the JSON files.
- Do not write any file other than the JSON outputs.

## Output: one file per dataset, /home/claude/paper_check/out/<uid>.json

```json
{
  "uid": "...",
  "paper_read": "full text" | "abstract only" | "not accessible",
  "paper_url": "the URL you actually read",
  "ground_truth": [
    {
      "kind": "cell types" | "segmentation" | "spatial domains" | "other",
      "made_by": "authors, manual" | "authors, computational" | "pipeline or vendor" | "unclear",
      "description": "one sentence: what it is and how it was made",
      "where_in_paper": "e.g. Methods, section 'Cell type annotation'"
    }
  ],
  "resources": [
    {
      "what": "one line: what the file contains",
      "url": "direct file URL if you saw one, else the landing page",
      "direct_download": true | false,
      "url_seen": true | false,
      "filename": "name to save it as, or null for a landing page"
    }
  ],
  "verdict": "yes" | "likely" | "no" | "could not tell",
  "verdict_reason": "one sentence",
  "evidence_quote": "at most 12 words, verbatim, or null",
  "evidence_url": "page the quote is from, or null",
  "label_columns_match": "one sentence, or null if label_columns was null",
  "notes": "anything a person must know before using this (access limits, sample mismatch, doubts), or null"
}
```

Verdict: "yes" = ground truth from the authors exists AND a downloadable file with it was found. "likely" = the paper
describes it but you did not find the file. "no" = you read the paper and deposit and there is none.
`ground_truth` and `resources` may be empty lists.

When done, reply with one line per dataset: `<uid>: <verdict>`. Nothing else.
