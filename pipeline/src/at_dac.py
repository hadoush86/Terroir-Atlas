"""Austria: mark the 18 DAC areas (Districtus Austriae Controllatus) from the DAC regulations in force on the
federal legal information system (RIS), list in pipeline/raw/ris/dac_in_force_2026-12-12.json.
Sets classification.national_tier = "DAC", tier_note and national_tier_source. Keeps each file's trailing newline."""
import json
import pathlib
import unicodedata

ROOT = pathlib.Path(__file__).resolve().parents[2]
LIST = json.loads((ROOT / "pipeline/raw/ris/dac_in_force_2026-12-12.json").read_text())


def slug(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    return "at-" + "-".join("".join(c if c.isalnum() else " " for c in s).split())


n = 0
for gnr, e in LIST.items():
    f = ROOT / "data/regions" / f"{slug(e['name'])}.json"
    if not f.exists():
        print("no record for", e["name"])
        continue
    raw = f.read_text()
    r = json.loads(raw)
    cl = r["classification"]
    cl["national_tier"] = "DAC"
    cl["tier_note"] = (f"Districtus Austriae Controllatus: the area's regionally typical quality wine, with its own grapes and rules set by "
                       f"the {e['short_title']} (in force on 12 Dec 2026). Wines that do not meet it are sold under the wider region's name.")
    cl["national_tier_source"] = {
        "url": f"https://www.ris.bka.gv.at/GeltendeFassung.wxe?Abfrage=Bundesnormen&Gesetzesnummer={gnr}",
        "title": f"{e['short_title']}, consolidated text (Gesetzesnummer {gnr})",
        "publisher": "Rechtsinformationssystem des Bundes (RIS), Bundeskanzleramt; official legal text, free of copyright under § 7 UrhG",
        "accessed": "2026-12-12", "tier": "official"}
    f.write_text(json.dumps(r, ensure_ascii=False, indent=1) + ("\n" if raw.endswith("\n") else ""))
    n += 1
print("Austrian DAC areas:", n, "of", len(LIST))

QW_SRC = {
    "url": "https://www.ris.bka.gv.at/GeltendeFassung.wxe?Abfrage=Bundesnormen&Gesetzesnummer=20006524",
    "title": "Bundesgesetz über den Verkehr mit Wein und Obstwein (Weingesetz 2009), §§ 10, 21, 25",
    "publisher": "Rechtsinformationssystem des Bundes (RIS), Bundeskanzleramt; official legal text, free of copyright under § 7 UrhG",
    "accessed": "2027-01-02", "tier": "official",
    "note": "Official Austrian PDO traditional term (Qualitätswein) for generic wine-growing regions (Weinbaugebiete) without a region-wide DAC."}
QW_NOTE = {
    "at-burgenland": "Qualitätswein: Austria's official PDO tier for wines from the Weinbaugebiet Burgenland that are not bottled under one of its sub-regional DACs; registered in the EU as a PDO.",
    "at-wien": "Qualitätswein: Austria's official PDO tier for generic wines from the Weinbaugebiet Wien (alongside its separate Wiener Gemischter Satz DAC); registered in the EU as a PDO.",
}
for rid, note in QW_NOTE.items():
    f = ROOT / "data/regions" / f"{rid}.json"
    raw = f.read_text()
    r = json.loads(raw)
    cl = r["classification"]
    cl["national_tier"], cl["tier_note"], cl["national_tier_source"] = "Qualitätswein", note, QW_SRC
    f.write_text(json.dumps(r, ensure_ascii=False, indent=1) + ("\n" if raw.endswith("\n") else ""))
print("Austrian generic PDO tiers: Qualitätswein on", len(QW_NOTE))
