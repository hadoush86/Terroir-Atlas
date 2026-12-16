"""Bordeaux's Left Bank, Right Bank and Entre-Deux-Mers.

The definition is the official one: the Bordeaux AOC specification (cahier des charges, PDO-FR-A0821) divides the
Gironde vineyard into three ensembles, "the Nord-Gironde on the right bank of the Dordogne and the estuary, the area
bounded by the Dordogne to the north and the Garonne to the south, and the left bank of the Garonne and the estuary".
The banks are not legal appellations, so no register lists which appellation sits where. This step places each one by
its own official outline: the three rivers (OpenStreetMap, ODbL; data/sources/osm/gironde_rivers.json, fetched from
the Overpass API on 2026-12-16) cut the land into three zones, and an appellation belongs to a zone when at least 85%
of its outline on land lies in it (river bed and the islands between channels are left out). Regional appellations that cover more than one zone (Bordeaux, Bordeaux Supérieur, Crémant
de Bordeaux) are listed as spanning them.

Output: data/web/banks.json  {"zones": {...}, "areas": {id: {"bank": ..., "share": {...}}}, "source": ...}
Run: .venv/bin/python pipeline/src/build_banks.py
"""
import json, pathlib
from shapely.geometry import shape, LineString, box, Point
from shapely.ops import unary_union, linemerge, polygonize
from shapely.validation import make_valid

ROOT = pathlib.Path(__file__).resolve().parents[2]
DATA = ROOT / "data"
FRAME = box(-1.6, 44.1, 0.6, 45.9)

# one well-known place in each zone names the zone the rivers cut out (Pauillac, Créon, Saint-Émilion)
ZONES = {
    "left": {"name": "Left Bank", "fr": "Rive gauche", "probe": (-0.749, 45.199),
             "says": "the left bank of the Garonne and the estuary: Médoc, Graves, Pessac-Léognan, Sauternes"},
    "between": {"name": "Entre-Deux-Mers", "fr": "Entre-deux-Mers", "probe": (-0.349, 44.775),
                "says": "between the Dordogne and the Garonne"},
    "right": {"name": "Right Bank", "fr": "Rive droite", "probe": (-0.156, 44.894),
              "says": "the right bank of the Dordogne and the estuary: Saint-Émilion, Pomerol, Fronsac, Blaye, Bourg"},
}
SOURCE = {"title": "Cahier des charges de l'AOC Bordeaux (PDO-FR-A0821), chapter I, X: link with the geographical area",
          "publisher": "INAO / Ministère de l'Agriculture, via European Commission eAmbrosia",
          "method": "Zone from the appellation's official outline against the Garonne, Dordogne and Gironde "
                    "(© OpenStreetMap contributors, ODbL); 85% of the outline must lie in one zone."}


def rivers():
    d = json.loads((DATA / "sources/osm/gironde_rivers.json").read_text())
    lines = [LineString([(p["lon"], p["lat"]) for p in e["geometry"]]) for e in d["elements"] if len(e.get("geometry", [])) > 1]
    # each river stops where the download box ended (Garonne, Dordogne upstream) or at the sea (Gironde): carry its
    # loose ends on in the same direction, past the frame, so the three rivers cut the land in full
    from shapely.ops import linemerge as lm
    for name in ("La Garonne", "La Dordogne", "La Gironde"):
        u = unary_union([LineString([(p["lon"], p["lat"]) for p in e["geometry"]])
                         for e in d["elements"] if e["tags"].get("name") == name])
        m = u if u.geom_type == "LineString" else lm(u)
        main = m if m.geom_type == "LineString" else max(m.geoms, key=lambda g: g.length)
        c = list(main.coords)
        for (xa, ya), (xb, yb) in ((c[1], c[0]), (c[-2], c[-1])):
            if abs(xb + 0.614) < 0.01 and abs(yb - 45.045) < 0.01:
                continue  # the Bec d'Ambès, where the three meet
            k = 2.0 / max(1e-9, ((xb - xa) ** 2 + (yb - ya) ** 2) ** 0.5)
            lines.append(LineString([(xb, yb), (xb + (xb - xa) * k, yb + (yb - ya) * k)]))
    return unary_union(lines + [FRAME.exterior])


def main():
    cells = list(polygonize(rivers()))
    zones = {}
    for key, z in ZONES.items():
        pt = Point(z["probe"])
        hit = [c for c in cells if c.contains(pt)]
        assert hit, f"no zone around {key}"
        zones[key] = hit[0]
    assert len({id(v) for v in zones.values()}) == 3, "the rivers did not cut three zones"

    def outline(rid):
        f = DATA / "regions" / f"{rid}.json"
        if not f.exists():
            return None
        bf = (json.loads(f.read_text()).get("location") or {}).get("boundary_file")
        if not bf or not (DATA / bf).exists():
            return None
        fc = json.loads((DATA / bf).read_text())
        gs = [make_valid(shape(x["geometry"])) for x in fc.get("features", []) if x.get("geometry")]
        return unary_union(gs) if gs else None

    bdx = outline("fr-bordeaux")
    regs = json.loads((DATA / "web/regions.json").read_text())
    regs = regs if isinstance(regs, list) else list(regs.values())
    areas = {}
    for r in regs:
        if r.get("c") != "FR":
            continue
        g = outline(r["id"])
        if g is None or g.is_empty or not g.intersects(bdx):
            continue
        if g.intersection(bdx).area < 0.8 * g.area:  # Bergerac, Cognac country and the like: outside Bordeaux
            continue
        share = {k: round(g.intersection(z).area / g.area, 3) for k, z in zones.items()}
        best = max(share, key=share.get)
        # what falls on none of the three is river bed and islands between the channels: leave it out of the share
        land = sum(share.values()) or 1
        one = share[best] / land >= 0.85
        areas[r["id"]] = {"bank": best if one else None,
                          "spans": None if one else [k for k, v in share.items() if v / land >= 0.05],
                          "share": share}
    # a label point for each zone: the middle of the appellations placed in it
    out_z = {}
    for k, z in ZONES.items():
        ids = [i for i, a in areas.items() if a["bank"] == k]
        # in the zone's cluster with the most appellations (the Médoc peninsula, the Libournais, the plateau), so the
        # three names sit in their own land and not together near the Bec d'Ambès
        u = unary_union([outline(i) for i in ids]).intersection(zones[k])
        blobs = unary_union([p.buffer(0.03) for p in (u.geoms if hasattr(u, "geoms") else [u])])
        shapes = {i: outline(i) for i in ids}
        blob = max(blobs.geoms, key=lambda b: sum(1 for g in shapes.values() if g.intersects(b))) if hasattr(blobs, "geoms") else blobs
        c = blob.centroid if u.buffer(0.01).contains(blob.centroid) else blob.intersection(u).representative_point()
        out_z[k] = {"name": z["name"], "fr": z["fr"], "says": z["says"], "xy": [round(c.x, 4), round(c.y, 4)], "n": len(ids)}
    (DATA / "web/banks.json").write_text(json.dumps({"zones": out_z, "areas": areas, "source": SOURCE}, ensure_ascii=False, separators=(",", ":")))
    for k in ZONES:
        print(k, sorted(i for i, a in areas.items() if a["bank"] == k))
    print("spanning", sorted((i, a["spans"]) for i, a in areas.items() if a["bank"] is None))


if __name__ == "__main__":
    main()
