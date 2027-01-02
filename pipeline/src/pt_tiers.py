"""Portugal: national tier DOC for each PDO, from the glossary of the Instituto da Vinha e do Vinho (IVV):
"DOC ou Denominação de Origem Controlada: Menção tradicional especifica que pode ser utilizada em Portugal na
rotulagem dos produtos com denominação de origem" (alínea a) do art. 8.º do Decreto-Lei n.º 212/2004).
So every Portuguese wine PDO may carry DOC on the label. PGIs are left as they are (the glossary has no entry for
their label term). Pages kept in pipeline/raw/ivv/. Keeps each file's trailing newline."""
import json
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parents[2]
GLOSS = ROOT / "pipeline/raw/ivv/glossario_2026-12-12.html"
SRC = {"url": "https://www.ivv.gov.pt/glossario/",
       "title": "Glossário: DOC ou Denominação de Origem Controlada",
       "publisher": "Instituto da Vinha e do Vinho, I.P. (IVV); quotes Decreto-Lei n.º 212/2004, art. 8.º, alínea a); the site states no licence, so only the fact and a short quote are used",
       "accessed": "2026-12-12", "tier": "official",
       "note": "DOC is the Portuguese traditional term that any wine with a designation of origin may use on its label instead of 'DOP'. Applied to every PT record registered as a PDO (eAmbrosia). Page kept as pipeline/raw/ivv/glossario_2026-12-12.html."}
NOTE = "Denominação de Origem Controlada, Portugal's traditional term for a wine with a designation of origin; registered in the EU as a PDO."

assert re.search(r"DOC ou Denomina..o de Origem Controlada", GLOSS.read_text(errors="ignore")), "glossary entry not found"
n = 0
for f in sorted((ROOT / "data/regions").glob("pt-*.json")):
    raw = f.read_text()
    r = json.loads(raw)
    cl = r["classification"]
    if not (cl.get("register_id") or "").startswith("PDO-PT-"):
        continue
    cl["national_tier"], cl["tier_note"], cl["national_tier_source"] = "DOC", NOTE, SRC
    f.write_text(json.dumps(r, ensure_ascii=False, indent=1) + ("\n" if raw.endswith("\n") else ""))
    n += 1
print("Portuguese tiers: DOC on", n, "PDOs")

VR_SRC = {"url": "https://www.ivv.gov.pt/glossario/",
          "title": "Vinho Regional (VR) — Decreto-Lei n.º 212/2004, art. 8.º, alínea b)",
          "publisher": "Instituto da Vinha e do Vinho, I.P. (IVV)",
          "accessed": "2027-01-02", "tier": "official",
          "note": "Vinho Regional (VR) is Portugal's official traditional term for wines with a protected geographical indication (IGP / EU PGI) under Decreto-Lei n.º 212/2004, art. 8.º, alínea b)."}
VR_NOTE = "Vinho Regional (VR), Portugal's traditional term for a wine with a geographical indication; registered in the EU as a PGI."
cur_pt = {x.stem for x in (ROOT / "data/curated").glob("pt-*.json")}
n_vr = 0
for f in sorted((ROOT / "data/regions").glob("pt-*.json")):
    if f.stem not in cur_pt:
        continue
    raw = f.read_text()
    r = json.loads(raw)
    cl = r["classification"]
    if cl.get("eu_type") != "PGI":
        continue
    cl["national_tier"], cl["tier_note"], cl["national_tier_source"] = "Vinho Regional", VR_NOTE, VR_SRC
    f.write_text(json.dumps(r, ensure_ascii=False, indent=1) + ("\n" if raw.endswith("\n") else ""))
    n_vr += 1
print("Portuguese curated PGI tiers: Vinho Regional on", n_vr)
