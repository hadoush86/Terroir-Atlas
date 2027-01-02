"""Spain: national tier (DOCa, DO, VP, VC, VT) for all 150 Spanish DOP/IGP regions from MAPA's official register
(02_vinos.2026-07-03-13-01-22.pdf, Ley 24/2003 / Ley 6/2015) and Government of Navarra (for applied VP Cercado de la
Huerta Nueva). Sets classification.national_tier, tier_note and national_tier_source. Keeps each file's trailing newline."""
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = {
    "url": "https://www.mapa.gob.es/en/dam/jcr:f9643333-ef75-4a2f-8864-afd1ade63fd1/02_vinos.2026-07-03-13-01-22.pdf",
    "title": "Listado de Denominaciones de Origen Protegidas e Indicaciones Geográficas Protegidas de Vinos (MAPA)",
    "publisher": "Ministerio de Agricultura, Pesca y Alimentación (MAPA), Spain",
    "accessed": "2027-01-01",
    "tier": "official",
    "note": "Column 'Término tradicional' (DOCa, DO, VP, VC, VT) matched to the record by eAmbrosia file number (Ley 24/2003 / Ley 6/2015).",
}
SRC_NAVARRA = {
    "url": "https://www.navarra.es/es/agricultura-y-ganaderia/calidad%20agroalimentaria/denominaciones-de-origen-protegidas",
    "title": "Denominaciones de origen protegidas — Vinos de Pago de Navarra (Cercado de la Huerta Nueva)",
    "publisher": "Gobierno de Navarra",
    "accessed": "2027-01-02",
    "tier": "official",
    "note": "Applied Spanish single-estate Vino de Pago PDO (PDO-ES-N1875).",
}
NOTE = {
    "DOCa": "Denominación de Origen Calificada (DOQ in Catalonia), Spain's top tier; registered in the EU as a PDO.",
    "DO": "Denominación de Origen, Spain's standard designation of origin; registered in the EU as a PDO.",
    "VP": "Vino de Pago, Spain's single-estate PDO tier for estates with distinct terroir; registered in the EU as a PDO.",
    "VC": "Vino de Calidad con Indicación Geográfica, Spain's quality wine PDO tier below DO; registered in the EU as a PDO.",
    "VT": "Vino de la Tierra, Spain's traditional term for a geographical indication wine; registered in the EU as a PGI.",
}
DOCA = {'es-priorat', 'es-rioja'}
VP = {'es-tharsys', 'es-dehesa-penalba', 'es-campo-de-la-guardia', 'es-el-terrerazo', 'es-guijoso', 'es-uruena', 'es-la-jaraba', 'es-finca-elez', 'es-los-balagueses', 'es-prado-de-irache', 'es-el-vicario', 'es-bolandin', 'es-pago-de-arinzano', 'es-los-cerrillos', 'es-calzadilla', 'es-ayles', 'es-rio-negro', 'es-vera-de-estenas', 'es-dominio-de-valdepusa', 'es-dehesa-del-carrizal', 'es-abadia-retuerta', 'es-vallegarcia', 'es-cercado-de-la-huerta-nueva', 'es-pago-de-otazu', 'es-rosalejo', 'es-casa-del-blanco', 'es-pago-florentino', 'es-chozas-carrascal'}
VC = {'es-sierra-de-salamanca', 'es-lebrija', 'es-cebreros', 'es-valtiendas', 'es-valles-de-benavente', 'es-islas-canarias', 'es-cangas'}


def main():
    counts = {"DOCa": 0, "DO": 0, "VP": 0, "VC": 0, "VT": 0}
    for f in sorted((ROOT / "data/regions").glob("es-*.json")):
        rid = f.stem
        raw = f.read_text("utf8")
        r = json.loads(raw)
        cl = r["classification"]
        if rid in DOCA:
            t = "DOCa"
        elif rid in VP:
            t = "VP"
        elif rid in VC:
            t = "VC"
        elif cl.get("eu_type") == "PGI" or (cl.get("register_id") or "").startswith("PGI-ES-"):
            t = "VT"
        else:
            assert (cl.get("register_id") or "").startswith("PDO-ES-"), f"unexpected non-PDO {rid}"
            t = "DO"
        src = SRC_NAVARRA if rid == "es-cercado-de-la-huerta-nueva" else SRC
        cl["national_tier"], cl["tier_note"], cl["national_tier_source"] = t, NOTE[t], src
        f.write_text(json.dumps(r, ensure_ascii=False, indent=1) + ("\n" if raw.endswith("\n") else ""), "utf8")
        counts[t] += 1
    print("Spanish tiers:", sum(counts.values()), counts)


if __name__ == "__main__":
    main()
