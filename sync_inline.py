#!/usr/bin/env python3
"""Embed listings.json in index.html so the page also works when opened as a file.

Usage:
  python3 sync_inline.py                  sync listings.json into index.html
  python3 sync_inline.py --from-research  first regenerate listings.json from data/puppies.json
"""
import json, re, pathlib, copy, sys
here = pathlib.Path(__file__).resolve().parent
source_path = here / ("data/puppies.json" if "--from-research" in sys.argv[1:] else "listings.json")
data = copy.deepcopy(json.loads(source_path.read_text()))
data.pop("candidates", None)
data.pop("pathBase", None)
for listing in data["listings"]:
    for photo in listing["photos"]:
        photo.pop("absolutePath", None)
        if not (here / photo["path"]).is_file():
            raise SystemExit(f"Missing photo: {photo['path']}")
(here / "listings.json").write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n")
blob = json.dumps(data, separators=(",", ":"), ensure_ascii=False).replace("</", "<\\/")
src = here / "index.html"
html = src.read_text()
block = '<!--PUPPY-DATA-START-->\n<script id="puppy-data" type="application/json">' + blob + '</' + 'script>\n<!--PUPPY-DATA-END-->'
html, n = re.subn(r"<!--PUPPY-DATA-START-->.*?<!--PUPPY-DATA-END-->", lambda m: block, html, flags=re.S)
if n != 1:
    raise SystemExit("data markers not found in index.html")
src.write_text(html)
print(f"Synced {len(data['listings'])} breeders.")
