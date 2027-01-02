"""Add the United States, Spain and Australia (owner request, 13 Dec 2026; until then they were excluded by project rule).

Pure Python + numpy (no shapely needed). Writes data/regions/{us,es,au}-*.json, data/boundaries/us/*.geojson, the three
countries in data/countries.json, data/web/countries.json, data/web/countries.geojson and countries.q.json, and the grape
back-links in data/grapes/. Rebuild the web indexes afterwards with build_web_light.py.

Sources (all saved under pipeline/raw/, see the meta.json next to each):
- USA: UC Davis AVA Digitizing Project, avas.geojson (CC0): every American Viticultural Area with its CFR section, the date
  it took effect, the official boundary description and a boundary digitised from it (pipeline/raw/us_ava/).
- Spain: eAmbrosia (the EU register, already in pipeline/raw/eambrosia_wine.json); permitted varieties, yields and the
  municipality list from Candiago et al. 2022 (pipeline/raw/eu_pdo/PDO_EU_id.csv); main varieties and official texts from
  the eAmbrosia single documents (pipeline/raw/specs/); municipality coordinates from Wikidata (pipeline/raw/es_wikidata/).
- Australia: Wine Australia's Register of Protected GIs (pipeline/raw/au_gi/register.txt) and, for an approximate marker
  only, Wikidata coordinates of the place a GI region is named after (pipeline/raw/au_gi/wikidata_places.json).
Nothing is estimated: where a source has no value the record says so.
"""
if __name__ == '__main__':  # before the imports: these need packages the check may not have
    from published import base_step
    base_step(__file__)
import csv
import datetime as dt
import json
import pathlib
import re
import sys
import unicodedata

import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[2]
RAW, DATA = ROOT / "pipeline" / "raw", ROOT / "data"
REG, BND, WEB = DATA / "regions", DATA / "boundaries", DATA / "web"
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from official_texts import extract  # noqa: E402

TODAY = "2026-12-13"


def slug(s):
    s = unicodedata.normalize("NFKD", s)
    s = "".join(c for c in s if not unicodedata.combining(c)).lower().replace("'", "").replace("’", "")
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")


def norm(s):
    s = unicodedata.normalize("NFKD", s or "")
    s = "".join(c for c in s if not unicodedata.combining(c)).lower()
    return " ".join("".join(c if c.isalnum() else " " for c in s).split())


def nn(v):
    return None if v in (None, "", "None") else v


# ---------------------------------------------------------------- geometry helpers
def rdp(pts, tol):
    """Ramer-Douglas-Peucker on an (n,2) array, iterative."""
    n = len(pts)
    if n < 4:
        return pts
    keep = np.zeros(n, bool)
    keep[0] = keep[-1] = True
    stack = [(0, n - 1)]
    while stack:
        a, b = stack.pop()
        if b - a < 2:
            continue
        p, q = pts[a], pts[b]
        seg = pts[a + 1:b]
        d = q - p
        L = np.hypot(*d)
        if L == 0:
            dist = np.hypot(*(seg - p).T)
        else:
            dist = np.abs(d[0] * (seg[:, 1] - p[1]) - d[1] * (seg[:, 0] - p[0])) / L
        i = int(np.argmax(dist))
        if dist[i] > tol:
            k = a + 1 + i
            keep[k] = True
            stack += [(a, k), (k, b)]
    return pts[keep]


def ring_area(r):
    x, y = r[:, 0], r[:, 1]
    return 0.5 * (np.dot(x, np.roll(y, -1)) - np.dot(y, np.roll(x, -1)))


def polys_of(geom):
    return geom["coordinates"] if geom["type"] == "MultiPolygon" else [geom["coordinates"]]


def simplify_geom(geom, tol, nd, min_area=0.0):
    out = []
    for poly in polys_of(geom):
        rings = []
        for k, ring in enumerate(poly):
            a = np.asarray(ring, float)[:, :2]
            s = rdp(a, tol)
            if len(s) < 4 or abs(ring_area(s)) < (min_area if k == 0 else min_area / 4):
                if k == 0:
                    break
                continue
            s = np.round(s, nd)
            rings.append(s.tolist())
        if rings:
            out.append(rings)
    if not out:
        return None
    return {"type": "MultiPolygon", "coordinates": out} if len(out) > 1 else {"type": "Polygon", "coordinates": out[0]}


def centroid_bbox(geom):
    A = cx = cy = 0.0
    xs, ys = [], []
    for poly in polys_of(geom):
        for k, ring in enumerate(poly):
            r = np.asarray(ring, float)[:, :2]
            xs.append(r[:, 0]); ys.append(r[:, 1])
            x, y = r[:, 0], r[:, 1]
            x1, y1 = np.roll(x, -1), np.roll(y, -1)
            c = x * y1 - x1 * y
            a = c.sum() / 2
            A += a
            cx += ((x + x1) * c).sum() / 6
            cy += ((y + y1) * c).sum() / 6
    X, Y = np.concatenate(xs), np.concatenate(ys)
    bbox = [round(float(X.min()), 5), round(float(Y.min()), 5), round(float(X.max()), 5), round(float(Y.max()), 5)]
    if abs(A) < 1e-12:
        return [round(float(X.mean()), 5), round(float(Y.mean()), 5)], bbox
    return [round(cx / A, 5), round(cy / A, 5)], bbox


def point_loc(lon, lat, sources, note, d=0.06):
    return {"boundary_file": None, "boundary_source_tier": "approx", "approx": True, "resolution": "approx",
            "centroid": [round(lon, 5), round(lat, 5)],
            "bbox": [round(lon - d, 5), round(lat - d, 5), round(lon + d, 5), round(lat + d, 5)],
            "sources": sources, "boundary_note": note}


# ---------------------------------------------------------------- shared
GRAPES = json.loads((DATA / "grapes" / "index.json").read_text())
G_BY_VIVC = {g["vivc"]: g["id"] for g in GRAPES}
G_KEYS = {}
for g in GRAPES:
    for k in {norm(g["name"]), norm(g["prime"]), *(norm(s) for s in g["syn"])}:
        if k:
            G_KEYS.setdefault(k, set()).add(g["id"])
EAMB = json.loads((RAW / "eambrosia_wine.json").read_text())
EAMB_UI = "https://ec.europa.eu/agriculture/eambrosia/geographical-indications-register/"


def eamb_source(r):
    return {"url": EAMB_UI, "title": f"eAmbrosia {r['fileName']} — {r['protectedName']}",
            "publisher": "European Commission, DG AGRI (eAmbrosia)", "accessed": EAMB["accessed"], "tier": "official",
            "note": f"Public API record id {r['id']}"}


def ddmmyyyy(s):
    return dt.datetime.strptime(s, "%d/%m/%Y").date().isoformat() if s else None


# ================================================================= USA
# Dates the UC Davis dataset has wrong, read in each final rule (effective date). The rules of us-virginias-eastern-shore
# and us-warren-hills could not be opened: theirs is the publication date in the TTB list and the eCFR citation.
AVA_DATES = {
    "us-alexandria-lakes": "2005-08-01",
    "us-alisos-canyon": "2020-09-24",
    "us-chehalem-mountains": "2006-12-27",
    "us-coombsville": "2012-01-13",
    "us-high-valley": "2005-08-01",
    "us-leelanau-peninsula": "1982-04-29",
    "us-mississippi-delta": "1984-10-01",
    "us-niagara-escarpment": "2005-10-11",
    "us-old-mission-peninsula": "1987-07-08",
    "us-ozark-highlands": "1987-09-30",
    "us-shenandoah-valley": "1983-01-27",
    "us-southeastern-new-england": "1984-04-27",
    "us-tip-of-the-mitt": "2016-08-22",
    "us-umpqua-valley": "1984-04-30",
    "us-virginias-eastern-shore": "1991-01-02",
    "us-warren-hills": "1988-08-08",
}


def us_records():
    meta = json.loads((RAW / "us_ava" / "meta.json").read_text())
    feats = json.loads((RAW / "us_ava" / "avas.geojson").read_text())["features"]
    ucd = {"url": meta["repo"], "title": meta["title"], "publisher": meta["publisher"], "accessed": meta["accessed"],
           "tier": "scholarly", "note": f"Commit {meta['commit_at_download'][:10]}; boundaries digitised from the descriptions in 27 CFR part 9."}
    eu = {r["fileName"]: r for r in EAMB["results"] if r["countryId"] == "us"}
    eu_by_name = {"Napa Valley": eu.get("PDO-US-17738"), "Willamette Valley": eu.get("PGI-US-02439")}
    ids, recs = {}, []
    for f in feats:
        p = f["properties"]
        rid = "us-" + slug(p["name"])
        assert rid not in ids.values(), rid
        ids[p["name"]] = rid
    (BND / "us").mkdir(parents=True, exist_ok=True)
    for f in feats:
        p = f["properties"]
        rid = ids[p["name"]]
        sec = nn(p.get("cfr_index"))
        cfr = {"url": f"https://www.ecfr.gov/current/title-27/chapter-I/subchapter-A/part-9/subpart-C/section-{sec}" if sec else
               "https://www.ecfr.gov/current/title-27/chapter-I/subchapter-A/part-9",
               "title": f"27 CFR § {sec} {p['name']}" if sec else "27 CFR part 9, American Viticultural Areas",
               "publisher": "Alcohol and Tobacco Tax and Trade Bureau (TTB), Electronic Code of Federal Regulations",
               "accessed": TODAY, "tier": "official",
               "note": "Legal reference. The build could not download eCFR pages directly; the section number, date and boundary "
                       "text come from the UC Davis dataset, which copies them from the CFR."}
        p["created"] = AVA_DATES.get(rid, p.get("created"))
        year = int(p["created"][:4]) if nn(p.get("created")) else None
        cls = {"scheme": "United States: American Viticultural Areas (27 CFR part 9)", "level": "AVA", "eu_type": None,
               **({"register_id": f"27 CFR § {sec}"} if sec else {}), "status": "registered",
               "year_created": ({"value": year, "unit": "year", "sources": [ucd, cfr],
                                 "note": (f"The final rule was published on {p['created']}. The day it took effect could not be checked."
                                          if rid in ("us-virginias-eastern-shore", "us-warren-hills") else f"The AVA took effect on {p['created']}.")} if year else
                                {"value": None, "note": "The dataset gives no date for this AVA."}),
               "governing_body": "Alcohol and Tobacco Tax and Trade Bureau (TTB), US Department of the Treasury"}
        e = eu_by_name.get(p["name"])
        if e:
            cls["eu_register_id"] = e["fileName"]
            cls["eu_protection_date"] = ddmmyyyy(e["registrationDate"])
            cls["eu_note"] = (f"Also protected in the EU as a {e['geographicalIndicatorTypeCode']} of a non-EU country "
                              f"({e['fileName']}).")
        within = [ids[w] for w in (nn(p.get("within")) or "").split("|") if w and w in ids]
        contains = [ids[w] for w in (nn(p.get("contains")) or "").split("|") if w and w in ids]
        geom = simplify_geom(f["geometry"], 0.0015, 5)
        cen, bbox = centroid_bbox(f["geometry"])
        (BND / "us" / f"{rid}.geojson").write_text(json.dumps(
            {"type": "FeatureCollection", "features": [{"type": "Feature", "properties": {"id": rid, "register_id": cls.get("register_id"),
                                                                                         "source": "UC Davis AVA Digitizing Project (CC0)"},
                                                        "geometry": geom}]}, separators=(",", ":")))
        name = {"local": p["name"], "en": p["name"]}
        aka = [a for a in (nn(p.get("aka")) or "").split("|") if a]
        if aka:
            name["alt"] = aka
        states = [s for s in (nn(p.get("state")) or "").split("|") if s]
        rec = {"id": rid, "name": name, "country": "US", "parent": within[0] if within else None, "children": contains,
               "classification": cls, "identity_sources": [ucd, cfr] + ([eamb_source(e)] if e else []),
               "completeness": {"phase": "partial", "expert_reviewed": False,
                                "missing": ["soil, history, highlights, food", "sommelier layer"]},
               "location": {"boundary_file": f"boundaries/us/{rid}.geojson", "boundary_source_tier": "scholarly",
                            "approx": False, "resolution": "register_polygon", "centroid": cen, "bbox": bbox, "sources": [ucd],
                            "boundary_note": "Digitised by UC Davis from the boundary description in 27 CFR part 9. TTB's "
                                             "description and the USGS maps it names are the legal boundary."},
               "grapes": {"permitted": [], "unresolved": [],
                          "note": "An AVA sets no list of grape varieties. A wine labelled with the AVA's name must have at least "
                                  "85% of its grapes grown inside the AVA, and must be fully finished in the State, or one of the "
                                  "States, where the AVA lies (27 CFR 4.25(e)(3)).",
                          "sources": [{"url": "https://www.ecfr.gov/current/title-27/chapter-I/subchapter-A/part-4/subpart-C/section-4.25",
                                       "title": "27 CFR § 4.25 Appellations of origin", "publisher": "TTB, Electronic Code of Federal Regulations",
                                       "accessed": TODAY, "tier": "official"}]},
               "official_texts": {"boundary": {"text": p["boundary_description"].strip(), "lang": "en", "machine_translated": False,
                                               "sources": [cfr, ucd]}} if nn(p.get("boundary_description")) else {}}
        if len(within) > 1:
            cls["also_within"] = within[1:]
        if states:
            cls["us_states"] = states
        if not rec["official_texts"]:
            del rec["official_texts"]
        recs.append(rec)
    return recs


# ================================================================= Spain
CAND = {"url": "https://doi.org/10.6084/m9.figshare.19312100.v1",
        "title": "Wine PDO regulatory information by PDO (PDO_EU_id.csv), Candiago et al. 2022, Sci Data 9:394",
        "publisher": "Candiago S. et al. (Eurac Research), figshare, CC0; extracted from eAmbrosia product specifications",
        "accessed": "2026-12-11", "tier": "scholarly",
        "note": "Snapshot of specifications as of 2021-11-04; later amendments not reflected"}
STATUS = {"Registered": "registered", "Applied": "applied", "Published": "published"}
PRINC = re.compile(r"^\s*\d{1,2}\.\s*(PRINCIPALES UVAS|UVAS DE VINIFICACI[ÓO]N\s*$|VARIEDAD)", re.I)


def es_municipalities():
    b = json.loads((RAW / "es_wikidata" / "es_muni.json").read_text())["results"]["bindings"]
    # Catalan (and some other regional) municipalities carry their own Wikidata class, queried separately
    b += json.loads((RAW / "es_wikidata" / "es_muni_regional.json").read_text())["results"]["bindings"]
    b += json.loads((RAW / "es_wikidata" / "es_ine.json").read_text())["results"]["bindings"]
    by = {}
    for x in b:
        m = re.match(r"Point\(([-\d.]+) ([-\d.]+)\)", x["coord"]["value"])
        if not m:
            continue
        q = x["item"]["value"].rsplit("/", 1)[1]
        by.setdefault(norm(x["name"]["value"]), {})[q] = (float(m.group(1)), float(m.group(2)))
    return by


def muni_key(n):
    n = n.strip()
    m = re.match(r"^(.*),\s*(El|La|Los|Las|L'|Els|Les|O|A|Os|As|Es|Sa|Ses)$", n, re.I)
    if m:
        art = m.group(2)
        n = f"{art}{m.group(1)}" if art.endswith("'") else f"{art} {m.group(1)}"
    return norm(n)


def es_location(row, munis, wd_item):
    pts, miss = [], 0
    for n in (row["Municip_nam"] if row else "").split("/"):
        if not n.strip() or n.strip() == "na":
            continue
        c = munis.get(muni_key(n)) or munis.get(norm(n))
        if not c:
            miss += 1
            continue
        pts.append(list(c.values()))
    listed = len(pts) + miss
    if pts and len(pts) >= max(1, 0.3 * listed):
        single = [p[0] for p in pts if len(p) == 1]
        med = np.median(np.array(single if single else [p[0] for p in pts]), axis=0)
        xy = np.array([min(p, key=lambda c: (c[0] - med[0]) ** 2 + (c[1] - med[1]) ** 2) for p in pts])
        if len(xy) >= 3:  # drop same-name places far from the rest (a namesake elsewhere in Spain)
            d = np.hypot(xy[:, 0] - med[0], (xy[:, 1] - med[1]))
            xy = xy[d < max(1.5, 3 * np.median(d))]
        # marker at the densest cluster, so an area spread over several provinces is not placed between them
        dd = np.hypot(xy[:, None, 0] - xy[None, :, 0], xy[:, None, 1] - xy[None, :, 1])
        core = xy[dd[int(np.argmax((dd < 0.5).sum(1)))] < 0.5]
        lon, lat = core.mean(axis=0)
        n = len(xy)
        bbox = [round(float(xy[:, 0].min()) - .03, 5), round(float(xy[:, 1].min()) - .03, 5),
                round(float(xy[:, 0].max()) + .03, 5), round(float(xy[:, 1].max()) + .03, 5)]
        loc = point_loc(float(lon), float(lat), [CAND, {"url": "https://query.wikidata.org/", "title": "Wikidata: coordinates of Spanish municipalities",
                                                        "publisher": "Wikidata (CC0)", "accessed": TODAY, "tier": "secondary",
                                                        "note": "Saved as pipeline/raw/es_wikidata/es_muni.json, es_muni_regional.json and es_ine.json"}],
                        f"Centre of the main cluster of the {n} municipalities placed from the product specification's list"
                        + (f" ({miss} names could not be placed)" if miss else "") + ". This is a marker, not the boundary.")
        loc["bbox"] = bbox
        return loc
    if wd_item and wd_item.get("coord"):
        lon, lat = wd_item["coord"]
        return point_loc(lon, lat, [{"url": f"https://www.wikidata.org/wiki/{wd_item['q']}", "title": f"Wikidata {wd_item['q']}: {wd_item['label']}",
                                     "publisher": "Wikidata (CC0)", "accessed": TODAY, "tier": "secondary"}],
                         "Coordinate that Wikidata gives for this geographical indication. This is a marker, not the boundary.", d=0.3)
    return None


def principal_from_sd(text, permitted):
    lines = text.splitlines()
    out, names = [], {}
    for i, l in enumerate(lines):
        if PRINC.match(l):
            for l2 in lines[i + 1:i + 60]:
                s = l2.strip()
                if not s:
                    continue
                if re.match(r"^\d{1,2}\.\s+[A-ZÁÉÍÓÚÑ]", s) or re.match(r"^(FICHA|N[úu]mero de expediente|\d+\s*/\s*\d+$)", s):
                    if re.match(r"^\d{1,2}\.\s", s):
                        break
                    continue
                for part in s.split(","):
                    k = norm(part)
                    ids = G_KEYS.get(k, set())
                    pick = ids & set(permitted) if permitted else ids
                    if len(pick) == 1:
                        gid = next(iter(pick))
                        if gid not in out:
                            out.append(gid)
                            names[gid] = s.title()
                        break
            break
    return out, names


def es_lang(t):
    ca = len(re.findall(r"\b(els|amb|dels|vins|aquest|zona de producció)\b", t, re.I))
    es = len(re.findall(r"\b(los|con|del|vinos|este|las)\b", t, re.I))
    return "ca" if ca > es else "es"


def es_records():
    munis = es_municipalities()
    wd = {}
    for x in json.loads((RAW / "es_wikidata" / "es_wd.json").read_text())["results"]["bindings"]:
        c = re.match(r"Point\(([-\d.]+) ([-\d.]+)\)", x.get("coord", {}).get("value", ""))
        wd[x["id"]["value"]] = {"q": x["item"]["value"].rsplit("/", 1)[1], "label": x.get("itemLabel", {}).get("value", ""),
                                "coord": (float(c.group(1)), float(c.group(2))) if c else None}
    cand = {r["PDOid"]: r for r in csv.DictReader(open(RAW / "eu_pdo" / "PDO_EU_id.csv", encoding="utf-8-sig")) if r["Country"] == "ES"}
    res = json.loads((RAW / "eu_variety_resolution.json").read_text())
    recs, merged, used = [], {}, set()
    for r in EAMB["results"]:
        if r["countryId"] != "es" or r["status"] not in STATUS:
            continue
        name = r["protectedName"].strip()
        typ = r["geographicalIndicatorTypeCode"]
        key = (name, typ)
        if key in merged:
            m = merged[key]
            m["classification"].setdefault("other_register_ids", []).append(r["fileName"])
            m["identity_sources"].append(eamb_source(r))
            continue
        parts = [x.strip() for x in name.split(" / ")]
        rid = "es-" + slug(parts[0])
        if rid in used:
            rid += "-" + typ.lower()
        used.add(rid)
        n = {"local": parts[0]}
        if len(parts) > 1:
            n["alt"] = parts[1:]
        cls = {"scheme": "EU PDO/PGI (Reg. (EU) 2024/1143 & 1308/2013)", "level": typ, "eu_type": typ, "register_id": r["fileName"],
               "status": STATUS[r["status"]],
               "year_created": {"value": None, "note": "The EU register gives only the date of EU protection; the date of the "
                                                       "national recognition (Spanish or regional order) is not in the sources "
                                                       "loaded so far."},
               "governing_body": None}
        if r.get("registrationDate"):
            cls["eu_protection_date"] = ddmmyyyy(r["registrationDate"])
        rec = {"id": rid, "name": n, "country": "ES", "parent": None, "children": [], "classification": cls,
               "identity_sources": [eamb_source(r)],
               "completeness": {"phase": "partial", "expert_reviewed": False,
                                "missing": ["boundary", "hierarchy", "ageing and must-weight rules", "soil, history, highlights, food",
                                            "sommelier layer"]}}
        row = cand.get(r["fileName"])
        permitted, unresolved, spec_names = [], [], {}
        if row:
            for col in ("Varieties_OIV", "Varieties_Other"):
                for x in (row[col] or "").split("/"):
                    x = x.strip()
                    if not x or x == "na":
                        continue
                    v = res.get(x, {})
                    gid = G_BY_VIVC.get(v.get("vivc"))
                    if gid:
                        if gid not in permitted:
                            permitted.append(gid)
                            spec_names[gid] = re.sub(r"\s+(B|N|Rs|G|Rg)$", "", x)
                    else:
                        unresolved.append({"name": x, "why": v.get("why") or "not found"})
        sd_file = RAW / "specs" / f"{r['fileName']}_sd0.txt"
        sd_meta = RAW / "specs" / f"{r['fileName']}.json"
        principal, pnames = ([], {})
        sd_src = None
        if sd_file.exists():
            txt = sd_file.read_text(errors="ignore")
            principal, pnames = principal_from_sd(txt, permitted)
            doc = json.loads(sd_meta.read_text())["docs"][0] if sd_meta.exists() else {}
            sd_src = {"url": EAMB_UI, "title": f"eAmbrosia single document {r['fileName']}",
                      "publisher": "European Commission, eAmbrosia (EU geographical indications register)",
                      "accessed": doc.get("accessed", TODAY), "tier": "official",
                      "note": f"Downloaded from {doc.get('url', 'the eAmbrosia attachments API')}; text saved as pipeline/raw/specs/{sd_file.name}."}
            desc, link = extract(sd_file)
            ot = {}
            for k, t in (("wine", desc), ("link", link)):
                if t and len(t) > 80:
                    ot[k] = {"text": t, "original": t, "lang": es_lang(t), "machine_translated": False, "translated_by": None,
                             "sources": [sd_src]}
            if ot:
                rec["official_texts"] = ot
        if permitted or principal:
            gr = {"permitted": sorted(permitted) if permitted else [], "unresolved": unresolved, "sources": []}
            if permitted:
                gr["sources"].append(CAND)
                gr["spec_names"] = spec_names
            if principal:
                gr["principal"] = principal
                gr["sources"].append(sd_src)
                for g, nm in pnames.items():
                    gr.setdefault("spec_names", {}).setdefault(g, nm)
            gr["note"] = ("Main grapes as the single document lists them; the full list is every variety the product "
                          "specification permits." if principal and permitted else
                          "Main grapes as the single document lists them; the full permitted list is not in the sources loaded "
                          "so far." if principal else
                          "Every variety the product specification permits. The single document's list of main grapes could "
                          "not be read for this area.")
            rec["grapes"] = gr
        if row:
            rules = {}
            for k, col in (("max_yield_hl_ha", "Maximum_yield_hl"), ("max_yield_kg_ha", "Maximum_yield_kg"),
                           ("min_planting_density_vines_ha", "Minimum_planting_density")):
                try:
                    rules[k] = float(row[col])
                except (TypeError, ValueError):
                    pass
            if row["Irrigation"] and row["Irrigation"] != "na":
                rules["irrigation"] = row["Irrigation"].lower()
            cats = [c.strip() for c in (row["Category_of_wine_product"] or "").split("/") if c.strip()]
            rec["styles"] = {"eu_categories": cats, "rules": rules, "sources": [CAND]}
        loc = es_location(row, munis, wd.get(r["appUniqueId"]))
        if row and row["PDOid"] == "PDO-ES-A1132":  # the table lists Alicante's towns for Valdeorras
            import fix_valdeorras_location
            loc = fix_valdeorras_location.location()
        if loc:
            rec["location"] = loc
        merged[key] = rec
        recs.append(rec)
    return recs


# ================================================================= Australia
AU_LEVEL = {"State": "State GI", "Super Zone": "Super zone", "Zone": "Zone", "Region": "Region", "Sub-Region": "Sub-region"}
AU_STATE = {"Barossa": "South Australia", "Big Rivers": "New South Wales", "Central Ranges": "New South Wales",
            "Central Victoria": "Victoria", "Far North": "South Australia", "Fleurieu": "South Australia",
            "Greater Perth": "Western Australia", "Hunter Valley": "New South Wales", "Limestone Coast": "South Australia",
            "Lower Murray": "South Australia", "Mount Lofty Ranges": "South Australia", "North East Victoria": "Victoria",
            "Northern Rivers": "New South Wales", "Northern Slopes": "New South Wales", "Queensland": "Queensland",
            "South Coast": "New South Wales", "Southern New South Wales": "New South Wales", "South West Australia": "Western Australia",
            "Port Phillip": "Victoria", "Western Victoria": "Victoria", "North West Victoria": "Victoria"}
AU_REJECT = {"Hunter", "Geographe"}  # the only same-name places Wikidata offers are elsewhere or a single suburb


def au_place(name, state, by):
    best, bs = None, -99
    for x in by.get(name, []):
        d = x.get("desc", {}).get("value", "").lower()
        s = 0
        if "wine" in d or "geographical indication" in d:
            s += 10
        if state and state.lower() in d:
            s += 3
        if any(k in d for k in ["town", "locality", "region", "valley", "island", "city", "peninsula", "range", "mountain", "plain", "parish", "river in new south wales"]):
            s += 2
        if any(k in d for k in ["electoral", "station", "weather", "cutter", "suburb of sydney", "hundred", "county of", "darwin"]):
            s -= 5
        if s > bs:
            best, bs = x, s
    if best is None or bs < 2 or name in AU_REJECT:
        return None
    m = re.match(r"Point\(([-\d.]+) ([-\d.]+)\)", best["coord"]["value"])
    return {"q": best["item"]["value"].rsplit("/", 1)[1], "desc": best.get("desc", {}).get("value", ""),
            "lon": float(m.group(1)), "lat": float(m.group(2))}


def au_records():
    meta = json.loads((RAW / "au_gi" / "register.meta.json").read_text())
    src = {k: meta[k] for k in ("url", "title", "publisher", "accessed", "tier")}
    src["note"] = "Rows saved as pipeline/raw/au_gi/register.txt."
    by = {}
    for x in json.loads((RAW / "au_gi" / "wikidata_places.json").read_text())["results"]["bindings"]:
        by.setdefault(x["l"]["value"], []).append(x)
    rows = [l.rstrip("\n").split(" | ") for l in (RAW / "au_gi" / "register.txt").read_text().splitlines() if l.strip()]
    recs, byname = [], {}
    for name, typ, zone, date in rows:
        if typ == "Country":
            continue
        if name in byname:  # listed once per zone (e.g. Murray Darling, Swan Hill)
            byname[name]["_zones"].append(zone)
            continue
        d = dt.datetime.strptime(date, "%d %B %Y").date()
        rid = "au-" + slug(name)
        level = AU_LEVEL[typ]
        if name == "Northern Rivers":
            level = "Zone"  # the register's zone list shows it under Region; it is the zone of Hastings River
        rec = {"id": rid, "name": {"local": name, "en": name}, "country": "AU", "parent": None, "children": [],
               "classification": {"scheme": "Australia: Register of Protected Geographical Indications and Other Terms (Wine Australia Act 2013)",
                                  "level": level, "eu_type": None, "status": "registered",
                                  "year_created": {"value": d.year, "unit": "year", "sources": [src],
                                                   "note": f"Entered on the Register of Protected GIs on {d.isoformat()}."},
                                  "governing_body": "Geographical Indications Committee, Wine Australia"},
               "identity_sources": [src],
               "completeness": {"phase": "partial", "expert_reviewed": False,
                                "missing": ["boundary", "soil, history, highlights, food", "sommelier layer"]},
               "grapes": {"permitted": [], "unresolved": [],
                          "note": "An Australian GI sets no list of grape varieties. How much of a wine must come from the GI to "
                                  "use its name is set by the blending rules of the Wine Australia Regulations.",
                          "sources": [{"url": "https://www.wineaustralia.com/labelling/further-information/the-blending-rules",
                                       "title": "The blending rules", "publisher": "Wine Australia", "accessed": TODAY, "tier": "official"}]},
               "_zones": [zone]}
        if name == "Northern Rivers":
            rec["classification"]["level_note"] = "Listed among the zones; the register's type column reads Region."
        recs.append(rec)
        byname[name] = rec
    for rec in recs:
        zones = [z for z in rec.pop("_zones") if z != "—"]
        zs = [re.sub(r" Zone$", "", z) for z in zones]
        par = [byname[z]["id"] for z in zs if z in byname]
        if par:
            rec["parent"] = par[0]
            if len(par) > 1:
                rec["classification"]["also_within"] = par[1:]
        if zones:
            rec["classification"]["zone_as_listed"] = "; ".join(zones)
        if rec["classification"]["level"] in ("Region", "Sub-region"):
            st = AU_STATE.get(zs[0]) if zs else None
            p = au_place(rec["name"]["local"], st, by)
            if p:
                rec["location"] = point_loc(p["lon"], p["lat"], [{"url": f"https://www.wikidata.org/wiki/{p['q']}",
                                                                   "title": f"Wikidata {p['q']}: {rec['name']['local']} ({p['desc']})",
                                                                   "publisher": "Wikidata (CC0)", "accessed": TODAY, "tier": "secondary"}],
                                            f"Point at the place the GI is named after (Wikidata: {p['desc']}), not the GI boundary. "
                                            "Wine Australia publishes the boundaries, but its map service could not be reached "
                                            "from this build environment.")
    kids = {}
    for rec in recs:
        if rec["parent"]:
            kids.setdefault(rec["parent"], []).append(rec["id"])
    for rec in recs:
        rec["children"] = sorted(kids.get(rec["id"], []))
    return recs


# ================================================================= countries
NE_NAMES = {"US": "United States of America", "ES": "Spain", "AU": "Australia"}
C_INFO = {"US": ("United States", "United States", "new"), "ES": ("Spain", "España", "old"), "AU": ("Australia", "Australia", "new")}
REGISTERS = {"US": ["TTB American Viticultural Areas (27 CFR part 9) - https://www.ttb.gov/wine/american-viticultural-area-ava",
                    "UC Davis AVA Digitizing Project (boundaries) - https://github.com/UCDavisLibrary/ava"],
             "ES": ["eAmbrosia (EU register of geographical indications) - https://ec.europa.eu/agriculture/eambrosia/geographical-indications-register/"],
             "AU": ["Wine Australia Register of Protected GIs and Other Terms - https://wineaustralia.com/labelling/register-of-protected-gis-and-other-terms/geographical-indications"]}
OIV_SRC = {"url": "https://www.oiv.int/what-we-do/data-discovery-report", "title": "OIV Statistical Database (wine production, vineyard surface area)",
           "publisher": "International Organisation of Vine and Wine (OIV)", "accessed": "2026-12-10", "tier": "official"}
NE_SRC = {"url": "https://www.naturalearthdata.com/downloads/10m-cultural-vectors/", "title": "Natural Earth 1:10m Admin 0 countries",
          "publisher": "Natural Earth (public domain)", "accessed": TODAY, "tier": "reference"}


def oiv_latest(oiv_name):
    import openpyxl
    ws = openpyxl.load_workbook(RAW / "oiv_wine_vineyard.xlsx").active
    best = {}
    for row in ws.iter_rows(min_row=4, values_only=True):
        cont, name, prod, var, year, unit, q = row[:7]
        if name != oiv_name or q in (None, "") or not isinstance(q, (int, float)) or q <= 0:
            continue
        u = str(unit).replace("\xa0", " ").strip() if unit is not None else ""
        k = "wine" if (prod == "Wine" and u == "1000 hl") else "vine" if u == "ha" else None
        if k and (k not in best or year > best[k][0]):
            best[k] = (year, float(q))
    return best


def countries():
    ne = {f["properties"]["NAME"]: f for f in json.loads((RAW / "ne" / "ne_10m_admin_0_countries.geojson").read_text())["features"]}
    g = json.loads((WEB / "countries.geojson").read_text())
    g["features"] = [f for f in g["features"] if f["properties"]["iso"] not in NE_NAMES]
    web = [c for c in json.loads((WEB / "countries.json").read_text()) if c["iso"] not in NE_NAMES]
    full = [c for c in json.loads((DATA / "countries.json").read_text()) if c["iso2"] not in NE_NAMES]
    oiv_names = {"US": "United States of America", "ES": "Spain", "AU": "Australia"}
    for iso, nm in NE_NAMES.items():
        f = ne[nm]
        p = f["properties"]
        geom = simplify_geom(f["geometry"], 0.03, 3, min_area=0.002)
        en, local, world = C_INFO[iso]
        g["features"].append({"type": "Feature", "properties": {"iso": iso, "name": en, "local": local, "status": "wine",
                                                                "lbl": [round(p["LABEL_X"], 2), round(p["LABEL_Y"], 2), p["LABELRANK"]]},
                              "geometry": geom})
        o = oiv_latest(oiv_names[iso])
        oiv = {"listed": True, "oiv_name": oiv_names[iso]}
        for k, key, unit in (("wine", "wine_production_khl", "1000 hl"), ("vine", "vineyard_area_ha", "ha")):
            oiv[key] = ({"value": o[k][1], "unit": unit, "year": o[k][0], "sources": [OIV_SRC]} if k in o else
                        {"value": None, "note": "No positive value in the OIV database"})
        note = {"US": "American Viticultural Areas only; state and county appellations are not listed.",
                "ES": "EU-registered PDOs and PGIs. Spanish quality tiers inside a PDO (Vino de Pago, Calificada) are not split out yet.",
                "AU": "All registered GIs: states, zones, regions and sub-regions. Tasmania is a State GI with no regions of its own."}[iso]
        web.append({"iso": iso, "name": en, "local": local, "status": "wine", "world": world, "note": note, "political_note": None,
                    "overseas_of": None, "register": {"status": "official_loaded", "registers": REGISTERS[iso]}, "oiv": oiv,
                    "sources": [OIV_SRC, NE_SRC]})
        full.append({"id": iso.lower(), "iso2": iso, "name": {"local": local, "en": en}, "status": "wine", "world": world, "oiv": oiv,
                     "region_register": {"status": "official_loaded", "registers": REGISTERS[iso], "note": note},
                     "sources": [OIV_SRC, NE_SRC]})
    web.sort(key=lambda c: c["name"])
    full.sort(key=lambda c: c["name"]["en"])
    (WEB / "countries.geojson").write_text(json.dumps(g, ensure_ascii=False, separators=(",", ":")))
    (WEB / "countries.json").write_text(json.dumps(web, ensure_ascii=False, separators=(",", ":")))
    (DATA / "countries.json").write_text(json.dumps(full, ensure_ascii=False, indent=1))


# ================================================================= write
def main():
    for pre in ("us-", "es-", "au-"):
        for f in REG.glob(pre + "*.json"):
            f.unlink()
    recs = us_records() + es_records() + au_records()
    for r in recs:
        (REG / f"{r['id']}.json").write_text(json.dumps(r, ensure_ascii=False, indent=1))
    # grape back-links
    back = {}
    for f in REG.glob("*.json"):
        if f.name == "index.json":
            continue
        r = json.loads(f.read_text())
        for gid in set(((r.get("grapes") or {}).get("permitted") or []) + ((r.get("grapes") or {}).get("principal") or [])):
            back.setdefault(gid, set()).add(r["id"])
    idx = json.loads((DATA / "grapes" / "index.json").read_text())
    for g in idx:
        gf = DATA / "grapes" / f"{g['id']}.json"
        gr = json.loads(gf.read_text())
        new = sorted(back.get(g["id"], set()))
        if new != gr.get("regions"):
            gr["regions"] = new
            gf.write_text(json.dumps(gr, ensure_ascii=False, indent=1))
        g["n_regions"] = len(new)
    (DATA / "grapes" / "index.json").write_text(json.dumps(idx, ensure_ascii=False, separators=(",", ":")))
    # region index
    ip = REG / "index.json"
    if ip.exists():
        ix = json.loads(ip.read_text())
        if isinstance(ix, list) and ix and isinstance(ix[0], dict):
            keep = [x for x in ix if not str(x.get("id", "")).startswith(("us-", "es-", "au-"))]
            for r in recs:
                keep.append({"id": r["id"], "name": r["name"]["local"], "alt": r["name"].get("alt"), "translit": None,
                             "country": r["country"], "type": r["classification"]["level"],
                             "status": r["classification"]["status"], "register_id": r["classification"].get("register_id")})
            ip.write_text(json.dumps(keep, ensure_ascii=False, indent=0))
    countries()
    from collections import Counter
    c = Counter(r["country"] for r in recs)
    print("records:", dict(c), "| with marker:", Counter(r["country"] for r in recs if r.get("location", {}).get("centroid")),
          "| ES with grapes:", sum(1 for r in recs if r["country"] == "ES" and r.get("grapes")),
          "| ES main grapes:", sum(1 for r in recs if r["country"] == "ES" and (r.get("grapes") or {}).get("principal")),
          "| ES official texts:", sum(1 for r in recs if r["country"] == "ES" and r.get("official_texts")))


if __name__ == '__main__':
    main()
