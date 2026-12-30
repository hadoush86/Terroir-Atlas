"""Tier 5, fourth list, group 15 (26 Dec 2026): nine French appellations.

Touraine (Loire); Vin de Savoie (Savoie); Côtes du Jura (Jura);
Cairanne, Ventoux (Rhône); Rivesaltes (Roussillon);
Bergerac (South-West); Entre-deux-Mers (Bordeaux); Ajaccio (Corsica).

Run after t5_europe3.py, before build_curated.py. Safe to run again: every value is set, not appended.
All INAO, InterLoire, Inter Rhône, CIVJ and IVBD pages cited here were read on 26 December 2026.
"""
import json

import batch11_spain_italy as b11
from batch9_usa import ROOT, load

S = lambda url, title, pub, tier='official': {'url': url, 'title': title, 'publisher': pub, 'accessed': '2026-12-26', 'tier': tier}

INAO = lambda path, title: S(f'https://www.inao.gouv.fr/{path}', f'{title} (in French)',
                             'Institut national de l’origine et de la qualité (INAO)')
LOIRE = lambda path, title: S(f'https://www.vinsdeloire.fr/{path}', title,
                              'InterLoire (Vins de Loire)')
VR = lambda path, title: S(f'https://www.vins-rhone.com/{path}', title,
                           'Inter Rhône (Interprofession des Vins AOC Côtes du Rhône et Vallée du Rhône)')
JURA = lambda path, title: S(f'https://www.jura-vins.com/{path}', title,
                             'CIVJ (Comité Interprofessionnel des Vins du Jura)')
IVBD = lambda path, title: S(f'https://www.vins-bergeracduras.fr/{path}', title,
                             'IVBD (Interprofession des Vins de Bergerac et Duras)')

LOIRE_TOU = LOIRE('fr/vins-loire/touraine/tout-sur-touraine', 'Tout sur la Touraine (in French)')
INAO_TOU = INAO('node/35533/printable/pdf', 'Touraine')

INAO_SAV = INAO('produit/vin-de-savoie-crepy-17470', 'Vin de Savoie')

INAO_JUR = INAO('node/6266/printable/pdf', 'Côtes du Jura')
JURA_CDJ = JURA('aoc-cotes-du-jura.htm', 'AOC Côtes du Jura (in French)')
JURA_PDF = JURA('medias/documents-a-telecharger/docs-utiles/CIVJ_PLQ_Pro_2009_GB_web.pdf', 'The Jura wine region')

INAO_CAI = INAO('produit/cairanne-rouge-25333', 'Cairanne')
VR_CAI = VR('en/cotes-du-rhone-cru-aoc-cairanne', 'Côtes du Rhône Cru AOC Cairanne')

INAO_VEN = INAO('produit/ventoux-primeur-ou-nouveau-blanc-25531', 'Ventoux')
VR_VEN = VR('en/aoc-ventoux', 'AOC Ventoux')

INAO_RIV = INAO('produit/rivesaltes-17223', 'Rivesaltes')

INAO_BER = INAO('produit/bergerac-rouge-16505', 'Bergerac')
IVBD_BER = IVBD('en/bergerac-cotes-de-bergerac/', 'The Bergerac and Côtes de Bergerac appellations')

INAO_EDM = INAO('node/40468/printable/pdf', 'Entre-deux-Mers')
INAO_EDMR = INAO('produit/entre-deux-mers-rouge-25527', 'Entre-deux-Mers (recognition record)')

INAO_AJA = INAO('produit/ajaccio-rouge-7937', 'Ajaccio')

FRANCE4 = {
    'fr-touraine': {
        'history': ('Recognised by decree on 24 December 1939 as “Coteaux de Touraine” for still wines (and in October 1946 for sparkling wines), the appellation adopted the name Touraine by decree on 23 February 1953 alongside the Azay-le-Rideau designation. Geographic designations Amboise and Mesland followed in 1955, and Chenonceaux and Oisly in 2011.',
                    [(1939, 'Recognised as AOC Coteaux de Touraine (24 December)'), (1953, 'Name Touraine definitively adopted (23 February)'), (2011, 'Chenonceaux and Oisly geographic designations created')],
                    [LOIRE_TOU, INAO_TOU]),
        'year': (1939, 'AOC initially recognised by decree of 24 December 1939 as Coteaux de Touraine (InterLoire and INAO).', LOIRE_TOU),
        'search': ['touraine blanc', 'touraine rouge', 'coteaux de touraine'],
    },
    'fr-vin-de-savoie': {
        'history': ('Planted in an arc across the Alpine foothills of Savoie and Haute-Savoie, the vineyard gained appellation recognition in 1957 and was confirmed as AOC Vin de Savoie (or Savoie) by decree of 4 September 1973. The appellation includes 16 named communal crus and added the Crémant de Savoie sparkling designation in 2015.',
                    [(1957, 'Savoie appellation initially recognised'), (1973, 'AOC Vin de Savoie confirmed by decree (4 September)'), (2015, 'Crémant designation added for sparkling wines')],
                    [INAO_SAV]),
        'year': None,  # keep existing eAmbrosia 1973 record
        'search': ['savoie', 'vin de savoie'],
    },
    'fr-cotes-du-jura': {
        'history': ('Documented in Roman Sequania and regulated as early as 1272 by Jean de Chalon to protect vine-growing standards, Jura viticulture earned four foundational AOCs in 1936–1937. Côtes du Jura was recognised by decree of 31 July 1937 and remains the Jura’s most widespread appellation, spanning 105 communes along the Revermont foothills.',
                    [(1272, 'Jean de Chalon regulates Jura vine cultivation'), (1937, 'Côtes du Jura recognised as an AOC (31 July)')],
                    [INAO_JUR, JURA_CDJ, JURA_PDF]),
        'year': None,  # keep existing eAmbrosia 1937 record
        'search': ['cotes du jura', 'jura'],
    },
    'fr-cairanne': {
        'history': ('Cairanne growers founded their cooperative cellar in 1929 and joined the Côtes du Rhône AOC in 1937. Permitted to append the village name in 1953 and elevated to Côtes du Rhône Villages Cairanne in 1967, the single-commune appellation was officially recognised as a Cru des Côtes du Rhône AOC on 29 June 2016.',
                    [(1937, 'Included in AOC Côtes du Rhône'), (1967, 'Elevated to Côtes du Rhône Villages Cairanne'), (2016, 'Recognised as a Cru des Côtes du Rhône AOC (29 June)')],
                    [INAO_CAI, VR_CAI]),
        'year': (2016, 'Recognised as an independent Cru des Côtes du Rhône AOC on 29 June 2016 (INAO and Inter Rhône).', VR_CAI),
        'search': ['cairanne cru', 'cotes du rhone cairanne'],
    },
    'fr-ventoux': {
        'history': ('Planted on Tertiary marine sediments and limestone scree around the 1,912 m Mont Ventoux massif across 53 Vaucluse communes, the vineyard received AOC recognition as Côtes du Ventoux by decree on 27 July 1973 and now bears the shortened name AOC Ventoux.',
                    [(1973, 'Recognised as AOC Côtes du Ventoux (27 July)')],
                    [INAO_VEN, VR_VEN]),
        'year': (1973, 'AOC recognised as Côtes du Ventoux by decree of 27 July 1973 (INAO and Inter Rhône).', VR_VEN),
        'search': ['cotes du ventoux', 'mont ventoux'],
    },
    'fr-rivesaltes': {
        'history': ('Rooted in more than 2,500 years of Roussillon viticulture and the 13th-century mutage technique (halting fermentation with grape spirit to retain natural grape sugar), Rivesaltes was among France’s earliest AOCs when recognised in 1936 across 85 communes of Pyrénées-Orientales and 9 of Aude.',
                    [(1936, 'Rivesaltes recognised among France’s first wine AOCs')],
                    [INAO_RIV]),
        'year': (1936, 'Recognised as one of France’s earliest wine AOCs in 1936 (INAO product sheet).', INAO_RIV),
        'search': ['rivesaltes vdn', 'rivesaltes ambre', 'rivesaltes tuile'],
    },
    'fr-bergerac': {
        'history': ('Shipped down the Dordogne to Northern Europe from the Middle Ages—a trade that encouraged blending and ageing skills—Bergerac was recognised as one of France’s earliest AOCs by decree on 11 September 1936, covering red, dry white and rosé wines across the Bergeracois hillsides.',
                    [(1936, 'Bergerac recognised as an AOC (11 September)')],
                    [INAO_BER]),
        'year': None,  # keep existing eAmbrosia 1936 record
        'search': ['bergerac rouge', 'bergerac sec', 'bergerac blanc'],
    },
    'fr-entre-deux-mers': {   # history and year are set again, with the red wine, by t14_fr_entre_deux_mers.py
        'history': ('Named for the land between the tidal Garonne and Dordogne rivers, Entre-deux-Mers was recognised as a dry white Bordeaux AOC by decree on 31 July 1937, built on Sauvignon Blanc, Sémillon and Muscadelle.',
                    [(1937, 'Entre-deux-Mers recognised as an AOC (31 July)')],
                    [INAO_EDM, INAO_EDMR]),
        'year': (1937, 'AOC recognised by decree of 31 July 1937 (INAO).', INAO_EDMR),
        'search': ['entre deux mers', 'entre-deux-mers blanc'],
    },
    'fr-ajaccio': {
        'history': ('Set across 36 granite-hill communes in western Corsica from the Gulf of Porto to Sartène, Ajaccio’s vineyards were initially recognised within AOC Vin de Corse (1971/1972) before growers secured a standalone AOC Ajaccio by decree of 3 April 1984 to highlight indigenous Sciaccarello and Vermentino.',
                    [(1971, 'Initially recognised within AOC Vin de Corse'), (1984, 'Standalone AOC Ajaccio recognised by decree (3 April)')],
                    [INAO_AJA]),
        'year': None,  # keep existing eAmbrosia 1971 record
        'search': ['ajaccio corse', 'vin de corse ajaccio'],
    },
}

# Clarified source & date notes for the existing official-sourced producer lists (no fame/ranking wording)
SHORT = {
    'fr-touraine': 'Four producers listed on the undated InterLoire (Vins de Loire) directory, read in December 2026. The directory covers the wider Loire Valley, so being listed does not confirm every wine carries AOC Touraine; this is a small selection, not a ranking.',
    'fr-cairanne': 'Five estates from the undated producer directory of the Cairanne appellation site, read in December 2026. This is a small selection, not a ranking.',
    'fr-ventoux': 'Five estates from the undated producer directory of AOC Ventoux, read in December 2026. This is a small selection, not a ranking.',
    'fr-rivesaltes': 'Four producers named in 2021, 2022 and 2025 articles on the Wines of Roussillon (CIVR) site, read in December 2026. This is a small selection, not a ranking.',
    'fr-bergerac': 'Five estates from the undated producer directory of the Interprofession des Vins de Bergerac et Duras (IVBD), read in December 2026. The directory covers Bergerac and Duras broadly; this is a small selection, not a ranking.',
    'fr-entre-deux-mers': 'Five estates from the undated producer directory of the Maison des Vins de l’Entre-deux-Mers, read in December 2026. This is a small selection, not a ranking.',
    'fr-ajaccio': 'Five estates from the undated producer directory of the Conseil Interprofessionnel des Vins de Corse (CIV Corse), read in December 2026. This is a small selection, not a ranking.',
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


def wines_and_producers():
    for rid, note in SHORT.items():
        p = ROOT / f'data/wines/{rid}.json'
        w = json.loads(p.read_text('utf8'))
        w['producers']['selection_note'] = note
        p.write_text(json.dumps(w, ensure_ascii=False, separators=(',', ':')), 'utf8')


def search_names():
    s = load('data/web/search.json')
    by = {(e['k'], e['id']): e for e in s}
    for rid, x in FRANCE4.items():
        e = by['region', rid]
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in x['search']) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for rid, x in FRANCE4.items():
        apply(rid, x)
    wines_and_producers()
    search_names()
    print(len(FRANCE4), 'regions')
