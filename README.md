# Golden Puppy Finder

A static dashboard of English Cream Golden Retriever puppies and breeders, with photos, availability, parent health records, and a map.

Live site: https://golden-puppy-finder.onrender.com

## Files
- index.html: the page, including styles, scripts, and an embedded copy of the data.
- listings.json: the published data.
- photos/: breeder photos. Each photo in the data links to its original source page; copyright remains with the original owners.
- sync_inline.py: updates the embedded copy of the data in index.html.
- publish.sh: validates, syncs, commits, pushes, and checks the live deployment.

## Updating
Edit listings.json, then run python3 sync_inline.py.
To regenerate listings.json from the original local research file data/puppies.json, run python3 sync_inline.py --from-research.

Preview locally with python3 -m http.server 8000.
Publish updates with ./publish.sh.

## Hosting
Render static site, published from the repository root with no build step.

Availability is based on breeder websites as of December 29, 2026 and should be confirmed with each breeder.
