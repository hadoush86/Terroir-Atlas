"""France: the wine basin (bassin viticole) of each appellation and IGP, from the annex of Décret n° 2008-1359.

The annex assigns whole départements to the ten basins, and splits seven départements by canton (as they stood in 2008)
or commune. An area's basin is found from the communes whose centre lies inside its official boundary
(pipeline/raw/fr_basins/communes.json, Wikidata) and the département of each (its INSEE code). In a split département a
commune is placed by the annex's commune and canton lists (canton composition: pipeline/raw/fr_basins/cantons.json);
a commune the lists cannot place is left out rather than guessed. Basins holding at least 10 % of the placed communes
are kept, largest first. When more than a quarter of an area's communes cannot be placed (cantons whose 2008
composition is not on file), the area is left without a basin and listed under "unplaced". Communes in départements the annex does not list count for no basin.

Config: pipeline/config/fr_basins.json. Writes data/derived/fr_basins.json. Run build_web.py regions() after.
"""
if __name__ == '__main__':  # before the imports: these need packages the check may not have
    from published import base_step
    base_step(__file__)
import json
import pathlib
import unicodedata

from shapely.geometry import Point, shape
from shapely.strtree import STRtree

ROOT = pathlib.Path(__file__).resolve().parents[2]
DATA, RAW = ROOT / "data", ROOT / "pipeline" / "raw" / "fr_basins"
CFG = json.loads((ROOT / "pipeline" / "config" / "fr_basins.json").read_text())


def norm(s):
    s = unicodedata.normalize("NFKD", (s or "").replace("œ", "oe").replace("’", "'"))
    s = "".join(c for c in s if not unicodedata.combining(c)).lower()
    return " ".join("".join(c if c.isalnum() else " " for c in s).split())


DEP2B = {d: b for b, v in CFG["basins"].items() for d in v["deps"]}
canton_communes = {}
for label, members in json.loads((RAW / "cantons.json").read_text())["cantons"].items():
    nm = norm(label.replace("canton de ", "", 1).replace("canton d'", "", 1))
    canton_communes[nm] = {m[0] for m in members}


def split_rules(dep):
    """(insee -> basin, name -> basin, unresolved canton names on a named side) for one split département."""
    by_code, by_name, unresolved = {}, {}, set()
    for b, side in CFG["split"][dep].items():
        if b == "rest":
            continue
        for c in side["cantons"]:
            k = norm(c)
            if k in canton_communes:
                for code in canton_communes[k]:
                    by_code[code] = b
            else:
                unresolved.add(k)
                by_name[k] = b  # the canton's chief town at least
        for c in side["communes"]:
            by_name[norm(c)] = b
    return by_code, by_name, unresolved


SPLIT = {d: split_rules(d) for d in CFG["split"]}


def basin_of(code, name):
    dep = code[:2]
    if dep in SPLIT:
        by_code, by_name, unresolved = SPLIT[dep]
        if code in by_code:
            return by_code[code]
        if norm(name) in by_name:
            return by_name[norm(name)]
        return None if unresolved else CFG["split"][dep]["rest"]
    return DEP2B.get(dep, "")  # "" = département not in the annex


def main():
    com = json.loads((RAW / "communes.json").read_text())["communes"]
    codes = list(com)
    pts = [Point(com[c][1], com[c][2]) for c in codes]
    tree = STRtree(pts)
    out, unplaced, stats = {}, [], {"placed": 0, "none": 0, "no_boundary": 0}
    for f in sorted((DATA / "regions").glob("fr-*.json")):
        r = json.loads(f.read_text())
        bf = (r.get("location") or {}).get("boundary_file")
        if not bf:
            stats["no_boundary"] += 1
            continue
        g = shape(json.loads((DATA / bf).read_text())["features"][0]["geometry"])
        g = g if g.is_valid else g.buffer(0)
        idx = list(tree.query(g, predicate="contains"))
        if not idx:  # very small areas: the commune nearest to the area
            idx = [tree.nearest(g.representative_point())]
        count = {}
        for i in idx:
            b = basin_of(codes[i], com[codes[i]][0])
            count[b] = count.get(b, 0) + 1
        tot = sum(count.values())
        keep = sorted((b for b in count if b and count[b] >= 0.10 * tot), key=lambda b: -count[b])
        if count.get(None, 0) > 0.25 * tot:  # too many communes the annex's lists cannot place
            unplaced.append(r["id"])
            stats["none"] += 1
        elif keep:
            out[r["id"]] = keep
            stats["placed"] += 1
        else:
            stats["none"] += 1
    res = {"_about": "Wine basin(s) of each French area under the annex of Décret n° 2008-1359 (see pipeline/src/fr_basins.py).",
           "source": CFG["source"],
           "basins": {b: v["name"] for b, v in CFG["basins"].items()},
           "regions": out,
           "unplaced": sorted(unplaced),
           "unplaced_note": "In Gard, Lot-et-Garonne and Isère the official annex names whole 2008 cantons rather than communes, so areas mostly in those cantons have no basin listed."}
    (DATA / "derived" / "fr_basins.json").write_text(json.dumps(res, ensure_ascii=False, indent=1))
    print(stats)


if __name__ == "__main__":
    main()
