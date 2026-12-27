"""Tier 8, eighth list (France 108), group 47 (27 Dec 2026): eighteen Rhône, Languedoc-Roussillon, Provence & Crémant AOCs (779 curated total).

Rhône (7): Côtes du Rhône Villages, Lirac, Vinsobres, Costières de Nîmes, Grignan-les-Adhémar,
Côtes du Vivarais, Muscat de Beaumes-de-Venise.
Languedoc-Roussillon (6): Fitou, Saint-Chinian, La Livinière, Côtes du Roussillon Villages,
Maury, Banyuls grand cru.
Provence (2): Les Baux de Provence, Palette.
Crémants (3): Crémant d'Alsace, Crémant de Bourgogne, Crémant de Loire.

Run after t8_fr_bj_loire.py, before build_curated.py. Safe to run again: every value is set, not appended.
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

EU_CDRV = EAMB('PDO-FR-A0664', 'Côtes du Rhône Villages')
EU_LIR = EAMB('PDO-FR-A0331', 'Lirac')
EU_VIN = EAMB('PDO-FR-A0690', 'Vinsobres')
EU_CDN = EAMB('PDO-FR-A0161', 'Costières de Nîmes')
EU_GLA = EAMB('PDO-FR-A0929', 'Grignan-les-Adhémar')
EU_CDV = EAMB('PDO-FR-A0390', 'Côtes du Vivarais')
EU_MBV = EAMB('PDO-FR-A0716', 'Muscat de Beaumes-de-Venise')
EU_FIT = EAMB('PDO-FR-A0195', 'Fitou')
EU_STC = EAMB('PDO-FR-A0203', 'Saint-Chinian')
EU_LLV = EAMB('PDO-FR-A0667', 'La Livinière')
EU_CDRSV = EAMB('PDO-FR-A0999', 'Côtes du Roussillon Villages')
EU_MAU = EAMB('PDO-FR-A0719', 'Maury')
EU_BGC = EAMB('PDO-FR-A0673', 'Banyuls grand cru')
EU_BDP = EAMB('PDO-FR-A0272', 'Les Baux de Provence')
EU_PAL = EAMB('PDO-FR-A0185', 'Palette')
EU_CRA = EAMB('PDO-FR-A0917', "Crémant d'Alsace")
EU_CRB = EAMB('PDO-FR-A0676', 'Crémant de Bourgogne')
EU_CRL = EAMB('PDO-FR-A0391', 'Crémant de Loire')

FR_RHONE_SOUTH_CREM = {
    'fr-cotes-du-rhone-villages': {
        'year': None,
        'history': (
            'Côtes du Rhône Villages is a southern Rhône AOC tier sitting above regional Côtes du Rhône with stricter yield and grape-proportion rules. Initially recognised by decree on 2 November 1966 (EU PDO-FR-A0664), it produces Grenache-, Syrah- and Mourvèdre-based reds alongside rosés and dry whites.',
            [(1966, 'Recognised as an AOC by decree of 2 November 1966 (EU PDO-FR-A0664)')],
            [EU_CDRV],
        ),
        'search': ['Côtes du Rhône Villages', 'Cotes du Rhone Villages', 'CdR Villages'],
    },
    'fr-lirac': {
        'year': None,
        'history': (
            'Lirac is a southern Rhône cru AOC on the right bank of the Rhône River opposite Châteauneuf-du-Pape, neighbouring Tavel. Initially recognised by decree on 14 October 1947 (EU PDO-FR-A0331), it produces Grenache-led dry red, rosé and white wines.',
            [(1947, 'Recognised as an AOC by decree of 14 October 1947 (EU PDO-FR-A0331)')],
            [EU_LIR],
        ),
        'search': ['Lirac', 'Lirac AOC'],
    },
    'fr-vinsobres': {
        'year': None,
        'history': (
            'Vinsobres is a red-only southern Rhône cru AOC on south-facing hills and terraces in the Drôme department northeast of Orange. Initially recognised by decree on 15 February 2006 (EU PDO-FR-A0690), it produces Grenache-, Syrah- and Mourvèdre-based blends.',
            [(2006, 'Recognised as an AOC by decree of 15 February 2006 (EU PDO-FR-A0690)')],
            [EU_VIN],
        ),
        'search': ['Vinsobres', 'Vinsobres AOC'],
    },
    'fr-costieres-de-nimes': {
        'year': None,
        'history': (
            'Costières de Nîmes is the southernmost AOC of the Rhône Valley, stretching across rolled-pebble terraces south and east of Nîmes in the Gard department. Initially recognised by decree on 4 July 1986 (EU PDO-FR-A0161), it produces red, rosé and dry white wines.',
            [(1986, 'Recognised as an AOC by decree of 4 July 1986 (EU PDO-FR-A0161)')],
            [EU_CDN],
        ),
        'search': ['Costières de Nîmes', 'Costieres de Nimes'],
    },
    'fr-grignan-les-adhemar': {
        'year': (1973, 'AOC initially recognised as Coteaux du Tricastin by decree of 27 July 1973; renamed Grignan-les-Adhémar in 2010.', EU_GLA),
        'history': (
            'Grignan-les-Adhémar is a northernmost southern Rhône AOC between Montélimar and Saint-Paul-Trois-Châteaux in the Drôme department. Initially recognised as Coteaux du Tricastin by decree of 27 July 1973 and renamed Grignan-les-Adhémar in 2010 (EU PDO-FR-A0929), it yields red, rosé and white wines.',
            [(1973, 'Recognised as Coteaux du Tricastin AOC by decree of 27 July 1973'), (2010, 'Renamed Grignan-les-Adhémar AOC (EU PDO-FR-A0929)')],
            [EU_GLA],
        ),
        'search': ['Grignan-les-Adhémar', 'Grignan les Adhemar', 'Coteaux du Tricastin'],
    },
    'fr-cotes-du-vivarais': {
        'year': None,
        'history': (
            'Côtes du Vivarais is a right-bank Rhône Valley AOC spanning limestone plateaux and hillsides across southern Ardèche and northern Gard. Initially recognised by decree on 23 September 1999 (EU PDO-FR-A0390), it produces Grenache- and Syrah-led reds and rosés plus dry whites.',
            [(1999, 'Recognised as an AOC by decree of 23 September 1999 (EU PDO-FR-A0390)')],
            [EU_CDV],
        ),
        'search': ['Côtes du Vivarais', 'Cotes du Vivarais'],
    },
    'fr-muscat-de-beaumes-de-venise': {
        'year': None,
        'history': (
            'Muscat de Beaumes-de-Venise is a fortified sweet wine (vin doux naturel) AOC on south-facing slopes of the Dentelles de Montmirail in the Vaucluse department. Initially recognised by decree on 1 June 1945 (EU PDO-FR-A0716), it is made exclusively from Muscat à Petits Grains.',
            [(1945, 'Recognised as an AOC by decree of 1 June 1945 (EU PDO-FR-A0716)')],
            [EU_MBV],
        ),
        'search': ['Muscat de Beaumes-de-Venise', 'Muscat de Beaumes de Venise'],
    },
    'fr-fitou': {
        'year': None,
        'history': (
            'Fitou is a red-only Languedoc AOC split between inland schist-rich hills around Tuchan and coastal limestone terraces overlooking the Mediterranean. Initially recognised by decree on 28 April 1948 (EU PDO-FR-A0195), it is one of Languedoc’s oldest AOCs and centres on Carignan and Grenache.',
            [(1948, 'Recognised as an AOC by decree of 28 April 1948 (EU PDO-FR-A0195)')],
            [EU_FIT],
        ),
        'search': ['Fitou', 'Fitou AOC'],
    },
    'fr-saint-chinian': {
        'year': None,
        'history': (
            'Saint-Chinian is a Languedoc AOC northwest of Béziers spanning schist slopes in the north and clay-limestone hillsides in the south. Initially recognised by decree on 5 May 1982 (EU PDO-FR-A0203), it produces red, rosé and dry white wines.',
            [(1982, 'Recognised as an AOC by decree of 5 May 1982 (EU PDO-FR-A0203)')],
            [EU_STC],
        ),
        'search': ['Saint-Chinian', 'Saint Chinian', 'St Chinian'],
    },
    'fr-la-liviniere': {
        'year': None,
        'history': (
            'La Livinière is a red-only Languedoc cru AOC nested within Minervois on south-facing sandstone and limestone terraces of the Montagne Noire foothills. Initially recognised by decree on 12 February 1999 (EU PDO-FR-A0667), it produces structured Syrah-, Grenache- and Mourvèdre-led blends.',
            [(1999, 'Recognised as an AOC by decree of 12 February 1999 (EU PDO-FR-A0667)')],
            [EU_LLV],
        ),
        'search': ['La Livinière', 'La Liviniere', 'Minervois La Livinière'],
    },
    'fr-cotes-du-roussillon-villages': {
        'year': None,
        'history': (
            'Côtes du Roussillon Villages is a red-only AOC covering the northern hillsides of Roussillon in the Pyrénées-Orientales department. Initially recognised by decree on 28 March 1977 (EU PDO-FR-A0999), it yields concentrated blends led by Carignan, Grenache, Syrah and Mourvèdre.',
            [(1977, 'Recognised as an AOC by decree of 28 March 1977 (EU PDO-FR-A0999)')],
            [EU_CDRSV],
        ),
        'search': ['Côtes du Roussillon Villages', 'Cotes du Roussillon Villages'],
    },
    'fr-maury': {
        'year': None,
        'history': (
            'Maury is a Roussillon AOC set in the black-schist Agly valley north of Perpignan. Initially recognised by decree on 6 August 1936 (EU PDO-FR-A0719), it is historically known for Grenache-based fortified vins doux naturels alongside a dry red tier.',
            [(1936, 'Recognised as an AOC by decree of 6 August 1936 (EU PDO-FR-A0719)')],
            [EU_MAU],
        ),
        'search': ['Maury', 'Maury AOC'],
    },
    'fr-banyuls-grand-cru': {
        'year': (1962, 'AOC initially recognised by decree of 16 November 1962.', EU_BGC),
        'history': (
            'Banyuls grand cru is a red fortified wine (vin doux naturel) AOC on steep coastal schist terraces of the Côte Vermeille in Roussillon. Initially recognised by decree on 16 November 1962 (EU PDO-FR-A0673), it requires at least 75% Grenache Noir and extended ageing in wood.',
            [(1962, 'Recognised as an AOC by decree of 16 November 1962 (EU PDO-FR-A0673)')],
            [EU_BGC],
        ),
        'search': ['Banyuls grand cru', 'Banyuls Grand Cru'],
    },
    'fr-les-baux-de-provence': {
        'year': None,
        'history': (
            'Les Baux de Provence is a Provence AOC spanning the limestone hillsides of the Alpilles massif south of Avignon. Initially recognised by decree on 20 April 1995 (EU PDO-FR-A0272), it produces Grenache-, Mourvèdre- and Syrah-led reds alongside dry rosés and whites.',
            [(1995, 'Recognised as an AOC by decree of 20 April 1995 (EU PDO-FR-A0272)')],
            [EU_BDP],
        ),
        'search': ['Les Baux de Provence', 'Les Baux-de-Provence', 'Baux de Provence'],
    },
    'fr-palette': {
        'year': None,
        'history': (
            'Palette is a tiny Provence AOC set on limestone scree slopes east of Aix-en-Provence around the village of Le Tholonet. Initially recognised by decree on 28 April 1948 (EU PDO-FR-A0185), it permits a broad traditional blend for red, rosé and white wines.',
            [(1948, 'Recognised as an AOC by decree of 28 April 1948 (EU PDO-FR-A0185)')],
            [EU_PAL],
        ),
        'search': ['Palette', 'Palette AOC'],
    },
    'fr-cremant-d-alsace': {
        'year': None,
        'history': (
            'Crémant d’Alsace is the traditional-method sparkling wine AOC of Alsace in northeastern France. Initially recognised by decree on 24 August 1976 (EU PDO-FR-A0917), it is produced predominantly from Pinot Blanc, Pinot Gris, Riesling, Auxerrois, Chardonnay and Pinot Noir.',
            [(1976, 'Recognised as an AOC by decree of 24 August 1976 (EU PDO-FR-A0917)')],
            [EU_CRA],
        ),
        'search': ["Crémant d'Alsace", 'Cremant d Alsace', 'Crémant d’Alsace'],
    },
    'fr-cremant-de-bourgogne': {
        'year': (1975, 'AOC initially recognised by decree of 17 October 1975.', EU_CRB),
        'history': (
            'Crémant de Bourgogne is the regional traditional-method sparkling wine AOC covering Burgundy and Beaujolais. Initially recognised by decree on 17 October 1975 (EU PDO-FR-A0676), it is made chiefly from Pinot Noir and Chardonnay alongside Aligoté and Gamay.',
            [(1975, 'Recognised as an AOC by decree of 17 October 1975 (EU PDO-FR-A0676)')],
            [EU_CRB],
        ),
        'search': ['Crémant de Bourgogne', 'Cremant de Bourgogne'],
    },
    'fr-cremant-de-loire': {
        'year': None,
        'history': (
            'Crémant de Loire is the regional traditional-method sparkling wine AOC spanning Anjou, Saumur and Touraine along the Loire Valley. Initially recognised by decree on 17 October 1975 (EU PDO-FR-A0391), it centres on Chenin Blanc, Chardonnay, Cabernet Franc and Pinot Noir.',
            [(1975, 'Recognised as an AOC by decree of 17 October 1975 (EU PDO-FR-A0391)')],
            [EU_CRL],
        ),
        'search': ['Crémant de Loire', 'Cremant de Loire'],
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
    for rid, x in FR_RHONE_SOUTH_CREM.items():
        e = by['region', rid]
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in x['search']) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


WINE_NOTES = {
    'fr-cotes-du-rhone-villages': 'From the Inter Rhône directory (no publication year given; accessed 2026-12-13).',
    'fr-lirac': 'From the Vins de Lirac syndicate directory (no publication year given; accessed 2026-12-13).',
    'fr-vinsobres': 'From the official Vinsobres appellation directory (no publication year given; accessed 2026-12-13).',
    'fr-costieres-de-nimes': "From the Syndicat de l'AOP Costières de Nîmes directory (no publication year given; accessed 2026-12-13).",
    'fr-fitou': 'From the 2023 CIVL wine-tourism press release.',
    'fr-saint-chinian': 'From the official Saint-Chinian appellation directory (no publication year given; accessed 2026-12-13).',
    'fr-maury': 'From CIVR Wines of Roussillon pages dated 2016, 2021 and 2022.',
    'fr-palette': 'From the Route des Vins du Sud / Chambre Régionale d’Agriculture PACA directory (no publication year given; accessed 2026-12-13).',
    'fr-cremant-d-alsace': 'From the CIVA Vins d’Alsace blog (no publication year given; accessed 2026-12-13).',
    'fr-cremant-de-bourgogne': 'From the BIVB directory (no publication year given; accessed 2026-12-13).',
    'fr-cremant-de-loire': 'From the InterLoire directory (no publication year given; accessed 2026-12-13).',
}


def wine_notes():
    for rid, add_note in WINE_NOTES.items():
        wp = f'data/wines/{rid}.json'
        w = load(wp)
        old_n = w['producers'].get('note') or ''
        if add_note not in old_n:
            w['producers']['note'] = (old_n + ' ' + add_note).strip()
            (ROOT / wp).write_text(json.dumps(w, ensure_ascii=False, indent=1), 'utf8')


if __name__ == '__main__':
    for rid, x in FR_RHONE_SOUTH_CREM.items():
        apply(rid, x)
    wine_notes()
    search_names()
    print(len(FR_RHONE_SOUTH_CREM), 'regions')
