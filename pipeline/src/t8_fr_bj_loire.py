"""Tier 8, eighth list (France 108), group 46 (27 Dec 2026): eighteen Beaujolais & Loire AOCs (761 curated total).

Beaujolais (7): Brouilly, Côte de Brouilly, Chénas, Chiroubles, Juliénas, Régnié, Saint-Amour.
Loire (11): Menetou-Salon, Quincy, Reuilly, Montlouis-sur-Loire, Cheverny, Cour-Cheverny,
Coteaux du Giennois, Coteaux du Loir, Jasnières, Coulée de Serrant, Savennières Roche aux Moines.

Run after t8_fr_bdx_sw.py, before build_curated.py. Safe to run again: every value is set, not appended.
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

EU_BRO = EAMB('PDO-FR-A0935', 'Brouilly')
EU_CDB = EAMB('PDO-FR-A1027', 'Côte de Brouilly')
EU_CHN = EAMB('PDO-FR-A1029', 'Chénas')
EU_CHI = EAMB('PDO-FR-A0911', 'Chiroubles')
EU_JUL = EAMB('PDO-FR-A1025', 'Juliénas')
EU_REG = EAMB('PDO-FR-A0912', 'Régnié')
EU_STA = EAMB('PDO-FR-A1028', 'Saint-Amour')
EU_MNS = EAMB('PDO-FR-A0300', 'Menetou-Salon')
EU_QUI = EAMB('PDO-FR-A0498', 'Quincy')
EU_REU = EAMB('PDO-FR-A0727', 'Reuilly')
EU_MON = EAMB('PDO-FR-A0169', 'Montlouis-sur-Loire')
EU_CHV = EAMB('PDO-FR-A0164', 'Cheverny')
EU_CCV = EAMB('PDO-FR-A0304', 'Cour-Cheverny')
EU_CDG = EAMB('PDO-FR-A0394', 'Coteaux du Giennois')
EU_CDL = EAMB('PDO-FR-A0299', 'Coteaux du Loir')
EU_JAS = EAMB('PDO-FR-A0393', 'Jasnières')
EU_CDS = EAMB('PDO-FR-A0983', 'Coulée de Serrant')
EU_SRM = EAMB('PDO-FR-A0982', 'Savennières Roche aux Moines')

FR_BJ_LOIRE = {
    'fr-brouilly': {
        'year': (1938, 'AOC initially recognised by decree of 19 October 1938.', EU_BRO),
        'history': (
            'Brouilly is the largest and southernmost of the ten Beaujolais cru AOCs, surrounding the foot of Mont Brouilly in the Rhône department. Initially recognised by decree on 19 October 1938 (EU PDO-FR-A0935), it produces red wines made from Gamay.',
            [(1938, 'Recognised as an AOC by decree of 19 October 1938 (EU PDO-FR-A0935)')],
            [EU_BRO],
        ),
        'search': ['Brouilly', 'Brouilly AOC', 'Cru Brouilly'],
    },
    'fr-cote-de-brouilly': {
        'year': (1938, 'AOC initially recognised by decree of 19 October 1938.', EU_CDB),
        'history': (
            'Côte de Brouilly is a Beaujolais cru AOC occupying the steeper upper volcanic and granite slopes of Mont Brouilly, surrounded by Brouilly. Initially recognised by decree on 19 October 1938 (EU PDO-FR-A1027), it produces structured red wines from Gamay.',
            [(1938, 'Recognised as an AOC by decree of 19 October 1938 (EU PDO-FR-A1027)')],
            [EU_CDB],
        ),
        'search': ['Côte de Brouilly', 'Cote de Brouilly', 'Côte de Brouilly AOC'],
    },
    'fr-chenas': {
        'year': (1936, 'AOC initially recognised by decree of 11 September 1936.', EU_CHN),
        'history': (
            'Chénas is one of the smallest Beaujolais cru AOCs, straddling the Rhône and Saône-et-Loire departments next to Moulin-à-Vent and Juliénas. Initially recognised by decree on 11 September 1936 (EU PDO-FR-A1029), it produces Gamay red wines.',
            [(1936, 'Recognised as an AOC by decree of 11 September 1936 (EU PDO-FR-A1029)')],
            [EU_CHN],
        ),
        'search': ['Chénas', 'Chenas', 'Chénas AOC'],
    },
    'fr-chiroubles': {
        'year': (1936, 'AOC initially recognised by decree of 11 September 1936.', EU_CHI),
        'history': (
            'Chiroubles is a high-elevation Beaujolais cru AOC nestled between Fleurie and Morgon on sandy pink granite slopes. Initially recognised by decree on 11 September 1936 (EU PDO-FR-A0911), it produces aromatic, bright red wines from Gamay.',
            [(1936, 'Recognised as an AOC by decree of 11 September 1936 (EU PDO-FR-A0911)')],
            [EU_CHI],
        ),
        'search': ['Chiroubles', 'Chiroubles AOC'],
    },
    'fr-julienas': {
        'year': (1938, 'AOC initially recognised by decree of 11 March 1938.', EU_JUL),
        'history': (
            'Juliénas is a northern Beaujolais cru AOC spanning communes in the Rhône and Saône-et-Loire departments on granite, schist and clay-rich soils. Initially recognised by decree on 11 March 1938 (EU PDO-FR-A1025), it produces Gamay red wines.',
            [(1938, 'Recognised as an AOC by decree of 11 March 1938 (EU PDO-FR-A1025)')],
            [EU_JUL],
        ),
        'search': ['Juliénas', 'Julienas', 'Juliénas AOC'],
    },
    'fr-regnie': {
        'year': (1988, 'AOC initially recognised by decree of 20 December 1988.', EU_REG),
        'history': (
            'Régnié is the newest of the ten Beaujolais cru AOCs, situated between Morgon and Brouilly on sandy pink granite hillsides. Initially recognised by decree on 20 December 1988 (EU PDO-FR-A0912), it produces red wines from Gamay.',
            [(1988, 'Recognised as an AOC by decree of 20 December 1988 (EU PDO-FR-A0912)')],
            [EU_REG],
        ),
        'search': ['Régnié', 'Regnie', 'Régnié AOC'],
    },
    'fr-saint-amour': {
        'year': (1946, 'AOC initially recognised by decree of 8 February 1946.', EU_STA),
        'history': (
            'Saint-Amour is the northernmost of the ten Beaujolais cru AOCs, located in Saône-et-Loire bordering the Mâconnais. Initially recognised by decree on 8 February 1946 (EU PDO-FR-A1028), it produces Gamay red wines across granite, schist and clay-limestone parcels.',
            [(1946, 'Recognised as an AOC by decree of 8 February 1946 (EU PDO-FR-A1028)')],
            [EU_STA],
        ),
        'search': ['Saint-Amour', 'Saint Amour', 'St Amour'],
    },
    'fr-menetou-salon': {
        'year': (1959, 'AOC initially recognised by decree of 23 January 1959.', EU_MNS),
        'history': (
            'Menetou-Salon is a Centre-Loire AOC situated southwest of Sancerre in the Cher department on Kimmeridgian clay-limestone hills. Initially recognised by decree on 23 January 1959 (EU PDO-FR-A0300), it produces Sauvignon Blanc whites and Pinot Noir reds and rosés.',
            [(1959, 'Recognised as an AOC by decree of 23 January 1959 (EU PDO-FR-A0300)')],
            [EU_MNS],
        ),
        'search': ['Menetou-Salon', 'Menetou Salon'],
    },
    'fr-quincy': {
        'year': None,
        'history': (
            'Quincy is a white-only Centre-Loire AOC on gravelly sand terraces along the Cher River west of Bourges. Initially recognised by decree on 6 August 1936 (EU PDO-FR-A0498), it is one of France’s earliest AOCs and produces dry wines solely from Sauvignon Blanc.',
            [(1936, 'Recognised as an AOC by decree of 6 August 1936 (EU PDO-FR-A0498)')],
            [EU_QUI],
        ),
        'search': ['Quincy', 'Quincy AOC'],
    },
    'fr-reuilly': {
        'year': None,
        'history': (
            'Reuilly is a Centre-Loire AOC along the Arnon and Cher rivers in the Berry region. Initially recognised by decree on 9 September 1937 (EU PDO-FR-A0727), it produces dry Sauvignon Blanc whites alongside Pinot Noir reds and pale Pinot Gris and Pinot Noir rosés.',
            [(1937, 'Recognised as an AOC by decree of 9 September 1937 (EU PDO-FR-A0727)')],
            [EU_REU],
        ),
        'search': ['Reuilly', 'Reuilly AOC'],
    },
    'fr-montlouis-sur-loire': {
        'year': None,
        'history': (
            'Montlouis-sur-Loire is a Touraine AOC on the left bank of the Loire opposite Vouvray, set on tuffeau limestone plateau and river-edge clay-flint soils. Initially recognised by decree on 6 December 1938 (EU PDO-FR-A0169), it produces still and sparkling white wines from Chenin Blanc.',
            [(1938, 'Recognised as an AOC by decree of 6 December 1938 (EU PDO-FR-A0169)')],
            [EU_MON],
        ),
        'search': ['Montlouis-sur-Loire', 'Montlouis', 'Montlouis sur Loire'],
    },
    'fr-cheverny': {
        'year': None,
        'history': (
            'Cheverny is a Loire Valley AOC south of Blois spanning sandy, clay and limestone soils in the Loir-et-Cher department. Initially recognised by decree on 26 March 1993 (EU PDO-FR-A0164), it produces blended Sauvignon Blanc whites and Pinot Noir–Gamay reds and rosés.',
            [(1993, 'Recognised as an AOC by decree of 26 March 1993 (EU PDO-FR-A0164)')],
            [EU_CHV],
        ),
        'search': ['Cheverny', 'Cheverny AOC'],
    },
    'fr-cour-cheverny': {
        'year': None,
        'history': (
            'Cour-Cheverny is a white-only Loire Valley AOC overlapping the Cheverny area south of Blois. Initially recognised by decree on 24 March 1993 (EU PDO-FR-A0304), it is dedicated exclusively to the rare local Romorantin grape.',
            [(1993, 'Recognised as an AOC by decree of 24 March 1993 (EU PDO-FR-A0304)')],
            [EU_CCV],
        ),
        'search': ['Cour-Cheverny', 'Cour Cheverny'],
    },
    'fr-coteaux-du-giennois': {
        'year': None,
        'history': (
            'Coteaux du Giennois is a northernmost Centre-Loire AOC extending along both banks of the Loire between Cosne-sur-Loire and Gien. Initially recognised by decree on 15 May 1998 (EU PDO-FR-A0394), it yields dry Sauvignon Blanc whites and Pinot Noir–Gamay reds and rosés.',
            [(1998, 'Recognised as an AOC by decree of 15 May 1998 (EU PDO-FR-A0394)')],
            [EU_CDG],
        ),
        'search': ['Coteaux du Giennois', 'Coteaux-du-Giennois', 'Giennois'],
    },
    'fr-coteaux-du-loir': {
        'year': None,
        'history': (
            'Coteaux du Loir is a cool-climate Loire Valley AOC lining the Loir River valley north of Tours across Sarthe and Indre-et-Loire. Initially recognised by decree on 12 May 1948 (EU PDO-FR-A0299), it produces Chenin Blanc whites and Pineau d’Aunis-led reds and rosés.',
            [(1948, 'Recognised as an AOC by decree of 12 May 1948 (EU PDO-FR-A0299)')],
            [EU_CDL],
        ),
        'search': ['Coteaux du Loir', 'Coteaux-du-Loir'],
    },
    'fr-jasnieres': {
        'year': None,
        'history': (
            'Jasnières is a small white-only AOC on south-facing clay-flint and tuffeau limestone slopes along the Loir River within Coteaux du Loir. Initially recognised by decree on 31 July 1937 (EU PDO-FR-A0393), it produces still wines solely from Chenin Blanc.',
            [(1937, 'Recognised as an AOC by decree of 31 July 1937 (EU PDO-FR-A0393)')],
            [EU_JAS],
        ),
        'search': ['Jasnières', 'Jasnieres', 'Jasnières AOC'],
    },
    'fr-coulee-de-serrant': {
        'year': (1952, 'Originally recognised within Savennières by decree of 8 December 1952; distinct AOC in 2011.', EU_CDS),
        'history': (
            'Coulée de Serrant is a monopole white-only AOC overlooking the Loire within the commune of Savennières in Anjou. Originally recognised within Savennières by decree of 8 December 1952 and established as a standalone AOC in 2011 (EU PDO-FR-A0983), its steep schist slopes produce Chenin Blanc.',
            [(1952, 'Recognised within Savennières by decree of 8 December 1952'), (2011, 'Established as a standalone AOC (EU PDO-FR-A0983)')],
            [EU_CDS],
        ),
        'search': ['Coulée de Serrant', 'Coulee de Serrant', 'Savennières-Coulée de Serrant'],
    },
    'fr-savennieres-roche-aux-moines': {
        'year': (1952, 'Originally recognised within Savennières by decree of 8 December 1952; distinct AOC in 2011.', EU_SRM),
        'history': (
            'Savennières Roche aux Moines is a small white-only AOC perched on south-facing schist and volcanic slopes above the Loire in Savennières, Anjou. Originally recognised within Savennières by decree of 8 December 1952 and established as a standalone AOC in 2011 (EU PDO-FR-A0982), it produces Chenin Blanc.',
            [(1952, 'Recognised within Savennières by decree of 8 December 1952'), (2011, 'Established as a standalone AOC (EU PDO-FR-A0982)')],
            [EU_SRM],
        ),
        'search': ['Savennières Roche aux Moines', 'Savennieres Roche aux Moines', 'Roche aux Moines'],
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
    for rid, x in FR_BJ_LOIRE.items():
        e = by['region', rid]
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in x['search']) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


WINE_NOTES = {
    'fr-brouilly': 'From the Inter Beaujolais directory (no publication year given; accessed 2026-12-13).',
    'fr-cote-de-brouilly': 'From the Inter Beaujolais directory (no publication year given; accessed 2026-12-13).',
    'fr-chenas': 'From the Inter Beaujolais directory (no publication year given; accessed 2026-12-13).',
    'fr-chiroubles': 'From the Inter Beaujolais directory (no publication year given; accessed 2026-12-13).',
    'fr-julienas': 'From the Inter Beaujolais directory (no publication year given; accessed 2026-12-13).',
    'fr-regnie': 'From the Inter Beaujolais directory (no publication year given; accessed 2026-12-13).',
    'fr-saint-amour': 'From the Inter Beaujolais directory (no publication year given; accessed 2026-12-13).',
    'fr-menetou-salon': 'From the August 2025 Union Viticole du Menetou-Salon open cellars leaflet.',
    'fr-quincy': 'From the BIVC directory (no publication year given; accessed 2026-12-13).',
    'fr-montlouis-sur-loire': 'From the InterLoire directory (no publication year given; accessed 2026-12-13).',
    'fr-cheverny': 'From the InterLoire directory (no publication year given; accessed 2026-12-13).',
    'fr-coteaux-du-giennois': 'From the BIVC directory (no publication year given; accessed 2026-12-13).',
    'fr-jasnieres': 'From the InterLoire directory (no publication year given; accessed 2026-12-13).',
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
    for rid, x in FR_BJ_LOIRE.items():
        apply(rid, x)
    wine_notes()
    search_names()
    print(len(FR_BJ_LOIRE), 'regions')
