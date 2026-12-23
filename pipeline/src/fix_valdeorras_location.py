"""Valdeorras: marker from its own rule book, not from the Candiago table (23 Dec 2026).

The table's row for Valdeorras (PDO-ES-A1132) carries the municipality list of Alicante, so add_es_us_au.es_location put the
marker in Alicante. This writes the centre of the eight municipalities that the official single document names. Coordinates:
Wikidata (CC0), the municipality items, checked by their INE municipality codes on 23 Dec 2026.
Writes data/regions/es-valdeorras.json, data/web/regions.json and data/web/borders/labels.json. Safe to run again.
"""
import json, math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
RID, DAY = "es-valdeorras", "2026-12-23"
TOWNS = {  # INE code: name, Wikidata item, lon, lat
    "32009": ("O Barco de Valdeorras", "Q1607428", -6.983056, 42.416667),
    "32072": ("A Rúa", "Q1607619", -7.114302, 42.393814),
    "32088": ("Vilamartín de Valdeorras", "Q1618272", -7.059167, 42.415556),
    "32015": ("O Bolo", "Q1617349", -7.098889, 42.306667),
    "32017": ("Carballeda de Valdeorras", "Q1607709", -6.8775, 42.376111),
    "32038": ("Larouco", "Q1631787", -7.163236, 42.346604),
    "32060": ("Petín", "Q670366", -7.125833, 42.382222),
    "32073": ("Rubiá", "Q516631", -6.948889, 42.449722),
}


def load(p):
    return json.loads((ROOT / p).read_text())


def location():
    lon, lat = [t[2] for t in TOWNS.values()], [t[3] for t in TOWNS.values()]
    return {
        "boundary_file": None, "boundary_source_tier": "approx", "approx": True, "resolution": "approx",
        "centroid": [round(sum(lon) / len(lon), 5), round(sum(lat) / len(lat), 5)],
        "bbox": [round(min(lon) - .03, 5), round(min(lat) - .03, 5), round(max(lon) + .03, 5), round(max(lat) + .03, 5)],
        "sources": [
            {"url": "https://agacal.xunta.gal/sites/default/files/calidade-alimentaria/vinos/Documento_unico_DOP_Valdeorras_octubre_2024_ES.pdf",
             "title": "Documento único, DOP Valdeorras (October 2024): demarcated area", "publisher": "Agacal, Xunta de Galicia",
             "accessed": DAY, "tier": "official"},
            {"url": "https://query.wikidata.org/", "title": "Wikidata: coordinates of the eight municipalities",
             "publisher": "Wikidata (CC0)", "accessed": DAY, "tier": "secondary",
             "note": "Items " + ", ".join(t[1] for t in TOWNS.values())}],
        "boundary_note": "Centre of the 8 municipalities in the province of Ourense that the single document names. "
                         "This is a marker, not the boundary."}


def main():
    loc = location()
    p = f"data/regions/{RID}.json"
    raw = (ROOT / p).read_text()
    d = json.loads(raw)
    d["location"] = loc
    (ROOT / p).write_text(json.dumps(d, ensure_ascii=False, indent=1) + ("\n" if raw.endswith("\n") else ""))

    b = loc["bbox"]
    size = lambda b: (b[2] - b[0]) * (b[3] - b[1]) * math.cos(math.radians((b[1] + b[3]) / 2))
    raw = (ROOT / "data/web/regions.json").read_text()
    regs = json.loads(raw)
    r = next(x for x in regs if x["id"] == RID)
    # label rank: that of the Spanish PDO with the most similar size (build_web.py ranks all areas afresh)
    like = min((x for x in regs if x["c"] == "ES" and x["eu"] == "PDO" and x.get("bbox") and x["id"] != RID and not x.get("parent")),
               key=lambda x: abs(size(x["bbox"]) - size(b)))
    r.update(xy=loc["centroid"], bbox=b, bsrc="approx", rk=like["rk"])
    (ROOT / "data/web/regions.json").write_text(json.dumps(regs, ensure_ascii=False, separators=(",", ":")) + ("\n" if raw.endswith("\n") else ""))

    raw = (ROOT / "data/web/borders/labels.json").read_text()
    lab = json.loads(raw)
    f = next(x for x in lab["features"] if x["properties"]["id"] == RID)
    span = max(b[2] - b[0], b[3] - b[1])
    f["properties"].update(rk=like["rk"], z=max(3.0, min(13.0, round(math.log2(360 / span) - 1.6, 1))))
    f["geometry"]["coordinates"] = loc["centroid"]
    (ROOT / "data/web/borders/labels.json").write_text(json.dumps(lab, ensure_ascii=False, separators=(",", ":")) + ("\n" if raw.endswith("\n") else ""))
    print(loc["centroid"], b, "rank like", like["id"], like["rk"], "zoom", f["properties"]["z"])


if __name__ == "__main__":
    main()
