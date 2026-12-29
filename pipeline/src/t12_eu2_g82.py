"""Twelfth List — Group 82 (EU II: DE 22 + DK 3 = 25 data/wines regions -> 1,560 curated).

Adds official EU eAmbrosia history, key_dates and search aliases for 25 European
PDO/PGI regions (Germany 22, Denmark 3). Safe to run again.
"""
import json
from pathlib import Path
import batch11_spain_italy as b11
import doc_only

ROOT = Path(__file__).resolve().parents[2]
ACC = '2026-12-28'
EU_URL = 'https://ec.europa.eu/agriculture/eambrosia/geographical-indications-register/'
EU_PUB = 'European Commission, DG AGRI (eAmbrosia)'


def eu(title):
    return {'url': EU_URL, 'title': title, 'publisher': EU_PUB, 'accessed': ACC, 'tier': 'official'}


EU_LOBE = eu('Landwein Oberrhein (PGI-DE-A1285, EU eAmbrosia register)')
EU_LRHE = eu('Landwein Rhein (PGI-DE-A1286, EU eAmbrosia register)')
EU_LRHN = eu('Landwein Rhein-Neckar (PGI-DE-A1287, EU eAmbrosia register)')
EU_MECK = eu('Mecklenburger Landwein (PGI-DE-A1290, EU eAmbrosia register)')
EU_MDEL = eu('Mitteldeutscher Landwein (PGI-DE-A1291, EU eAmbrosia register)')
EU_MHAV = eu('mittlere Havel (PDO-DE-03277, EU eAmbrosia register)')
EU_MONZ = eu('Monzinger Niederberg (PDO-DE-02363, EU eAmbrosia register)')
EU_NAHL = eu('Nahegauer Landwein (PGI-DE-A1293, EU eAmbrosia register)')
EU_PFAL = eu('Pfälzer Landwein (PGI-DE-A1294, EU eAmbrosia register)')
EU_REGL = eu('Regensburger Landwein (PGI-DE-A1296, EU eAmbrosia register)')
EU_RHBL = eu('Rheinburgen-Landwein (PGI-DE-A1298, EU eAmbrosia register)')
EU_RHGL = eu('Rheingauer Landwein (PGI-DE-A1299, EU eAmbrosia register)')
EU_RHIL = eu('Rheinischer Landwein (PGI-DE-A1301, EU eAmbrosia register)')
EU_SAAL = eu('Saarländischer Landwein (PGI-DE-A1302, EU eAmbrosia register)')
EU_SACL = eu('Sächsischer Landwein (PGI-DE-A1303, EU eAmbrosia register)')
EU_SHOL = eu('Schleswig-Holsteinischer Landwein (PGI-DE-A1304, EU eAmbrosia register)')
EU_SCHW = eu('Schwäbischer Landwein (PGI-DE-A1305, EU eAmbrosia register)')
EU_STAR = eu('Starkenburger Landwein (PGI-DE-A1306, EU eAmbrosia register)')
EU_TAUB = eu('Taubertäler Landwein (PGI-DE-A1307, EU eAmbrosia register)')
EU_UHBL = eu('Uhlen Blaufüsser Lay (PDO-DE-02081, EU eAmbrosia register)')
EU_UHLA = eu('Uhlen Laubach (PDO-DE-02082, EU eAmbrosia register)')
EU_UHRL = eu('Uhlen Roth Lay (PDO-DE-02083, EU eAmbrosia register)')
EU_BORN = eu('Bornholm (PGI-DK-A1249, EU eAmbrosia register)')
EU_FYN  = eu('Fyn (PGI-DK-A1248, EU eAmbrosia register)')
EU_JYLL = eu('Jylland (PGI-DK-A1247, EU eAmbrosia register)')


G82 = {
    'de-landwein-oberrhein': {
        'year': None,
        'history': (
            'Landwein Oberrhein is a German PGI (Landwein) covering the Upper Rhine plain in southern Baden (EU PGI-DE-A1285). It spans dry and off-dry white, red, rosé and Blanc de Noirs wines from Riesling, Müller-Thurgau, Spätburgunder and local varieties.',
            [('EU PGI', 'German PGI registered on EU eAmbrosia (PGI-DE-A1285)')],
            [EU_LOBE],
        ),
        'search': ['Landwein Oberrhein PGI', 'Oberrhein Landwein'],
    },
    'de-landwein-rhein': {
        'year': None,
        'history': (
            'Landwein Rhein is a German PGI (Landwein) covering the Rhine valley across Hesse and Rhineland-Palatinate (EU PGI-DE-A1286). It covers dry and off-dry white, rosé and red wines from Riesling, Müller-Thurgau, Spätburgunder, Dornfelder and Silvaner.',
            [('EU PGI', 'German PGI registered on EU eAmbrosia (PGI-DE-A1286)')],
            [EU_LRHE],
        ),
        'search': ['Landwein Rhein PGI', 'Rhein Landwein'],
    },
    'de-landwein-rhein-neckar': {
        'year': None,
        'history': (
            'Landwein Rhein-Neckar is a German PGI (Landwein) covering the Rhine–Neckar confluence area of northern Baden-Württemberg (EU PGI-DE-A1287). It produces dry and off-dry white, red, rosé and Blanc de Noirs country wines.',
            [('EU PGI', 'German PGI registered on EU eAmbrosia (PGI-DE-A1287)')],
            [EU_LRHN],
        ),
        'search': ['Landwein Rhein-Neckar PGI', 'Rhein-Neckar Landwein'],
    },
    'de-mecklenburger-landwein': {
        'year': None,
        'history': (
            'Mecklenburger Landwein is a northern German PGI (Landwein) covering vineyards in Mecklenburg-Vorpommern (EU PGI-DE-A1290). Grown in cool Baltic-influenced sites, it focuses on early-ripening varieties such as Müller-Thurgau, Regent, Ortega, Phoenix and Elbling.',
            [('EU PGI', 'German PGI registered on EU eAmbrosia (PGI-DE-A1290)')],
            [EU_MECK],
        ),
        'search': ['Mecklenburger Landwein PGI', 'Mecklenburg Landwein'],
    },
    'de-mitteldeutscher-landwein': {
        'year': None,
        'history': (
            'Mitteldeutscher Landwein is a central German PGI (Landwein) covering the Saale-Unstrut area across Saxony-Anhalt, Thuringia and Brandenburg (EU PGI-DE-A1291). It produces dry and off-dry white, rosé and red country wines.',
            [('EU PGI', 'German PGI registered on EU eAmbrosia (PGI-DE-A1291)')],
            [EU_MDEL],
        ),
        'search': ['Mitteldeutscher Landwein PGI', 'Mitteldeutschland Landwein'],
    },
    'de-mittlere-havel': {
        'year': None,
        'history': (
            'mittlere Havel is a German PDO application for vineyards along the middle Havel river valley in Brandenburg around Werder and Potsdam (EU PDO-DE-03277). Its EU eAmbrosia dossier is currently recorded with applied status.',
            [('EU PDO', 'German PDO application recorded on EU eAmbrosia (PDO-DE-03277)')],
            [EU_MHAV],
        ),
        'search': ['mittlere Havel PDO', 'Mittlere Havel Brandenburg'],
    },
    'de-monzinger-niederberg': {
        'year': None,
        'history': (
            'Monzinger Niederberg is a German single-site PDO in Monzingen along the Nahe river in Rhineland-Palatinate (EU PDO-DE-02363, EU-protected 2018). Dedicated exclusively to Riesling, its specification caps yields at 75 hl/ha.',
            [('2018', 'Protected as an EU PDO on 13 December 2018 (PDO-DE-02363)')],
            [EU_MONZ],
        ),
        'search': ['Monzinger Niederberg PDO', 'Monzinger Niederberg Nahe'],
    },
    'de-nahegauer-landwein': {
        'year': None,
        'history': (
            'Nahegauer Landwein is a German PGI (Landwein) covering the Nahe valley in Rhineland-Palatinate (EU PGI-DE-A1293). It produces dry and off-dry white, rosé and red country wines from Riesling, Müller-Thurgau, Spätburgunder and Dornfelder.',
            [('EU PGI', 'German PGI registered on EU eAmbrosia (PGI-DE-A1293)')],
            [EU_NAHL],
        ),
        'search': ['Nahegauer Landwein PGI', 'Nahe Landwein'],
    },
    'de-pfalzer-landwein': {
        'year': None,
        'history': (
            'Pfälzer Landwein is a German PGI (Landwein) covering the Palatinate (Pfalz) in Rhineland-Palatinate (EU PGI-DE-A1294). It spans dry and off-dry white, rosé and red country wines led by Riesling, Müller-Thurgau, Spätburgunder and Dornfelder.',
            [('EU PGI', 'German PGI registered on EU eAmbrosia (PGI-DE-A1294)')],
            [EU_PFAL],
        ),
        'search': ['Pfalzer Landwein PGI', 'Palatinate Landwein'],
    },
    'de-regensburger-landwein': {
        'year': None,
        'history': (
            'Regensburger Landwein is a Bavarian German PGI (Landwein) covering the Danube valley around Regensburg (EU PGI-DE-A1296). It spans white, red, rosé and Blanc de Noirs country wines from Riesling, Müller-Thurgau, Silvaner and Spätburgunder.',
            [('EU PGI', 'German PGI registered on EU eAmbrosia (PGI-DE-A1296)')],
            [EU_REGL],
        ),
        'search': ['Regensburger Landwein PGI', 'Regensburg Landwein'],
    },
    'de-rheinburgen-landwein': {
        'year': None,
        'history': (
            'Rheinburgen-Landwein is a German PGI (Landwein) covering the Middle Rhine gorge across Rhineland-Palatinate and North Rhine-Westphalia (EU PGI-DE-A1298). It produces dry and off-dry white, rosé and red country wines.',
            [('EU PGI', 'German PGI registered on EU eAmbrosia (PGI-DE-A1298)')],
            [EU_RHBL],
        ),
        'search': ['Rheinburgen-Landwein PGI', 'Rheinburgen Landwein'],
    },
    'de-rheingauer-landwein': {
        'year': None,
        'history': (
            'Rheingauer Landwein is a German PGI (Landwein) covering the Rheingau in Hesse (EU PGI-DE-A1299). It spans dry and off-dry white, red, Weißherbst and rosé wines led by Riesling, Spätburgunder and Müller-Thurgau.',
            [('EU PGI', 'German PGI registered on EU eAmbrosia (PGI-DE-A1299)')],
            [EU_RHGL],
        ),
        'search': ['Rheingauer Landwein PGI', 'Rheingau Landwein'],
    },
    'de-rheinischer-landwein': {
        'year': None,
        'history': (
            'Rheinischer Landwein is a German PGI (Landwein) covering Rheinhessen in Rhineland-Palatinate (EU PGI-DE-A1301). It spans dry and off-dry white, rosé and red country wines from Riesling, Müller-Thurgau, Silvaner, Spätburgunder and Dornfelder.',
            [('EU PGI', 'German PGI registered on EU eAmbrosia (PGI-DE-A1301)')],
            [EU_RHIL],
        ),
        'search': ['Rheinischer Landwein PGI', 'Rheinhessen Landwein'],
    },
    'de-saarlandischer-landwein': {
        'year': None,
        'history': (
            'Saarländischer Landwein is a German PGI (Landwein) covering vineyards in the state of Saarland along the upper Mosel and Saar (EU PGI-DE-A1302). It produces dry and off-dry white, rosé and red country wines.',
            [('EU PGI', 'German PGI registered on EU eAmbrosia (PGI-DE-A1302)')],
            [EU_SAAL],
        ),
        'search': ['Saarlandischer Landwein PGI', 'Saarland Landwein'],
    },
    'de-sachsischer-landwein': {
        'year': None,
        'history': (
            'Sächsischer Landwein is an eastern German PGI (Landwein) covering the Elbe valley vineyards of Saxony (EU PGI-DE-A1303). It spans dry and off-dry white, rosé, red and Blanc de Noirs country wines.',
            [('EU PGI', 'German PGI registered on EU eAmbrosia (PGI-DE-A1303)')],
            [EU_SACL],
        ),
        'search': ['Sachsischer Landwein PGI', 'Saxony Landwein'],
    },
    'de-schleswig-holsteinischer-landwein': {
        'year': None,
        'history': (
            'Schleswig-Holsteinischer Landwein is Germany’s northernmost PGI (Landwein), covering Schleswig-Holstein between the North and Baltic seas (EU PGI-DE-A1304). It focuses on cool-climate varieties including Müller-Thurgau, Regent, Solaris, Helios, Ortega and Rondo.',
            [('EU PGI', 'German PGI registered on EU eAmbrosia (PGI-DE-A1304)')],
            [EU_SHOL],
        ),
        'search': ['Schleswig-Holsteinischer Landwein PGI', 'Schleswig-Holstein Landwein'],
    },
    'de-schwabischer-landwein': {
        'year': None,
        'history': (
            'Schwäbischer Landwein is a German PGI (Landwein) covering Swabia in Baden-Württemberg and southwestern Bavaria (EU PGI-DE-A1305). It spans dry and off-dry white, red, rosé and Blanc de Noir country wines.',
            [('EU PGI', 'German PGI registered on EU eAmbrosia (PGI-DE-A1305)')],
            [EU_SCHW],
        ),
        'search': ['Schwabischer Landwein PGI', 'Swabian Landwein'],
    },
    'de-starkenburger-landwein': {
        'year': None,
        'history': (
            'Starkenburger Landwein is a German PGI (Landwein) covering the Hessische Bergstraße area in southern Hesse (EU PGI-DE-A1306). It spans dry and off-dry white, red, Weißherbst and rosé wines led by Riesling, Spätburgunder and Müller-Thurgau.',
            [('EU PGI', 'German PGI registered on EU eAmbrosia (PGI-DE-A1306)')],
            [EU_STAR],
        ),
        'search': ['Starkenburger Landwein PGI', 'Starkenburg Landwein'],
    },
    'de-taubertaler-landwein': {
        'year': None,
        'history': (
            'Taubertäler Landwein is a German PGI (Landwein) covering the Tauber river valley straddling northern Baden-Württemberg and Bavaria (EU PGI-DE-A1307). It produces white, red, rosé and Rotling wines including Gutedel, Regent, Lemberger, Schwarzriesling and Trollinger.',
            [('EU PGI', 'German PGI registered on EU eAmbrosia (PGI-DE-A1307)')],
            [EU_TAUB],
        ),
        'search': ['Taubertaler Landwein PGI', 'Tauber Valley Landwein'],
    },
    'de-uhlen-blaufusser-lay': {
        'year': None,
        'history': (
            'Uhlen Blaufüsser Lay is a German single-parcel PDO on the steep Terrassenmosel slopes of Winningen on the lower Mosel (EU PDO-DE-02081, EU-protected 2018). Dedicated strictly to Riesling for still and quality sparkling wine, it sets a 70 hl/ha yield cap and 7,000 vines/ha minimum density.',
            [('2018', 'Protected as an EU PDO on 13 December 2018 (PDO-DE-02081)')],
            [EU_UHBL],
        ),
        'search': ['Uhlen Blaufusser Lay PDO', 'Winninger Uhlen Blaufusser Lay'],
    },
    'de-uhlen-laubach': {
        'year': None,
        'history': (
            'Uhlen Laubach is a German single-parcel PDO on the steep Terrassenmosel slopes of Winningen on the lower Mosel (EU PDO-DE-02082, EU-protected 2018). Dedicated strictly to Riesling for still and quality sparkling wine, it sets a 70 hl/ha yield cap and 7,000 vines/ha minimum density.',
            [('2018', 'Protected as an EU PDO on 13 December 2018 (PDO-DE-02082)')],
            [EU_UHLA],
        ),
        'search': ['Uhlen Laubach PDO', 'Winninger Uhlen Laubach'],
    },
    'de-uhlen-roth-lay': {
        'year': None,
        'history': (
            'Uhlen Roth Lay is a German single-parcel PDO on the steep Terrassenmosel slopes of Winningen on the lower Mosel (EU PDO-DE-02083, EU-protected 2018). Dedicated strictly to Riesling for still and quality sparkling wine, it sets a 70 hl/ha yield cap and 7,000 vines/ha minimum density.',
            [('2018', 'Protected as an EU PDO on 13 December 2018 (PDO-DE-02083)')],
            [EU_UHRL],
        ),
        'search': ['Uhlen Roth Lay PDO', 'Winninger Uhlen Roth Lay'],
    },
    'dk-bornholm': {
        'year': None,
        'history': (
            'Bornholm is a Danish PGI covering the Baltic island of Bornholm (EU PGI-DK-A1249, EU-protected 2011). Moderated by the surrounding sea, it produces cool-climate still white, rosé and red wines from early-ripening varieties including Solaris, Rondo, Regent, Ortega and Spätburgunder.',
            [('2011', 'Protected as an EU PGI on 21 December 2011 (PGI-DK-A1249)')],
            [EU_BORN],
        ),
        'search': ['Bornholm PGI', 'Bornholm Danish wine'],
    },
    'dk-fyn': {
        'year': None,
        'history': (
            'Fyn (Funen) is a Danish PGI covering the island of Funen and surrounding archipelago in central Denmark (EU PGI-DK-A1248, EU-protected 2011). It produces crisp cool-climate white, rosé, red and sparkling wines from Solaris, Rondo, Regent, Ortega, Chardonnay and Spätburgunder.',
            [('2011', 'Protected as an EU PGI on 21 December 2011 (PGI-DK-A1248)')],
            [EU_FYN],
        ),
        'search': ['Fyn PGI', 'Funen wine Denmark'],
    },
    'dk-jylland': {
        'year': None,
        'history': (
            'Jylland (Jutland) is a Danish PGI covering the Jutland peninsula of mainland Denmark (EU PGI-DK-A1247, EU-protected 2011). It produces cool-climate white, rosé, red and sparkling wines from early-ripening varieties including Solaris, Rondo, Regent, Ortega and Spätburgunder.',
            [('2011', 'Protected as an EU PGI on 21 December 2011 (PGI-DK-A1247)')],
            [EU_JYLL],
        ),
        'search': ['Jylland PGI', 'Jutland wine Denmark'],
    },
}


def load(p):
    return json.loads((ROOT / p).read_text('utf8'))


def apply(rid, x):
    p = f'data/regions/{rid}.json'
    d = load(p)
    text, dates, src = x['history']
    d['history'] = {'text': text, 'key_dates': [{'year': a, 'event': b} for a, b in dates], 'sources': src}
    if x['year'] is not None:
        y, note, s = x['year']
        d['classification']['year_created'] = {'value': y, 'unit': 'year', 'sources': [s], 'note': note}
        if isinstance(d.get('gaps'), dict) and isinstance(d['gaps'].get('items'), list):
            d['gaps']['items'] = [g for g in d['gaps']['items'] if g.get('what') != 'Year the name was first recognised']
    d['completeness']['missing'] = [m for m in d['completeness']['missing'] if m in ('boundary', 'hierarchy')] + ['sommelier layer', 'soil units from an official soil map']
    doc_only.history(rid, d)
    (ROOT / p).write_text(json.dumps(d, ensure_ascii=False, indent=1) + '\n', 'utf8')


def search_names():
    s = load('data/web/search.json')
    by = {(e['k'], e['id']): e for e in s}
    for rid, x in G82.items():
        e = by['region', rid]
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in x['search']) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for rid, x in G82.items():
        apply(rid, x)
    search_names()
    print(len(G82), 'regions')
