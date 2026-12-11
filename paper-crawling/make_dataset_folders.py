"""Write one folder per candidate dataset from the paper checks.

Run:  python make_dataset_folders.py     (in paper-crawling/)
Reads ../candidates/candidates.csv and datasets/<technology>/<uid>/paper_check.json (written by an agent, see paper_check_brief.md).
Writes README.md and download.py into each of those folders, and the overview paper_check.md.
"""

import json
from pathlib import Path

import pandas as pd

DOWNLOAD = '''"""Download {uid} ({technology}) and the files with the authors' ground truth.

Written by make_dataset_folders.py from paper_check.json. Nobody has run this file yet.
Needs:  pip install git+https://github.com/theislab/spatialdata-db-client   and   lamin login
"""

from pathlib import Path
from urllib.request import urlretrieve

import sddb

UID = "{uid}"

# file name -> URL of a file with ground truth from the authors
FILES = {{
{files}}}

folder = Path(__file__).parent / "data"
folder.mkdir(exist_ok=True)

print("SpatialData-DB store ->", folder / f"{{UID}}.zarr")
sddb.Catalog(version="2026-11-26").dataset(UID).to_sdata(dest=folder)

for name, url in FILES.items():
  print(url, "->", folder / name)
  urlretrieve(url, folder / name)
{pages}'''

candidates = pd.read_csv("../candidates/candidates.csv")
overview = []

for row in candidates.itertuples():
  folder = Path("datasets") / row.technology / row.uid
  if not (folder / "paper_check.json").exists():
    continue
  check = json.loads((folder / "paper_check.json").read_text())

  # download.py: files with a direct link are downloaded, the other pages are printed for a person to open
  files, pages = "", ""
  for r in check["resources"]:
    if r["direct_download"] and r["filename"]:
      guessed = "" if r["url_seen"] else "  URL built from a pattern, not seen on a page"
      files += f"  # {r['what']}{guessed}\n  {r['filename']!r}: {r['url']!r},\n"
    else:
      pages += f'print("By hand:", {r["url"]!r})  # {r["what"]}\n'
  if pages:
    pages = "\n# no direct file link was found for these, open the page and pick the files\n" + pages
  (folder / "download.py").write_text(DOWNLOAD.format(uid=row.uid, technology=row.technology, files=files, pages=pages))

  # README.md: the paper check in a form people read
  lines = [
    f"# {row.uid}",
    "",
    f"{row.technology}, {row.organism}, {row.tissue}, {row.n_obs:,} observations, {row.size_mb:,} MB",
    "",
    row.title,
    "",
    f"**Ground truth from the authors: {check['verdict']}.** {check['verdict_reason']}",
    "",
    f"Checked by an AI agent on 9 December 2026, not by a person. Paper read: {check['paper_read']} ({check['paper_url']}).",
    "",
    "## What the paper describes",
    "",
  ]
  for g in check["ground_truth"]:
    lines.append(f"- **{g['kind']}** ({g['made_by']}): {g['description']} Where: {g['where_in_paper']}.")
  if not check["ground_truth"]:
    lines.append("Nothing.")
  lines += ["", "## Where the files are", ""]
  for r in check["resources"]:
    lines.append(f"- {r['what']}: <{r['url']}>")
  if not check["resources"]:
    lines.append("No file found.")
  if check["label_columns_match"]:
    lines += ["", "## Label columns already in the SpatialData-DB table", "", f"`{row.label_columns}`: {check['label_columns_match']}"]
  if check["notes"]:
    lines += ["", "## Before you use it", "", check["notes"]]
  if check["evidence_quote"]:
    lines += ["", f"Quote from {check['evidence_url']}: \"{check['evidence_quote']}\""]
  (folder / "README.md").write_text("\n".join(lines) + "\n")

  kinds = ", ".join(sorted({g["kind"] for g in check["ground_truth"] if g["made_by"].startswith("authors")}))
  overview.append((row.technology, row.uid, folder, check["verdict"], kinds, check["paper_read"]))

with open("paper_check.md", "w") as f:
  f.write("# Paper check: ground truth from the authors\n\n")
  f.write("One row per candidate dataset. Checked by AI agents on 9 December 2026, see `paper_check_brief.md`.\n")
  f.write("Each folder has the details and a `download.py`.\n\n")
  f.write("| technology | dataset | ground truth | what | paper read |\n|---|---|---|---|---|\n")
  for technology, uid, folder, verdict, kinds, paper_read in overview:
    f.write(f"| {technology} | [`{uid}`]({folder}) | {verdict} | {kinds} | {paper_read} |\n")

print(f"{len(overview)} of {len(candidates)} candidates have a paper check")
