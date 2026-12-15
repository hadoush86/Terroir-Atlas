# Country badge photos (v10.12)

`data/web/badges/<iso>.webp` are 192 px square crops of landmark photos from Wikimedia Commons, one per country that has
areas in 3D. `data/web/badges.json` names each photo's landmark, Commons page, author and licence; the app lists them in
Settings > Data and licences. `picks.json` records the source file and the crop (centre x, centre y, share of the short side)
for each country; `crop.py` makes the crops from downloaded previews and `meta.py` writes badges.json from the Commons
image info. The photos are copied in, not loaded from Wikimedia, because Wikimedia throttles a strip of 29 images loaded
at once (HTTP 429) and the copies keep working offline through the service worker.
