"""Tier 5, fifth list, group 23 (27 Dec 2026): nine Italian DOC/DOCG appellations (455 curated total).

Teroldego Rotaliano (Trentino); Boca, Bramaterra, Verduno Pelaverga (Piedmont);
Carignano del Sulcis (Sardinia); Aglianico del Taburno (Campania);
Cerasuolo d'Abruzzo (Abruzzo); Castel del Monte (Puglia); Greco di Bianco (Calabria).

Run after t5_france5.py, before build_curated.py. Safe to run again: every value is set, not appended.
All MASAF disciplinari di produzione and EU eAmbrosia records cited here were read on 27 December 2026.
"""
import json

import batch11_spain_italy as b11
import doc_only
from batch9_usa import ROOT, load

S = lambda url, title, pub, tier='official': {'url': url, 'title': title, 'publisher': pub, 'accessed': '2026-12-27', 'tier': tier}

MASAF = lambda name: S(
    'https://www.masaf.gov.it/flex/cm/pages/ServeBLOB.php/L/IT/IDPagina/4625',
    f'Disciplinare di produzione: {name} (in Italian)',
    'Ministero dell’agricoltura, della sovranità alimentare e delle foreste (MASAF)'
)
EAMB = lambda code, title: S(
    'https://ec.europa.eu/agriculture/eambrosia/geographical-indications-register/',
    f'{title} ({code}, EU eAmbrosia register)',
    'European Commission, DG AGRI (eAmbrosia)'
)

MASAF_TER = MASAF('Teroldego Rotaliano DOC (DPR 18.02.1971)')
EU_TER = EAMB('PDO-IT-A0749', 'Teroldego Rotaliano')

MASAF_BOC = MASAF('Boca DOC (DPR 18.07.1969)')
EU_BOC = EAMB('PDO-IT-A1074', 'Boca')

MASAF_BRA = MASAF('Bramaterra DOC (DPR 09.04.1979)')
EU_BRA = EAMB('PDO-IT-A1075', 'Bramaterra')

MASAF_VER = MASAF('Verduno Pelaverga o Verduno DOC (DM 20.10.1995)')
EU_VER = EAMB('PDO-IT-A1244', 'Verduno Pelaverga')

MASAF_CAR = MASAF('Carignano del Sulcis DOC (DPR 01.06.1977)')
EU_CAR = EAMB('PDO-IT-A1172', 'Carignano del Sulcis')

MASAF_AGL = MASAF('Aglianico del Taburno DOCG (DM 21.09.2011; già DOC DPR 29.10.1986)')
EU_AGL = EAMB('PDO-IT-A0277', 'Aglianico del Taburno')

MASAF_CER = MASAF('Cerasuolo d’Abruzzo DOC (DM 18.10.2010)')
EU_CER = EAMB('PDO-IT-A0743', 'Cerasuolo d’Abruzzo')

MASAF_CDM = MASAF('Castel del Monte DOC (DPR 19.05.1971)')
EU_CDM = EAMB('PDO-IT-A0545', 'Castel del Monte')

MASAF_GDB = MASAF('Greco di Bianco DOC (DPR 18.06.1980)')
EU_GDB = EAMB('PDO-IT-A0617', 'Greco di Bianco')

ITALY5 = {
    'it-teroldego-rotaliano': {
        'year': (1971, 'Recognised as Teroldego Rotaliano DOC by DPR 18 February 1971 (MASAF disciplinare)', MASAF_TER),
        'history': (
            'Teroldego is documented in the province of Trento from 1480 and noted in 1673 in the Chronicles of the Council of Trent. Its dedicated appellation covers the triangular alluvial fan of the Campo Rotaliano—bounded by the Noce and Adige rivers across Mezzolombardo, Mezzocorona and Grumo (San Michele all’Adige)—recognised as a DOC in 1971.',
            [(1480, 'Earliest documented mention of Teroldego in Trento'),
             (1971, 'Teroldego Rotaliano DOC recognised by DPR 18 February 1971'),
             (1973, 'Registered as an EU Protected Designation of Origin (PDO-IT-A0749)')],
            [MASAF_TER, EU_TER],
        ),
        'search': ['Teroldego Rotaliano', 'Campo Rotaliano', 'Teroldego'],
    },
    'it-boca': {
        'year': (1969, 'Recognised as Boca DOC by DPR 18 July 1969 (MASAF disciplinare)', MASAF_BOC),
        'history': (
            'Boca lies on the left bank of the Sesia river in the Alto Piemonte hills of Novara (300–550 m), where vineyards sit on acidic volcanic porphyry soils formed by the ancient Sesia supervolcano. Recognised as a DOC in 1969, it preserves traditional Nebbiolo (locally Spanna) blends with Vespolina and Uva Rara.',
            [(1969, 'Boca DOC recognised by DPR 18 July 1969'),
             (1973, 'Registered as an EU Protected Designation of Origin (PDO-IT-A1074)')],
            [MASAF_BOC, EU_BOC],
        ),
        'search': ['Boca', 'Boca DOC', 'Alto Piemonte Boca'],
    },
    'it-bramaterra': {
        'year': (1979, 'Recognised as Bramaterra DOC by DPR 9 April 1979 (MASAF disciplinare)', MASAF_BRA),
        'history': (
            'Bramaterra spans seven hillside communes in the provinces of Vercelli and Biella (200–600 m) on the right side of the Sesia valley, rooted in weathered acidic volcanic porphyry and marine sands. Recognised as a DOC in 1979, it pairs Nebbiolo (Spanna) with Croatina, Vespolina and Uva Rara.',
            [(1979, 'Bramaterra DOC recognised by DPR 9 April 1979'),
             (1981, 'Registered as an EU Protected Designation of Origin (PDO-IT-A1075)')],
            [MASAF_BRA, EU_BRA],
        ),
        'search': ['Bramaterra', 'Bramaterra DOC'],
    },
    'it-verduno-pelaverga': {
        'year': (1995, 'Recognised as Verduno Pelaverga DOC by DM 20 October 1995 (MASAF disciplinare)', MASAF_VER),
        'history': (
            'Verduno Pelaverga (or Verduno DOC) is centred on the Barolo-zone commune of Verduno and adjacent parcels of La Morra and Roddi, where nineteenth-century cellar trials at the Castle of Verduno helped define modern Langhe winemaking. Recognised as a DOC in 1995, it is dedicated to the rare indigenous Pelaverga Piccolo grape.',
            [(1995, 'Verduno Pelaverga DOC recognised by DM 20 October 1995'),
             (2004, 'Registered as an EU Protected Designation of Origin (PDO-IT-A1244)')],
            [MASAF_VER, EU_VER],
        ),
        'search': ['Verduno Pelaverga', 'Pelaverga', 'Verduno DOC'],
    },
    'it-carignano-del-sulcis': {
        'year': (1977, 'Recognised as Carignano del Sulcis DOC by DPR 1 June 1977 (MASAF disciplinare)', MASAF_CAR),
        'history': (
            'Carignano del Sulcis covers the historic Sulcis area of south-western Sardinia, including the sandy coastal plains and the island of Sant’Antioco where ungrafted bush-trained (alberello) vines survive in deep coastal sands. Recognised as a DOC in 1977, it centres on Carignano for reds, rosés, Superiore and Passito.',
            [(1977, 'Carignano del Sulcis DOC recognised by DPR 1 June 1977'),
             (1996, 'Registered as an EU Protected Designation of Origin (PDO-IT-A1172)')],
            [MASAF_CAR, EU_CAR],
        ),
        'search': ['Carignano del Sulcis', 'Sulcis', 'Carignano'],
    },
    'it-aglianico-del-taburno': {
        'year': (1986, 'Initially recognised as DOC by DPR 29 October 1986; elevated to DOCG by DM 21 September 2011 (MASAF disciplinare)', MASAF_AGL),
        'history': (
            'Aglianico del Taburno grows on the south- and south-east-facing calcareous-marl and volcanic-ash slopes of the Monte Taburno massif in the province of Benevento (Campania). Originally recognised as a DOC in 1986, it was promoted to DOCG status in 2011 for structured Aglianico reds, Riserva and rosés.',
            [(1986, 'Recognised as Taburno / Aglianico del Taburno DOC (DPR 29 October 1986)'),
             (2011, 'Elevated to Aglianico del Taburno DOCG (DM 21 September 2011)')],
            [MASAF_AGL, EU_AGL],
        ),
        'search': ['Aglianico del Taburno', 'Taburno', 'Aglianico del Taburno DOCG'],
    },
    'it-cerasuolo-d-abruzzo': {
        'year': (2010, 'Recognised as an autonomous DOC by DM 18 October 2010 (MASAF disciplinare)', MASAF_CER),
        'history': (
            'Cerasuolo d’Abruzzo takes its name from the cherry-red hue (cerasa in Abruzzese dialect) of briefly macerated Montepulciano grapes grown on the hilly corridor between the Adriatic coast and the Gran Sasso and Maiella massifs. Formerly a rosé style under Montepulciano d’Abruzzo, it became an autonomous DOC in 2010.',
            [(2010, 'Cerasuolo d’Abruzzo recognised as an autonomous DOC (DM 18 October 2010)'),
             (2011, 'Registered as an EU Protected Designation of Origin (PDO-IT-A0743)')],
            [MASAF_CER, EU_CER],
        ),
        'search': ["Cerasuolo d'Abruzzo", 'Cerasuolo Abruzzo', 'Cerasuolo'],
    },
    'it-castel-del-monte': {
        'year': (1971, 'Recognised as Castel del Monte DOC by DPR 19 May 1971 (MASAF disciplinare)', MASAF_CDM),
        'history': (
            'Castel del Monte spans the rocky limestone plateau of the central Murgia around Emperor Frederick II’s thirteenth-century octagonal fortress in northern Puglia. Recognised as a DOC in 1971, it anchors local Nero di Troia (Uva di Troia), Bombino Nero and Bombino Bianco alongside three later DOCG spin-offs.',
            [(1971, 'Castel del Monte DOC recognised by DPR 19 May 1971'),
             (1973, 'Registered as an EU Protected Designation of Origin (PDO-IT-A0545)')],
            [MASAF_CDM, EU_CDM],
        ),
        'search': ['Castel del Monte', 'Castel del Monte DOC', 'Murgia'],
    },
    'it-greco-di-bianco': {
        'year': (1980, 'Recognised as Greco di Bianco DOC by DPR 18 June 1980 (MASAF disciplinare)', MASAF_GDB),
        'history': (
            'Greco di Bianco is a tiny Ionian-coast appellation covering the commune of Bianco and part of Casignana in Reggio Calabria, where the grape (genetically identical to Malvasia di Lipari / Malvasia Dubrovačka) has grown since ancient Greek settlement. Recognised as a DOC in 1980, it is dedicated exclusively to sun-dried passito sweet white wine.',
            [(1980, 'Greco di Bianco DOC recognised by DPR 18 June 1980'),
             (1981, 'Registered as an EU Protected Designation of Origin (PDO-IT-A0617)')],
            [MASAF_GDB, EU_GDB],
        ),
        'search': ['Greco di Bianco', 'Greco di Bianco DOC', 'Bianco Calabria'],
    },
}


def apply(rid, x):
    p = f'data/regions/{rid}.json'
    d = load(p)
    text, dates, src = x['history']
    d['history'] = {'text': text, 'key_dates': [{'year': a, 'event': b} for a, b in dates], 'sources': src}
    y, note, s = x['year']
    d['classification']['year_created'] = {'value': y, 'unit': 'year', 'sources': [s], 'note': note}
    if isinstance(d.get('gaps'), dict) and isinstance(d['gaps'].get('items'), list):
        d['gaps']['items'] = [g for g in d['gaps']['items'] if g.get('what') != 'Year the name was first recognised']
    d['completeness']['missing'] = [m for m in d['completeness']['missing'] if m in ('boundary', 'hierarchy')] + ['sommelier layer', 'soil units from an official soil map']
    doc_only.history(rid, d)
    (ROOT / p).write_text(json.dumps(d, ensure_ascii=False, indent=1), 'utf8')


def search_names():
    s = load('data/web/search.json')
    by = {(e['k'], e['id']): e for e in s}
    for rid, x in ITALY5.items():
        e = by['region', rid]
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in x['search']) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for rid, x in ITALY5.items():
        apply(rid, x)
    search_names()
    print(len(ITALY5), 'regions')
