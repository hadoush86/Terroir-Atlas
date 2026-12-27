"""Tier 5, fifth list, group 22 (27 Dec 2026): nine French appellations (446 curated total).

Barsac, Canon Fronsac (Bordeaux); Bonnezeaux, Saint-Nicolas-de-Bourgueil (Loire);
Saint-Véran (Burgundy / Mâconnais); Saint-Péray, Clairette de Die (Rhône / Diois);
L'Étoile (Jura); Bellet (Provence / Nice).

Run after t5_europe4.py, before build_curated.py. Safe to run again: every value is set, not appended.
All INAO / BO Agri and EU eAmbrosia specifications cited here were read on 27 December 2026.
"""
import json

import batch11_spain_italy as b11
from batch9_usa import ROOT, load

S = lambda url, title, pub, tier='official': {'url': url, 'title': title, 'publisher': pub, 'accessed': '2026-12-27', 'tier': tier}

BOAGRI = lambda doc_id, title: S(
    f'https://info.agriculture.gouv.fr/boagri/document_administratif-{doc_id}/telechargement',
    f'Cahier des charges de l’AOC {title} (in French)',
    'INAO / Ministère de l’Agriculture (BO Agri)'
)
EAMB = lambda code, title: S(
    'https://ec.europa.eu/agriculture/eambrosia/geographical-indications-register/',
    f'{title} ({code}, EU eAmbrosia register)',
    'European Commission, DG AGRI (eAmbrosia)'
)
EAMB_ATT = lambda att_id, code, title: S(
    f'https://ec.europa.eu/geographical-indications-register/eambrosia-public-api/api/v1/attachments/{att_id}',
    f'Cahier des charges {title} ({code}, eAmbrosia attachment {att_id})',
    'INAO / Ministère de l’Agriculture, via European Commission eAmbrosia'
)

CDC_BAR = BOAGRI('1a477297-6fbd-4fc0-a606-c32c25b2450d', 'Barsac')
EU_BAR = EAMB('PDO-FR-A0186', 'Barsac')

CDC_BON = BOAGRI('9d4179cc-6768-4be5-bd1b-2e66d9483314', 'Bonnezeaux')
EU_BON = EAMB('PDO-FR-A0926', 'Bonnezeaux')

CDC_STV = EAMB_ATT('5146', 'PDO-FR-A0577', 'Saint-Véran')
EU_STV = EAMB('PDO-FR-A0577', 'Saint-Véran')

CDC_SNB = EAMB_ATT('5283', 'PDO-FR-A0585', 'Saint-Nicolas-de-Bourgueil')
EU_SNB = EAMB('PDO-FR-A0585', 'Saint-Nicolas-de-Bourgueil')

CDC_STP = EAMB_ATT('3713', 'PDO-FR-A0398', 'Saint-Péray')
EU_STP = EAMB('PDO-FR-A0398', 'Saint-Péray')

CDC_CDD = BOAGRI('e690900b-1ff8-4820-8c8b-a0abdc1acad2', 'Clairette de Die')
EU_CDD = EAMB('PDO-FR-A0301', 'Clairette de Die')

CDC_ETO = EAMB_ATT('2083', 'PDO-FR-A0598', 'L’Étoile')
EU_ETO = EAMB('PDO-FR-A0598', 'L’Étoile')

CDC_CFR = EAMB_ATT('2595', 'PDO-FR-A0924', 'Canon Fronsac')
EU_CFR = EAMB('PDO-FR-A0924', 'Canon Fronsac')

CDC_BEL = BOAGRI('0e0995d5-16d4-4508-9220-58c47e3609a6', 'Bellet')
EU_BEL = EAMB('PDO-FR-A0663', 'Bellet')

FRANCE5 = {
    'fr-barsac': {
        'year': (1936, 'AOC initially recognised by decree of 11 September 1936 (cahier des charges, chapter I)', CDC_BAR),
        'history': (
            'Barsac lies on the left bank of the Garonne where the cold Ciron stream meets the warmer river, creating autumn morning mists followed by sunny afternoons that favour Botrytis cinerea (noble rot). The historical Prévôté de Barsac traded sweet white wines through Bordeaux from the seventeenth century, and Barsac wines may be declared under either the Barsac or Sauternes AOC on its fractured asteriated-limestone plateau.',
            [(1647, 'Prévôté de Barsac sweet whites recorded in Bordeaux trade taxation'),
             (1936, 'Barsac AOC recognised by decree of 11 September 1936'),
             (1973, 'Registered as an EU Protected Designation of Origin (PDO-FR-A0186)')],
            [CDC_BAR, EU_BAR],
        ),
        'search': ['Barsac', 'Barsac AOC', 'Sauternes-Barsac'],
    },
    'fr-bonnezeaux': {
        'year': (1951, 'AOC initially recognised by decree of 6 November 1951 (cahier des charges, chapter I)', CDC_BON),
        'history': (
            'Bonnezeaux is a small enclave of three south-west-facing hillside slopes above the Layon river in Anjou, planted exclusively to Chenin Blanc on shallow schist and quartz-veined soils. Autumn mists rising from the Layon and drying winds allow late-harvest concentration and noble rot, harvested strictly by successive hand passes (tries).',
            [(1951, 'Bonnezeaux AOC recognised by decree of 6 November 1951'),
             (1973, 'Registered as an EU Protected Designation of Origin (PDO-FR-A0926)')],
            [CDC_BON, EU_BON],
        ),
        'search': ['Bonnezeaux', 'Bonnezeaux AOC', 'Coteaux du Layon Bonnezeaux'],
    },
    'fr-saint-veran': {
        'year': None,
        'history': (
            'Saint-Véran was created in 1971 across eight communes in southern Saône-et-Loire, framing Pouilly-Fuissé to the north and south around the limestone crags of Solutré and Vergisson. Its white-only Chardonnay vineyards sit on Jurassic limestone and marl hillsides at the southern edge of Burgundy’s Mâconnais.',
            [(1971, 'Saint-Véran AOC recognised by decree of 6 January 1971'),
             (1973, 'Registered as an EU Protected Designation of Origin (PDO-FR-A0577)')],
            [CDC_STV, EU_STV],
        ),
        'search': ['Saint-Veran', 'Saint-Véran', 'St-Veran', 'St-Véran'],
    },
    'fr-saint-nicolas-de-bourgueil': {
        'year': None,
        'history': (
            'Saint-Nicolas-de-Bourgueil covers a single commune on the north bank of the Loire in western Touraine, sheltered from northerly winds by forest above the slopes. Its Cabernet Franc vineyards span sandy-gravel alluvial terraces near the river and tuffeau chalk-limestone slopes further uphill.',
            [(1937, 'Saint-Nicolas-de-Bourgueil AOC recognised by decree of 31 July 1937'),
             (1973, 'Registered as an EU Protected Designation of Origin (PDO-FR-A0585)')],
            [CDC_SNB, EU_SNB],
        ),
        'search': ['Saint-Nicolas-de-Bourgueil', 'St-Nicolas-de-Bourgueil', 'Saint Nicolas de Bourgueil'],
    },
    'fr-saint-peray': {
        'year': None,
        'history': (
            'Saint-Péray occupies two Ardèche communes on the right bank of the Rhône opposite Valence, forming the southernmost cru of the Northern Rhône. Recognised in 1936 exclusively for white wines from Marsanne and Roussanne, it produces both still dry whites and bottle-fermented sparkling wines on granite, limestone and colluvial slope soils.',
            [(1936, 'Saint-Péray AOC recognised by decree of 8 December 1936'),
             (1973, 'Registered as an EU Protected Designation of Origin (PDO-FR-A0398)')],
            [CDC_STP, EU_STP],
        ),
        'search': ['Saint-Peray', 'Saint-Péray', 'St-Peray', 'St-Péray'],
    },
    'fr-clairette-de-die': {
        'year': (1942, 'AOC initially recognised by decree in 1942 (cahier des charges, chapter I)', CDC_CDD),
        'history': (
            'Clairette de Die grows in the Drôme valley at the southern foothills of the Vercors Alps, where vineyards climb high limestone-scree terraces up to 700 m. Its signature sparkling wine is made by the ancestral Diois method (méthode dioise ancestrale): partially fermented Muscat à Petits Grains and Clairette must is chilled, bottled without liqueur de tirage, and finishes fermentation naturally in bottle for at least four months on lees.',
            [(1942, 'Clairette de Die AOC recognised by decree in 1942'),
             (1973, 'Registered as an EU Protected Designation of Origin (PDO-FR-A0301)'),
             (2024, 'Updated cahier des charges approved by order of 27 February 2024')],
            [CDC_CDD, EU_CDD],
        ),
        'search': ['Clairette de Die', 'Diois', 'Methode Dioise Ancestrale'],
    },
    'fr-l-etoile': {
        'year': None,
        'history': (
            'L’Étoile is a small white-only Jura appellation centred on four communes in the Revermont foothills, named both for the five surrounding hills and for the star-shaped crinoid fossils (pentacrines) found in its Jurassic marls. Recognised in 1937, it produces dry Chardonnay and Savagnin whites alongside traditional Vin Jaune and Vin de Paille.',
            [(1937, 'L’Étoile AOC recognised by decree of 31 July 1937'),
             (1973, 'Registered as an EU Protected Designation of Origin (PDO-FR-A0598)')],
            [CDC_ETO, EU_ETO],
        ),
        'search': ["L'Etoile", "L'Étoile", 'Etoile Jura'],
    },
    'fr-canon-fronsac': {
        'year': None,
        'history': (
            'Canon Fronsac sits on the asteriated-limestone plateau and clay-limestone slopes overlooking the confluence of the Dordogne and Isle rivers west of Libourne. Historically shipped under the Côte de Canon name from the eighteenth century, it was recognised as a distinct Right Bank red AOC in 1939.',
            [(1939, 'Canon Fronsac AOC recognised by decree of 1 July 1939'),
             (2011, 'EU PDO register update recorded for PDO-FR-A0924')],
            [CDC_CFR, EU_CFR],
        ),
        'search': ['Canon Fronsac', 'Canon-Fronsac', 'Cote de Canon'],
    },
    'fr-bellet': {
        'year': None,
        'history': (
            'Bellet (or Vin de Bellet) is an urban hillside appellation entirely within the commune of Nice, perched at 200–400 m above the left bank of the Var river on Pliocene puddingstone pebbles (galets roulés) and sand. Recognised in 1941, it preserves rare Niçois varieties—Rolle for whites, and Folle Noire and Braquet for reds and rosés—cooled by sea breezes and Alpine valley air.',
            [(1941, 'Bellet AOC recognised by decree of 11 November 1941'),
             (1973, 'Registered as an EU Protected Designation of Origin (PDO-FR-A0663)')],
            [CDC_BEL, EU_BEL],
        ),
        'search': ['Bellet', 'Vin de Bellet', 'Bellet Nice'],
    },
}

SHORT = {
    'fr-barsac': 'Selection of Barsac estates from the checked official directory.',
    'fr-bonnezeaux': 'Selection of Bonnezeaux growers from the checked official directory.',
    'fr-saint-veran': 'Selection of Saint-Véran estates from the checked official directory.',
    'fr-saint-nicolas-de-bourgueil': 'Selection of Saint-Nicolas-de-Bourgueil estates from the checked official directory.',
    'fr-saint-peray': 'Selection of Saint-Péray estates from the checked official directory.',
    'fr-clairette-de-die': 'Selection of Clairette de Die producers from the checked official directory.',
    'fr-bellet': 'Selection of Bellet estates from the checked official directory.',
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
        if not p.exists():
            continue
        w = json.loads(p.read_text('utf8'))
        if isinstance(w.get('producers'), dict):
            w['producers']['selection_note'] = note
            p.write_text(json.dumps(w, ensure_ascii=False, separators=(',', ':')), 'utf8')


def search_names():
    s = load('data/web/search.json')
    by = {(e['k'], e['id']): e for e in s}
    for rid, x in FRANCE5.items():
        e = by['region', rid]
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in x['search']) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for rid, x in FRANCE5.items():
        apply(rid, x)
    wines_and_producers()
    search_names()
    print(len(FRANCE5), 'regions')
