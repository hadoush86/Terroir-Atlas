# Country badge photos (v10.12)

`data/web/badges/<iso>.webp` are 192 px square crops of landmark photos from Wikimedia Commons, one per country that has
areas in 3D. `data/web/badges.json` names each photo's landmark, Commons page, author and licence; the app lists them in
Settings > Data and licences. `picks.json` records the source file and the crop (centre x, centre y, share of the short side)
for each country; `crop.py` makes the crops from downloaded previews and `meta.py` writes badges.json from the Commons
image info. The photos are copied in, not loaded from Wikimedia, because Wikimedia throttles a strip of 29 images loaded
at once (HTTP 429) and the copies keep working offline through the service worker.

v10.13 (16 Dec 2026): Lebanon, Egypt, Turkey, Syria, Jordan, Iraq and Palestine added (each the lead image of the
landmark's English Wikipedia article, licence checked on Commons: CC BY 2.0, CC BY-SA 2.0/3.0/4.0). Their previews
are recorded in picks.json under `mena/`.

v10.16 (16 Dec 2026): Albania, Australia, Canada, China, Spain, Japan, Liechtenstein, Poland, Serbia and Ukraine added, so
all 46 countries have a landmark badge (each the lead image of the landmark's English Wikipedia article, licence read from
Commons: CC BY 4.0, CC BY-SA 3.0/4.0, Free Art Licence). Previews recorded in picks.json under `lead/`.
