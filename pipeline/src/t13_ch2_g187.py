"""Tier 13, Switzerland Pack 2 — All 22 Genève Local AOCs (AOC locale / Geneva AOC Premier cru),
group 187 (31 Dec 2026): +22 curated guides (2,176 curated total; Switzerland 63/95 — all 63
Swiss federal AOCs 100% COMPLETE).

Covers all 22 uncurated Canton of Geneva local AOCs listed on page 3 of the Swiss Federal
Directory of Wine AOCs (Répertoire suisse des appellations d'origine contrôlée, Situation au
1er janvier 2026, OFAG/BLW; Art. 25 Ordonnance sur le vin, RS 916.140) and governed at cantonal
level by the Règlement sur la vigne et les vins de Genève (RVV, rsGE M 2 50.05):
  - Château de Choully, Château de Collex, Château du Crest, Coteau de Bossy,
    Coteau de Bourdigny, Coteau de Chevrens, Coteau de Choulex, Coteau de Choully,
    Coteau de Genthod, Coteau de la vigne blanche, Coteau de Lully, Coteau de Peissy,
    Coteau des Baillets, Coteaux de Dardagny, Coteaux de Peney, Côtes de Landecy,
    Côtes de Russin, Domaine de l'Abbaye, Grand Carraz, La Feuillée,
    Mandement de Jussy, Rougemont.

Sources (official only, accessed 2026-12-31):
  - Répertoire suisse des appellations d'origine contrôlée (AOC), Situation au 1er janvier 2026
    (Art. 25 Ordonnance sur le vin, RS 916.140), Office fédéral de l'agriculture (OFAG/BLW)
  - Wine — Swiss wine legislation and AOC register (Ordonnance sur le vin, RS 916.140),
    Federal Office for Agriculture (FOAG/BLW), Switzerland
  - rsGE M 2 50.05: Règlement sur la vigne et les vins de Genève (RVV),
    Canton de Genève, Recueil systématique genevois (SIL Genève)

Run after t13_ch1_g186.py, before build_curated.py. Safe to run again: idempotent.
"""
import json

import batch11_spain_italy as b11
from batch9_usa import ROOT
from t13_ch1_g186 import ACC_CH, CH_BLW_DIR, CH_BLW_WINE

CH_GE_RVV = {
    'url': 'https://silgeneve.ch/legis/data/rsg_m2_50p05.htm',
    'title': 'rsGE M 2 50.05: Règlement sur la vigne et les vins de Genève (RVV)',
    'publisher': 'Canton de Genève, Recueil systématique genevois (SIL Genève)',
    'accessed': ACC_CH,
    'tier': 'official',
}
SRCS_CH_GE = [CH_BLW_DIR, CH_GE_RVV, CH_BLW_WINE]

CH_GE_RULE_BASE = (
    'Registered in the Swiss Federal Directory of Wine AOCs (OFAG/BLW, 1 January 2026) under '
    'Article 25 of the Federal Wine Ordinance (Ordonnance sur le vin, RS 916.140) as one of '
    'Geneva’s 22 local AOCs (AOC locale), and governed by the Canton of Geneva Règlement sur '
    'la vigne et les vins de Genève (RVV, rsGE M 2 50.05): AOC Premier cru blending (coupage) '
    'is restricted to Geneva wines of the same class and colour (Art. 36B), must sweetening of '
    'still AOC wines and oak chips are prohibited (Arts. 36E–36F), and blind tasting by the '
    'cantonal AOC commission requires a minimum average score of 80/100 on the OIV scale (Arts. 41–42).'
)

CH_GE_GRAPES_TXT = (
    'Authorised Canton of Geneva AOC cultivars under the cantonal RVV (rsGE M 2 50.05) include '
    'whites (Chasselas, Chardonnay, Pinot Blanc, Pinot Gris, Sauvignon Blanc, Aligoté, Viognier) '
    'and reds (Gamay, Pinot Noir, Gamaret, Garanoir, Merlot, Cabernet Sauvignon, Syrah); the '
    'federal AOC directory lists no narrower single-variety rule per local AOC.'
)

# Each entry: (id, local, try_list, aliases)
CH_PACK2 = [
    (
        'ch-chateau-de-choully', 'Château de Choully',
        [
            {'id': 'ch-geneve', 'why': 'Parent Canton of Geneva cantonal AOC'},
            {'id': 'ch-coteau-de-choully', 'why': 'Adjacent Choully Geneva local AOC'},
            {'id': 'ch-coteau-de-peissy', 'why': 'Fellow Mandement Geneva local AOC'},
        ],
        ['Château de Choully', 'Chateau de Choully', 'Château de Choully AOC', 'Château de Choully Premier Cru'],
    ),
    (
        'ch-chateau-de-collex', 'Château de Collex',
        [
            {'id': 'ch-geneve', 'why': 'Parent Canton of Geneva cantonal AOC'},
            {'id': 'ch-coteau-de-bossy', 'why': 'Neighbouring Right Bank Geneva local AOC'},
            {'id': 'ch-coteau-de-genthod', 'why': 'Neighbouring Lake Geneva Right Bank local AOC'},
        ],
        ['Château de Collex', 'Chateau de Collex', 'Château de Collex AOC', 'Coteau de Collex'],
    ),
    (
        'ch-chateau-du-crest', 'Château du Crest',
        [
            {'id': 'ch-geneve', 'why': 'Parent Canton of Geneva cantonal AOC'},
            {'id': 'ch-mandement-de-jussy', 'why': 'Neighbouring Jussy Geneva local AOC'},
            {'id': 'ch-coteau-de-choulex', 'why': 'Neighbouring Entre Arve et Lac Geneva local AOC'},
        ],
        ['Château du Crest', 'Chateau du Crest', 'Château du Crest AOC', 'Château du Crest Premier Cru'],
    ),
    (
        'ch-coteau-de-bossy', 'Coteau de Bossy',
        [
            {'id': 'ch-geneve', 'why': 'Parent Canton of Geneva cantonal AOC'},
            {'id': 'ch-chateau-de-collex', 'why': 'Neighbouring Right Bank Geneva local AOC'},
            {'id': 'ch-coteau-de-genthod', 'why': 'Neighbouring Lake Geneva Right Bank local AOC'},
        ],
        ['Coteau de Bossy', 'Coteau de Bossy AOC', 'Coteau de Bossy Premier Cru'],
    ),
    (
        'ch-coteau-de-bourdigny', 'Coteau de Bourdigny',
        [
            {'id': 'ch-geneve', 'why': 'Parent Canton of Geneva cantonal AOC'},
            {'id': 'ch-coteau-de-choully', 'why': 'Neighbouring Mandement Geneva local AOC'},
            {'id': 'ch-coteau-de-peissy', 'why': 'Neighbouring Mandement Geneva local AOC'},
        ],
        ['Coteau de Bourdigny', 'Coteau de Bourdigny AOC', 'Coteau de Bourdigny Premier Cru'],
    ),
    (
        'ch-coteau-de-chevrens', 'Coteau de Chevrens',
        [
            {'id': 'ch-geneve', 'why': 'Parent Canton of Geneva cantonal AOC'},
            {'id': 'ch-coteau-de-choulex', 'why': 'Neighbouring Entre Arve et Lac Geneva local AOC'},
            {'id': 'ch-mandement-de-jussy', 'why': 'Neighbouring Entre Arve et Lac Geneva local AOC'},
        ],
        ['Coteau de Chevrens', 'Coteau de Chevrens AOC', 'Coteau de Chevrens Premier Cru'],
    ),
    (
        'ch-coteau-de-choulex', 'Coteau de Choulex',
        [
            {'id': 'ch-geneve', 'why': 'Parent Canton of Geneva cantonal AOC'},
            {'id': 'ch-coteau-de-chevrens', 'why': 'Neighbouring Entre Arve et Lac Geneva local AOC'},
            {'id': 'ch-chateau-du-crest', 'why': 'Neighbouring Entre Arve et Lac Geneva local AOC'},
        ],
        ['Coteau de Choulex', 'Coteau de Choulex AOC', 'Coteau de Choulex Premier Cru'],
    ),
    (
        'ch-coteau-de-choully', 'Coteau de Choully',
        [
            {'id': 'ch-geneve', 'why': 'Parent Canton of Geneva cantonal AOC'},
            {'id': 'ch-chateau-de-choully', 'why': 'Adjacent Choully Geneva local AOC'},
            {'id': 'ch-coteau-de-peissy', 'why': 'Neighbouring Mandement Geneva local AOC'},
        ],
        ['Coteau de Choully', 'Coteau de Choully AOC', 'Coteau de Choully Premier Cru'],
    ),
    (
        'ch-coteau-de-genthod', 'Coteau de Genthod',
        [
            {'id': 'ch-geneve', 'why': 'Parent Canton of Geneva cantonal AOC'},
            {'id': 'ch-chateau-de-collex', 'why': 'Neighbouring Right Bank Geneva local AOC'},
            {'id': 'ch-coteau-de-bossy', 'why': 'Neighbouring Right Bank Geneva local AOC'},
        ],
        ['Coteau de Genthod', 'Coteau de Genthod AOC', 'Coteau de Genthod Premier Cru'],
    ),
    (
        'ch-coteau-de-la-vigne-blanche', 'Coteau de la vigne blanche',
        [
            {'id': 'ch-geneve', 'why': 'Parent Canton of Geneva cantonal AOC'},
            {'id': 'ch-coteau-de-chevrens', 'why': 'Neighbouring Entre Arve et Lac Geneva local AOC'},
            {'id': 'ch-coteau-de-choulex', 'why': 'Neighbouring Entre Arve et Lac Geneva local AOC'},
        ],
        ['Coteau de la vigne blanche', 'Coteau de la Vigne Blanche', 'Coteau de la vigne blanche AOC'],
    ),
    (
        'ch-coteau-de-lully', 'Coteau de Lully',
        [
            {'id': 'ch-geneve', 'why': 'Parent Canton of Geneva cantonal AOC'},
            {'id': 'ch-cotes-de-landecy', 'why': 'Neighbouring Entre Arve et Rhône Geneva local AOC'},
            {'id': 'ch-grand-carraz', 'why': 'Fellow Geneva local AOC'},
        ],
        ['Coteau de Lully', 'Coteau de Lully AOC', 'Coteau de Lully Premier Cru'],
    ),
    (
        'ch-coteau-de-peissy', 'Coteau de Peissy',
        [
            {'id': 'ch-geneve', 'why': 'Parent Canton of Geneva cantonal AOC'},
            {'id': 'ch-coteau-de-choully', 'why': 'Neighbouring Mandement Geneva local AOC'},
            {'id': 'ch-coteaux-de-peney', 'why': 'Neighbouring Mandement Geneva local AOC'},
        ],
        ['Coteau de Peissy', 'Coteau de Peissy AOC', 'Coteau de Peissy Premier Cru'],
    ),
    (
        'ch-coteau-des-baillets', 'Coteau des Baillets',
        [
            {'id': 'ch-geneve', 'why': 'Parent Canton of Geneva cantonal AOC'},
            {'id': 'ch-cotes-de-russin', 'why': 'Neighbouring Mandement Geneva local AOC'},
            {'id': 'ch-coteaux-de-dardagny', 'why': 'Neighbouring Mandement Geneva local AOC'},
        ],
        ['Coteau des Baillets', 'Coteau des Baillets AOC', 'Coteau des Baillets Premier Cru'],
    ),
    (
        'ch-coteaux-de-dardagny', 'Coteaux de Dardagny',
        [
            {'id': 'ch-geneve', 'why': 'Parent Canton of Geneva cantonal AOC'},
            {'id': 'ch-cotes-de-russin', 'why': 'Neighbouring Mandement Geneva local AOC'},
            {'id': 'ch-coteau-des-baillets', 'why': 'Neighbouring Mandement Geneva local AOC'},
        ],
        ['Coteaux de Dardagny', 'Coteaux de Dardagny AOC', 'Coteaux de Dardagny Premier Cru'],
    ),
    (
        'ch-coteaux-de-peney', 'Coteaux de Peney',
        [
            {'id': 'ch-geneve', 'why': 'Parent Canton of Geneva cantonal AOC'},
            {'id': 'ch-coteau-de-peissy', 'why': 'Neighbouring Mandement Geneva local AOC'},
            {'id': 'ch-coteau-de-choully', 'why': 'Neighbouring Mandement Geneva local AOC'},
        ],
        ['Coteaux de Peney', 'Coteaux de Peney AOC', 'Coteaux de Peney Premier Cru'],
    ),
    (
        'ch-cotes-de-landecy', 'Côtes de Landecy',
        [
            {'id': 'ch-geneve', 'why': 'Parent Canton of Geneva cantonal AOC'},
            {'id': 'ch-coteau-de-lully', 'why': 'Neighbouring Entre Arve et Rhône Geneva local AOC'},
            {'id': 'ch-grand-carraz', 'why': 'Fellow Geneva local AOC'},
        ],
        ['Côtes de Landecy', 'Cotes de Landecy', 'Côtes de Landecy AOC', 'Cotes de Landecy Premier Cru'],
    ),
    (
        'ch-cotes-de-russin', 'Côtes de Russin',
        [
            {'id': 'ch-geneve', 'why': 'Parent Canton of Geneva cantonal AOC'},
            {'id': 'ch-coteaux-de-dardagny', 'why': 'Neighbouring Mandement Geneva local AOC'},
            {'id': 'ch-coteau-des-baillets', 'why': 'Neighbouring Mandement Geneva local AOC'},
        ],
        ['Côtes de Russin', 'Cotes de Russin', 'Côtes de Russin AOC', 'Cotes de Russin Premier Cru'],
    ),
    (
        'ch-domaine-de-l-abbaye', 'Domaine de l’Abbaye',
        [
            {'id': 'ch-geneve', 'why': 'Parent Canton of Geneva cantonal AOC'},
            {'id': 'ch-mandement-de-jussy', 'why': 'Fellow Entre Arve et Lac Geneva local AOC'},
            {'id': 'ch-chateau-du-crest', 'why': 'Fellow Entre Arve et Lac Geneva local AOC'},
        ],
        ['Domaine de l’Abbaye', "Domaine de l'Abbaye", 'Domaine de l Abbaye', 'Domaine de l’Abbaye AOC'],
    ),
    (
        'ch-grand-carraz', 'Grand Carraz',
        [
            {'id': 'ch-geneve', 'why': 'Parent Canton of Geneva cantonal AOC'},
            {'id': 'ch-coteau-de-lully', 'why': 'Fellow Geneva local AOC'},
            {'id': 'ch-cotes-de-landecy', 'why': 'Fellow Geneva local AOC'},
        ],
        ['Grand Carraz', 'Grand Carraz AOC', 'Grand Carraz Premier Cru'],
    ),
    (
        'ch-la-feuillee', 'La Feuillée',
        [
            {'id': 'ch-geneve', 'why': 'Parent Canton of Geneva cantonal AOC'},
            {'id': 'ch-rougemont', 'why': 'Fellow Geneva local AOC'},
            {'id': 'ch-coteau-de-peissy', 'why': 'Fellow Geneva local AOC'},
        ],
        ['La Feuillée', 'La Feuillee', 'La Feuillée AOC', 'La Feuillee Premier Cru'],
    ),
    (
        'ch-mandement-de-jussy', 'Mandement de Jussy',
        [
            {'id': 'ch-geneve', 'why': 'Parent Canton of Geneva cantonal AOC'},
            {'id': 'ch-chateau-du-crest', 'why': 'Neighbouring Entre Arve et Lac Geneva local AOC'},
            {'id': 'ch-domaine-de-l-abbaye', 'why': 'Fellow Entre Arve et Lac Geneva local AOC'},
        ],
        ['Mandement de Jussy', 'Mandement de Jussy AOC', 'Mandement de Jussy Premier Cru'],
    ),
    (
        'ch-rougemont', 'Rougemont',
        [
            {'id': 'ch-geneve', 'why': 'Parent Canton of Geneva cantonal AOC'},
            {'id': 'ch-la-feuillee', 'why': 'Fellow Geneva local AOC'},
            {'id': 'ch-coteaux-de-dardagny', 'why': 'Fellow Geneva local AOC'},
        ],
        ['Rougemont', 'Rougemont AOC', 'Rougemont Genève', 'Rougemont Premier Cru'],
    ),
]


def apply_regions_and_search():
    sp = ROOT / 'data/web/search.json'
    sj = json.loads(sp.read_text('utf8'))
    by_s = {(x['k'], x['id']): x for x in sj}

    for (rid, local, _trylist, aliases) in CH_PACK2:
        p = ROOT / f'data/regions/{rid}.json'
        d = json.loads(p.read_text('utf8'))
        d['history'] = {
            'text': (
                f'{local} is one of 22 statutory local wine AOCs (AOC locale) in the Canton of Geneva, '
                f'recorded in the Swiss Federal Directory of Wine AOCs (OFAG/BLW, 1 January 2026) under '
                f'Article 25 of the Federal Wine Ordinance (Ordonnance sur le vin, RS 916.140) and '
                f'governed at cantonal level by the Règlement sur la vigne et les vins de Genève '
                f'(RVV, rsGE M 2 50.05).'
            ),
            'key_dates': [
                {'year': 2007, 'event': 'Federal Wine Ordinance (Ordonnance sur le vin, RS 916.140) enacted governing Switzerland’s federal AOC directory'},
                {'year': 2009, 'event': 'Canton of Geneva Règlement sur la vigne et les vins de Genève (RVV, rsGE M 2 50.05) enacted (20 May 2009, in force 28 May 2009)'},
            ],
            'sources': SRCS_CH_GE,
        }
        p.write_text(json.dumps(d, ensure_ascii=False, indent=1), 'utf8')

        if ('region', rid) in by_s:
            se = by_s['region', rid]
            norms = list(se.get('n', []))
            for a in aliases:
                na = b11.norm(a)
                if na not in norms:
                    norms.append(na)
            se['n'] = norms

    sp.write_text(json.dumps(sj, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    apply_regions_and_search()
    print(f'{len(CH_PACK2)} Switzerland Pack 2 Genève local AOC regions updated')
