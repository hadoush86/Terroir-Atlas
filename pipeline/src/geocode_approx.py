"""Approximate positions for wine areas that have no location at all (16 Dec 2026, owner request: every area should open
on a real satellite view, data/web/tiles/s-*).

For each region file whose location is null, look for a GeoNames feature IN THE SAME COUNTRY whose name (or one of its
alternate names) equals one of the area's names. The area is then shown as a point at that feature, flagged approximate
(boundary_source_tier "approx"), with the GeoNames feature as the source. This is the rule already used for the Middle
East records (me_regions.py) and for the Spanish and Australian markers (add_es_us_au.py).

Matching is conservative, and an area stays unplaced when:
  - no same-name feature exists (generic words such as "wine", "vino", "pu tao jiu" are dropped from the name first);
  - the best features are of the same kind, more than 60 km apart and none is clearly larger (population);
  - the area has a placed parent and the feature lies more than 150 km from it.
Feature kinds in order of preference: administrative division (A), region (L), valley/hills/island/peninsula (T),
populated place (P), farm (S.FRM: South African wards are often named after a farm). Rivers, lakes and roads are never used.

Data: GeoNames country dumps (https://download.geonames.org/export/dump/, CC BY 4.0) in pipeline/raw/geonames/XX.txt.
Run: .venv/bin/python pipeline/src/geocode_approx.py [--write]   then pipeline/src/build_web_light.py
"""
import json, math, re, sys, unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
REG = ROOT / "data/regions"
GN = ROOT / "pipeline/raw/geonames"
ACC = "2026-12-16"
KIND = {"A": 0, "L": 1, "T": 2, "P": 3, "S": 4}
T_OK = {"VAL", "VALS", "MT", "MTS", "HLL", "HLLS", "ISL", "ISLS", "PEN", "PLAT", "PLN", "RDGE", "UPLD", "CAPE"}
L_OK = {"RGN", "RGNL", "AREA", "RGNE"}
# checked by hand on 16 Dec 2026: the same-name feature is not the wine area
REJECT = {"au-fleurieu": "Hunter Island (Tasmania)", "au-western-plains": "a plain in Tasmania; the zone is in NSW",
          "za-goudini": "Goudiniweg, 100 km south of the ward", "ar-tafi": "Tafí Viejo; the I.G. is Tafí del Valle",
          "it-bergamasca": "a hamlet near Cremona; the IGT is the Bergamo area", "al-kolonje": "two Kolonjë, not clear which",
          "rs-rajachko-rajac": "Rajac mountain near Ljig; the wine village is near Negotin",
          "rs-rachansko-raca": "matched a peak (Kauši), not the town", "rs-vrbichko-vrbica": "several Vrbica, not clear which"}
GENERIC = re.compile(r"\b(wine|wines|vino|vin|vinho|wein|pu tao jiu|bing jiu|ice wine|gi|wo|district|ward|region)\b")


def norm(s):
    s = unicodedata.normalize("NFKD", s or "")
    s = "".join(ch for ch in s if not unicodedata.combining(ch)).lower()
    return re.sub(r"[^\w]+", " ", s).strip()


def names(rec):
    n = rec.get("name") or {}
    raw = [n.get("en"), n.get("translit"), n.get("local")] + list(n.get("alt") or [])
    out = []
    for s in raw:
        for part in (s or "").split("/"):
            k = norm(part)
            for v in (k, GENERIC.sub(" ", k)):
                v = re.sub(r"\s+", " ", v).strip()
                if len(v) >= 3 and v not in out:
                    out.append(v)
    return out


def load(cc):
    f = GN / f"{cc}.txt"
    if not f.exists():
        return {}
    idx = {}
    for line in f.open(encoding="utf-8"):
        c = line.rstrip("\n").split("\t")
        fcl, fco = c[6], c[7]
        if fcl not in KIND or (fcl == "T" and fco not in T_OK) or (fcl == "L" and fco not in L_OK) or (fcl == "S" and fco != "FRM"):
            continue
        if fcl == "A" and fco.startswith("PCL"):
            continue  # the country itself
        feat = {"id": c[0], "name": c[1], "lat": float(c[4]), "lon": float(c[5]), "fcl": fcl, "fco": fco, "pop": int(c[14] or 0)}
        for nm in {c[1], c[2], *[a for a in c[3].split(",") if a]}:
            idx.setdefault(norm(nm), []).append(feat)
    return idx


def km(a, b):
    la1, lo1, la2, lo2 = map(math.radians, (a[1], a[0], b[1], b[0]))
    h = math.sin((la2 - la1) / 2) ** 2 + math.cos(la1) * math.cos(la2) * math.sin((lo2 - lo1) / 2) ** 2
    return 6371 * 2 * math.asin(math.sqrt(h))


def pick(cands, parent_xy):
    if parent_xy:
        cands = [f for f in cands if km((f["lon"], f["lat"]), parent_xy) <= 150]
    if not cands:
        return None, "no feature near the parent area" if parent_xy else "no same-name feature"
    rank = lambda f: 1.5 if f["fcl"] == "P" and f["pop"] >= 1000 else KIND[f["fcl"]]  # a town beats a same-name hill
    best = min(rank(f) for f in cands)
    top = sorted([f for f in cands if rank(f) == best], key=lambda f: -f["pop"])
    far = [f for f in top[1:] if km((f["lon"], f["lat"]), (top[0]["lon"], top[0]["lat"])) > 60]
    if far and not (top[0]["pop"] > 0 and top[0]["pop"] >= 5 * max(1, far[0]["pop"])):
        return None, f"{len(top)} same-name features far apart ({top[0]['fco']})"
    return top[0], None


def half_size(f):
    if f["fco"] in ("ADM1", "RGN", "ISL", "PEN", "ISLS"):
        return 0.25
    if f["fco"] in ("ADM2", "ADMD", "VAL", "VALS", "MTS", "PLAT", "RGNL", "HLLS"):
        return 0.12
    return 0.06


def main(write):
    recs = {p.stem: json.loads(p.read_text()) for p in REG.glob("*.json") if p.name != "index.json"}
    recs = {k: v for k, v in recs.items() if isinstance(v, dict)}
    todo = [r for r in recs.values() if not r.get("location")]
    by_cc, placed, left = {}, [], []
    for r in sorted(todo, key=lambda r: r["id"]):
        cc = r["id"].split("-")[0].upper()
        idx = by_cc.setdefault(cc, load(cc))
        par = recs.get(r.get("parent") or "")
        pxy = (par.get("location") or {}).get("centroid") if par else None
        cands, seen = [], set()
        for n in names(r):
            for f in idx.get(n, []):
                if f["id"] not in seen:
                    seen.add(f["id"]); cands.append(f)
        f, why = pick(cands, pxy)
        if r["id"] in REJECT:
            f, why = None, "rejected: " + REJECT[r["id"]]
        if not f:
            left.append((r["id"], why)); continue
        d = half_size(f)
        src = {"url": f"https://www.geonames.org/{f['id']}", "title": f"{f['name']} ({f['fco']})",
               "publisher": "GeoNames (CC BY 4.0)", "accessed": ACC, "tier": "secondary"}
        loc = {"boundary_file": None, "boundary_source_tier": "approx", "approx": True, "resolution": "approx",
               "centroid": [round(f["lon"], 5), round(f["lat"], 5)],
               "bbox": [round(f["lon"] - d, 5), round(f["lat"] - d, 5), round(f["lon"] + d, 5), round(f["lat"] + d, 5)],
               "sources": [src],
               "boundary_note": f"Point at the GeoNames feature the area is named after ({f['name']}, {f['fco']}); "
                                "position approximate, no defined boundary in the data."}
        placed.append((r["id"], f["name"], f["fco"], f["lat"], f["lon"]))
        if write:
            r["location"] = loc
            (REG / f"{r['id']}.json").write_text(json.dumps(r, ensure_ascii=False, indent=1) + "\n")
    for p in placed:
        print("placed", *p)
    for l in left:
        print("left  ", *l)
    print(f"{len(placed)} placed, {len(left)} left of {len(todo)}", file=sys.stderr)


if __name__ == "__main__":
    main("--write" in sys.argv)
