"""Tier 9, ninth list (France 132), group 51 (27 Dec 2026): eighteen Aveyron, Languedoc-Roussillon, Muscats, Provence & Corsica AOCs (860 curated total).

Run after t9_fr_g50.py, before build_curated.py. Safe to run again: every value is set, not appended.
All EU eAmbrosia records cited here were read on 27 December 2026.
"""
import json

import batch11_spain_italy as b11
from batch9_usa import ROOT, load

S = lambda url, title, pub, tier='official': {'url': url, 'title': title, 'publisher': pub, 'accessed': '2026-12-27', 'tier': tier}

EAMB = lambda code, title: S(
    'https://ec.europa.eu/agriculture/eambrosia/geographical-indications-register/',
    f'{title} ({code}, EU eAmbrosia register)',
    'European Commission, DG AGRI (eAmbrosia)'
)

EU_MIL = EAMB('PDO-FR-A0596', 'Côtes de Millau')
EU_ENT = EAMB('PDO-FR-A0986', 'Entraygues - Le Fel')
EU_EST = EAMB('PDO-FR-A1000', 'Estaing')
EU_MAR = EAMB('PDO-FR-A0818', 'Marcillac')
EU_BOU = EAMB('PDO-FR-A0670', 'Boutenac')
EU_CAB = EAMB('PDO-FR-A1011', 'Cabardès')
EU_CDB = EAMB('PDO-FR-A0160', 'Clairette de Bellegarde')
EU_CDL = EAMB('PDO-FR-A0486', 'Clairette du Languedoc')
EU_CRL = EAMB('PDO-FR-A1003', 'Crémant de Limoux')
EU_GRO = EAMB('PDO-FR-A0721', 'Grand Roussillon')
EU_MAL = EAMB('PDO-FR-A0196', 'Malepère')
EU_PIE = EAMB('PDO-FR-A0918', 'Pierrevert')
EU_MFR = EAMB('PDO-FR-A0675', 'Muscat de Frontignan')
EU_MLU = EAMB('PDO-FR-A0717', 'Muscat de Lunel')
EU_MMI = EAMB('PDO-FR-A0715', 'Muscat de Mireval')
EU_MRI = EAMB('PDO-FR-A1102', 'Muscat de Rivesaltes')
EU_MSJ = EAMB('PDO-FR-A0666', 'Muscat de Saint-Jean-de-Minervois')
EU_MCC = EAMB('PDO-FR-A0722', 'Muscat du Cap Corse')

FR_G51 = {
    'fr-cotes-de-millau': {
        'year': None,
        'history': (
            'Côtes de Millau is an Aveyron AOC on limestone and marl slopes along the Tarn gorges around Millau (EU PDO-FR-A0596). It produces dry reds led by Gamay and Syrah with Cabernet Sauvignon, crisp Gamay-led rosés, and dry whites centred on Chenin Blanc and Mauzac.',
            [('2011', 'Cahier des charges version recorded on EU eAmbrosia (PDO-FR-A0596)')],
            [EU_MIL]
        ),
        'search': ['Cotes de Millau', 'Millau'],
    },
    'fr-entraygues-le-fel': {
        'year': None,
        'history': (
            'Entraygues - Le Fel is a small northern Aveyron AOC on steep terraced slopes above the Lot and Truyère rivers (EU PDO-FR-A0986). Hand-picked vineyards yield dry reds and rosés led by Fer Servadou with Cabernet Franc and Cabernet Sauvignon, alongside dry whites dominated by Chenin Blanc.',
            [('2011', 'Cahier des charges version recorded on EU eAmbrosia (PDO-FR-A0986)')],
            [EU_ENT]
        ),
        'search': ['Entraygues - Le Fel', 'Entraygues Le Fel', 'Entraygues'],
    },
    'fr-estaing': {
        'year': None,
        'history': (
            'Estaing is a mountain-slope Aveyron AOC on hand-harvested terraces of the upper Lot valley (EU PDO-FR-A1000). Dry reds and rosés centre on Fer Servadou and Gamay with Cabernet Franc and Cabernet Sauvignon, while dry whites pair Chenin Blanc with Mauzac.',
            [('2011', 'Cahier des charges version recorded on EU eAmbrosia (PDO-FR-A1000)')],
            [EU_EST]
        ),
        'search': ['Estaing', 'Vin d Estaing'],
    },
    'fr-marcillac': {
        'year': None,
        'history': (
            'Marcillac is an Aveyron AOC set in a red-sandstone amphitheatre (rougiers) northwest of Rodez. Initially recognised by decree on 2 April 1990 (EU PDO-FR-A0818), it produces distinctive dry reds and rosés made from at least 80% Fer Servadou (locally called Mansois).',
            [('1990', 'AOC initially recognised by decree of 2 April 1990 (EU PDO-FR-A0818)')],
            [EU_MAR]
        ),
        'search': ['Marcillac', 'Marcillac AOC'],
    },
    'fr-boutenac': {
        'year': None,
        'history': (
            'Boutenac (Corbières-Boutenac) is a red-only cru AOC on stony hills in the heart of the Corbières in Aude. Initially recognised by decree on 20 May 2005 (EU PDO-FR-A0670), it mandates hand-picked Carignan (30–50%) blended with Grenache and Mourvèdre (together at least 70%) plus Syrah.',
            [('2005', 'AOC initially recognised by decree of 20 May 2005 (EU PDO-FR-A0670)')],
            [EU_BOU]
        ),
        'search': ['Boutenac', 'Corbieres-Boutenac', 'Corbieres Boutenac'],
    },
    'fr-cabardes': {
        'year': None,
        'history': (
            'Cabardès is a Languedoc red and rosé AOC on the southern slopes of the Montagne Noire north of Carcassonne. Initially recognised by decree on 12 February 1999 (EU PDO-FR-A1011), it is defined by its mandatory marriage of Atlantic varieties (Cabernet Franc, Cabernet Sauvignon, Merlot ≥40%) and Mediterranean varieties (Grenache, Syrah ≥40%).',
            [('1999', 'AOC initially recognised by decree of 12 February 1999 (EU PDO-FR-A1011)')],
            [EU_CAB]
        ),
        'search': ['Cabardes', 'Cabardès'],
    },
    'fr-clairette-de-bellegarde': {
        'year': None,
        'history': (
            'Clairette de Bellegarde is a dry white-only AOC on rolled-pebble Costières terraces around Bellegarde in the Gard department. Initially recognised by decree on 28 June 1949 (EU PDO-FR-A0160), it is made exclusively from the Clairette variety.',
            [('1949', 'AOC initially recognised by decree of 28 June 1949 (EU PDO-FR-A0160)')],
            [EU_CDB]
        ),
        'search': ['Clairette de Bellegarde', 'Bellegarde'],
    },
    'fr-clairette-du-languedoc': {
        'year': None,
        'history': (
            'Clairette du Languedoc is a white-only AOC along the Hérault valley north of Pézenas. Initially recognised by decree on 28 September 1948 (EU PDO-FR-A0486), it is crafted exclusively from Clairette across dry, medium-sweet (moelleux), oxidatively aged rancio (at least three years) and fortified vin de liqueur styles.',
            [('1948', 'AOC initially recognised by decree of 28 September 1948 (EU PDO-FR-A0486)')],
            [EU_CDL]
        ),
        'search': ['Clairette du Languedoc'],
    },
    'fr-cremant-de-limoux': {
        'year': None,
        'history': (
            'Crémant de Limoux is a traditional-method sparkling wine AOC in the Pyrenean foothills around Limoux in Aude. Initially recognised by decree on 21 August 1990 (EU PDO-FR-A1003), it produces white and rosé sparkling blends led by Chardonnay (at least 50%) and Chenin Blanc (10–40%) alongside Pinot Noir and Mauzac.',
            [('1990', 'AOC initially recognised by decree of 21 August 1990 (EU PDO-FR-A1003)')],
            [EU_CRL]
        ),
        'search': ['Cremant de Limoux', 'Crémant de Limoux'],
    },
    'fr-grand-roussillon': {
        'year': None,
        'history': (
            'Grand Roussillon is a fortified vin doux naturel AOC spanning the Roussillon plain and foothills in Pyrénées-Orientales. Initially recognised by decree on 23 October 1957 (EU PDO-FR-A0721), it covers oxidatively aged red, rosé and white sweet fortified wines made from Grenache Noir, Gris and Blanc, Macabeu and Tourbat with up to 20% Muscat.',
            [('1957', 'AOC initially recognised by decree of 23 October 1957 (EU PDO-FR-A0721)')],
            [EU_GRO]
        ),
        'search': ['Grand Roussillon'],
    },
    'fr-malepere': {
        'year': None,
        'history': (
            'Malepère is a western Languedoc red and rosé AOC on the wooded Massif de la Malepère hills southwest of Carcassonne. Initially recognised by decree on 2 May 2007 (EU PDO-FR-A0196), it bridges Atlantic and Mediterranean influences with Merlot-led dry reds and Cabernet Franc-led dry rosés.',
            [('2007', 'AOC initially recognised by decree of 2 May 2007 (EU PDO-FR-A0196)')],
            [EU_MAL]
        ),
        'search': ['Malepere', 'Malepère'],
    },
    'fr-pierrevert': {
        'year': None,
        'history': (
            'Pierrevert is a high-altitude Provence AOC in Alpes-de-Haute-Provence between the Luberon massif and the Durance valley (EU PDO-FR-A0918). Cool nights shape its Grenache–Syrah reds, crisp dry rosés and Grenache Blanc–Vermentino dry whites.',
            [('2011', 'Cahier des charges version recorded on EU eAmbrosia (PDO-FR-A0918)')],
            [EU_PIE]
        ),
        'search': ['Pierrevert', 'Coteaux de Pierrevert'],
    },
    'fr-muscat-de-frontignan': {
        'year': None,
        'history': (
            'Muscat de Frontignan (also known as Frontignan or Vin de Frontignan) is a coastal Hérault AOC between Montpellier and Sète (EU PDO-FR-A0675). Made exclusively from Muscat à Petits Grains Blancs, it produces sweet fortified white vin doux naturel (≥110 g/l sugar) and vin de liqueur (≥185 g/l sugar).',
            [('EU PDO', 'Protected Designation of Origin registered on EU eAmbrosia (PDO-FR-A0675)')],
            [EU_MFR]
        ),
        'search': ['Muscat de Frontignan', 'Frontignan', 'Vin de Frontignan'],
    },
    'fr-muscat-de-lunel': {
        'year': None,
        'history': (
            'Muscat de Lunel is a sweet fortified white vin doux naturel AOC on rolled-pebble slopes around Lunel in eastern Hérault. Initially recognised by decree on 27 October 1943 (EU PDO-FR-A0717), it is made solely from Muscat à Petits Grains Blancs (≥110 g/l sugar) and includes early-release Muscat de Noël.',
            [('1943', 'AOC initially recognised by decree of 27 October 1943 (EU PDO-FR-A0717)')],
            [EU_MLU]
        ),
        'search': ['Muscat de Lunel', 'Lunel'],
    },
    'fr-muscat-de-mireval': {
        'year': None,
        'history': (
            'Muscat de Mireval is a sweet fortified white vin doux naturel AOC on limestone slopes of the Gardiole massif between Frontignan and Montpellier. Initially recognised by decree on 28 December 1959 (EU PDO-FR-A0715), it is made exclusively from Muscat à Petits Grains Blancs with at least 110 g/l residual sugar.',
            [('1959', 'AOC initially recognised by decree of 28 December 1959 (EU PDO-FR-A0715)')],
            [EU_MMI]
        ),
        'search': ['Muscat de Mireval', 'Mireval'],
    },
    'fr-muscat-de-rivesaltes': {
        'year': None,
        'history': (
            'Muscat de Rivesaltes is a major fortified Muscat vin doux naturel AOC of Roussillon in Pyrénées-Orientales and southern Aude. Initially recognised by decree on 29 August 1956 (EU PDO-FR-A1102), it blends Muscat à Petits Grains Blancs and Muscat d’Alexandrie (≥100 g/l sugar), including seasonal Muscat de Noël.',
            [('1956', 'AOC initially recognised by decree of 29 August 1956 (EU PDO-FR-A1102)')],
            [EU_MRI]
        ),
        'search': ['Muscat de Rivesaltes', 'Muscat de Noel Rivesaltes'],
    },
    'fr-muscat-de-saint-jean-de-minervois': {
        'year': None,
        'history': (
            'Muscat de Saint-Jean-de-Minervois is a sweet fortified white vin doux naturel AOC on elevated chalky limestone plateaux in the northern Minervois (Hérault). Initially recognised by decree on 10 November 1949 (EU PDO-FR-A0666), it is made solely from Muscat à Petits Grains Blancs with at least 125 g/l residual sugar.',
            [('1949', 'AOC initially recognised by decree of 10 November 1949 (EU PDO-FR-A0666)')],
            [EU_MSJ]
        ),
        'search': ['Muscat de Saint-Jean-de-Minervois', 'Saint-Jean-de-Minervois'],
    },
    'fr-muscat-du-cap-corse': {
        'year': None,
        'history': (
            'Muscat du Cap Corse is a sweet fortified white vin doux naturel AOC on steep coastal schist slopes of northern Corsica’s Cap Corse peninsula. Initially recognised by decree on 19 November 1997 (EU PDO-FR-A0722), it is made solely from Muscat à Petits Grains Blancs with at least 90 g/l sugar and 15–18% alcohol.',
            [('1997', 'AOC initially recognised by decree of 19 November 1997 (EU PDO-FR-A0722)')],
            [EU_MCC]
        ),
        'search': ['Muscat du Cap Corse', 'Cap Corse Muscat'],
    },
}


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
    (ROOT / p).write_text(json.dumps(d, ensure_ascii=False, indent=1), 'utf8')


def search_names():
    s = load('data/web/search.json')
    by = {(e['k'], e['id']): e for e in s}
    for rid, x in FR_G51.items():
        e = by['region', rid]
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in x['search']) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for rid, x in FR_G51.items():
        apply(rid, x)
    search_names()
    print(len(FR_G51), 'regions')
