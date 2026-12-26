"""All appellation borders as one map layer (v10.17).

The map is one continuous MapLibre map, so the borders are no longer drawn per baked tile: every official outline goes
into a few GeoJSON files that MapLibre tiles in the browser.

  data/web/borders/world.json   every outline, simplified to ~500 m, for zooms below 8 (small areas left out: they
                                are too small to see there and appear with the country file)
  data/web/borders/cells/<lon>_<lat>.json  the outlines touching one 1-degree square at ~20 m (coarser for very large
                                areas), loaded for the squares in view from zoom 7; cells.json lists the squares
  data/web/borders/labels.json  one point per area that has a position (outline or approximate), with the zoom from
                                which its name is shown, so names appear as you come closer

Inputs: data/web/regions.json (built by build_web.py) and the boundary files named in each region's location.
Run: .venv/bin/python pipeline/src/build_borders.py
"""
import json, math, pathlib, sys
from shapely.geometry import shape, mapping, box
from shapely.validation import make_valid

ROOT = pathlib.Path(__file__).resolve().parents[2]
DATA, WEB = ROOT / "data", ROOT / "data" / "web"
OUT = WEB / "borders"
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from build_web import rname  # noqa: E402  same display-name rule as the app (English or transliterated)


def rounded(geom, nd):
    def r(c):
        if isinstance(c[0], (int, float)):
            return [round(c[0], nd), round(c[1], nd)]
        return [r(x) for x in c]
    g = mapping(geom)
    if g["type"] == "GeometryCollection":
        return None
    return {"type": g["type"], "coordinates": r(g["coordinates"])}


def polys_only(g):
    if g.geom_type in ("Polygon", "MultiPolygon"):
        return g
    if g.geom_type == "GeometryCollection":
        from shapely.geometry import MultiPolygon
        parts = []
        for p in g.geoms:
            if p.geom_type == "Polygon":
                parts.append(p)
            elif p.geom_type == "MultiPolygon":
                parts.extend(p.geoms)
        return MultiPolygon(parts) if parts else None
    return None


def clean(g, close, min_part, min_hole, tol):
    """Outline fit for one zoom range: parcels closer than `close` degrees merge into one shape (a closing: grow,
    then shrink back), pieces and holes smaller than their limits (square degrees) go, then the line is simplified."""
    from shapely.geometry import Polygon, MultiPolygon
    if close:
        g = g.buffer(close, 2).buffer(-close, 2)
    parts = [g] if g.geom_type == "Polygon" else list(getattr(g, "geoms", []))
    keep = []
    for p in parts:
        if p.geom_type != "Polygon" or p.area < min_part:
            continue
        holes = [h for h in p.interiors if Polygon(h).area >= min_hole]
        keep.append(Polygon(p.exterior, holes))
    if not keep:  # a very small area keeps its largest piece, so it never vanishes from its own country file
        big = max((p for p in parts if p.geom_type == "Polygon"), key=lambda p: p.area, default=None)
        if big is None:
            return None
        keep = [Polygon(big.exterior)]
    out = MultiPolygon(keep) if len(keep) > 1 else keep[0]
    out = polys_only(make_valid(out.simplify(tol, preserve_topology=True)))
    return out if out is not None and not out.is_empty else None


def frame_box(g):
    """The box a region page opens on, when it differs from the outline's: small pieces far from the main body (legal
    exclaves such as the Rheingau's Böddiger Berg, 130 km north) stay on the map but would otherwise shrink the view to
    nothing. Pieces within ~5 km of each other form one cluster (parcel-built outlines are thousands of pieces); the
    largest clusters are kept until they hold 80% of the area, then any other cluster that lies within twice the kept
    box's size of it (Chablis stays in Bourgogne). Returns None when the frame is (nearly) the whole outline."""
    from shapely.ops import unary_union as uu
    parts = [g] if g.geom_type == "Polygon" else list(g.geoms)
    if len(parts) < 2:
        return None
    blobs = uu([p.buffer(0.05, 4) for p in parts])
    blobs = [blobs] if blobs.geom_type == "Polygon" else list(blobs.geoms)
    if len(blobs) < 2:
        return None
    clusters = sorted(([p for p in parts if p.intersects(b)] for b in blobs), key=lambda c: -sum(p.area for p in c))
    total = sum(p.area for p in parts) or 1
    kept, rest, acc = [], [], 0.0
    for c in clusters:
        if acc < 0.8 * total:
            kept += c; acc += sum(p.area for p in c)
        else:
            rest.append(c)
    kx0, ky0, kx1, ky1 = uu(kept).bounds
    gx, gy = kx1 - kx0, ky1 - ky0
    near = box(kx0 - 2 * gx, ky0 - 2 * gy, kx1 + 2 * gx, ky1 + 2 * gy)
    for c in rest:
        if any(p.intersects(near) for p in c):
            kept += c
    fx0, fy0, fx1, fy1 = uu(kept).bounds
    x0, y0, x1, y1 = g.bounds
    if (fx1 - fx0) * (fy1 - fy0) > 0.6 * (x1 - x0) * (y1 - y0):
        return None
    return [round(fx0, 4), round(fy0, 4), round(fx1, 4), round(fy1, 4)]


def label_zoom(span):
    """Zoom from which a name is shown: about when the area is 60-100 px across on screen."""
    return max(3.0, min(13.0, round(math.log2(360 / max(span, 0.01)) - 1.6, 1)))


def main():
    regs = json.loads((WEB / "regions.json").read_text())
    by_id = {r["id"]: r for r in regs}

    def depth(r):
        d, p = 0, r.get("parent")
        while p and p in by_id and d < 6:
            d, p = d + 1, by_id[p].get("parent")
        return d

    OUT.mkdir(exist_ok=True)
    world, per_c, labels = [], {}, []
    props_frame = {}
    n_out = 0
    for r in regs:
        f = DATA / "regions" / f"{r['id']}.json"
        loc = json.loads(f.read_text()).get("location") or {}
        bf = loc.get("boundary_file")
        props = {"id": r["id"], "n": rname(r), "c": r["c"], "l": r.get("lvl") or "", "d": depth(r), "rk": r.get("rk") or 0}
        span = None
        if bf and (DATA / bf).exists():
            fc = json.loads((DATA / bf).read_text())
            geoms = [shape(x["geometry"]) for x in fc.get("features", []) if x.get("geometry")]
            if geoms:
                from shapely.ops import unary_union
                geoms = [polys_only(make_valid(x)) for x in geoms]
                geoms = [x for x in geoms if x is not None and not x.is_empty]
                try:
                    u = unary_union(geoms)
                except Exception:  # GEOS topology conflicts in a few source files: snap to ~1 cm and retry
                    from shapely import set_precision
                    u = unary_union([set_precision(x, 1e-7) for x in geoms])
                g = polys_only(make_valid(u)) if geoms else None
                if g is not None and not g.is_empty:
                    n_out += 1
                    x0, y0, x1, y1 = g.bounds
                    fb = frame_box(g)
                    if fb:
                        props_frame[r["id"]] = fb
                    span = max(x1 - x0, y1 - y0)
                    # the zoom its name appears at: the map draws each border from just before then to ~4.5 zooms
                    # after, so Bourgogne's parcel outline frames the map from afar but does not scribble over Gevrey
                    props["z"] = label_zoom(span)
                    # ~40 m closing, 0.2 ha pieces; lines to ~20 m on small areas, coarser on very large ones
                    det = clean(g, 0.0004, 2e-7, 2e-6, max(0.0002, span / 2500))
                    if det is not None and not det.is_empty:
                        gj = rounded(det, 5)
                        if gj:
                            # clipped to each 1-degree square: the fill (for taps and highlight) and the border as a
                            # line, so a border never shows the square's edge and nothing is stored twice
                            from shapely.geometry import box
                            edge = det.boundary
                            for cx in range(math.floor(x0), math.floor(x1) + 1):
                                for cy in range(math.floor(y0), math.floor(y1) + 1):
                                    cell = box(cx, cy, cx + 1, cy + 1)
                                    fp = polys_only(make_valid(det.intersection(cell))) if not cell.contains(det) else det
                                    ln = edge.intersection(cell) if not cell.contains(det) else edge
                                    out = per_c.setdefault(f"{cx}_{cy}", [])
                                    if fp is not None and not fp.is_empty:
                                        g1 = rounded(fp.simplify(0.0002, preserve_topology=True), 4)  # taps only: ~10 m
                                        if g1:
                                            out.append({"type": "Feature", "properties": props, "geometry": g1})
                                    if not ln.is_empty and ln.geom_type in ("LineString", "MultiLineString"):
                                        out.append({"type": "Feature", "properties": dict(props, b=1), "geometry": rounded(ln, 5)})
                                    elif not ln.is_empty and ln.geom_type == "GeometryCollection":
                                        ls = [x for x in ln.geoms if x.geom_type in ("LineString", "MultiLineString")]
                                        if ls:
                                            from shapely.ops import linemerge
                                            from shapely.geometry import MultiLineString
                                            flat = [y for x in ls for y in (x.geoms if x.geom_type == "MultiLineString" else [x])]
                                            out.append({"type": "Feature", "properties": dict(props, b=1), "geometry": rounded(MultiLineString(flat), 5)})
                    if span >= 0.04:
                        lo = clean(det if det is not None else g, 0.004, 4e-5, 4e-4, 0.003)
                        if lo is not None and not lo.is_empty:
                            gj = rounded(lo, 3)
                            if gj:
                                world.append({"type": "Feature", "properties": props, "geometry": gj})
        if r.get("xy"):
            if span is None:
                b = r.get("bbox")
                span = max(b[2] - b[0], b[3] - b[1]) if b else 0.2
            lp = dict(props, z=label_zoom(span), o=1 if bf else 0)
            if r["id"] in props_frame:
                lp["f"] = props_frame[r["id"]]
            labels.append({"type": "Feature", "properties": lp,
                           "geometry": {"type": "Point", "coordinates": [round(r["xy"][0], 5), round(r["xy"][1], 5)]}})

    # Spread overlapping pin coordinates (same 4-decimal point) on a tight golden-angle spiral so labels
    # and pins never stack invisibly on top of each other; the highest-priority region stays at its exact centroid.
    import math
    rank_by = {r["id"]: (r.get("rk") is None, r.get("rk") or 999999, r["id"]) for r in regions}
    by_xy = {}
    for feat in labels:
        lon, lat = feat["geometry"]["coordinates"]
        by_xy.setdefault((round(lon, 4), round(lat, 4)), []).append(feat)
    golden = math.pi * (3.0 - math.sqrt(5.0))
    for grp in by_xy.values():
        if len(grp) <= 1:
            continue
        grp.sort(key=lambda f: rank_by.get(f["properties"]["id"], (True, 999999, f["properties"]["id"])))
        base_lon, base_lat = grp[0]["geometry"]["coordinates"]
        cos_lat = max(0.2, math.cos(math.radians(base_lat)))
        for idx, feat in enumerate(grp[1:], start=1):
            rad = 0.0025 * math.sqrt(idx)
            ang = idx * golden
            feat["geometry"]["coordinates"] = [
                round(base_lon + (rad * math.cos(ang)) / cos_lat, 5),
                round(base_lat + rad * math.sin(ang), 5),
            ]

    def dump(name, feats):
        p = OUT / name
        p.write_text(json.dumps({"type": "FeatureCollection", "features": feats}, ensure_ascii=False, separators=(",", ":")))
        return p.stat().st_size

    import shutil
    shutil.rmtree(OUT, ignore_errors=True); (OUT / "cells").mkdir(parents=True)
    tot = dump("world.json", world) + dump("labels.json", labels)
    for c, feats in per_c.items():
        tot += dump(f"cells/{c}.json", feats)
    (OUT / "cells.json").write_text(json.dumps(sorted(per_c)))
    per_c = {k: v for k, v in per_c.items() if v}
    big = max(per_c, key=lambda c: len(json.dumps(per_c[c])))
    print(f"outlines: {n_out}  world: {len(world)}  cells: {len(per_c)} (largest {big})  labels: {len(labels)}  size: {tot/1e6:.1f} MB")


if __name__ == "__main__":
    main()
