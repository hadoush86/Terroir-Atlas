"""Tier 6, sixth list, group 30 (27 Dec 2026): nine Italian DOC/DOCG appellations (518 curated total).

Alta Langa, Colli Tortonesi (Piedmont); Valle d'Aosta; Cinque Terre (Liguria);
Romagna Albana (Emilia-Romagna); Offida (Marche); Campi Flegrei (Campania);
Faro (Sicily); Vernaccia di Oristano (Sardinia).

Run after t6_france6.py, before build_curated.py. Safe to run again: every value is set, not appended.
All MASAF disciplinari di produzione and EU eAmbrosia records cited here were read on 27 December 2026.
"""
import json

import batch11_spain_italy as b11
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

MASAF_ALA = MASAF('Alta Langa DOCG (DM 21.02.2011; già DOC DM 31.10.2002)')
EU_ALA = EAMB('PDO-IT-A1252', 'Alta Langa')

MASAF_CTO = MASAF('Colli Tortonesi DOC (DPR 09.10.1973)')
EU_CTO = EAMB('PDO-IT-A1097', 'Colli Tortonesi')

MASAF_VDA = MASAF('Valle d’Aosta o Vallée d’Aoste DOC (DPR 30.07.1985; primo riconoscimento DPR 08.02.1971)')
EU_VDA = EAMB('PDO-IT-A0296', 'Valle d’Aosta / Vallée d’Aoste')

MASAF_CT = MASAF('Cinque Terre e Cinque Terre Sciacchetrà DOC (DPR 29.05.1973)')
EU_CT = EAMB('PDO-IT-A0352', 'Cinque Terre / Cinque Terre Sciacchetrà')

MASAF_RAL = MASAF('Romagna Albana DOCG (DPR 13.04.1987; già DOC DPR 21.07.1967)')
EU_RAL = EAMB('PDO-IT-A0285', 'Romagna Albana')

MASAF_OFF = MASAF('Offida DOCG (DM 15.06.2011; già DOC DM 23.05.2001)')
EU_OFF = EAMB('PDO-IT-A0477', 'Offida')

MASAF_CFL = MASAF('Campi Flegrei DOC (DM 03.10.1994)')
EU_CFL = EAMB('PDO-IT-A0239', 'Campi Flegrei')

MASAF_FAR = MASAF('Faro DOC (DPR 03.12.1976)')
EU_FAR = EAMB('PDO-IT-A0781', 'Faro')

MASAF_VOR = MASAF('Vernaccia di Oristano DOC (DPR 11.08.1971)')
EU_VOR = EAMB('PDO-IT-A1170', 'Vernaccia di Oristano')

ITALY6 = {
    'it-alta-langa': {
        'year': (2002, 'Recognised as Alta Langa DOC by DM 31 October 2002; elevated to DOCG by DM 21 February 2011 (MASAF disciplinare)', MASAF_ALA),
        'history': (
            'Alta Langa builds on Piedmont’s mid-nineteenth-century classic-method sparkling wine tradition, revived in the 1990s through an experimental hillside vineyard programme across Cuneo, Asti and Alessandria above 250 m elevation. Recognised as a DOC in 2002 and promoted to DOCG in 2011, it mandates vintage-dated Pinot Nero and Chardonnay sparkling wines aged at least 30 months on lees.',
            [(2002, 'Alta Langa DOC recognised by DM 31 October 2002'),
             (2011, 'Elevated to Alta Langa DOCG by DM 21 February 2011')],
            [MASAF_ALA, EU_ALA],
        ),
        'search': ['Alta Langa', 'Alta Langa DOCG', 'Alta Langa Spumante'],
    },
    'it-colli-tortonesi': {
        'year': (1973, 'Recognised as Colli Tortonesi DOC by DPR 9 October 1973 (MASAF disciplinare)', MASAF_CTO),
        'history': (
            'Colli Tortonesi occupies the calcareous marl hills of south-eastern Piedmont around Tortona (province of Alessandria), bordering Oltrepò Pavese and Liguria. Recognised as a DOC in 1973 for Barbera, Cortese and Croatina, it gained renewed identity from the late-twentieth-century revival of the native white Timorasso grape, now codified under the Derthona subzone.',
            [(1973, 'Colli Tortonesi DOC recognised by DPR 9 October 1973'),
             (1975, 'Registered as an EU Protected Designation of Origin (PDO-IT-A1097)')],
            [MASAF_CTO, EU_CTO],
        ),
        'search': ['Colli Tortonesi', 'Derthona', 'Timorasso', 'Colli Tortonesi DOC'],
    },
    'it-valle-d-aosta': {
        'year': (1971, 'First valley DOCs recognised by DPR 8 February 1971; unified regional Valle d’Aosta DOC established by DPR 30 July 1985 (MASAF disciplinare)', MASAF_VDA),
        'history': (
            'Valle d’Aosta / Vallée d’Aoste stretches along the steep Dora Baltea glacial valley from Donnas near Piedmont up to Europe’s highest alpine terraces at Morgex and La Salle (above 1,200 m). First valley DOCs appeared in 1971 before a unified regional DOC was established in 1985 covering seven subzones and mountain varieties including Prié Blanc, Petite Arvine, Petit Rouge, Fumin and Nebbiolo.',
            [(1971, 'Initial Valle d’Aosta DOCs recognised by DPR 8 February 1971'),
             (1985, 'Unified Valle d’Aosta / Vallée d’Aoste DOC established by DPR 30 July 1985')],
            [MASAF_VDA, EU_VDA],
        ),
        'search': ["Valle d'Aosta", "Vallee d'Aoste", 'Aosta Valley', 'Morgex', 'Donnas'],
    },
    'it-cinque-terre': {
        'year': (1973, 'Recognised as Cinque Terre e Cinque Terre Sciacchetrà DOC by DPR 29 May 1973 (MASAF disciplinare)', MASAF_CT),
        'history': (
            'Cinque Terre clings to dry-stone-walled (muretti a secco) coastal terraces carved into steep sandstone cliffs plunging into the Ligurian Sea across Riomaggiore, Vernazza, Monterosso and the Tramonti slopes of La Spezia. Recognised as a DOC in 1973, it produces saline dry white blends and the amber passito Sciacchetrà from Bosco, Albarola and Vermentino.',
            [(1973, 'Cinque Terre e Cinque Terre Sciacchetrà DOC recognised by DPR 29 May 1973'),
             (1975, 'Registered as an EU Protected Designation of Origin (PDO-IT-A0352)')],
            [MASAF_CT, EU_CT],
        ),
        'search': ['Cinque Terre', 'Sciacchetra', 'Sciacchetrà', 'Cinque Terre DOC'],
    },
    'it-romagna-albana': {
        'year': (1967, 'Recognised as DOC by DPR 21 July 1967; elevated to DOCG by DPR 13 April 1987 (MASAF disciplinare)', MASAF_RAL),
        'history': (
            'Romagna Albana (formerly Albana di Romagna) spans the Apennine foothills between Bologna, Ravenna, Forlì-Cesena and Rimini, cultivating the thick-skinned, high-acid Albana grape documented in the region since the Middle Ages. Recognised as a DOC in 1967, in 1987 it became Italy’s first white wine promoted to DOCG status across dry, off-dry and passito styles.',
            [(1967, 'Albana di Romagna DOC recognised by DPR 21 July 1967'),
             (1987, 'Elevated to DOCG by DPR 13 April 1987 — Italy’s first white DOCG')],
            [MASAF_RAL, EU_RAL],
        ),
        'search': ['Romagna Albana', 'Albana di Romagna', 'Albana DOCG'],
    },
    'it-offida': {
        'year': (2001, 'Recognised as Offida DOC by DM 23 May 2001; elevated to DOCG by DM 15 June 2011 (MASAF disciplinare)', MASAF_OFF),
        'history': (
            'Offida covers hilly clay-limestone terrain in the southern Marche provinces of Ascoli Piceno and Fermo, stretching between the Sibillini mountains and the Adriatic coast. Created as a DOC in 2001 and promoted to DOCG in 2011, it anchors the revival of native Pecorino and Passerina dry whites alongside wood-aged Montepulciano reds.',
            [(2001, 'Offida DOC recognised by DM 23 May 2001'),
             (2011, 'Elevated to Offida DOCG by DM 15 June 2011')],
            [MASAF_OFF, EU_OFF],
        ),
        'search': ['Offida', 'Offida DOCG', 'Offida Pecorino', 'Offida Passerina'],
    },
    'it-campi-flegrei': {
        'year': (1994, 'Recognised as Campi Flegrei DOC by DM 3 October 1994 (MASAF disciplinare)', MASAF_CFL),
        'history': (
            'Campi Flegrei occupies the active volcanic caldera west of Naples—formed by the Campanian Ignimbrite and Neapolitan Yellow Tuff eruptions—where sandy volcanic-ash soils still host ungrafted old vines. Recognised as a DOC in 1994, it showcases local Falanghina whites and Piedirosso (Pèr ’e Palummo) reds, rosés, sparkling wines and passiti.',
            [(1994, 'Campi Flegrei DOC recognised by DM 3 October 1994'),
             (1996, 'Registered as an EU Protected Designation of Origin (PDO-IT-A0239)')],
            [MASAF_CFL, EU_CFL],
        ),
        'search': ['Campi Flegrei', 'Phlegraean Fields', 'Campi Flegrei DOC'],
    },
    'it-faro': {
        'year': (1976, 'Recognised as Faro DOC by DPR 3 December 1976 (MASAF disciplinare)', MASAF_FAR),
        'history': (
            'Faro is a small, historic red-only appellation restricted to the hilly slopes of the commune of Messina overlooking the Strait of Messina in north-eastern Sicily, where viticulture dates back to Mycenaean and Greek antiquity. Recognised as a DOC in 1976, it blends Nerello Mascalese, Nerello Cappuccio and the rare local Nocera grape.',
            [(1976, 'Faro DOC recognised by DPR 3 December 1976'),
             (1979, 'Registered as an EU Protected Designation of Origin (PDO-IT-A0781)')],
            [MASAF_FAR, EU_FAR],
        ),
        'search': ['Faro', 'Faro DOC', 'Faro Messina'],
    },
    'it-vernaccia-di-oristano': {
        'year': (1971, 'Recognised as Vernaccia di Oristano DOC by DPR 11 August 1971 (MASAF disciplinare)', MASAF_VOR),
        'history': (
            'Vernaccia di Oristano grows on the alluvial Tirso river plains (Bennaxi and Gregori soils) around the Gulf of Oristano in central-western Sardinia. Recognised in 1971 as Sardinia’s first DOC, it preserves a distinctive biological ageing method in ullaged chestnut or oak casks under a natural flor yeast veil, yielding dry amber oxidative and fortified wines.',
            [(1971, 'Vernaccia di Oristano recognised by DPR 11 August 1971 — Sardinia’s first DOC'),
             (1973, 'Registered as an EU Protected Designation of Origin (PDO-IT-A1170)')],
            [MASAF_VOR, EU_VOR],
        ),
        'search': ['Vernaccia di Oristano', 'Oristano', 'Vernaccia di Oristano DOC'],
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
    (ROOT / p).write_text(json.dumps(d, ensure_ascii=False, indent=1), 'utf8')


def search_names():
    s = load('data/web/search.json')
    by = {(e['k'], e['id']): e for e in s}
    for rid, x in ITALY6.items():
        e = by['region', rid]
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in x['search']) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for rid, x in ITALY6.items():
        apply(rid, x)
    search_names()
    print(len(ITALY6), 'regions')
