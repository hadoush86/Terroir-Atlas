"""Spain: national tier (DOCa, DO, VC, VT) for each curated Spanish DOP/IGP from MAPA's official register
(02_vinos.2026-07-03-13-01-22.pdf, Ley 24/2003 / Ley 6/2015). Sets classification.national_tier, tier_note
and national_tier_source on the 54 curated Spanish regions. Keeps each file's trailing newline."""
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = {
    "url": "https://www.mapa.gob.es/en/dam/jcr:f9643333-ef75-4a2f-8864-afd1ade63fd1/02_vinos.2026-07-03-13-01-22.pdf",
    "title": "Listado de Denominaciones de Origen Protegidas e Indicaciones Geográficas Protegidas de Vinos (MAPA)",
    "publisher": "Ministerio de Agricultura, Pesca y Alimentación (MAPA), Spain",
    "accessed": "2027-01-01",
    "tier": "official",
    "note": "Column 'Término tradicional' (DOCa, DO, VC, VT) matched to the record by eAmbrosia file number (Ley 24/2003 / Ley 6/2015).",
}
NOTE = {
    "DOCa": "Denominación de Origen Calificada (DOQ in Catalonia), Spain's top tier; registered in the EU as a PDO.",
    "DO": "Denominación de Origen, Spain's standard designation of origin; registered in the EU as a PDO.",
    "VC": "Vino de Calidad con Indicación Geográfica, Spain's quality wine PDO tier below DO; registered in the EU as a PDO.",
    "VT": "Vino de la Tierra, Spain's traditional term for a geographical indication wine; registered in the EU as a PGI.",
}
DOCA = {"es-rioja", "es-priorat"}
VC = {"es-cangas", "es-cebreros", "es-sierra-de-salamanca"}
VT = {"es-serra-de-tramuntana-costa-nord", "es-sierra-norte-de-sevilla"}


def main():
    curated = sorted(p.stem for p in (ROOT / "data/curated").glob("es-*.json"))
    counts = {"DOCa": 0, "DO": 0, "VC": 0, "VT": 0}
    for rid in curated:
        f = ROOT / f"data/regions/{rid}.json"
        raw = f.read_text("utf8")
        r = json.loads(raw)
        cl = r["classification"]
        if rid in DOCA:
            t = "DOCa"
        elif rid in VC:
            t = "VC"
        elif rid in VT:
            t = "VT"
        else:
            assert (cl.get("register_id") or "").startswith("PDO-ES-"), f"unexpected non-PDO {rid}"
            t = "DO"
        cl["national_tier"], cl["tier_note"], cl["national_tier_source"] = t, NOTE[t], SRC
        f.write_text(json.dumps(r, ensure_ascii=False, indent=1) + ("\n" if raw.endswith("\n") else ""), "utf8")
        counts[t] += 1
    print("Spanish tiers:", sum(counts.values()), counts)


if __name__ == "__main__":
    main()
