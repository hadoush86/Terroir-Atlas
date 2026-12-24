"""What each region page does not have, and why, in plain words (data/regions/<id>.json "gaps").

The wine data audit (December 2026) asked that nothing be missing without a reason. This step looks at every region
record and its wine file and writes two short lists that the region panel shows to everyone:

- gaps.items: a fact the page lacks (a grape list, a wine colour, the year created, a wine basin...) or a name that could
  not be matched, each with the reason;
- gaps.checks: figures and links that look unusual but are shown as the official source gives them, with why.

Nothing is filled in here; this step only explains. Run after build_wines.py (it reads data/wines) and before build_web.
"""
if __name__ == '__main__':  # before the imports: these need packages the check may not have
    from published import base_step
    base_step(__file__)
import json
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parents[2]
DATA, RAW, CONF = ROOT / "data", ROOT / "pipeline" / "raw", ROOT / "pipeline" / "config"
TODAY = "2026-12-15"

GRAPES = {g["id"]: g for g in json.loads((DATA / "grapes" / "index.json").read_text())}

# Kinds of name that certify only where the grapes were grown: their rules set no grape list for the area.
GEO_ONLY = {
    "US": "An American Viticultural Area (AVA) certifies only where the grapes were grown; federal rules set no grape list for it.",
    "AU": "An Australian geographical indication certifies only where the grapes were grown; it sets no grape list.",
    "NZ": "A New Zealand geographical indication certifies only where the grapes were grown; it sets no grape list.",
    "ZA": "A Wine of Origin area certifies where the grapes were grown; it has no grape list of its own (the national list of approved varieties applies).",
    "CL": "Chile's wine zones (Decreto 464) certify where the grapes were grown; an area has no grape list of its own (the national list of varieties applies).",
    "AR": "An Argentine geographical indication (I.G.) certifies where the grapes were grown; it sets no grape list of its own.",
}
UK_ONLY = "This name is listed here from the UK register of protected names, which records the name only, without grape rules."


def why_unresolved(u):
    w = (u.get("why") or "") if isinstance(u, dict) else ""
    if w.startswith("ambiguous") or w.startswith("fits more than one") or "homonym" in w or w == "no single VIVC match":
        return "VIVC, the international variety catalogue, uses the name for more than one variety, and the rules don't say which"
    if w.startswith("not found in VIVC") or w in ("not in VIVC", "no VIVC match found"):
        return "VIVC, the international variety catalogue, has no variety by this name"
    if w == "colour mismatch":
        return "the name fits a variety in VIVC, but its berry colour differs from the colour the rules give"
    if w.startswith("generic"):
        return "the rules name a group of varieties, not one variety"
    if w.startswith("no exact match") or "not in the atlas grape list" in w or "not among the grapes" in w:
        return "no variety in the atlas grape list goes by this name"
    if "names it, but it fits no single variety" in w:
        return "the official document names it, but it fits no single variety in the atlas grape list"
    if w:
        return w[0].upper() + w[1:] if len(w) < 140 else "could not be matched to one variety"
    return "could not be matched to one variety in VIVC, the international variety catalogue"


def name_of(u):
    return re.sub(r"\s+(N|B|Rs|G|Gr|Rg)\.?$", "", (u.get("name") if isinstance(u, dict) else str(u)) or "").strip()


def no_grape_reason(r, sd_meta):
    cl = r["classification"]
    cc = r["country"]
    if cl.get("status") == "unregulated":
        return "No official wine rules apply to this area, so there is no grape list."
    if "UK GI register" in (cl.get("scheme") or ""):
        return UK_ONLY
    if cc in GEO_ONLY and not (cc == "AR" and cl.get("level") != "I.G."):
        return GEO_ONLY[cc]
    if cc == "CH":
        return "Swiss grape lists are set in each canton's wine rules, which are not in the sources loaded so far."
    rid = cl.get("register_id") or ""
    meta = sd_meta.get(rid)
    if meta is not None:
        if not meta.get("docs"):
            return ("The EU register (eAmbrosia) holds no single document or product specification file for this name, and the "
                    "national copy of the rules could not be reached from here.")
        txt = ""
        for d in meta["docs"]:
            p = RAW / "specs" / (d.get("text_file") or "")
            if d.get("text_file") and p.exists():
                txt += p.read_text(errors="ignore")
        if re.search(r"HPA verordening|volledige rassenlijst", txt):
            return ("The single document leaves its grape list empty and refers to the Dutch national wine rules for the full "
                    "list, which are not in the sources loaded so far.")
        return "The official single document in the EU register leaves its grape section empty."
    if r.get("completeness", {}).get("phase") == "index":
        return "This area's rules have not been read yet; only its name and place are loaded so far."
    return "No official grape list in the sources loaded so far."


def main():
    sd_meta = {}
    for f in (RAW / "specs").glob("*.json"):
        try:
            j = json.loads(f.read_text())
            sd_meta[j.get("fileName") or f.stem] = j
        except ValueError:
            pass
    basins = json.loads((DATA / "derived" / "fr_basins.json").read_text())
    unplaced = set(basins.get("unplaced") or [])
    border = {c["id"]: c for c in json.loads((CONF / "border_overlap.json").read_text())["cases"]}
    notes = json.loads((CONF / "gap_notes.json").read_text())
    regions = {}
    for f in sorted((DATA / "regions").glob("*.json")):
        if f.name != "index.json":
            regions[f.stem] = (f, json.loads(f.read_text()))
    stats = {"regions_with_gaps": 0, "items": 0, "checks": 0}
    for rid, (f, r) in regions.items():
        cl = r["classification"]
        items, checks = [], []
        g = r.get("grapes") or {}
        wf = DATA / "wines" / f"{rid}.json"
        w = json.loads(wf.read_text()) if wf.exists() else None
        styles = ((w or {}).get("styles") or {}).get("list") or []

        # grapes
        if not (g.get("permitted") or g.get("principal") or g.get("roles")):
            if g.get("unresolved"):
                why = ("The official document names grape varieties, but none of them could be matched to one variety in the "
                       "atlas grape list; their names are listed below.")
            else:
                why = no_grape_reason(r, sd_meta)
            items.append({"what": "Grape varieties", "why": why})
        groups = {}
        for u in (g.get("unresolved") or []):
            groups.setdefault(why_unresolved(u), []).append(name_of(u))
        for u in (g.get("principal_unresolved") or []):
            groups.setdefault("named as a main grape, but it fits no single variety in the atlas grape list", []).append(name_of(u))
        for why, names in groups.items():
            names = [n for n in dict.fromkeys(names) if n]
            if names:
                items.append({"what": "Grape names not linked to a variety", "names": names[:30],
                              "why": why[0].upper() + why[1:] + "."})

        # wines of the appellation
        eu = cl.get("eu_type")
        if eu in ("PDO", "PGI") and not styles and r.get("completeness", {}).get("phase") != "index":
            st_note = (((w or {}).get("styles") or {}).get("note")) or ""
            items.append({"what": "Wine types", "why": st_note or
                          "The wine types this name covers have not been read from its specification yet."})
        nocol = [s["name"] for s in styles if not s.get("colour")]
        if nocol:
            items.append({"what": "Wine colour", "names": nocol[:20],
                          "why": "The specification names these wine types (for example sparkling or liqueur wine) without "
                                 "tying them to one colour."})
        unl = [f"{s['name']}: {x.get('name')}" for s in styles for x in (s.get("grapes") or []) if not x.get("id")]
        if unl:
            items.append({"what": "Grapes named for a wine but not linked", "names": unl[:20],
                          "why": "The specification names them for that wine, but each fits no single variety in VIVC."})
        perm = set(g.get("permitted") or []) | set(g.get("principal") or []) | set(g.get("secondary") or [])
        offlist = [f"{s['name']}: {x.get('name')}" for s in styles for x in (s.get("grapes") or [])
                   if x.get("id") and perm and x["id"] not in perm]
        if offlist:
            checks.append({"what": "Grapes named for a wine but missing from the permitted list", "names": offlist[:20],
                           "why": "The wine's own rules name them, but the area's permitted list comes from another copy of "
                                  "the rules; one of the two is probably older."})

        # identity
        if eu in ("PDO", "PGI") and not (cl.get("year_created") or {}).get("value"):
            ep = cl.get("eu_protection_date")
            items.append({"what": "Year the name was first recognised",
                          "why": "Not in the sources loaded so far." + (
                              f" The EU register dates its protection from {ep}; that is the register's date, often "
                              "later than the name's own history." if ep else "")})
        if r["country"] == "FR" and rid in unplaced:
            items.append({"what": "Wine basin", "why": basins.get("unplaced_note") or "Not placed in a basin."})

        # grapes that are not pure vinifera in a PDO
        if eu == "PDO":
            nv = [GRAPES[x]["name"] for x in sorted(perm) if x in GRAPES and GRAPES[x].get("species") not in (None, "vinifera")]
            if nv:
                checks.append({"what": "Varieties that are not pure Vitis vinifera", "names": nv,
                               "why": "VIVC classes them as crosses with other vine species; the rules for this name permit them."})

        # rules that look unusual
        ru = (r.get("styles") or {}).get("rules") or {}
        y, k, d = ru.get("max_yield_hl_ha"), ru.get("max_yield_kg_ha"), ru.get("min_planting_density_vines_ha")
        dried = any("dried-grape" in (s.get("kinds") or []) for s in styles) or re.search(
            r"passito|vin santo|recioto|scanzo", (r["name"].get("local") or "").lower())
        if y and k and not (40 <= y * 10000 / k <= 95):
            checks.append({"what": "Yield in litres compared with grapes",
                           "why": f"{y:g} hl of wine from {k:,.0f} kg of grapes per hectare is about {y * 10000 / k:.0f} litres per "
                                  "100 kg, far below the usual 60 to 75" + (", because the grapes are dried before pressing" if dried
                                                                          else "") + ". Shown as the specification gives it."})
        if d is not None and d < 1000:
            checks.append({"what": "Minimum planting density",
                           "why": f"{d:,.0f} vines per hectare is far below most European rules. Shown as the specification gives it."})
        for n in notes.get(rid, []) if isinstance(notes.get(rid), list) else []:
            checks.append(n)

        # boundary against the parent area
        b = border.get(rid)
        if b:
            pname = regions.get(b["parent"], (None, {}))[1].get("name", {})
            pname = pname.get("translit") or pname.get("local") or b["parent"]
            pct = round(b["share_inside"] * 100)
            checks.append({"what": "Boundary against " + pname,
                           "why": (f"About {pct}% of this area's mapped boundary lies inside {pname}, which is listed as its parent. "
                                   "Areas drawn under separate official rules can cross each other's lines, so this need not be "
                                   "an error" + (", but with so little overlap the parent link may be out of date." if pct < 10 else "."))})

        new = {"items": items, "checks": checks, "checked": TODAY} if items or checks else None
        if new:
            stats["regions_with_gaps"] += 1
            stats["items"] += len(items)
            stats["checks"] += len(checks)
        if r.get("gaps") != new:
            if new:
                r["gaps"] = new
            else:
                r.pop("gaps", None)
            f.write_text(json.dumps(r, ensure_ascii=False, indent=1) + "\n")
    print(stats)


if __name__ == '__main__':
    main()
