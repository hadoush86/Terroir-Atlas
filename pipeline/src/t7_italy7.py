"""Tier 7, seventh list, group 37 (27 Dec 2026): eighteen Italian DOC appellations (599 curated total).

Piemonte, Monferrato (Piedmont); delle Venezie, Valdadige, Garda, Venezia, Friuli (North-East);
Riviera Ligure di Ponente (Liguria); Vin Santo del Chianti, Colli dell’Etruria Centrale (Tuscany);
Rosso Piceno (Marche); Roma, Cerveteri (Lazio); Molise (Molise); Terra d’Otranto (Puglia);
Matera (Basilicata); Terre di Cosenza (Calabria); Cagliari (Sardinia).

Run after t7_france7.py, before build_curated.py. Safe to run again: every value is set, not appended.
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

MASAF_PIE = MASAF('Piemonte DOC (DM 22.11.1994)')
EU_PIE = EAMB('PDO-IT-A1224', 'Piemonte')

MASAF_MON = MASAF('Monferrato DOC (DM 22.11.1994)')
EU_MON = EAMB('PDO-IT-A1210', 'Monferrato')

MASAF_DLV = MASAF('delle Venezie DOC (DM 30.03.2017)')
EU_DLV = EAMB('PDO-IT-02360', 'delle Venezie')

MASAF_VAD = MASAF('Valdadige o Etschtaler DOC (DPR 24.03.1975)')
EU_VAD = EAMB('PDO-IT-A0474', 'Valdadige')

MASAF_GAR = MASAF('Garda DOC (DM 08.10.1996)')
EU_GAR = EAMB('PDO-IT-A1320', 'Garda')

MASAF_VEN = MASAF('Venezia DOC (DM 22.12.2010)')
EU_VEN = EAMB('PDO-IT-A0517', 'Venezia')

MASAF_FRI = MASAF('Friuli o Friuli Venezia Giulia DOC (DM 21.07.2016)')
EU_FRI = EAMB('PDO-IT-02176', 'Friuli')

MASAF_RLP = MASAF('Riviera Ligure di Ponente DOC (DPR 31.03.1988)')
EU_RLP = EAMB('PDO-IT-A0357', 'Riviera Ligure di Ponente')

MASAF_VSC = MASAF('Vin Santo del Chianti DOC (DM 28.08.1997)')
EU_VSC = EAMB('PDO-IT-A1513', 'Vin Santo del Chianti')

MASAF_CEC = MASAF('Colli dell’Etruria Centrale DOC (DPR 05.12.1990)')
EU_CEC = EAMB('PDO-IT-A1384', 'Colli dell’Etruria Centrale')

MASAF_RPI = MASAF('Rosso Piceno o Piceno DOC (DPR 11.08.1968)')
EU_RPI = EAMB('PDO-IT-A0427', 'Rosso Piceno')

MASAF_ROM = MASAF('Roma DOC (DM 03.11.2011)')
EU_ROM = EAMB('PDO-IT-A0759', 'Roma')

MASAF_CER = MASAF('Cerveteri DOC (DPR 30.10.1974)')
EU_CER = EAMB('PDO-IT-A0696', 'Cerveteri')

MASAF_MOL = MASAF('Molise o del Molise DOC (DM 18.05.1988)')
EU_MOL = EAMB('PDO-IT-A0575', 'Molise')

MASAF_TDO = MASAF('Terra d’Otranto DOC (DM 04.10.2011)')
EU_TDO = EAMB('PDO-IT-A0572', 'Terra d’Otranto')

MASAF_MAT = MASAF('Matera DOC (DM 06.07.2005)')
EU_MAT = EAMB('PDO-IT-A0533', 'Matera')

MASAF_TDC = MASAF('Terre di Cosenza DOC (DM 18.10.2011)')
EU_TDC = EAMB('PDO-IT-A0627', 'Terre di Cosenza')

MASAF_CAG = MASAF('Cagliari DOC (DM 30.11.2011)')
EU_CAG = EAMB('PDO-IT-A1313', 'Cagliari')

ITALY7 = {
    'it-piemonte': {
        'year': (1994, 'Recognised as Piemonte DOC by DM 22 November 1994 (MASAF disciplinare)', MASAF_PIE),
        'history': (
            'Piemonte DOC is Piedmont’s region-wide umbrella appellation, created in 1994 to give hillside growers across Alessandria, Asti, Cuneo and northern Piedmont a flexible DOC for local and international varieties alongside the region’s historic village crus. It spans dry and frizzante whites, Barbera and Albarossa reds, Moscato and Brachetto.',
            [(1994, 'Piemonte DOC recognised by DM 22 November 1994'),
             (2004, 'EU Protected Designation of Origin protection recorded (PDO-IT-A1224)')],
            [MASAF_PIE, EU_PIE],
        ),
        'search': ['Piemonte', 'Piemonte DOC', 'Piedmont DOC'],
    },
    'it-monferrato': {
        'year': (1994, 'Recognised as Monferrato DOC by DM 22 November 1994 (MASAF disciplinare)', MASAF_MON),
        'history': (
            'Monferrato covers the rolling marl and limestone hills of Asti and Alessandria in eastern Piedmont, created in 1994 to unite traditional local varieties—Barbera, Dolcetto, Freisa, Grignolino, Cortese and Nebbiolo—with regional red, white and Chiaretto blends.',
            [(1994, 'Monferrato DOC recognised by DM 22 November 1994'),
             (1996, 'EU Protected Designation of Origin protection recorded (PDO-IT-A1210)')],
            [MASAF_MON, EU_MON],
        ),
        'search': ['Monferrato', 'Monferrato DOC', 'Monferrato Rosso'],
    },
    'it-delle-venezie': {
        'year': (2017, 'Recognised as delle Venezie DOC by DM 30 March 2017 (elevating the former IGT; MASAF)', MASAF_DLV),
        'history': (
            'delle Venezie is the inter-regional north-eastern Italian DOC created in 2017 across Veneto, Friuli-Venezia Giulia and the autonomous province of Trento, elevating the former delle Venezie IGT to tighten yield, quality and origin controls on Pinot Grigio.',
            [(2017, 'delle Venezie DOC recognised by DM 30 March 2017'),
             (2020, 'Registered as an EU Protected Designation of Origin (PDO-IT-02360)')],
            [MASAF_DLV, EU_DLV],
        ),
        'search': ['delle Venezie', 'Delle Venezie DOC', 'Pinot Grigio delle Venezie'],
    },
    'it-valdadige': {
        'year': (1975, 'Recognised as Valdadige / Etschtaler DOC by DPR 24 March 1975 (MASAF disciplinare)', MASAF_VAD),
        'history': (
            'Valdadige (Etschtaler in German) follows the glacial Adige river corridor across Bolzano, Trento and northern Verona, linking alpine Trentino-Alto Adige with the Veronese foothills. Recognised in 1975, it covers crisp alpine whites and light Schiava, Lagrein and Enantio reds.',
            [(1975, 'Valdadige / Etschtaler DOC recognised by DPR 24 March 1975'),
             (1976, 'EU Protected Designation of Origin protection recorded (PDO-IT-A0474)')],
            [MASAF_VAD, EU_VAD],
        ),
        'search': ['Valdadige', 'Valdadige DOC', 'Etschtaler'],
    },
    'it-garda': {
        'year': (1996, 'Recognised as Garda DOC by DM 8 October 1996 (MASAF disciplinare)', MASAF_GAR),
        'history': (
            'Garda DOC spans the morainic hills around Lake Garda across Brescia, Mantua and Verona, created in 1996 as an umbrella for varietal still whites, reds and sparkling wines from the lake’s mild microclimate.',
            [(1996, 'Garda DOC recognised by DM 8 October 1996'),
             (2004, 'EU Protected Designation of Origin protection recorded (PDO-IT-A1320)')],
            [MASAF_GAR, EU_GAR],
        ),
        'search': ['Garda', 'Garda DOC', 'Lake Garda wine'],
    },
    'it-venezia': {
        'year': (2010, 'Recognised as Venezia DOC by DM 22 December 2010 (MASAF disciplinare)', MASAF_VEN),
        'history': (
            'Venezia DOC covers the alluvial plains of Venice and Treviso provinces between the Venetian lagoon and the Piave river, established in 2010 to bring together the area’s traditional Merlot, Cabernet, Pinot Grigio and Chardonnay under the historic Venetian name.',
            [(2010, 'Venezia DOC recognised by DM 22 December 2010'),
             (2011, 'EU Protected Designation of Origin protection recorded (PDO-IT-A0517)')],
            [MASAF_VEN, EU_VEN],
        ),
        'search': ['Venezia', 'Venezia DOC', 'Venice DOC'],
    },
    'it-friuli': {
        'year': (2016, 'Recognised as Friuli / Friuli Venezia Giulia DOC by DM 21 July 2016 (MASAF)', MASAF_FRI),
        'history': (
            'Friuli (or Friuli Venezia Giulia) is the region-wide DOC introduced in 2016 across the entire Friuli-Venezia Giulia region, creating a unified regional tier alongside its hillside and gravelly sub-appellations for Friulano, Pinot Grigio, Ribolla Gialla, Refosco and Merlot.',
            [(2016, 'Friuli / Friuli Venezia Giulia DOC recognised by DM 21 July 2016'),
             (2020, 'Registered as an EU Protected Designation of Origin (PDO-IT-02176)')],
            [MASAF_FRI, EU_FRI],
        ),
        'search': ['Friuli', 'Friuli DOC', 'Friuli Venezia Giulia DOC'],
    },
    'it-riviera-ligure-di-ponente': {
        'year': (1988, 'Recognised as Riviera Ligure di Ponente DOC by DPR 31 March 1988 (MASAF disciplinare)', MASAF_RLP),
        'history': (
            'Riviera Ligure di Ponente runs along the terraced coastal hillsides of western Liguria across Imperia, Savona and western Genoa. Recognised in 1988, it is the core home of Ligurian Pigato and coastal Vermentino whites alongside Rossese and Granaccia reds.',
            [(1988, 'Riviera Ligure di Ponente DOC recognised by DPR 31 March 1988'),
             (1996, 'EU Protected Designation of Origin protection recorded (PDO-IT-A0357)')],
            [MASAF_RLP, EU_RLP],
        ),
        'search': ['Riviera Ligure di Ponente', 'Pigato Liguria', 'Riviera Ligure DOC'],
    },
    'it-vin-santo-del-chianti': {
        'year': (1997, 'Recognised as Vin Santo del Chianti DOC by DM 28 August 1997 (MASAF disciplinare)', MASAF_VSC),
        'history': (
            'Vin Santo del Chianti codifies Tuscany’s centuries-old passito tradition across the wider Chianti zone, separated into its own dedicated DOC in 1997. Grapes are dried naturally on mats or racks and slowly fermented and matured for years in small wooden caratelli, including Sangiovese-based Occhio di Pernice.',
            [(1997, 'Vin Santo del Chianti DOC recognised by DM 28 August 1997'),
             (2004, 'EU Protected Designation of Origin protection recorded (PDO-IT-A1513)')],
            [MASAF_VSC, EU_VSC],
        ),
        'search': ['Vin Santo del Chianti', 'Vin Santo Chianti DOC', 'Occhio di Pernice Chianti'],
    },
    'it-colli-dell-etruria-centrale': {
        'year': (1990, 'Recognised as Colli dell’Etruria Centrale DOC by DPR 5 December 1990 (MASAF)', MASAF_CEC),
        'history': (
            'Colli dell’Etruria Centrale overlaps the historic Chianti provinces of Florence, Arezzo, Pisa, Pistoia, Prato and Siena, created in 1990 to accommodate traditional Tuscan white, rosé, Novello and Vin Santo styles alongside Sangiovese reds outside the stricter Chianti DOCG rules.',
            [(1990, 'Colli dell’Etruria Centrale DOC recognised by DPR 5 December 1990'),
             (1996, 'EU Protected Designation of Origin protection recorded (PDO-IT-A1384)')],
            [MASAF_CEC, EU_CEC],
        ),
        'search': ['Colli dell Etruria Centrale', 'Colli dell’Etruria Centrale', 'Etruria Centrale DOC'],
    },
    'it-rosso-piceno': {
        'year': (1968, 'Recognised as Rosso Piceno DOC by DPR 11 August 1968 (MASAF disciplinare)', MASAF_RPI),
        'history': (
            'Rosso Piceno is the largest red-wine appellation of Marche, stretching across Adriatic coastal and inland clay-limestone hills from Ancona south to Ascoli Piceno. Recognised in 1968, it blends Montepulciano and Sangiovese, with the deeper Superiore tier restricted to the southern Piceno hills.',
            [(1968, 'Rosso Piceno DOC recognised by DPR 11 August 1968'),
             (1973, 'EU Protected Designation of Origin protection recorded (PDO-IT-A0427)')],
            [MASAF_RPI, EU_RPI],
        ),
        'search': ['Rosso Piceno', 'Rosso Piceno Superiore', 'Piceno DOC'],
    },
    'it-roma': {
        'year': (2011, 'Recognised as Roma DOC by DM 3 November 2011 (MASAF disciplinare)', MASAF_ROM),
        'history': (
            'Roma DOC was established in 2011 across the volcanic and coastal hills surrounding the Italian capital—from the Castelli Romani and Sabina to the Tyrrhenian littoral—spotlighting Malvasia del Lazio and Bellone whites alongside Montepulciano and Cesanese reds.',
            [(2011, 'Roma DOC recognised by DM 3 November 2011'),
             (2011, 'EU Protected Designation of Origin protection recorded (PDO-IT-A0759)')],
            [MASAF_ROM, EU_ROM],
        ),
        'search': ['Roma', 'Roma DOC', 'Rome DOC wine'],
    },
    'it-cerveteri': {
        'year': (1974, 'Recognised as Cerveteri DOC by DPR 30 October 1974 (MASAF disciplinare)', MASAF_CER),
        'history': (
            'Cerveteri occupies ancient Etruscan volcanic-tufa hills north-west of Rome near the Tyrrhenian coast around Cerveteri and Ladispoli. Recognised in 1974, it produces approachable Malvasia and Trebbiano whites alongside Sangiovese, Montepulciano and Merlot reds.',
            [(1974, 'Cerveteri DOC recognised by DPR 30 October 1974'),
             (1976, 'EU Protected Designation of Origin protection recorded (PDO-IT-A0696)')],
            [MASAF_CER, EU_CER],
        ),
        'search': ['Cerveteri', 'Cerveteri DOC', 'Cerveteri Lazio'],
    },
    'it-molise': {
        'year': (1988, 'Recognised as Molise / del Molise DOC by DM 18 May 1988 (MASAF disciplinare)', MASAF_MOL),
        'history': (
            'Molise (or del Molise) is the region-wide DOC spanning the Adriatic hills and Apennine valleys of Campobasso and Isernia provinces in southern Italy. Recognised in 1988, it covers Montepulciano, Aglianico, Falanghina, Fiano and Greco varietals and blends.',
            [(1988, 'Molise DOC recognised by DM 18 May 1988'),
             (1999, 'EU Protected Designation of Origin protection recorded (PDO-IT-A0575)')],
            [MASAF_MOL, EU_MOL],
        ),
        'search': ['Molise', 'Molise DOC', 'del Molise DOC'],
    },
    'it-terra-d-otranto': {
        'year': (2011, 'Recognised as Terra d’Otranto DOC by DM 4 October 2011 (MASAF disciplinare)', MASAF_TDO),
        'history': (
            'Terra d’Otranto covers the sun-baked limestone peninsula of Salento across Lecce, Brindisi and Taranto provinces in southern Puglia. Recognised in 2011, it brings together Negroamaro, Primitivo and Malvasia Nera reds and rosés with Fiano, Verdeca and Chardonnay whites.',
            [(2011, 'Terra d’Otranto DOC recognised by DM 4 October 2011'),
             (2011, 'EU Protected Designation of Origin protection recorded (PDO-IT-A0572)')],
            [MASAF_TDO, EU_TDO],
        ),
        'search': ['Terra d Otranto', 'Terra d’Otranto', 'Terra d Otranto DOC'],
    },
    'it-matera': {
        'year': (2005, 'Recognised as Matera DOC by DM 6 July 2005 (MASAF disciplinare)', MASAF_MAT),
        'history': (
            'Matera DOC spans the limestone Murgia plateau and clay-hill valleys of Matera province in eastern Basilicata, contrasting with the volcanic Vulture hills to the north. Recognised in 2005, it centres on Primitivo, Sangiovese and Cabernet-based Moro reds alongside aromatic Malvasia Bianca di Basilicata whites.',
            [(2005, 'Matera DOC recognised by DM 6 July 2005'),
             (2011, 'EU Protected Designation of Origin protection recorded (PDO-IT-A0533)')],
            [MASAF_MAT, EU_MAT],
        ),
        'search': ['Matera', 'Matera DOC', 'Matera Moro'],
    },
    'it-terre-di-cosenza': {
        'year': (2011, 'Recognised as Terre di Cosenza DOC by DM 18 October 2011 consolidating seven local DOCs (MASAF)', MASAF_TDC),
        'history': (
            'Terre di Cosenza was created in 2011 to unify seven historic northern Calabrian appellations—including Donnici, Pollino, San Vito di Luzzi and Verbicaro—as subzones across the province of Cosenza. It showcases indigenous Magliocco Dolce and Greco Bianco from mountain slopes between the Tyrrhenian and Ionian seas.',
            [(2011, 'Terre di Cosenza DOC recognised by DM 18 October 2011'),
             (2011, 'EU Protected Designation of Origin protection recorded (PDO-IT-A0627)')],
            [MASAF_TDC, EU_TDC],
        ),
        'search': ['Terre di Cosenza', 'Terre di Cosenza DOC', 'Cosenza DOC'],
    },
    'it-cagliari': {
        'year': (2011, 'Consolidated as Cagliari DOC in 2011 uniting historic southern Sardinian varietal DOCs (MASAF)', MASAF_CAG),
        'history': (
            'Cagliari DOC covers the Campidano plain and coastal hills around Sardinia’s capital, consolidated in 2011 from historic single-variety appellations (Malvasia, Monica and Moscato di Cagliari) alongside Vermentino. It ranges from dry, salty Vermentino and soft Monica reds to golden, aromatic dessert Malvasia and Moscato.',
            [(2011, 'Cagliari DOC consolidated by Ministerial Decree (PDO-IT-A1313)'),
             (2011, 'EU Protected Designation of Origin protection recorded (21 December 2011)')],
            [MASAF_CAG, EU_CAG],
        ),
        'search': ['Cagliari', 'Cagliari DOC', 'Monica di Cagliari', 'Malvasia di Cagliari'],
    },
}


def apply(rid, x):
    p = f'data/regions/{rid}.json'
    d = load(p)
    text, dates, src = x['history']
    d['history'] = {'text': text, 'key_dates': [{'year': a, 'event': b} for a, b in dates], 'sources': src}
    if x['year']:
        y, note, s = x['year']
        d['classification']['year_created'] = {'value': y, 'unit': 'year', 'sources': [s], 'note': note}
        if isinstance(d.get('gaps'), dict) and isinstance(d['gaps'].get('items'), list):
            d['gaps']['items'] = [g for g in d['gaps']['items'] if g.get('what') != 'Year the name was first recognised']
    d['completeness']['missing'] = [m for m in d['completeness']['missing'] if m in ('boundary', 'hierarchy')] + ['sommelier layer', 'soil units from an official soil map']
    (ROOT / p).write_text(json.dumps(d, ensure_ascii=False, indent=1), 'utf8')


def search_names():
    s = load('data/web/search.json')
    by = {(e['k'], e['id']): e for e in s}
    for rid, x in ITALY7.items():
        e = by['region', rid]
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in x['search']) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for rid, x in ITALY7.items():
        apply(rid, x)
    search_names()
    print(len(ITALY7), 'regions')
