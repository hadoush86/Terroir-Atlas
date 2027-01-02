"""Main grapes of EU wine PDOs/PGIs (other than Spain) from each area's single document (eAmbrosia).

The single document has a grape section in one of two layouts:
- current layout: a heading such as "6. VITIGNI PRINCIPALI" / "6. CÉPAGES PRINCIPAUX" / "6. MAIN WINE GRAPE VARIETIES",
  then one variety per line ("* MERLOT N. (MAIN)"; the tag says which kind of name it is: MAIN, OIV or OTHER);
- older layout: "a. Inventory of main wine grape varieties" (often empty), then "b. ... listed by OIV", "c. Other".
Only the main-varieties list is read. Names are matched to the grape encyclopedia (names and synonyms), restricted to
the varieties the area already permits where that list is known. Nothing is guessed: an unmatched name is listed as
unresolved, and an empty main list is recorded as such.

Input: pipeline/raw/specs/<fileName>_sd0.txt and <fileName>.json (fetched by the single-document fetcher).
Writes grapes.principal, grapes.principal_source and the note into data/regions/*.json. Re-run build_web_light.py after.
"""
import json
import pathlib
import re
import unicodedata

ROOT = pathlib.Path(__file__).resolve().parents[2]
DATA, RAW = ROOT / "data", ROOT / "pipeline" / "raw"
EAMB_UI = "https://ec.europa.eu/agriculture/eambrosia/geographical-indications-register/"


def norm(s):
    s = unicodedata.normalize("NFKD", (s or "").replace("ß", "ss"))
    s = "".join(c for c in s if not unicodedata.combining(c)).lower()
    return " ".join("".join(c if c.isalnum() else " " for c in s).split())


GRAPES = json.loads((DATA / "grapes" / "index.json").read_text())
G_COL = {g["id"]: g.get("colour") for g in GRAPES}
COL_LETTER = {"b": {"blanc"}, "n": {"noir"}, "rs": {"rose"}, "g": {"gris"}, "gr": {"gris"}, "rg": {"rouge"}, "r": {"rouge", "rose"}}
G_NAME = {}
for g in GRAPES:
    G_NAME.setdefault(norm(g["name"]), set()).add(g["id"])
G_KEYS = {}
for g in GRAPES:
    for k in {norm(g["name"]), norm(g.get("prime")), *(norm(s) for s in g.get("syn") or [])}:
        if k:
            G_KEYS.setdefault(k, set()).add(g["id"])

# current layout: section 6 heading in each official language
NEW_HEAD = re.compile(r"^\s*[67]\s*\.\s*(VITIGNI PRINCIPALI|K[YΎ]ΡΙΑ\s+ΟΙΝΟΠΟΙ|Κ[ΥΎ]ΡΙΑ\s+ΟΙΝΟΠΟΙ|C[ÉE]PAGES PRINCIPAUX|MAIN WINE GRAPE|WINE GRAPES|WICHTIGSTE KELTERTRAUBEN|"
                      r"HAUPTREBSORTE|FONTOSABB BORSZ|WIJNDRUIVEN|BELANGRIJKSTE|HLAVN[ÍI] MO[ŠS]TOV|HLAVN[ÉE] MU[ŠS]TOV|VINI[ČC] HROZNOROD|"
                      r"PRIM[ÆA]RE DRUESORTER|ОСНОВЕН ВИНЕН СОРТ|ΟΙΝΟΠΟΙ|PRINCIPAIS (UVAS|CASTAS)|PRINCIPALELE SOIURI|SOIURI(LE)? "
                      r"PRINCIPAL|GLAVNE SORTE|GLAVNE VINSKE SORTE|ГЛАВН|NAJWA[ŻZ]NIEJSZE|HUVUDDRUVSORT|PAGRINDIN|GALVEN|PEAMISED)", re.I)
# older layout: item a. of section 6
OLD_A = re.compile(r"^\s*a\s*[.)]\s*(Inventaire des principales|Inventory of main|Inventar der wichtigsten|Inventarul principalelor|"
                   r"Invent[áa]rio das principais|Απογραφή κύριων|Inventaris van de voornaamste|Inventario de las principales|"
                   r"Inventario delle principali|Súpis hlavných|Soupis hlavních|Popis glavnih|Popis osnovnih|Seznam glavnih|Opis glavnih|"
                   r"Списък на основните|Fortegnelse over de vigtigste|A fő|Wykaz głównych|Inventering av huvud)", re.I)
END_NEW = re.compile(r"^\s*\d{1,2}\s*\.\s+\S")
END_OLD = re.compile(r"^\s*(b\s*[.)]|\d{1,2}\s*\.\s+\S)")
SKIP = re.compile(r"^(FASCICOLO|FORMÁLNÍ|ТЕХНИЧЕСКО|Номер|FICHE|FICHEIRO|TECHNICAL|TECHNISCHE|SCHEDA|ΤΕΧΝΙΚ|TERMÉKLEÍRÁS|N[uú]mero|Number|Numéro|Aktenzeichen|"
                  r"Αριθμός|Numer|Číslo|Broj|DOSARUL|Număr|TEHNIČNA|Številka|TECHNICKÁ|Postojeći|Stvoreno|\d+\s*/\s*\d+$|Ares\()", re.I)
TAG = re.compile(r"\((MAIN|OIV|OTHER)\)\s*$", re.I)
COLOUR = re.compile(r"\s+(N|B|Rs|G|Rg|Gr|R|n|b)\.?$")


GR2 = {"ΑΥ": "AV", "ΕΥ": "EV", "ΟΥ": "OU", "ΓΚ": "GK", "ΓΓ": "NG", "ΜΠ": "MP", "ΝΤ": "NT", "ΤΣ": "TS", "ΤΖ": "TZ"}
GR1 = dict(zip("ΑΒΓΔΕΖΗΙΚΛΜΝΞΟΠΡΣΤΥΦΩ", ["A", "V", "G", "D", "E", "Z", "I", "I", "K", "L", "M", "N", "X", "O", "P", "R", "S", "T", "Y",
                                        "F", "O"]), Θ="TH", Χ="CH", Ψ="PS")
BG = dict(zip("АБВГДЕЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЬЮЯ", ["A", "B", "V", "G", "D", "E", "ZH", "Z", "I", "Y", "K", "L", "M", "N", "O", "P", "R",
                                             "S", "T", "U", "F", "H", "TS", "CH", "SH", "SHT", "A", "Y", "YU", "YA"]))


def romanise(s):
    """Plain romanisations of Greek and Bulgarian variety names (tried only as extra spellings; a match must be unique)."""
    u = "".join(c for c in unicodedata.normalize("NFKD", s.upper()) if not unicodedata.combining(c)).replace("Σ", "Σ")
    if not re.search(r"[Α-ΩА-Я]", u):
        return []
    out = []
    if re.search(r"[Α-Ω]", u):
        g = u
        for k, v in GR2.items():
            g = g.replace(k, v)
        g = "".join(GR1.get(c, c) for c in g)
        out += [g, g.replace("Y", "I"), g.replace("NT", "D"), g.replace("MP", "B")]
    if re.search(r"[А-Я]", u):
        out.append("".join(BG.get(c, c) for c in u))
    return out


def candidates(line):
    s = re.sub(r"^\s*[*•\-–]+\s*", "", line).strip()
    s = TAG.sub("", s).strip()
    s = re.sub(r"^\d{1,3}\s+", "", s)  # German register numbering "14 Gutedel"
    out = []
    for part in re.split(r"[;,]|\s+(?:o|or|ou|oder|ή|или)\s+", s):
        p = part.strip().rstrip(".")
        if not p:
            continue
        syn = re.findall(r"\((?:syn\.?|sin\.?|szin\.?)\s*([^)]*)\)", p, re.I)
        base = re.sub(r"\(.*?\)", "", p).strip()
        for x in [base, COLOUR.sub("", base)] + [y.strip() for z in syn for y in z.split(",")] + romanise(COLOUR.sub("", base)):
            if x and x not in out:
                out.append(x)
    return out


def read_main(text):
    """Returns (list of name lines, layout) or (None, None) when the document has no main-grapes list."""
    lines = text.splitlines()
    for i, l in enumerate(lines):
        new, old = NEW_HEAD.match(l), OLD_A.match(l)
        if not (new or old):
            continue
        end = END_NEW if new else END_OLD
        names = []
        for l2 in lines[i + 1:i + 400]:
            s = l2.strip()
            if not s:
                continue
            if new and re.match(r"^\s*a\s*[.)]\s*", s):  # current heading followed by the older a./b./c. items
                if not OLD_A.match(s):
                    break
                continue
            if end.match(s) or (new and re.match(r"^\s*b\s*[.)]", s)):
                break
            if SKIP.match(s) or len(s) > 70 or len(s.split()) > 8:  # page furniture and prose, not variety names
                continue
            names.append(s)
        return names, ("current" if new else "inventory")
    return None, None


def by_colour(ids, line):
    """Several varieties share the name (e.g. Chardonnay blanc / rose): the colour letter after it decides."""
    m = re.search(r"\s(N|B|Rs|G|Gr|Rg|R)\.?\s*(\((MAIN|OIV|OTHER)\))?\s*$", line, re.I)
    if len(ids) < 2 or not m:
        return ids
    want = COL_LETTER.get(m.group(1).lower(), set())
    return {i for i in ids if G_COL.get(i) in want} or ids


def resolve(key, line):
    ids = by_colour(G_KEYS.get(key, set()), line)
    if len(ids) > 1:  # several varieties carry this name: the one whose own name it is (not a synonym), if only one
        own = ids & G_NAME.get(key, set())
        if len(own) == 1:
            return own
    return ids


def match(names, permitted):
    found, spec, unresolved = [], {}, []
    for line in names:
        hit = None
        for cand in candidates(line):
            ids = resolve(norm(cand), line)
            pick = (ids & permitted) if permitted else ids
            if len(pick) == 1:
                hit = next(iter(pick))
                break
        if not hit:  # a main grape the permitted list (from another source) does not hold: accept a unique match
            for cand in candidates(line):
                ids = resolve(norm(cand), line)
                if len(ids) == 1:
                    hit = next(iter(ids))
                    break
        if hit:
            if hit not in found:
                found.append(hit)
                spec.setdefault(hit, TAG.sub("", re.sub(r"^\s*[*•\-–]+\s*", "", line)).strip())
        else:
            unresolved.append(TAG.sub("", re.sub(r"^\s*[*•\-–]+\s*", "", line)).strip())
    return found, spec, unresolved


def main():
    stats = {"docs": 0, "with_list": 0, "principal": 0, "empty_list": 0, "no_section": 0}
    for f in sorted((DATA / "regions").glob("*.json")):
        if f.name == "index.json":
            continue
        r = json.loads(f.read_text())
        cl = r.get("classification") or {}
        rid = cl.get("register_id") or ""
        if r.get("country") == "ES" or not re.match(r"^(PDO|PGI)-[A-Z]{2}-", rid):
            continue
        sd = RAW / "specs" / f"{rid}_sd0.txt"
        if not sd.exists():
            continue
        stats["docs"] += 1
        meta = RAW / "specs" / f"{rid}.json"
        doc = (json.loads(meta.read_text()).get("docs") or [{}])[0] if meta.exists() else {}
        names, layout = read_main(sd.read_text(errors="ignore"))
        g = r.get("grapes")
        if names is None:
            stats["no_section"] += 1
            continue
        stats["with_list"] += 1
        src = {"url": EAMB_UI, "title": f"eAmbrosia single document {rid}",
               "publisher": "European Commission, eAmbrosia (EU geographical indications register)",
               "accessed": doc.get("accessed", "2026-12-13"), "tier": "official",
               "note": f"Section 6 (main wine grape varieties); text saved as pipeline/raw/specs/{sd.name}."}
        permitted = set((g or {}).get("permitted") or [])
        found, spec, unres = match(names, permitted)
        if g is None:
            if not found:
                continue
            g = r["grapes"] = {"permitted": [], "unresolved": [], "sources": []}
        g.pop("principal_unresolved", None)
        if found:
            stats["principal"] += 1
            g["principal"] = found
            g["principal_source"] = src
            if unres:
                g["principal_unresolved"] = unres[:40]
            for k, v in spec.items():
                g.setdefault("spec_names", {}).setdefault(k, v)
            if not g.get("roles"):
                g["note"] = ("Main grapes as the single document lists them; the full list is every variety the product "
                             "specification permits." if g.get("permitted") else
                             "Main grapes as the single document lists them; the full permitted list is not in the sources "
                             "loaded so far.")
                if unres:
                    shown = [COLOUR.sub("", u) for u in unres[:6]]
                    g["note"] += (f" {len(unres)} name{'s' if len(unres) > 1 else ''} in that list could not be matched to a "
                                  f"variety in the atlas: {', '.join(shown)}{' and others' if len(unres) > 6 else ''}.")
        elif not names:
            stats["empty_list"] += 1
            g.pop("principal", None)
            if not g.get("roles"):
                g["note"] = ("Every variety the product specification permits. The single document leaves its list of main "
                             "grapes empty, so no variety is singled out as a main grape.")
            g["principal_source"] = src
        else:
            continue  # a list we could not match: leave the record as it was
        if src not in g.setdefault("sources", []) and found:
            g["sources"].append(src)
        f.write_text(json.dumps(r, ensure_ascii=False, indent=1) + "\n")
    print(stats)


STALE = "not read from the specification yet"


def fix_stale_notes():
    """Records whose main/accessory grapes were read from the French cahier des charges (grapes.roles) or from the
    single document still carried the older note saying main grapes were not read yet."""
    n = 0
    for f in (ROOT / "data/regions").glob("*.json"):
        if f.name == "index.json":
            continue
        r = json.loads(f.read_text())
        g = r.get("grapes") or {}
        if STALE not in (g.get("note") or "") or not (g.get("roles") or g.get("principal")):
            continue
        g["note"] = ("Every variety the product specification permits. The main grapes, and any accessory grapes and "
                     "blending rules, are read from the official specification and shown below.")
        f.write_text(json.dumps(r, ensure_ascii=False, indent=1) + "\n")
        n += 1
    print("stale notes fixed:", n)


if __name__ == "__main__":
    main()
    fix_stale_notes()
