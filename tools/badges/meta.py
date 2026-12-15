import json, re, sys, html
P = json.load(open("picks.json")); A = json.load(open("all.json"))
W = {}
try:
    for pg in json.load(open("wdmeta.json"))["query"]["pages"]:
        ii = pg["imageinfo"][0]; em = ii.get("extmetadata", {})
        W[pg["title"].replace("_", " ")] = {"page": ii["descriptionurl"], "lic": em.get("LicenseShortName", {}).get("value"),
            "licurl": em.get("LicenseUrl", {}).get("value"), "artist": em.get("Artist", {}).get("value")}
except FileNotFoundError: pass
def clean(s): return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", s or ""))).strip()
out = {}; missing = []
for iso, (f, src, name, *_ ) in P.items():
    if src.startswith("#"):
        k, i = src[1:].split("_"); m = A[k][int(i)]; title = m["title"]
    else:
        title = src; m = W.get(src.replace("_", " "))
        if not m: missing.append(iso); continue
    out[iso] = {"file": f"{iso.lower()}.webp", "landmark": name, "source": m["page"], "title": title[5:],
                "author": clean(m["artist"]) or "unknown", "licence": m["lic"], "licence_url": m.get("licurl")}
json.dump({"note": "Country badge photos (v10.12): landmark photos from Wikimedia Commons, cropped to 192 px squares and kept in data/web/badges/. Each keeps its own free licence; credits are listed in Settings > Data and licences.", "countries": out}, open(sys.argv[1], "w"), ensure_ascii=False, indent=1)
print("missing", missing)
for k, v in out.items(): print(k, v["licence"], v["author"][:50])
