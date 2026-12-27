"""Tier 7, seventh list, group 36 (27 Dec 2026): eighteen French appellations (581 curated total).

Coteaux bourguignons, Mâcon (Burgundy); Coteaux champenois (Champagne); Côtes de Bordeaux, Blaye (Bordeaux);
Côtes de Bergerac, Floc de Gascogne, Béarn (South-West); Gros Plant du Pays nantais, Muscadet Côtes de Grandlieu,
Fiefs Vendéens (Loire); Macvin du Jura (Jura); Moselle (Lorraine); Côtes d’Auvergne (Auvergne);
Luberon (Rhône); Coteaux d’Aix-en-Provence, Coteaux Varois en Provence (Provence); Côtes du Roussillon (Roussillon).

Run after t6_south6.py, before build_curated.py. Safe to run again: every value is set, not appended.
All INAO / BO Agri, Légifrance and EU eAmbrosia specifications cited here were read on 27 December 2026.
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
INAO = lambda path, title: S(
    f'https://www.inao.gouv.fr/{path}',
    f'{title} — Fiche produit INAO',
    'Institut national de l’origine et de la qualité (INAO)'
)

CDC_CBG = EAMB_ATT('5437', 'PDO-FR-A0931', 'Coteaux bourguignons')
EU_CBG = EAMB('PDO-FR-A0931', 'Coteaux bourguignons')
INAO_CBG = INAO('produit/coteaux-bourguignons-ou-bourgogne-grand-ordinaire-ou-bourgogne-ordinaire-blanc-nouveau-ou-0', 'Coteaux bourguignons')

CDC_CCH = EAMB_ATT('8193', 'PDO-FR-A1364', 'Coteaux champenois')
EU_CCH = EAMB('PDO-FR-A1364', 'Coteaux champenois')
INAO_CCH = INAO('produit/coteaux-champenois-blanc-25775', 'Coteaux champenois')

INAO_CDB = INAO('produit/cotes-de-bordeaux-25266', 'Côtes de Bordeaux')
EU_CDB = EAMB('PDO-FR-A0987', 'Côtes de Bordeaux')

CDC_BLA = EAMB_ATT('15394', 'PDO-FR-A0712', 'Blaye')
EU_BLA = EAMB('PDO-FR-A0712', 'Blaye')

CDC_BER = EAMB_ATT('2635', 'PDO-FR-A0191', 'Côtes de Bergerac')
EU_BER = EAMB('PDO-FR-A0191', 'Côtes de Bergerac')

INAO_FLO = INAO('produit/floc-de-gascogne-blanc-9020', 'Floc de Gascogne')
EU_FLO = EAMB('PDO-FR-A0503', 'Floc de Gascogne')

CDC_BEA = EAMB_ATT('5645', 'PDO-FR-A0597', 'Béarn')
EU_BEA = EAMB('PDO-FR-A0597', 'Béarn')

CDC_GPP = EAMB_ATT('3648', 'PDO-FR-A0275', 'Gros Plant du Pays nantais')
EU_GPP = EAMB('PDO-FR-A0275', 'Gros Plant du Pays nantais')
INAO_GPP = INAO('produit/gros-plant-du-pays-nantais-23352', 'Gros Plant du Pays nantais')

CDC_MCG = BOAGRI('33ac9578-546c-4866-920e-fbd175089d7a', 'Muscadet Côtes de Grandlieu')
EU_MCG = EAMB('PDO-FR-A0496', 'Muscadet Côtes de Grandlieu')

CDC_FVN = EAMB_ATT('4518', 'PDO-FR-A0733', 'Fiefs Vendéens')
EU_FVN = EAMB('PDO-FR-A0733', 'Fiefs Vendéens')
LEG_FVN = S(
    'https://www.legifrance.gouv.fr/loda/id/JORFTEXT000024546774/',
    'Décret n° 2011-1094 du 9 septembre 2011 relatif à l’appellation d’origine contrôlée « Fiefs vendéens »',
    'Légifrance / République française'
)

CDC_MAC = EAMB_ATT('5725', 'PDO-FR-A0649', 'Mâcon')
EU_MAC = EAMB('PDO-FR-A0649', 'Mâcon')

EU_MCV = EAMB('PDO-FR-A0192', 'Macvin du Jura')

CDC_MOS = EAMB_ATT('5214', 'PDO-FR-A0669', 'Moselle')
EU_MOS = EAMB('PDO-FR-A0669', 'Moselle')
INAO_MOS = INAO('produit/moselle-blanc-22311', 'Moselle')

EU_AUV = EAMB('PDO-FR-A0925', 'Côtes d’Auvergne')

CDC_LUB = EAMB_ATT('2942', 'PDO-FR-A0920', 'Luberon')
EU_LUB = EAMB('PDO-FR-A0920', 'Luberon')
INAO_LUB = INAO('produit/luberon-rouge-25538', 'Luberon')

CDC_AIX = EAMB_ATT('2337', 'PDO-FR-A0159', 'Coteaux d’Aix-en-Provence')
EU_AIX = EAMB('PDO-FR-A0159', 'Coteaux d’Aix-en-Provence')
INAO_AIX = INAO('produit/coteaux-daix-en-provence-rouge-25294', 'Coteaux d’Aix-en-Provence')

CDC_VAR = EAMB_ATT('5886', 'PDO-FR-A0725', 'Coteaux Varois en Provence')
EU_VAR = EAMB('PDO-FR-A0725', 'Coteaux Varois en Provence')
INAO_VAR = INAO('produit/coteaux-varois-en-provence-rose-24575', 'Coteaux Varois en Provence')

CDC_ROU = EAMB_ATT('6399', 'PDO-FR-A0919', 'Côtes du Roussillon')
EU_ROU = EAMB('PDO-FR-A0919', 'Côtes du Roussillon')

FRANCE7 = {
    'fr-coteaux-bourguignons': {
        'year': None,
        'history': (
            'Coteaux bourguignons is a Burgundy-wide regional AOC spanning from the Yonne to the Beaujolais border, created in 2011 as the modern name for Bourgogne Grand Ordinaire (originally recognised in 1937). It allows both single-varietal wines and blends across Burgundy’s red and white grapes.',
            [(1937, 'Bourgogne Grand Ordinaire / Bourgogne Ordinaire AOC recognised by decree of 31 July 1937'),
             (2011, 'Appellation renamed Coteaux bourguignons (EU PDO-FR-A0931)')],
            [CDC_CBG, INAO_CBG, EU_CBG],
        ),
        'search': ['Coteaux bourguignons', 'Coteaux Bourguignons AOC', 'Bourgogne Grand Ordinaire'],
    },
    'fr-coteaux-champenois': {
        'year': (1974, 'Coteaux champenois AOC recognised in 1974 (INAO product sheet)', INAO_CCH),
        'history': (
            'Coteaux champenois is the appellation for still red, white and rosé wines made within the delimited Champagne vineyard area, continuing Champagne’s pre-sparkling tradition of light still wines. Recognised as an AOC in 1974, it is bottled mainly in small quantities from Pinot Noir, Meunier and Chardonnay.',
            [(1974, 'Coteaux champenois AOC recognised for still wines of Champagne'),
             (1974, 'Protected as an EU Protected Designation of Origin (PDO-FR-A1364)')],
            [CDC_CCH, INAO_CCH, EU_CCH],
        ),
        'search': ['Coteaux champenois', 'Coteaux Champenois AOC', 'Champagne still wine'],
    },
    'fr-cotes-de-bordeaux': {
        'year': (2009, 'Côtes de Bordeaux AOC established in 2009 uniting historic hillside appellations (INAO)', INAO_CDB),
        'history': (
            'Côtes de Bordeaux unites hillside vineyards across 111 Gironde communes overlooking the Garonne, Dordogne and Gironde valleys under five geographical denominations: Blaye, Cadillac, Castillon, Francs and Sainte-Foy. Established in 2009 over appellations first decreed between 1936 and 1967, it focuses on Merlot-led reds alongside dry and sweet whites.',
            [(1936, 'Earliest constituent hillside appellations recognised (Premières Côtes de Blaye 1936, Premières Côtes de Bordeaux 1937)'),
             (2009, 'Côtes de Bordeaux umbrella AOC created uniting the hillside denominations (PDO-FR-A0987)')],
            [INAO_CDB, EU_CDB],
        ),
        'search': ['Cotes de Bordeaux', 'Côtes de Bordeaux', 'Cotes de Bordeaux AOC'],
    },
    'fr-blaye': {
        'year': (1936, 'Blaye AOC recognised by decree of 11 September 1936 (cahier des charges homologated 2011)', CDC_BLA),
        'history': (
            'Blaye is a Right Bank red-only Bordeaux appellation occupying clay-limestone slopes on the northern side of the Gironde estuary opposite the Médoc. Recognised in 1936, it requires higher planting density and lower base yields than the wider Côtes de Bordeaux umbrella, producing structured Merlot-led reds.',
            [(1936, 'Blaye AOC recognised by decree of 11 September 1936'),
             (2011, 'Updated cahier des charges homologated by decree of 2 December 2011 (PDO-FR-A0712)')],
            [CDC_BLA, EU_BLA],
        ),
        'search': ['Blaye', 'Blaye AOC', 'Blaye Bordeaux'],
    },
    'fr-cotes-de-bergerac': {
        'year': None,
        'history': (
            'Côtes de Bergerac covers the same Dordogne communes as Bergerac in South-West France but enforces stricter ripeness and yield rules. Recognised in 1936, it produces deeper, oak-aged Merlot and Cabernet reds alongside off-dry to sweet moelleux whites from Sémillon, Sauvignon Blanc and Muscadelle.',
            [(1936, 'Côtes de Bergerac AOC recognised by decree of 11 September 1936'),
             (2011, 'Updated cahier des charges homologated by decree of 7 October 2011 (PDO-FR-A0191)')],
            [CDC_BER, EU_BER],
        ),
        'search': ['Cotes de Bergerac', 'Côtes de Bergerac', 'Cotes de Bergerac AOC'],
    },
    'fr-floc-de-gascogne': {
        'year': None,
        'history': (
            'Floc de Gascogne is a traditional Gascon vin de liqueur (mistelle) from the Armagnac production zone in Gers, Landes and Lot-et-Garonne, made by blending fresh local grape must with young Armagnac brandy before fermentation. Recognised as an AOC in 1990, it is produced in both white and rosé styles at 16–18% alcohol.',
            [(1990, 'Floc de Gascogne AOC recognised for white and rosé liqueur wines'),
             (1990, 'Protected as an EU Protected Designation of Origin (PDO-FR-A0503)')],
            [INAO_FLO, EU_FLO],
        ),
        'search': ['Floc de Gascogne', 'Floc de Gascogne AOC', 'Gascony mistelle'],
    },
    'fr-bearn': {
        'year': (1975, 'Béarn AOC recognised by decree of 17 October 1975 (EU PDO-FR-A0597)', CDC_BEA),
        'history': (
            'Béarn spans three distinct Pyrenean foothill sectors across Pyrénées-Atlantiques, Gers and Hautes-Pyrénées—centred around Bellocq, Salies-de-Béarn and the borders of Jurançon and Madiran. Recognised as an AOC in 1975, it produces dry reds, rosés and whites built on Tannat, Cabernet Franc, Gros Manseng and Petit Manseng.',
            [(1975, 'Béarn AOC recognised by decree of 17 October 1975'),
             (1975, 'Protected as an EU Protected Designation of Origin (PDO-FR-A0597)')],
            [CDC_BEA, EU_BEA],
        ),
        'search': ['Bearn', 'Béarn', 'Bearn AOC', 'Bearn Bellocq'],
    },
    'fr-gros-plant-du-pays-nantais': {
        'year': (1954, 'Recognised as VDQS in 1954 and promoted to AOC by decree of 16 November 2011 (PDO-FR-A0275)', CDC_GPP),
        'history': (
            'Gros Plant du Pays nantais is the Atlantic-coastal dry white appellation surrounding Nantes in the far west of the Loire Valley, dedicated to Folle Blanche (known locally as Gros Plant). Recognised as a VDQS in 1954 and elevated to AOC in 2011, it yields pale, razor-crisp, saline whites often aged sur lie.',
            [(1954, 'Gros Plant du Pays nantais recognised as VDQS'),
             (2011, 'Promoted to AOC by decree of 16 November 2011 (PDO-FR-A0275)')],
            [CDC_GPP, INAO_GPP, EU_GPP],
        ),
        'search': ['Gros Plant du Pays nantais', 'Gros Plant', 'Folle Blanche Nantes'],
    },
    'fr-muscadet-cotes-de-grandlieu': {
        'year': None,
        'history': (
            'Muscadet Côtes de Grandlieu surrounds the shallow Lac de Grand-Lieu south-west of Nantes near the Atlantic coast, where the lake moderates winter frosts and speeds ripening. Recognised as a sub-regional AOC in 1994, it produces dry 100% Melon de Bourgogne whites with mandatory fine-lees ageing.',
            [(1994, 'Muscadet Côtes de Grandlieu AOC recognised by decree of 29 December 1994'),
             (2025, 'Updated cahier des charges approved by order of 26 November 2025 (PDO-FR-A0496)')],
            [CDC_MCG, EU_MCG],
        ),
        'search': ['Muscadet Cotes de Grandlieu', 'Muscadet Côtes de Grandlieu', 'Grandlieu Muscadet'],
    },
    'fr-fiefs-vendeens': {
        'year': (2011, 'Promoted from VDQS (1965) to AOC by Décret n° 2011-1094 of 9 September 2011', LEG_FVN),
        'history': (
            'Fiefs Vendéens stretches across five coastal and inland terroirs in Vendée south of the Loire estuary—Brem, Mareuil, Pissotte, Chantonnay and Vix—on schist, rhyolite and Jurassic limestone soils. Recognised as a VDQS in 1965 and promoted to AOC in 2011, it makes dry whites, rosés and reds led by Chenin Blanc, Pinot Noir and Négrette.',
            [(1965, 'Fiefs Vendéens recognised as VDQS'),
             (2011, 'Promoted to AOC by Décret n° 2011-1094 of 9 September 2011 (PDO-FR-A0733)')],
            [LEG_FVN, CDC_FVN, EU_FVN],
        ),
        'search': ['Fiefs Vendeens', 'Fiefs Vendéens', 'Fiefs Vendeens AOC'],
    },
    'fr-macon': {
        'year': None,
        'history': (
            'Mâcon is the broad southern Burgundy appellation covering the limestone hills of the Mâconnais between Tournus and the Beaujolais border. Recognised in 1937, it encompasses Mâcon, Mâcon-Villages and 27 named village geographical denominations—dominated by crisp, ripe Chardonnay alongside Gamay and Pinot Noir reds and rosés.',
            [(1937, 'Mâcon AOC recognised by decree of 31 July 1937'),
             (1973, 'Protected as an EU Protected Designation of Origin (PDO-FR-A0649)')],
            [CDC_MAC, EU_MAC],
        ),
        'search': ['Macon', 'Mâcon', 'Macon-Villages', 'Macon AOC'],
    },
    'fr-macvin-du-jura': {
        'year': None,
        'history': (
            'Macvin du Jura is a Jura liqueur wine (mistelle) with roots documented since the 14th century, made by muting unfermented Jura grape must with marc du Jura brandy aged in oak and maturing the blend in wood. Recognised as an AOC on 14 November 1991, it is produced in white, rosé and red styles.',
            [(1991, 'Macvin du Jura AOC recognised by decree of 14 November 1991'),
             (1991, 'Protected as an EU Protected Designation of Origin (PDO-FR-A0192)')],
            [EU_MCV],
        ),
        'search': ['Macvin du Jura', 'Macvin', 'Macvin du Jura AOC'],
    },
    'fr-moselle': {
        'year': (2011, 'Moselle promoted from VDQS (1951) to AOC in 2011 (INAO / EU PDO-FR-A0669)', INAO_MOS),
        'history': (
            'Moselle is France’s north-easternmost Lorraine appellation, planted on south-east-facing limestone-marl hillsides along the Moselle river valley near Metz and Sierck-les-Bains. Recognised as VDQS in 1951 and promoted to AOC in 2011, it specialises in crisp, floral Auxerrois and Pinot Gris whites alongside light Pinot Noir reds and rosés.',
            [(1951, 'Vins de Moselle recognised as VDQS (9 August 1951)'),
             (2011, 'Moselle promoted to AOC (EU PDO-FR-A0669)')],
            [CDC_MOS, INAO_MOS, EU_MOS],
        ),
        'search': ['Moselle', 'Moselle AOC', 'Vins de Moselle France'],
    },
    'fr-cotes-d-auvergne': {
        'year': (2011, 'Côtes d’Auvergne promoted from VDQS (1977) to AOC in 2011 (EU PDO-FR-A0925)', EU_AUV),
        'history': (
            'Côtes d’Auvergne occupies volcanic basalt, peperite and clay-limestone slopes along the Chaîne des Puys and Allier valley around Clermont-Ferrand in the Massif Central. Recognised as VDQS in 1977 and elevated to AOC in 2011, it includes five named cru denominations—Boudes, Chanturgue, Châteaugay, Corent and Madargue—led by Gamay, Pinot Noir and Chardonnay.',
            [(1977, 'Côtes d’Auvergne recognised as VDQS (14 March 1977)'),
             (2011, 'Côtes d’Auvergne promoted to AOC with five local denominations (PDO-FR-A0925)')],
            [EU_AUV],
        ),
        'search': ['Cotes d Auvergne', 'Côtes d’Auvergne', 'Auvergne AOC'],
    },
    'fr-luberon': {
        'year': (1988, 'Luberon AOC recognised in 1988 (originally Côtes du Luberon; INAO)', INAO_LUB),
        'history': (
            'Luberon spans 36 Vaucluse communes on the limestone foothills of the Luberon massif inside the Luberon Regional Natural Park, marking the transition between the southern Rhône and Provence. Recognised as an AOC in 1988, its elevated, alpine-influenced slopes yield bright Grenache-Syrah rosés and reds plus fresh Vermentino and Grenache Blanc whites.',
            [(1988, 'Côtes du Luberon AOC recognised by decree of 26 February 1988'),
             (2009, 'Appellation name shortened to Luberon (EU PDO-FR-A0920)')],
            [CDC_LUB, INAO_LUB, EU_LUB],
        ),
        'search': ['Luberon', 'Luberon AOC', 'Cotes du Luberon'],
    },
    'fr-coteaux-d-aix-en-provence': {
        'year': None,
        'history': (
            'Coteaux d’Aix-en-Provence covers western Provence from the Durance river to the Mediterranean around Aix-en-Provence, buffeted by the dry Mistral wind on stony clay-limestone slopes. Recognised as an AOC on 24 December 1985, it is predominantly a pale dry rosé appellation complemented by structured Mediterranean reds and crisp whites.',
            [(1985, 'Coteaux d’Aix-en-Provence AOC recognised by decree of 24 December 1985'),
             (2011, 'Updated cahier des charges homologated by decree of 11 October 2011 (PDO-FR-A0159)')],
            [CDC_AIX, INAO_AIX, EU_AIX],
        ),
        'search': ['Coteaux d Aix-en-Provence', 'Coteaux d’Aix-en-Provence', 'Aix en Provence AOC'],
    },
    'fr-coteaux-varois-en-provence': {
        'year': None,
        'history': (
            'Coteaux Varois en Provence occupies an elevated, limestone-rimmed amphitheatre in central Var around Brignoles, where cooler continental nights delay harvest relative to coastal Provence. Recognised as an AOC in 1993, it produces vivid dry rosés alongside structured Grenache-Syrah-Mourvèdre reds and aromatic Vermentino whites.',
            [(1993, 'Coteaux Varois AOC recognised in 1993 (renamed Coteaux Varois en Provence in 2005)'),
             (2011, 'Updated cahier des charges homologated by decree of 5 December 2011 (PDO-FR-A0725)')],
            [CDC_VAR, INAO_VAR, EU_VAR],
        ),
        'search': ['Coteaux Varois en Provence', 'Coteaux Varois', 'Varois Provence AOC'],
    },
    'fr-cotes-du-roussillon': {
        'year': None,
        'history': (
            'Côtes du Roussillon spans the sun-drenched Pyrenean amphitheatre of Pyrénées-Orientales bordering Catalonia, cooled by the Tramontane wind across schist, granite, gneiss and alluvial terraces. Recognised as an AOC on 28 March 1977, it makes deeply coloured Mediterranean reds and rosés from Carignan, Grenache, Syrah and Mourvèdre plus dry whites.',
            [(1977, 'Côtes du Roussillon AOC recognised by decree of 28 March 1977'),
             (1977, 'Protected as an EU Protected Designation of Origin (PDO-FR-A0919)')],
            [CDC_ROU, EU_ROU],
        ),
        'search': ['Cotes du Roussillon', 'Côtes du Roussillon', 'Roussillon AOC'],
    },
}

SHORT = {
    'fr-cotes-de-bordeaux': 'Selection of Côtes de Bordeaux estates from the checked official directory.',
    'fr-blaye': 'Selection of Blaye estates from the checked official directory.',
    'fr-macon': 'Selection of Mâcon estates from the checked official directory.',
    'fr-luberon': 'Selection of Luberon estates from the checked official directory.',
    'fr-coteaux-d-aix-en-provence': 'Selection of Coteaux d’Aix-en-Provence estates from the checked official directory.',
}


def apply(rid, x):
    p = f'data/regions/{rid}.json'
    d = load(p)
    summary, milestones, srcs = x['history']
    d['history'] = {'text': summary, 'key_dates': [{'year': y, 'event': e} for y, e in milestones], 'sources': srcs}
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
    for rid, x in FRANCE7.items():
        e = by['region', rid]
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in x['search']) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for rid, x in FRANCE7.items():
        apply(rid, x)
    wines_and_producers()
    search_names()
    print(len(FRANCE7), 'regions')
