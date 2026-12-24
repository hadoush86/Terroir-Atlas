#!/usr/bin/env python3
"""P9, satellite photo check (24 Dec 2026). Safe to run again; with --check it only prints.
1. Pins that stood on another place of the same name, or at the middle of a whole department, comuna or canton, now stand on the
   named place. Coordinates only from GeoNames, named in the source; each point was checked against the outline of the
   department, comuna, canton or region it belongs to. Their flat views are baked again (bake_sat_light.py), on the main site.
2. Bovlei and Goedemoed: the only points of these names are farms in other districts, so they have no position and no photo.
3. location.photo_note: one plain sentence, for Beginner and Expert, where the photo shows more or less than the area itself.
"""
import json, math, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]; WEB = ROOT / "data/web"; W = "--check" not in sys.argv; DAY = "2026-12-24"
INV = " No outline: the legal limit in the INV resolution was not transcribed."
RUR = " No official outline of this rural locality exists, so none is drawn."
NOB = " Position approximate, no defined boundary in the data."
SPEC = " The specification describes the area in words and cadastral references, not as a map, so there is no legal outline here."
SWI = " No outline."
# id: (lat, lon, GeoNames id, GeoNames name, what the point is, half width of the box in degrees, end of the note)
PINS = {
 "ge-salkhino-ojaleshi": (42.51171, 42.34207, 612149, "Salkhino", "Salkhino in Samegrelo; the specification places the area in Martvili municipality", .06, SPEC),
 "eg-beni-hasan": (27.90218, 30.85334, 359243, "Banī Ḩasan ash Shurūq", "Beni Hasan, the village beside the ancient tombs of that name", .1, " No defined boundary exists."),
 "za-stettyn": (-33.86523, 19.37617, 3361012, "Stettyn", "Stettyn, a farm in the Breede Valley municipality; the official notice for this ward names the farm Stettins Berg", .08, NOB),
 "ar-barreal": (-31.65, -69.4722, 3864688, "Barreal", "Barreal, inside the department of Calingasta (San Juan)", .1, INV),
 "ar-hilario-valle-de-calingasta": (-31.4786, -69.4028, 3854296, "Hilario", "Hilario, inside the department of Calingasta (San Juan)", .08, INV),
 "ar-sorocayense": (-31.5578, -69.4436, 3835073, "Sorocayense", "Sorocayense, inside the department of Calingasta (San Juan)", .08, INV),
 "ar-tamberias-valle-de-calingasta": (-31.4586, -69.4219, 3834704, "Tamberías", "Tamberías, inside the department of Calingasta (San Juan)", .08, INV),
 "ar-pozo-de-los-algarrobos": (-31.6786, -68.2319, 12560983, "Pozo de los Algarrobos", "Pozo de los Algarrobos, inside the department of Caucete (San Juan)", .08, INV),
 "ar-lunlunta": (-33.0411, -68.8225, 3845366, "Lunlunta", "Lunlunta, inside the department of Maipú (Mendoza)", .06, INV),
 "ar-canota-valle-de-canota": (-32.6336, -69.1322, 3842150, "Pampa de Canota", "Pampa de Canota, inside the department of Las Heras (Mendoza)", .1, INV),
 "ar-valle-del-pedernal": (-31.9931, -68.7533, 3841722, "Pedernal", "Pedernal, inside the department of Sarmiento (San Juan)", .1, INV),
 "ar-valle-de-zonda": (-31.55, -68.7333, 3832080, "Villa Basilio Nievas", "Villa Basilio Nievas, the main town of the department of Zonda (San Juan)", .1, INV),
 "ar-valle-de-chanarmuyo": (-28.6031, -67.5814, 3861769, "Chañarmuyo", "Chañarmuyo, inside the department of Famatina (La Rioja)", .08, INV),
 "ar-pampa-el-cepillo": (-33.9294, -69.1914, 3862108, "Pampa del Cepillo", "Pampa del Cepillo, inside the department of San Carlos (Mendoza)", .1, INV),
 "ar-cordon-el-cepillo": (-33.9047, -69.3492, 3862109, "Cordón del Cepillo", "Cordón del Cepillo, a range of hills inside the department of San Carlos (Mendoza)", .1, INV),
 "ar-distrito-medrano": (-33.1792, -68.6144, 3844473, "Medrano", "Medrano. The INV list places the district in the departments of Rivadavia and Junín (Mendoza)", .08, INV),
 "cl-apalta": (-34.6186, -71.2692, 3879880, "Millahue de Apalta", "Millahue de Apalta, in the comuna of Santa Cruz", .08, RUR),
 "cl-los-lingues": (-34.5192, -70.8847, 3881947, "Los Lingues", "Los Lingues, in the comuna of San Fernando", .08, RUR),
 "cl-lo-abarca": (-33.5219, -71.5433, 3882820, "Lo Abarca", "Lo Abarca, in the comuna of Cartagena", .06, RUR),
 "ch-bielersee-lac-de-bienne": (47.0811, 7.1719, 2661512, "Bielersee", "Lake Biel, in the canton of Bern", .1, SWI),
 "ch-bonvillars": (46.8397, 6.6714, 2661445, "Bonvillars", "Bonvillars, in the canton of Vaud", .06, SWI),
 "ch-cheyres": (46.8144, 6.7869, 2661179, "Cheyres", "Cheyres, in the canton of Fribourg", .06, SWI),
 "ch-vully": (46.9639, 7.0939, 2658089, "Mont Vully", "Mont Vully, between the lakes of Murten and Neuchâtel; the area lies in the cantons of Vaud and Fribourg", .06, SWI),
 "ch-chablais": (46.3181, 6.9644, 2661834, "Aigle", "Aigle, the main town of the Chablais in the canton of Vaud", .1, SWI),
}
GONE = {  # no sourced point: id -> why (Expert, "What is not available")
 "za-bovlei": "No position is shown. The official notice places this ward beside the town of Wellington; the only GeoNames point of this name is a farm in another district.",
 "za-goedemoed": "No position is shown. This ward belongs to the Robertson district; the GeoNames points of this name are farms in other districts.",
}
NOTES = json.loads((ROOT / "pipeline/content/photo_notes.json").read_text())   # id -> sentence
REBAKED = [*PINS, "rs-banatski-banat"]


def save(p, d, compact=False):
    raw = p.read_text()
    s = json.dumps(d, ensure_ascii=False, separators=(",", ":")) if compact else json.dumps(d, ensure_ascii=False, indent=1)
    if W: p.write_text(s + ("\n" if raw.endswith("\n") else ""))


regs = json.loads((WEB / "regions.json").read_text()); R = {r["id"]: r for r in regs}
lp = WEB / "borders/labels.json"; L = json.loads(lp.read_text()); F = {f["properties"]["id"]: f for f in L["features"]}
for i in {**PINS, **GONE, **NOTES}:
    p = ROOT / f"data/regions/{i}.json"; d = json.loads(p.read_text()); r = R[i]; loc = d.get("location")
    if i in PINS:
        lat, lon, gid, gname, what, h, end = PINS[i]; k = 1 / math.cos(math.radians(lat))
        bb = [round(v, 5) for v in (lon - h * k, lat - h, lon + h * k, lat + h)]
        keep = [s for s in loc["sources"] if "geonames" not in s["url"]]
        loc.update(centroid=[lon, lat], bbox=bb, boundary_note=f"Point at {what} (coordinates from GeoNames: {gname})." + end,
                   sources=keep + [{"url": f"https://www.geonames.org/{gid}", "title": f"{gname} (coordinates)", "publisher": "GeoNames (CC BY 4.0)", "accessed": DAY, "tier": "secondary"}])
        r.update(xy=[lon, lat], bbox=bb); r.pop("th", None)
        f = F[i]["properties"]; F[i]["geometry"]["coordinates"] = [lon, lat]
        f["z"] = max(3.0, min(13.0, round(math.log2(360 / max(bb[2] - bb[0], bb[3] - bb[1], .01)) - 1.6, 1)))
    if i in GONE:
        loc = d["location"] = {"boundary_file": None, "boundary_source_tier": None}
        r.update(xy=None, bbox=None, bsrc=None); r.pop("sat", None); r.pop("th", None); F.pop(i, None)
        g = d["gaps"]["items"]; g[:] = [x for x in g if x["what"] != "Position on the map"] + [{"what": "Position on the map", "why": GONE[i]}]
    if i in NOTES:
        if loc is None: loc = d["location"] = {"boundary_file": None, "boundary_source_tier": None}
        loc["photo_note"] = NOTES[i]
    save(p, d)
save(WEB / "regions.json", regs, True)
L["features"] = [F[r["id"]] for r in regs if r["id"] in F]; save(lp, L, True)

# the new views are served by the main site; the third site's older files of the same name are no longer read
mp, tp = ROOT / "pipeline/config/main_site_tiles.json", ROOT / "pipeline/config/third_site_tiles.json"
m, t = json.loads(mp.read_text()), json.loads(tp.read_text()); new = {"s-" + i for i in REBAKED}
if not new <= set(m["tiles"]) or (new | {"s-" + i for i in GONE}) & set(t["tiles"]):
    m["tiles"] = sorted(set(m["tiles"]) | new); t["tiles"] = [x for x in t["tiles"] if x not in new and x[2:] not in GONE and x != "s-za-bottelary"]
    save(mp, m); save(tp, t)
print("pins", len(PINS), "no position", len(GONE), "photo notes", len(NOTES), "third site", len(t["tiles"]), "main", len(m["tiles"]))
