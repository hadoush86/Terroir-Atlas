"""France: premier cru and grand cru climats named as such, Corton Grand Cru family, and the full Chablis premier cru climat list.

INAO's delimitation and register name these "dénominations géographiques complémentaires" (DGC) in full, e.g.
"Chablis premier cru Vaucoupin". Where that official name says premier cru or grand cru, the record gets
classification.national_tier "Premier cru climat" / "Grand cru climat" (the legal term stays in `level`).
For the 26 Corton Grand Cru records (2 AOCs: Corton, Corton-Charlemagne; 24 DGC climats fr-corton-*),
whose official names omit the literal words "grand cru", national_tier is assigned explicitly ("Grand cru" /
"Grand cru climat").
The Chablis premier cru page lists all climats from INAO's product register (pipeline/config/fr_inao.json).
Run after build_fr_boundaries.py.
"""
import json
import re
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
REG = ROOT / "data/regions"
CFG = json.loads((ROOT / "pipeline/config/fr_inao.json").read_text())
ACCESSED = "2026-12-12"
INAO_PUB = "Institut national de l'origine et de la qualité (INAO), Licence Ouverte / etalab-2.0"

CORTON_GRAND_CRU_AOCS = {"fr-corton", "fr-corton-charlemagne"}


def slug(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")


def main():
    n = {
        "Collective premier cru tier": 0,
        "Premier cru climat": 0,
        "Grand cru climat": 0,
        "Grand cru": 0,
        "corton_family": 0,
    }
    for f in sorted(REG.glob("fr-*.json")):
        raw = f.read_text()
        r = json.loads(raw)
        rid = r["id"]
        cl = r.get("classification") or {}
        is_dgc = "DGC" in (cl.get("level") or "")
        is_corton_aoc = rid in CORTON_GRAND_CRU_AOCS
        is_corton_dgc = is_dgc and rid.startswith("fr-corton-")
        if not is_dgc and not is_corton_aoc:
            continue

        name = r["name"].get("local") or ""
        if is_corton_aoc:
            tier = "Grand cru"
            tnote = "Burgundy Grand Cru AOC under INAO's official product register and cahier des charges."
        elif is_corton_dgc:
            tier = "Grand cru climat"
            tnote = (
                "Grand cru climat of AOC Corton; legally a dénomination géographique "
                "complémentaire (DGC) under the Corton cahier des charges."
            )
        else:
            tier = ("Collective premier cru tier" if re.search(r"\bpremier cru\s*$", name, re.I)
                    else "Premier cru climat" if re.search(r"\bpremier cru\b", name, re.I)
                    else "Grand cru climat" if re.search(r"\bgrand cru\b", name, re.I) else None)
            tnote = ("Collective premier cru tier covering all designated premier cru climats of its AOC; "
                     "not a single climat." if tier == "Collective premier cru tier" else
                     "Named as such in INAO's official name for it; legally a dénomination géographique "
                     "complémentaire (DGC) of its AOC.")

        changed = False
        corton_src = {
            "url": "https://www.inao.gouv.fr/rechercher-un-produit?search_api_fulltext=Corton",
            "title": "INAO product register: Corton & Corton-Charlemagne Grand Cru",
            "publisher": INAO_PUB,
            "accessed": ACCESSED,
            "tier": "official",
        }
        if tier and (
            cl.get("national_tier") != tier
            or ((is_corton_aoc or is_corton_dgc) and cl.get("tier_note") != tnote)
            or (is_corton_aoc and cl.get("national_tier_source") != corton_src)
        ):
            cl["national_tier"] = tier
            cl["tier_note"] = tnote
            if is_corton_aoc:
                cl["national_tier_source"] = corton_src
            changed = True
        if tier in n:
            n[tier] += 1
        if is_corton_aoc or is_corton_dgc:
            n["corton_family"] += 1

        if rid == "fr-chablis-premier-cru":
            have = {p.stem for p in REG.glob("fr-chablis-premier-cru-*.json")}
            cl["climats"] = [{"name": c["name"], "inao": c["inao"],
                              **({"region": f"fr-chablis-premier-cru-{slug(c['name'])}"} if f"fr-chablis-premier-cru-{slug(c['name'])}" in have else {})}
                             for c in sorted(CFG["chablis_premier_cru_climats"], key=lambda c: slug(c["name"]))]
            cl["climats_sources"] = [{"url": "https://www.inao.gouv.fr/rechercher-un-produit?search_api_fulltext=Chablis%20premier%20cru",
                                      "title": "INAO product register: Chablis premier cru and its climats", "publisher": INAO_PUB,
                                      "accessed": ACCESSED, "tier": "official",
                                      "note": "40 climats listed as products in their own right; boundaries are shown only where INAO's delimitation has a separate parcel layer"}]
            changed = True
        chk = CFG["spelling_checks"].get(rid)
        if chk:
            cl["name_check"] = (f"Spelling checked on {ACCESSED}: INAO writes \"{chk['as_written']}\", so the name is kept as INAO writes it.")
            cl["name_check_source"] = {"url": chk["inao"], "title": f"INAO product register: {chk['as_written']}", "publisher": INAO_PUB,
                                       "accessed": ACCESSED, "tier": "official"}
            changed = True
        if changed:
            r["classification"] = cl
            f.write_text(json.dumps(r, ensure_ascii=False, indent=1) + ('\n' if raw.endswith('\n') else ''))
    print("fr_tiers:", n)


if __name__ == "__main__":
    main()
