"""Grape lists for EU wine areas that had none, read from section 6 of their single document (eAmbrosia).

Older single documents list grapes in three parts: a. main varieties, b. varieties listed by the OIV, c. other
varieties. Together a, b and c are every variety the document names, so they become grapes.permitted; part a becomes
grapes.principal. Names run on in free text ("Bacchus ; Black Hamburg Blau Portugueser"), so words are matched to the
grape encyclopedia greedily, longest name first; only a name that fits exactly one variety is taken, and the leftover
words are kept as unresolved names. Only areas with no grape list at all are touched.

Input: pipeline/raw/specs/<register id>_sd0.txt (fetched from the eAmbrosia public API).
"""
if __name__ == '__main__':  # before the imports: these need packages the check may not have
    from published import base_step
    base_step(__file__)
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "pipeline" / "src"))
import main_grapes_eu as m  # noqa: E402

A_HEAD = re.compile(r"^\s*a\s*[.)]\s*(Inventory|Inventaire|Inventarul|Inventario|Inventaris|Inventar|Απογραφή|Spis|"
                    r"Seznam|Jegyzék|Fortegnelse|Verzeichnis|Inventário|Elenco|Wykaz|Zoznam|Inventaari)", re.I)
PART = re.compile(r"^\s*([abc])\s*[.)]\s+")
END = re.compile(r"^\s*7\s*\.\s*\S")
FURNITURE = re.compile(r"(TECHNICAL FILE|TECHNISCH DOSSIER|FICHE TECHNIQUE|File number|Dossiernummer|Numéro|"
                       r"DOSAR TEHNIC|EXPEDIENTE|ΤΕΧΝΙΚΟΣ ΦΑΚΕΛΟΣ|\d+\s*/\s*\d+\s*$)", re.I)


def read_parts(text):
    lines = text.splitlines()
    start = next((i for i, l in enumerate(lines) if A_HEAD.match(l)), None)
    if start is None:
        return None
    parts, cur = {"a": [], "b": [], "c": []}, "a"
    for l in lines[start:]:
        if END.match(l) and not re.match(r"^\s*7\s*\.\s*\d", l):
            break
        p = PART.match(l)
        if p:
            cur = p.group(1).lower()
            # the heading line itself ("b. Wine grape varieties listed by OIV") is not a list
            continue
        if FURNITURE.search(l):
            continue
        parts[cur].append(l)
    return parts


COLOUR_LETTER = re.compile(r"(?<![\w])(N|B|Rs|G|Gr|Rg)\.?(?![\w])")
REG_ID = re.compile(r"P[DG][OI]-[A-Z]{2}-[A-Z0-9]+")


# Plain misspellings in the documents, and Shiraz (which VIVC also lists as a synonym of Durif, but which in a wine
# document always means Syrah). The document's own spelling is kept in spec_names.
SPELLING = {"gewurtztraminer": "Gewurztraminer", "marselen": "Marselan", "petit mansen": "Petit Manseng",
            "shiraz": "Syrah", "cabernet gernischet": "Cabernet Gernischt"}


def one(piece):
    piece_n = SPELLING.get(m.norm(piece), piece)
    ids = m.resolve(m.norm(piece_n), piece_n)
    return next(iter(ids)) if len(ids) == 1 else None


def greedy(words):
    found, unres, pending, i = [], [], [], 0
    while i < len(words):
        hit = None
        for n in range(min(5, len(words) - i), 0, -1):
            cand = " ".join(words[i:i + n])
            g = one(cand)
            if g:
                hit = (g, n, cand)
                break
        if hit:
            if pending:
                unres.append(" ".join(pending)); pending = []
            found.append((hit[0], hit[2])); i += hit[1]
        else:
            pending.append(words[i]); i += 1
    if pending:
        unres.append(" ".join(pending))
    return found, unres


def match_run(text):
    """One variety per line or per ';'/',' piece. A piece that fits one variety is taken whole; a short piece that fits
    none stays unresolved as written (never cut into single words, so "Burgund Mare" is not read as "Burgund"); only
    long run-on pieces ("Black Hamburg Blau Portugueser Blauburger") are split, longest name first."""
    text = REG_ID.sub(" ", text)
    text = re.sub(r"\(([^)]*)\)", r" ; \1 ; ", text)
    text = re.sub(r"Synonyms?\s*:", " ", text, flags=re.I)
    found, unres = [], []
    for line in text.splitlines():
        line = re.sub(r"^\s*\d+\s*\.\s*", "", line)
        for piece in re.split(r"[;,*•:/]", line):
            piece = re.sub(r"\s+", " ", piece).strip(" .-")
            if not piece:
                continue
            g = one(piece) or one(COLOUR_LETTER.sub(" ", piece).strip())
            if g:
                found.append((g, piece)); continue
            words = COLOUR_LETTER.sub(" ", piece).split()
            if len(words) >= 4:
                f, u = greedy(words); found += f; unres += u
            elif words:
                unres.append(" ".join(words))
    seen, out = set(), []
    for gid, nm in found:
        if gid not in seen:
            seen.add(gid); out.append((gid, nm))
    junk = re.compile(r"^(and|et|e|y|und|si|și|şi|en|ve|και|of|the|white|black|red|blanc|noir)$|"
                      r"\b(follows|varieties|the main|wine)\b", re.I)
    unres = [u for u in unres if len(u) > 2 and not junk.search(u) and len(u.split()) <= 4 and not re.search(r"\d", u)]
    return out, unres


# Documents without the a/b/c layout: the span of text that lists the varieties (from the first marker to the second).
SPANS = {
    "PDO-GB-02365": (r"Permitted Grape Vine Varieties", r"The vineyard owner must keep"),
    "PGI-CN-2725": (r"Grape Variety", r"Concrete manifestation"),
    "PGI-CN-2716": (r"Varieties of Yantai", r"Sensory Characteristics and Physicochemical"),
    "PGI-CN-2714": (r"varieties\s*\n\s*The varieties", r"Quality Requirements"),
    "PGI-CN-2715": (r"Grape variety", r"Physical and chemical"),
}
LABEL = re.compile(r"(Red wine|White wine|Ros[eé]\s*wine|The main [a-z ]+ are( as)?( follows)?|The varieties to make\s*[a-z ]+ are|"
                   r"Sussex sparkling wine shall be made from the following|grape varieties|Permitted Grape Vine Varieties|"
                   r"Grape Variety|Varieties of Yantai Pu Tao Jiu|\(Tantai Wine\)|production|used for Yantai|etc\.?|and)\b", re.I)


def span_parts(rid, text):
    a, b = SPANS[rid]
    i = re.search(a, text)
    j = re.search(b, text[i.end():]) if i else None
    if not i or not j:
        return None
    chunk = text[i.start(): i.end() + j.start()]
    chunk = re.sub(r"[、，（）()①②③：]", ",", chunk)
    chunk = re.sub(r"\n\s*\d+\s*\n", "\n", chunk)
    chunk = LABEL.sub(",", chunk).replace("\n", " ")
    return {"a": [], "b": [], "c": [chunk]}


def main():
    stats = {"tried": 0, "filled": 0, "section_empty": 0, "no_section": 0}
    for f in sorted((ROOT / "data" / "regions").glob("*.json")):
        if f.name == "index.json":
            continue
        r = json.loads(f.read_text())
        if r.get("grapes") and not (r["grapes"].get("sources") and r["grapes"]["sources"][0].get("note", "").startswith(("Section 6 (wine grape varieties)", "Grape varieties section"))):
            continue
        rid = (r.get("classification") or {}).get("register_id") or ""
        sd = ROOT / "pipeline" / "raw" / "specs" / f"{rid}_sd0.txt"
        if not sd.exists():
            continue
        stats["tried"] += 1
        parts = (span_parts(rid, sd.read_text(errors="ignore")) if rid in SPANS
                 else read_parts(sd.read_text(errors="ignore")))
        if parts is None:
            stats["no_section"] += 1
            continue
        main_f, main_u = match_run("\n".join(parts["a"]))
        rest_f, rest_u = match_run("\n".join(parts["b"] + parts["c"]))
        allf = main_f + [x for x in rest_f if x[0] not in [y for y, _ in main_f]]
        if not allf and not (main_u or rest_u):
            stats["section_empty"] += 1
            continue
        meta = ROOT / "pipeline" / "raw" / "specs" / f"{rid}.json"
        doc = (json.loads(meta.read_text()).get("docs") or [{}])[0] if meta.exists() else {}
        kind = doc.get("kind") or "sd"
        src = {"url": m.EAMB_UI, "title": f"eAmbrosia single document {rid}",
               "publisher": "European Commission, eAmbrosia (EU geographical indications register)",
               "accessed": doc.get("accessed", "2026-12-15"), "tier": "official",
               "note": ("Section 6 (wine grape varieties)" if rid not in SPANS else "Grape varieties section")
                       + f"; text saved as pipeline/raw/specs/{sd.name}."}
        if kind != "sd":
            src["title"] = f"eAmbrosia {kind} {rid}"
        unres = [{"name": u, "why": f"the {'single document' if kind == 'sd' else kind} names it, but it fits no single variety in the atlas grape list"}
                 for u in dict.fromkeys(main_u + rest_u)][:40]
        g = {"permitted": [x for x, _ in allf], "unresolved": unres,
             "spec_names": {x: n for x, n in allf}, "sources": [src]}
        if main_f:
            g["principal"] = [x for x, _ in main_f]
            g["principal_source"] = src
        g["note"] = ("Every variety the " + ("single document" if kind == "sd" else kind) + " names in its grape section"
                     + (", with its main varieties shown first." if main_f else
                        "; it singles out no main variety.")
                     + (f" {len(unres)} name{'s' if len(unres) > 1 else ''} in that list could not be matched to a "
                        f"single variety in the atlas." if unres else ""))
        r["grapes"] = g
        f.write_text(json.dumps(r, ensure_ascii=False, indent=1) + "\n")
        stats["filled"] += 1
        print(r["id"], len(g["permitted"]), g.get("principal"), [u["name"] for u in unres][:5])
    print(stats)


if __name__ == "__main__":
    main()
