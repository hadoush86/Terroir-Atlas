#!/usr/bin/env python3
"""P6 follow-up to ta-v10-147 (23 Dec 2026). Safe to run again; without --write it only prints.
1. Bor and Zaječar (Serbia): the pins stood on rough district points; now on the town each vineyard area is named after.
   The Serbian zoning regulation names both vineyard areas after these towns (Књажевачки рејон, 1.3.1 and 1.3.3).
2. The map's own name layer (borders/labels.json) follows regions.json: the areas pinned in 10.147 get their name on the map
   and the corrected ones move. The fields are those of build_borders.py.
3. Langhe: one grape count. Article 2 lets Langhe rosso and bianco use any variety of Annex 1, and the official file's list of
   main grapes is that list (60 names, 59 in the atlas, Bonarda not linked), so all 59 are permitted, not only those with a
   wine of their own. "Riesling" was read as Riesling Italico; the official list has RIESLING B.
"""
import json, math, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]; WEB = ROOT / "data/web"; W = "--write" in sys.argv; DAY = "2026-12-23"
PINS = {"rs-borsko-bor": (44.07488, 22.09591, "Bor", "https://www.geonames.org/792456/bor.html", "Bor (town)", "GeoNames (CC BY 4.0)"),
        "rs-zajecharsko-zajecar": (43.90358, 22.26405, "Zaječar", "https://www.geodatos.net/en/coordinates/serbia/zajecar", "Zaječar (town)", "Geodatos")}
REGL = {"url": "https://faolex.fao.org/docs/pdf/srb154548.pdf", "title": "Serbian regulation on the zoning of vineyard areas: names the vineyard area", "publisher": "Government of Serbia, copy at FAOLEX", "accessed": DAY, "tier": "official"}


def save(p, d, compact=False):
    raw = p.read_text()
    s = json.dumps(d, ensure_ascii=False, separators=(",", ":")) if compact else json.dumps(d, ensure_ascii=False, indent=1)
    if W: p.write_text(s + ("\n" if raw.endswith("\n") else ""))


regs = json.loads((WEB / "regions.json").read_text()); R = {r["id"]: r for r in regs}
for i, (lat, lon, name, url, title, pub) in PINS.items():
    p = ROOT / f"data/regions/{i}.json"; d = json.loads(p.read_text()); bb = [round(lon - .1, 5), round(lat - .1, 5), round(lon + .1, 5), round(lat + .1, 5)]
    d["location"].update(centroid=[lon, lat], bbox=bb, sources=[{"url": url, "title": title, "publisher": pub, "accessed": DAY, "tier": "secondary"}, REGL],
                         boundary_note=f"Point at {name}, the town this vineyard area is named after. Position approximate, no defined boundary in the data.")
    print(i, R[i]["xy"], "->", [lon, lat]); R[i].update(xy=[lon, lat], bbox=bb); save(p, d)
save(WEB / "regions.json", regs, True)

lp = WEB / "borders/labels.json"; L = json.loads(lp.read_text()); F = {f["properties"]["id"]: f for f in L["features"]}
sys.path.insert(0, str(ROOT / "pipeline/src"))
NONLAT = re.compile("[\u0370-\u05ff\u0600-\u06ff\u10a0-\u10ff\u0400-\u052f\u0530-\u058f\u4e00-\u9fff\u3040-\u30ff]")
def rname(r):  # as build_web.py and app/util.js
    return r.get("tr") or (r.get("en") if r.get("en") and NONLAT.search(r["local"] or "") else r["local"]) or r.get("en") or r["id"]
def depth(r):
    n = 0
    while r.get("parent") and r["parent"] in R and n < 6: r = R[r["parent"]]; n += 1
    return n
same = [i for i in F if i in R and F[i]["properties"]["n"] != rname(R[i])], [i for i in F if F[i]["properties"]["d"] != depth(R[i])]
print("existing labels whose name or depth rule differs:", len(same[0]), same[0][:5], len(same[1]), same[1][:5])
new = moved = 0
for r in regs:
    if not r.get("xy"): continue
    f = F.get(r["id"]); b = r["bbox"]; xy = [round(r["xy"][0], 5), round(r["xy"][1], 5)]
    z = max(3.0, min(13.0, round(math.log2(360 / max(b[2] - b[0], b[3] - b[1], .01)) - 1.6, 1)))
    if not f:
        new += 1; F[r["id"]] = {"type": "Feature", "properties": {"id": r["id"], "n": rname(r), "c": r["c"], "l": r.get("lvl") or "", "d": depth(r), "rk": r.get("rk") or 0, "z": z, "o": 0}, "geometry": {"type": "Point", "coordinates": xy}}
    elif max(abs(a - c) for a, c in zip(xy, f["geometry"]["coordinates"])) > 1e-4:
        moved += 1; print("moved", r["id"]); f["geometry"]["coordinates"] = xy
        if not f["properties"]["o"]: f["properties"]["z"] = z
L["features"] = [F[r["id"]] for r in regs if r["id"] in F]
save(lp, L, True); print("names added", new, "moved", moved, "total", len(L["features"]))

p = ROOT / "data/regions/it-langhe.json"; d = json.loads(p.read_text()); g = d["grapes"]
OWN = ["arneis", "barbera-nera", "cabernet-sauvignon", "chardonnay-blanc", "dolcetto", "favorita", "freisa", "merlot-noir", "nascetta", "nebbiolo", "pinot-noir", "riesling-weiss", "rossese-bianco", "sauvignon-blanc"]
assert len(set(g["principal"])) == 59 and set(OWN) <= set(g["principal"])
g["permitted"] = sorted(g["principal"]); g["spec_names"].pop("welschriesling", None)
g["spec_names"].update({"riesling-weiss": "Riesling", "persan": "Becuet", "pinot-blanc": "Pinot Bianco", "pinot-gris": "Pinot Grigio", "silvaner-gruen": "Sylvaner Verde", "cellerina": "Slarina"})
g["note"] = ("Langhe red and white may be made from any non-aromatic grape on this list, alone or mixed with others of the same colour. Fourteen of them also give a wine their own name on the label, from at least 85% of that grape: "
             "Arneis, Barbera, Cabernet Sauvignon, Chardonnay, Dolcetto, Favorita, Freisa, Merlot, Nascetta, Nebbiolo, Pinot Nero, Riesling, Rossese Bianco and Sauvignon. "
             "The official list has 60 names; one, Bonarda, could not be matched to a variety in the atlas.")
save(p, d)
q = ROOT / "data/grapes/welschriesling.json"; w = json.loads(q.read_text())
if "it-langhe" in w["regions"]: w["regions"].remove("it-langhe"); save(q, w)
gj = json.loads((WEB / "grapes.json").read_text()); gj["welschriesling"][2] = len(w["regions"]); save(WEB / "grapes.json", gj, True)
fj = json.loads((WEB / "facets.json").read_text()); fj["it-langhe"]["g"] = g["permitted"]; save(WEB / "facets.json", fj, True)
print("Langhe", len(g["permitted"]), len(g["principal"]))
