"""Which appellation lies inside which, from the official delimited areas.

Many registers are flat: in the EU register Pauillac, Haut-Médoc, Médoc and Bordeaux are separate PDOs with no parent,
although each one's legally delimited area lies inside the next. This script finds that nesting from the boundaries
already loaded from official geodata (INAO parcels, register polygons, municipal reconstructions), so the map can name
the broad appellation first (Bordeaux, Bourgogne, Alsace, Champagne ...) and its inner appellations as you zoom in.

It is a geographic fact derived from official areas, NOT a legal parent/child relation, and it is stored apart from
"parent" (data/derived/area_nesting.json, field "within"). The legal grouping of French appellations into wine basins
(Décret n° 2008-1359, annex) could not be used: legifrance.gouv.fr answers automated requests with a bot challenge.

Rules:
  - only regions without a legal parent, with a boundary from official, register or scholarly municipal geodata
    (not approximate outlines), and not spirits regions
  - a container is in the same country and of the same EU type (PDO in PDO, PGI in PGI; non-EU with non-EU)
  - containers named for a style or a grape rather than a place are not used (Crémant de ..., Rosé de ...,
    Bourgogne Passe-tout-grains, Petit Chablis, Barbera d'Alba, Vermentino di Sardegna ...): a grape name is any
    first word of the appellation that is the first word (5+ letters) of a grape display name in the atlas grape list
  - at least 90 % of the inner area must lie inside the container, and the container must be at least 1.15 times larger
  - the smallest such container is kept, so chains form (Pauillac -> Haut-Médoc -> Médoc -> Bordeaux)

Run: .venv/bin/python pipeline/src/area_nesting.py   (then build_web regions())
"""
import json, re, time
from pathlib import Path
from shapely.geometry import shape
from shapely.strtree import STRtree
from shapely.validation import make_valid

ROOT = Path(__file__).resolve().parents[2]
REG, DATA = ROOT / "data/regions", ROOT / "data"
OK_TIERS = {"official", "scholarly_municipal", "register_polygon"}
STYLE = re.compile(r"^(crémant|cremant|rosé|rose|mousseux|vin mousseux|clairette|fine|marc|eau-de-vie|pommeau|cidre|"
                   r"vin de liqueur|vin doux|vino spumante|spumante|sekt|vin de paille|petit)\b|passe-tout-grains|"
                   r"\b(mousseux|spumante|sekt|crémant|cremant|frizzante|cerasuolo|semidano|novello|passito|liquoroso)\b", re.I)


def grape_words():
    words = set()
    for g in json.loads((DATA / "grapes" / "index.json").read_text()):
        for n in (g.get("name"),):
            w = re.split(r"[\s'’-]+", (n or "").lower())[0]
            if len(w) >= 5:
                words.add(w)
    # grapes named after a place that is also an appellation (Bourgogne Gros, Chernomorski Briliant / Eleksir)
    return words - {"bourgogne", "chernomorski"}


GRAPES = None


def named_for_grape(name):
    global GRAPES
    GRAPES = GRAPES or grape_words()
    w = re.split(r"[\s'’-]+", name.lower())
    # grape-named appellations start or end with the variety (Barbera d'Alba; Bourgogne aligoté, Romagna Albana);
    # "rayon" (district, as in Chernomorski rayon) is also the first word of the grape Rayon d'Or
    return w[0] in GRAPES or (w[-1] in GRAPES and w[-1] != "rayon")


def load():
    out = []
    for f in REG.glob("*.json"):
        if f.name == "index.json":
            continue
        r = json.loads(f.read_text())
        if not isinstance(r, dict):
            continue
        loc = r.get("location") or {}
        if r.get("parent") or r.get("is_spirits_region") or loc.get("boundary_source_tier") not in OK_TIERS:
            continue
        bf = loc.get("boundary_file")
        if not bf or not (DATA / bf).exists():
            continue
        gj = json.loads((DATA / bf).read_text())
        geoms = [shape(ft["geometry"]) for ft in gj["features"]] if gj.get("type") == "FeatureCollection" else [shape(gj.get("geometry", gj))]
        g = geoms[0] if len(geoms) == 1 else make_valid(geoms[0]).union(make_valid(geoms[1])) if len(geoms) == 2 else None
        if g is None:
            from shapely.ops import unary_union
            g = unary_union([make_valid(x) for x in geoms])
        g = make_valid(g.simplify(0.0005, preserve_topology=True))
        if g.is_empty or g.area == 0:
            continue
        name = r["name"].get("translit") or r["name"]["local"]
        out.append({"id": r["id"], "c": r["country"], "eu": r["classification"].get("eu_type"), "name": name, "g": g, "a": g.area})
    return out


def main():
    t0 = time.time()
    regs = load()
    print("regions with official areas and no legal parent:", len(regs), f"({time.time() - t0:.0f}s)")
    tree = STRtree([r["g"] for r in regs])
    within = {}
    for i, r in enumerate(regs):
        best = None
        for j in tree.query(r["g"]):
            c = regs[j]
            if j == i or c["c"] != r["c"] or c["eu"] != r["eu"] or STYLE.search(c["name"]) or named_for_grape(c["name"]) or c["a"] < 1.15 * r["a"]:
                continue
            share = r["g"].intersection(c["g"]).area / r["a"]
            if share >= 0.9 and (best is None or c["a"] < regs[best[0]]["a"]):
                best = (j, share)
        if best:
            within[r["id"]] = {"within": regs[best[0]]["id"], "share": round(best[1], 3)}
    (DATA / "derived").mkdir(exist_ok=True)
    (DATA / "derived" / "area_nesting.json").write_text(json.dumps({
        "method": "Geographic nesting of official delimited areas (pipeline/src/area_nesting.py): >= 90% of the inner area inside "
                  "a container of the same country and EU type that is >= 1.15x larger; smallest container kept. Not a legal "
                  "parent/child relation.",
        "nesting": dict(sorted(within.items()))}, ensure_ascii=False, indent=1) + "\n")
    tops = {v["within"] for v in within.values()} - set(within)
    print("nested:", len(within), "top-level containers:", len(tops), f"({time.time() - t0:.0f}s)")


if __name__ == "__main__":
    main()
