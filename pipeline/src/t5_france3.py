"""Tier 5, third list, group 8 (26 Dec 2026): nine classic French appellations.

Chassagne-Montrachet, Saint-Aubin, Pouilly-Fuissé (Burgundy); Coteaux du Layon, Saumur (Loire);
Beaumes de Venise (Rhône); Cassis (Provence); Collioure (Roussillon); Monbazillac (South-West).

Run after t5_east2.py, before build_curated.py. Safe to run again: every value is set, not appended.
All INAO, Légifrance, InterLoire, Inter Rhône and BIVB pages cited here were read on 26 December 2026.
Existing EU rule-book texts stay as they are; history, missing AOC creation years (Saint-Aubin,
Coteaux du Layon, Saumur, Monbazillac), clarified producer source/date notes and search names are set here.
"""
import json

import batch11_spain_italy as b11
from batch9_usa import ROOT, load

S = lambda url, title, pub, tier='official': {'url': url, 'title': title, 'publisher': pub, 'accessed': '2026-12-26', 'tier': tier}

INAO = lambda slug, title: S(f'https://www.inao.gouv.fr/produit/{slug}', f'{title} (in French)',
                             'Institut national de l’origine et de la qualité (INAO)')
LEGI = lambda path, title: S(f'https://www.legifrance.gouv.fr/{path}', f'{title} (in French)',
                             'Légifrance (French official legal database)')
LOIRE = lambda path, title: S(f'https://www.vinsdeloire.fr/{path}', title,
                              'InterLoire (Vins de Loire)')
VR = lambda path, title: S(f'https://www.vins-rhone.com/{path}', title,
                           'Inter Rhône (Interprofession des Vins AOC Côtes du Rhône et Vallée du Rhône)')

INAO_CM = INAO('chassagne-montrachet-rouge-ou-chassagne-montrachet-cote-de-beaune-9835', 'Chassagne-Montrachet')
BIVB_CM = S('https://www.bourgogne-wines.com/wine-and-terroir/bourgogne-and-its-appellations/gallery_files/site/321/19990/20208.pdf',
            'Chassagne-Montrachet appellation fact sheet', 'BIVB (Bureau Interprofessionnel des Vins de Bourgogne)')

INAO_SA = INAO('saint-aubin-rouge-ou-saint-aubin-cote-de-beaune-9988', 'Saint-Aubin')

INAO_PF = INAO('pouilly-fuisse-17635', 'Pouilly-Fuissé')

LOIRE_CL = LOIRE('fr/vins-loire/coteaux-du-layon/tout-sur-coteaux-du-layon', 'Tout sur l’AOC Coteaux du Layon (in French)')
LOIRE_CL_P = LOIRE('fr/vins-loire/coteaux-du-layon', 'Coteaux du Layon (in French)')

LOIRE_SM = LOIRE('fr/vins-loire/saumur/tout-sur-saumur', 'Tout sur l’AOC Saumur (in French)')
LOIRE_SM_FB = LOIRE('en/loire-wines/saumur-fines-bulles/all-about-saumur-fines-bulles', 'All about Saumur Fines Bulles')
INAO_SM = INAO('saumur-blanc-24305', 'Saumur blanc')
LEGI_SM = LEGI('loda/id/JORFTEXT000000661034', 'Décret du 14 novembre 1936 relatif à l’appellation Saumur')

VR_BV = VR('fr/aoc-cru-des-cotes-du-rhone-beaumes-de-venise', 'AOC Cru des Côtes du Rhône Beaumes de Venise (in French)')

INAO_CS = INAO('cassis-rouge-23344', 'Cassis')

INAO_CO = INAO('collioure-rouge-9424', 'Collioure')

INAO_MB = INAO('monbazillac-8208', 'Monbazillac')
LEGI_MB = LEGI('loda/article_lc/LEGIARTI000021144306/2009-10-12', 'Cahier des charges AOC Monbazillac (décret du 15 mai 1936)')

FRANCE3 = {
    'fr-chassagne-montrachet': {
        'history': ('Situated in southern Côte de Beaune, the village of Chassagne appended the name of its famed Montrachet hillside in 1878 to become Chassagne-Montrachet. Covering Chassagne-Montrachet and Remigny, the village appellation was recognised as an AOC in 1937 and encompasses 55 Premier Cru climats alongside three separate Grand Cru AOCs located in the commune (Montrachet, Bâtard-Montrachet and Criots-Bâtard-Montrachet).',
                    [(1878, 'Chassagne adds “Montrachet” to its village name'), (1937, 'Chassagne-Montrachet recognised as an AOC')],
                    [INAO_CM]),
        'year': None,  # keep existing eAmbrosia 1937 record
        'search': ['chassagne montrachet', 'chassagne'],
    },
    'fr-saint-aubin': {
        'history': ('The steep, winding valley of Saint-Aubin served as an important passage before the year 1000, guarded in the Middle Ages by a fortified castle at Gamay where fine wine production is attested from that era. Set slightly back from the main Côte de Beaune slope, Saint-Aubin was recognised as an AOC in 1937 and includes 30 lieux-dits (climats) classified as Premier Cru.',
                    [(1937, 'Saint-Aubin recognised as an AOC')],
                    [INAO_SA]),
        'year': (1937, 'Appellation d’origine contrôlée recognised in 1937 (INAO product sheet).', INAO_SA),
        'search': ['saint aubin', 'st aubin'],
    },
    'fr-pouilly-fuisse': {
        'history': ('Grown beneath the limestone escarpments of Solutré and Vergisson in southern Mâconnais, Pouilly-Fuissé had its production area delimited by the Mâcon civil court in December 1922 and gained AOC recognition in 1936. After a multi-year official review, Premier Cru classification was formally recognised for Pouilly-Fuissé by ministerial order of 5 November 2020 (published 21 November 2020).',
                    [(1922, 'Mâcon court delimits the Pouilly-Fuissé production area (December)'), (1936, 'Pouilly-Fuissé recognised as an AOC'), (2020, 'Pouilly-Fuissé Premier Cru recognised (5 November)')],
                    [INAO_PF]),
        'year': None,  # keep existing eAmbrosia 1936 record
        'search': ['pouilly fuisse'],
    },
    'fr-coteaux-du-layon': {
        'history': ('Dutch merchants developed the wine trade along the Layon river from 1579, canalising transport and encouraging growers to favour sweet white Chenin Blanc. Harvesting overripe and botrytised berries by successive manual passes (tries) is documented from the 18th century. Coteaux du Layon was recognised as an AOC in 1950.',
                    [(1579, 'Dutch merchants develop the Layon wine trade'), (1950, 'Coteaux du Layon recognised as an AOC')],
                    [LOIRE_CL]),
        'year': (1950, 'AOC created in 1950 (InterLoire official appellation guide).', LOIRE_CL),
        'search': ['coteaux du layon', 'layon'],
    },
    'fr-saumur': {
        'history': ('Saumur became a major Loire wine-trading hub from the 12th century, with cellars quarried directly into the soft tuffeau chalk hills. In 1811 Jean Ackerman began mastering bottle-fermented sparkling wine in Saumur. Still Saumur wines were recognised as an AOC by decree of 14 November 1936, and Saumur Fines Bulles (sparkling) gained AOC recognition in 1957.',
                    [(1811, 'Jean Ackerman pioneers bottle-fermented sparkling wine in Saumur'), (1936, 'Still Saumur recognised as an AOC (14 November)'), (1957, 'Saumur Fines Bulles (sparkling) recognised as an AOC')],
                    [LOIRE_SM, LOIRE_SM_FB, LEGI_SM, INAO_SM]),
        'year': (1936, 'AOC Saumur initially recognised by decree of 14 November 1936; sparkling Saumur Fines Bulles recognised in 1957.', LEGI_SM),
        'search': ['saumur fines bulles', 'saumur blanc', 'saumur rouge'],
    },
    'fr-beaumes-de-venise': {
        'history': ('Set at the foot of the Dentelles de Montmirail in Vaucluse, Beaumes-de-Venise wines were included in AOC Côtes du Rhône in 1957 and elevated to Côtes du Rhône Villages in 1978. Red wines from the four communes of Beaumes-de-Venise, Lafare, La Roque-Alric and Suzette gained independent Cru des Côtes du Rhône AOC status on 9 June 2005.',
                    [(1957, 'Included in AOC Côtes du Rhône'), (1978, 'Elevated to Côtes du Rhône Villages'), (2005, 'Beaumes de Venise red recognised as a Cru des Côtes du Rhône AOC (9 June)')],
                    [VR_BV]),
        'year': None,  # keep existing eAmbrosia 2005 record
        'search': ['beaumes de venise'],
    },
    'fr-cassis': {
        'history': ('First documented in the 12th century and rebuilt on terraced restanques after phylloxera from 1892, Cassis was one of France’s very first wine appellations, recognised by decree on 15 May 1936. Production is confined exclusively to the coastal commune of Cassis, roughly 20 km from Marseille.',
                    [(1892, 'Post-phylloxera vineyard replanting begins in Cassis'), (1936, 'Cassis becomes one of France’s first wine AOCs (15 May)')],
                    [INAO_CS]),
        'year': None,  # keep existing eAmbrosia 1936 record
        'search': ['vin de cassis'],
    },
    'fr-collioure': {
        'history': ('Viticulture on the steep schist terraces of the Côte Vermeille dates back to the 7th century BC, shaped by dry-stone retaining walls and stone drainage channels (peu de gall). Alongside the sweet Banyuls AOC, dry red Collioure gained AOC recognition by decree on 3 December 1971, followed by rosé in 1991 and white in 2003.',
                    [(1971, 'Dry red Collioure recognised as an AOC (3 December)'), (1991, 'Collioure rosé added to the AOC'), (2003, 'Collioure white added to the AOC')],
                    [INAO_CO]),
        'year': None,  # keep existing eAmbrosia 1971 record
        'search': ['collioure blanc', 'collioure rouge'],
    },
    'fr-monbazillac': {
        'history': ('Following the 1685 revocation of the Edict of Nantes, Protestant emigrants to Northern Europe drove strong Dutch demand for sweet Monbazillac, with barrels from 32 leading crus branded with “marques hollandaises”. Monbazillac was among France’s first six wine AOCs, recognised by decree on 15 May 1936. Fourteen bottles from the 1747 vintage recovered in 1984 off Hastings from the Dutch galleon Amsterdamer attested to its remarkable longevity.',
                    [(1685, 'Protestant emigration boosts Northern European and Dutch demand'), (1936, 'Monbazillac becomes one of France’s first wine AOCs (15 May)')],
                    [INAO_MB, LEGI_MB]),
        'year': (1936, 'AOC initially recognised by decree of 15 May 1936, one of France’s first six wine AOCs.', LEGI_MB),
        'search': ['monbazillac sweet'],
    },
}

# Clarified source & date notes for the existing official-sourced producer lists
SHORT = {
    'fr-chassagne-montrachet': 'Five estates from the undated producer directory of the Bureau Interprofessionnel des Vins de Bourgogne (BIVB), read in December 2026. This is a small selection, not a ranking.',
    'fr-saint-aubin': 'Five estates from the undated producer directory of the Bureau Interprofessionnel des Vins de Bourgogne (BIVB), read in December 2026. This is a small selection, not a ranking.',
    'fr-pouilly-fuisse': 'Five producers from the undated 250-producer directory of the Union des Producteurs de Pouilly-Fuissé, read in December 2026. This is a small selection, not a ranking.',
    'fr-coteaux-du-layon': 'Five estates listed on the undated InterLoire (Vins de Loire) directory, read in December 2026. That directory covers the wider Loire Valley, so being listed does not confirm every wine carries Coteaux du Layon.',
    'fr-saumur': 'Five estates listed on the undated InterLoire (Vins de Loire) directory, read in December 2026. That directory covers the wider Loire Valley, so being listed does not confirm every wine carries AOC Saumur.',
    'fr-beaumes-de-venise': 'Five estates from the undated producer directory of the Beaumes de Venise AOC site, read in December 2026. This is a small selection, not a ranking.',
    'fr-cassis': 'Five estates from the undated estate list of Vins de Cassis (AOC Cassis winegrowers), read in December 2026. This is a small selection, not a ranking.',
    'fr-collioure': 'Three producers named in 2018, 2019 and 2021 articles on the Wines of Roussillon (CIVR) site. This is a small part of the appellation’s producers, not a ranking.',
    'fr-monbazillac': 'Five estates from the undated producer directory of the Interprofession des Vins de Bergerac et Duras (IVBD), read in December 2026. The directory covers Bergerac and Duras broadly, so being listed does not confirm every wine carries Monbazillac.',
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
    for rid, x in FRANCE3.items():
        e = by['region', rid]
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in x['search']) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for rid, x in FRANCE3.items():
        apply(rid, x)
    wines_and_producers()
    search_names()
    print(len(FRANCE3), 'regions')
