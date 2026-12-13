"""Markers for Spanish GIs that the Candiago table does not cover (mostly the newer PGIs).

Reads section 5 (ZONA DELIMITADA / ZONA GEOGRÁFICA) of each area's eAmbrosia single document
(pipeline/raw/specs/<id>_sd0.txt), takes the municipality names it lists and places them with the saved Wikidata
municipality coordinates (pipeline/raw/es_wikidata/), using the same clustering as add_es_us_au.es_location.
Areas whose document names a whole island, province or autonomous community instead of municipalities are listed
as "whole" and placed in a second pass from Wikidata (pipeline/raw/es_wikidata/es_whole.json).
Only writes regions that have no marker yet.
"""
import json, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import add_es_us_au as A  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
REG, SPECS = ROOT / "data/regions", ROOT / "pipeline/raw/specs"
SEC5 = re.compile(r"^\s*5\.\s*(ZONA|DEMARCACI|DELIMITACI)", re.I)
NEXT = re.compile(r"^\s*6\.\s+\S")
WHOLE = re.compile(r"\b(toda la|todo el|la totalidad de la (?:isla|provincia|comunidad)|tota l'illa|totes les illes|"
                   r"todas las islas|territorio de la comunidad|ámbito territorial de la comunidad)\b", re.I)


def zone_text(f):
    lines = f.read_text(errors="ignore").splitlines()
    for i, l in enumerate(lines):
        if SEC5.match(l):
            out = []
            for l2 in lines[i + 1:i + 120]:
                if NEXT.match(l2):
                    break
                out.append(l2.strip())
            return " ".join(out)
    return ""


def names(t, munis=None):
    t = re.sub(r"\([^)]*\)|\*", " ", t)
    t = re.sub(r"(?i)^.*?(municipales|municipios|municipis|concellos|términos)\s*(de\s+la\s+provincia\s+de\s+[^:]+)?\s*(de)?\s*:?", "", t, count=1)
    out = []
    for part in re.split(r",|;|:|\.\s", t):
        part = re.sub(r"^\s*(y|e|i)\s+", "", part.strip(" .-"))
        if munis is not None and (munis.get(A.muni_key(part)) or munis.get(A.norm(part))):
            out.append(part); continue  # a name that itself contains " y ", e.g. Los Palacios y Villafranca
        out += [q.strip(" .-") for q in re.split(r"\s+y\s+|\s+e\s+|\s+i\s+", part)]
    return [q for q in out if 2 < len(q) < 40]


def main():
    munis = A.es_municipalities()
    placed, whole, none = [], [], []
    for p in sorted(REG.glob("es-*.json")):
        r = json.loads(p.read_text())
        if r.get("location", {}).get("centroid"):
            continue
        rid = (r["classification"].get("register_id") or "")[:12]
        f = SPECS / f"{rid}_sd0.txt"
        if not f.exists():
            none.append((r["id"], "no single document")); continue
        z = zone_text(f)
        nm = names(z, munis)
        loc = A.es_location({"Municip_nam": "/".join(nm)}, munis, None) if nm else None
        good = bool(loc) and int(re.search(r"the (\d+) municip", loc["boundary_note"]).group(1)) >= min(3, len(nm))
        if loc and good:
            loc["sources"][0] = {"url": "https://ec.europa.eu/agriculture/eambrosia/geographical-indications-register/",
                                 "title": f"eAmbrosia single document {rid}, section 5 (demarcated area)",
                                 "publisher": "European Commission, eAmbrosia", "accessed": "2026-12-13", "tier": "official",
                                 "note": f"Municipality list read from pipeline/raw/specs/{f.name}"}
            loc["boundary_note"] = loc["boundary_note"].replace("product specification's list", "single document's list of municipalities")
            r["location"] = loc
            if "--write" in sys.argv:
                p.write_text(json.dumps(r, ensure_ascii=False, indent=1) + "\n")
            print("  ", r["id"], loc["centroid"], loc["boundary_note"][:110])
            placed.append(r["id"])
        elif WHOLE.search(z) or len(nm) <= 2:
            whole.append((r["id"], z[:160]))
        else:
            none.append((r["id"], z[:160]))
    print("placed", len(placed), placed)
    print("whole", len(whole)); [print("  ", w) for w in whole]
    print("none", len(none)); [print("  ", w) for w in none]


if __name__ == "__main__":
    main()


# Second pass: the single document names a whole island, province or autonomous community. The marker is that place's
# Wikidata coordinate (saved in pipeline/raw/es_wikidata/es_whole.json and es_menorca.json).
WHOLE_PLACES = {"es-3-riberas": ("Q4018", "Navarra", "the Comunidad Foral de Navarra (with exclusions)"),
                "es-castilla": ("Q5748", "Castilla-La Mancha", "Castilla-La Mancha"),
                "es-cordoba": ("Q81972", "provincia de Córdoba", "the province of Córdoba"),
                "es-extremadura": ("Q5777", "Extremadura", "the provinces of Extremadura"),
                "es-formentera": ("Q52626", "Formentera", "the island of Formentera"),
                "es-ibiza": ("Q52631", "Ibiza", "the island of Ibiza"),
                "es-isla-de-menorca": ("Q52636", "Menorca", "the island of Menorca"),
                "es-mallorca": ("Q8828", "Mallorca", "the island of Mallorca"),
                "es-illes-balears": ("Q5765", "Islas Baleares", "all the Balearic Islands"),
                "es-costa-de-cantabria": ("Q3946", "Cantabria", "the coastal part of Cantabria")}


def whole():
    raw = ROOT / "pipeline/raw/es_wikidata"
    b = json.loads((raw / "es_whole.json").read_text())["results"]["bindings"] + json.loads((raw / "es_menorca.json").read_text())["results"]["bindings"]
    co = {}
    for x in b:
        m = re.match(r"Point\(([-\d.]+) ([-\d.]+)\)", x["coord"]["value"])
        co[x["item"]["value"].rsplit("/", 1)[1]] = (float(m.group(1)), float(m.group(2)))
    for rid, (q, label, area) in WHOLE_PLACES.items():
        p = REG / f"{rid}.json"
        r = json.loads(p.read_text())
        if r.get("location", {}).get("centroid"):
            continue
        lon, lat = co[q]
        reg = (r["classification"].get("register_id") or "")[:12]
        r["location"] = A.point_loc(lon, lat, [
            {"url": "https://ec.europa.eu/agriculture/eambrosia/geographical-indications-register/", "title": f"eAmbrosia single document {reg}, section 5",
             "publisher": "European Commission, eAmbrosia", "accessed": "2026-12-13", "tier": "official"},
            {"url": f"https://www.wikidata.org/wiki/{q}", "title": f"Wikidata {q}: {label}", "publisher": "Wikidata (CC0)", "accessed": "2026-12-13", "tier": "secondary"}],
            f"The single document's area is {area}; the marker is Wikidata's coordinate for {label}. This is a marker, not the boundary.", d=0.3)
        p.write_text(json.dumps(r, ensure_ascii=False, indent=1) + "\n")
        print("whole:", rid, lon, lat)


if __name__ == "__main__" and "--whole" in sys.argv:
    whole()
