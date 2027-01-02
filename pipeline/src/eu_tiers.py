"""EU national_tier for the 13 remaining curated EU countries (DE, HU, HR, SK, CZ, RO, GR, SI, BG, CY, BE, LU, DK).
Sets classification.national_tier, tier_note and national_tier_source on all 123 curated regions across those
countries from their official national wine registers / EU traditional-term rules. Keeps each file's trailing newline."""
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]
ACC = "2027-01-01"


def src(url, title, publisher, note):
    return {"url": url, "title": title, "publisher": publisher, "accessed": ACC, "tier": "official", "note": note}


SRC_DE = src(
    "https://www.winesofgermany.com/our-regions",
    "German Wine Law (Weingesetz) & EU Traditional Terms: Qualitätswein / Landwein",
    "Deutsches Weininstitut / Bundesanstalt für Landwirtschaft und Ernährung (BLE), Germany",
    "Official German traditional terms under the Weingesetz and EU wine labelling rules (Qualitätswein for PDO; Landwein for PGI).",
)
SRC_HU = src(
    "https://boraszat.kormany.hu/",
    "Hungarian Wine Register: OEM (PDO) and OFJ (PGI) designations",
    "Ministry of Agriculture of Hungary",
    "Official Hungarian national terms under the Hungarian Wine Act (OEM — Oltalom alatt álló eredetmegjelölés; OFJ — Oltalom alatt álló földrajzi jelzés).",
)
SRC_HR = src(
    "https://poljoprivreda.gov.hr/",
    "Register of Croatian Protected Designations of Origin for Wine (ZOI)",
    "Ministry of Agriculture of the Republic of Croatia",
    "Official Croatian term under Zakon o vinu (ZOI — Zaštićena oznaka izvornosti).",
)
SRC_SK = src(
    "https://ec.europa.eu/agriculture/eambrosia/geographical-indications-register/",
    "Slovak Protected Designations of Origin for Wine (CHOP — Act No. 313/2009, via eAmbrosia)",
    "Ministry of Agriculture and Rural Development of the Slovak Republic / European Commission eAmbrosia",
    "Official Slovak term under Act No. 313/2009 on Viticulture and Winemaking (CHOP — Chránené označenie pôvodu).",
)
SRC_CZ = src(
    "https://ec.europa.eu/agriculture/eambrosia/geographical-indications-register/",
    "Czech Protected Designations of Origin for Wine (CHOP — Act No. 321/2004, via eAmbrosia)",
    "Ministry of Agriculture of the Czech Republic (eAGRI) / European Commission eAmbrosia",
    "Official Czech term under Act No. 321/2004 on Viticulture and Winemaking (CHOP — Chráněné označení původu).",
)
SRC_RO = src(
    "https://www.onvpv.ro/",
    "National Register of Romanian DOC and IG Wine Designations",
    "Oficiul Național al Viei și Produselor Vitivinicole (ONVPV), Romania",
    "Official Romanian traditional terms under Law 164/2015 (DOC — Denumire de origine controlată; IG — Indicație geografică).",
)
SRC_GR = src(
    "https://www.minagric.gr/images/stories/docs/agrotis/Ampeli/odhgos_etiketon_oinou130314.pdf",
    "Greek Wine Labelling Guide: ΠΟΠ (PDO) and ΠΓΕ (PGI)",
    "Hellenic Ministry of Rural Development and Food (minagric.gr)",
    "Official Greek national terms (ΠΟΠ — Προστατευόμενη Ονομασία Προέλευσης; ΠΓΕ — Προστατευόμενη Γεωγραφική Ένδειξη).",
)
SRC_SI = src(
    "https://www.gov.si/en/topics/slovenian-wines/",
    "Slovenian Wine Designations: ZOP (PDO) and ZGO (PGI)",
    "Ministry of Agriculture, Forestry and Food of the Republic of Slovenia (gov.si)",
    "Official Slovenian terms under Zakon o vinu (ZOP — Zaščitena označba porekla; ZGO — Zaščitena geografska označba).",
)
SRC_BG = src(
    "https://www.mzh.government.bg/",
    "Bulgarian Wine Register: ЗНП (PDO) and ЗГУ (PGI)",
    "Ministry of Agriculture and Food / Executive Agency on Vine and Wine (EAVW), Bulgaria",
    "Official Bulgarian terms under the Wine and Spirit Drinks Act (ЗНП — Защитено наименование за произход; ЗГУ — Защитено географско указание).",
)
SRC_CY = src(
    "https://ec.europa.eu/agriculture/eambrosia/geographical-indications-register/",
    "Cyprus Wine Designations: ΟΕΟΠ (PDO) and Τοπικός Οίνος (PGI), via eAmbrosia",
    "Department of Agriculture, Republic of Cyprus / European Commission eAmbrosia",
    "Official Cypriot traditional terms (ΟΕΟΠ — Οίνος Ελεγχόμενης Ονομασίας Προέλευσης; Τοπικός Οίνος for PGI).",
)
SRC_BE_WAL = src(
    "https://agriculture.wallonie.be/files/20182/21867/l%C3%A9gislation%20vitivinicole.pdf",
    "Walloon Viticultural Legislation: AOP (PDO)",
    "Service public de Wallonie (SPW), Belgium",
    "Official Walloon French-language term (AOP — Appellation d'origine protégée).",
)
SRC_BE_VL = src(
    "https://ec.europa.eu/agriculture/eambrosia/geographical-indications-register/",
    "Flemish Wine Designations: BOB (PDO) and BGA / Landwijn (PGI), via eAmbrosia",
    "Departement Landbouw en Visserij, Flanders / European Commission eAmbrosia",
    "Official Flemish Dutch-language terms (BOB — Beschermde oorsprongsbenaming; BGA — Beschermde geografische aanduiding).",
)
SRC_LU = src(
    "https://aop.public.lu/dam-assets/publications/20150429-depliant-aop-gb.pdf",
    "AOP Moselle Luxembourgeoise",
    "Institut Viti-Vinicole (IVV), Government of Luxembourg",
    "Official Luxembourgish term (AOP — Appellation d'origine protégée).",
)
SRC_DK = src(
    "https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=OJ:C_202605039",
    "Publication of PDO application PDO-DK-03048 (Røsnæs, OJ C/2026/5039)",
    "Official Journal of the European Union / European Commission eAmbrosia",
    "Official Danish-language EU PDO term (BOB — Beskyttet oprindelsesbetegnelse).",
)

RULES = {
    ("DE", "PDO"): ("Qualitätswein", "Qualitätswein (g.U. — geschützte Ursprungsbezeichnung), Germany's traditional term for PDO quality wine under the Weingesetz; registered in the EU as a PDO.", SRC_DE),
    ("DE", "PGI"): ("Landwein", "Landwein (g.g.A. — geschützte geografische Angabe), Germany's traditional term for PGI regional wine under the Weingesetz; registered in the EU as a PGI.", SRC_DE),
    ("HU", "PDO"): ("OEM", "Oltalom alatt álló eredetmegjelölés (OEM), Hungary's official term for a protected designation of origin under the Hungarian Wine Act; registered in the EU as a PDO.", SRC_HU),
    ("HU", "PGI"): ("OFJ", "Oltalom alatt álló földrajzi jelzés (OFJ), Hungary's official term for a protected geographical indication under the Hungarian Wine Act; registered in the EU as a PGI.", SRC_HU),
    ("HR", "PDO"): ("ZOI", "Zaštićena oznaka izvornosti (ZOI), Croatia's official term for a protected designation of origin under the Croatian Wine Act (Zakon o vinu); registered in the EU as a PDO.", SRC_HR),
    ("SK", "PDO"): ("CHOP", "Chránené označenie pôvodu (CHOP), Slovakia's official term for a protected designation of origin under Act No. 313/2009 on Viticulture and Winemaking; registered in the EU as a PDO.", SRC_SK),
    ("CZ", "PDO"): ("CHOP", "Chráněné označení původu (CHOP), Czechia's official term for a protected designation of origin under Act No. 321/2004 on Viticulture and Winemaking; registered in the EU as a PDO.", SRC_CZ),
    ("RO", "PDO"): ("DOC", "Denumire de origine controlată (DOC), Romania's official traditional term for controlled-origin quality wine under Law 164/2015; registered in the EU as a PDO.", SRC_RO),
    ("RO", "PGI"): ("IG", "Indicație geografică (IG), Romania's official term for regional wine with geographical indication under Law 164/2015; registered in the EU as a PGI.", SRC_RO),
    ("GR", "PDO"): ("ΠΟΠ", "Προστατευόμενη Ονομασία Προέλευσης (ΠΟΠ; traditional terms ΟΠΑΠ / ΟΠΕ), Greece's official designation of origin; registered in the EU as a PDO.", SRC_GR),
    ("GR", "PGI"): ("ΠΓΕ", "Προστατευόμενη Γεωγραφική Ένδειξη (ΠΓΕ; traditional term Τοπικός Οίνος), Greece's official geographical indication; registered in the EU as a PGI.", SRC_GR),
    ("SI", "PDO"): ("ZOP", "Zaščitena označba porekla (ZOP), Slovenia's official term for a protected designation of origin under the Slovenian Wine Act (Zakon o vinu); registered in the EU as a PDO.", SRC_SI),
    ("SI", "PGI"): ("ZGO", "Zaščitena geografska označba (ZGO), Slovenia's official term for a protected geographical indication under the Slovenian Wine Act (Zakon o vinu); registered in the EU as a PGI.", SRC_SI),
    ("BG", "PDO"): ("ЗНП", "Защитено наименование за произход (ЗНП; traditional terms ГНП / ГКНП), Bulgaria's official term for a protected designation of origin under the Wine and Spirit Drinks Act; registered in the EU as a PDO.", SRC_BG),
    ("BG", "PGI"): ("ЗГУ", "Защитено географско указание (ЗГУ; Регионално вино), Bulgaria's official term for a protected geographical indication under the Wine and Spirit Drinks Act; registered in the EU as a PGI.", SRC_BG),
    ("CY", "PDO"): ("ΟΕΟΠ", "Οίνος Ελεγχόμενης Ονομασίας Προέλευσης (ΟΕΟΠ / ΠΟΠ), Cyprus's official traditional term for controlled designation of origin wine; registered in the EU as a PDO.", SRC_CY),
    ("CY", "PGI"): ("Τοπικός Οίνος", "Τοπικός Οίνος (ΠΓΕ), Cyprus's official traditional term for regional geographical indication wine; registered in the EU as a PGI.", SRC_CY),
    ("LU", "PDO"): ("AOP", "Appellation d'origine protégée (AOP), Luxembourg's official designation for Moselle Luxembourgeoise quality and sparkling wines; registered in the EU as a PDO.", SRC_LU),
    ("DK", "PDO"): ("BOB", "Beskyttet oprindelsesbetegnelse (BOB), Denmark's official Danish-language term for a protected designation of origin; EU PDO application PDO-DK-03048 (published 30 September 2026).", SRC_DK),
}

BE_BY_ID = {
    "be-cotes-de-sambre-et-meuse": ("AOP", "Appellation d'origine protégée (AOP; formerly AOC), Wallonia's official French-language term for a protected designation of origin; registered in the EU as a PDO.", SRC_BE_WAL),
    "be-heuvellandse-wijn": ("BOB", "Beschermde oorsprongsbenaming (BOB), Flanders's official Dutch-language term for a protected designation of origin; registered in the EU as a PDO.", SRC_BE_VL),
    "be-vlaamse-landwijn": ("BGA", "Beschermde geografische aanduiding (BGA; Landwijn), Flanders's official Dutch-language term for a protected geographical indication; registered in the EU as a PGI.", SRC_BE_VL),
}

TARGET_CCS = {"DE", "HU", "HR", "SK", "CZ", "RO", "GR", "SI", "BG", "CY", "BE", "LU", "DK"}


def main():
    curated = {p.stem for p in (ROOT / "data/curated").glob("*.json")}
    counts = {}
    for f in sorted((ROOT / "data/regions").glob("*.json")):
        if f.stem not in curated:
            continue
        raw = f.read_text("utf8")
        r = json.loads(raw)
        cc = r.get("country")
        if cc not in TARGET_CCS:
            continue
        cl = r["classification"]
        if cc == "BE":
            t, note, s = BE_BY_ID[f.stem]
        else:
            eu = cl.get("eu_type") or cl.get("level")
            t, note, s = RULES[(cc, eu)]
        cl["national_tier"], cl["tier_note"], cl["national_tier_source"] = t, note, s
        f.write_text(json.dumps(r, ensure_ascii=False, indent=1) + ("\n" if raw.endswith("\n") else ""), "utf8")
        counts[cc] = counts.get(cc, 0) + 1
    print("EU tiers:", sum(counts.values()), counts)


if __name__ == "__main__":
    main()
