"""Tier 13, France Médoc blanc AOC creation, group 215 (1 Jan 2027):
+1 curated guide (2,573 -> 2,574 curated total).

Creates `fr-medoc-blanc` (AOC/AOP Médoc blanc, wired parents-first under `fr-medoc`):
a single new white AOC covering the geographic area of the eight red Médoc appellations
(Médoc, Haut-Médoc, Listrac-Médoc, Moulis-en-Médoc, Margaux, Saint-Julien, Pauillac,
and Saint-Estèphe), homologated by Ministerial Order of 31 July 2025 (AGRT2518121A,
published in the Journal officiel on 5 August 2025 and BO Agri n°32 on 7 August 2025),
first vintage 2025.

Sources:
  - Cahier des charges de l'AOC Médoc, order of 31 July 2025 (AGRT2518121A, BO Agri n°32, 7 Aug 2025)
  - INAO fiche produit: Médoc blanc (https://www.inao.gouv.fr/produit/medoc-blanc-24900)
  - Conseil des Vins du Médoc official announcement (16 Dec 2026)
  - Conseil Interprofessionnel du Vin de Bordeaux (bordeaux.com) serving/food guidance

Run before build_curated.py. Safe to run again: idempotent.
"""
import json

from batch9_usa import ROOT
import batch11_spain_italy as b11

ACC = '2027-01-01'

CDC_URL = 'https://info.agriculture.gouv.fr/boagri/document_administratif-215c7e43-3794-4aea-b062-4ed370573b8c/telechargement'
INAO_URL = 'https://www.inao.gouv.fr/produit/medoc-blanc-24900'
CVM_URL = 'https://www.medoc-bordeaux.com/medoc-blanc-nouvelle-aoc/'
BDX_SERVE_URL = 'https://www.bordeaux.com/en/wine-tasting-basics/serve/'
BDX_STYLE_URL = 'https://www.bordeaux.com/en/wine-styles/'

SRC_CDC = {
    'url': CDC_URL,
    'title': 'Cahier des charges de l’AOC « Médoc », arrêté du 31 juillet 2025 (AGRT2518121A, BO Agri n°32 du 7 août 2025)',
    'publisher': 'Ministère de l’agriculture, Bulletin officiel (INAO cahier des charges)',
    'accessed': ACC,
    'tier': 'official',
}
SRC_INAO = {
    'url': INAO_URL,
    'title': 'Médoc blanc — fiche produit (AGRT2518121A)',
    'publisher': 'Institut national de l’origine et de la qualité (INAO)',
    'accessed': ACC,
    'tier': 'official',
}
SRC_CVM = {
    'url': CVM_URL,
    'title': 'Médoc blanc : la nouvelle AOC des vins blancs du Médoc',
    'publisher': 'Conseil des Vins du Médoc (ODG Médoc, Haut-Médoc et Listrac-Médoc)',
    'accessed': ACC,
    'tier': 'official',
}
SRC_BDX_SERVE = {
    'url': BDX_SERVE_URL,
    'title': 'How to serve wine: tips and best practices',
    'publisher': 'Conseil Interprofessionnel du Vin de Bordeaux (bordeaux.com)',
    'accessed': ACC,
    'tier': 'official',
}
SRC_BDX_STYLE = {
    'url': BDX_STYLE_URL,
    'title': 'Bordeaux wine styles',
    'publisher': 'Conseil Interprofessionnel du Vin de Bordeaux (bordeaux.com)',
    'accessed': ACC,
    'tier': 'official',
}

WHITE_GRAPES = [
    'alvarinho',
    'liliorila',
    'muscadelle',
    'sauvignon-blanc',
    'sauvignon-gris',
    'semillon',
    'souvignier-gris',
]

MEDOC_BLANC_CURATED = {
    'id': 'fr-medoc-blanc',
    'kind': 'typical',
    'checked': ACC,
    'wine': 'Médoc blanc',
    'colour': 'White',
    'grape': 'Sauvignon Blanc, Sémillon, Sauvignon Gris',
    'say': [
        {
            'text': 'Médoc blanc',
            'ipa': '/medɔk blɑ̃/',
            'easy': 'may-DOCK blahn',
            'src': [
                {
                    'url': 'https://en.wikipedia.org/wiki/M%C3%A9doc_AOC',
                    'title': 'Médoc AOC (pronunciation)',
                    'publisher': 'Wikipedia (CC BY-SA 4.0)',
                    'accessed': ACC,
                    'tier': 'reliable',
                }
            ],
        }
    ],
    'taste': {
        'text': (
            'Golden, fresh, tense, and mineral dry white with exotic fruit, citrus, acacia, and apricot notes, '
            'and a long finish.'
        ),
        'src': [SRC_CDC, SRC_CVM],
    },
    'style': {
        'text': (
            'Dry still white wine established under the AOC Médoc cahier des charges (order of 31 July 2025; '
            'first vintage 2025). Wines are aged at least until 31 March of the year after harvest, with at least '
            '30% of the volume aged in wood for three months or more (not for overt oak flavour, but for lees '
            'contact and roundness), and sold from 15 April. Limits: minimum 11.0% vol. natural alcohol '
            '(maximum 13.0% vol. total alcohol if enriched), maximum 4 g/L fermentable sugar, minimum 5,000 '
            'vines/ha, base yield 55 hl/ha (ceiling 65 hl/ha).'
        ),
        'src': [SRC_CDC, SRC_CVM],
    },
    'grapes': {
        'text': (
            'Bordeaux white varieties: Sauvignon Blanc, Sémillon, Sauvignon Gris, and Muscadelle, plus '
            'climate-adaptation varieties (Alvarinho, Liliorila, Souvignier Gris) permitted in small shares under '
            'the 31 July 2025 cahier des charges. In the inaugural 2025 plantings reported by the Conseil des Vins '
            'du Médoc, Sauvignon Blanc accounts for 66%, Sémillon 24%, Sauvignon Gris 8%, and Muscadelle 2%.'
        ),
        'src': [SRC_CDC, SRC_CVM],
    },
    'levels': {
        'text': (
            'A single white AOC/AOP (Médoc blanc) covering the delimited area of all eight red Médoc '
            'appellations — Médoc, Haut-Médoc, Listrac-Médoc, Moulis-en-Médoc, Margaux, Saint-Julien, Pauillac, '
            'and Saint-Estèphe. Homologated by Ministerial Order of 31 July 2025 (AGRT2518121A, published 5 '
            'August 2025; first vintage 2025). Base yield 55 hl/ha (ceiling 65 hl/ha); at least 30% wood-aged '
            'for 3+ months, aged until 31 March after harvest, released from 15 April.'
        ),
        'src': [SRC_CDC, SRC_INAO, SRC_CVM],
    },
    'area': {
        'text': (
            'The delimited area of the eight red Médoc appellations on the left bank of the Gironde north of '
            'Bordeaux (from the Jalle de Blanquefort toward the Pointe de Grave, 50 communes), planted mainly on '
            'cool clay-limestone soils with some gravel parcels under Atlantic and estuarine influence. Inaugural '
            '2025 vintage: 63 hectares claimed across 28 estates (about 200,000 bottles).'
        ),
        'src': [SRC_CDC, SRC_CVM],
    },
    'temp': {
        'text': 'General guide for Bordeaux wine: dry whites at 8–12 °C.',
        'src': [SRC_BDX_SERVE],
        'general': True,
    },
    'glass': {
        'text': 'General guide for Bordeaux wine: for dry whites, a slimmer glass with a gentle curve.',
        'src': [SRC_BDX_SERVE],
        'general': True,
    },
    'decant': {
        'text': (
            'General guide for Bordeaux wine: a young wine can be decanted briefly if closed; fragile older '
            'bottles are best left in the bottle.'
        ),
        'src': [SRC_BDX_SERVE],
        'general': True,
    },
    'age': {
        'text': 'White Médoc can age for up to 10 years, per the 31 July 2025 cahier des charges.',
        'src': [SRC_CDC],
    },
    'food': {
        'text': 'General guide for Bordeaux wine: dry whites go with seafood, grilled fish, poultry and risotto.',
        'src': [SRC_BDX_STYLE],
        'general': True,
    },
    'foods': ['poultry', 'seafood'],
    'try': [
        {'id': 'fr-medoc', 'why': 'Parent AOC Médoc covering the Médoc peninsula'},
        {'id': 'fr-pessac-leognan', 'why': 'Classic Left Bank barrel-aged Bordeaux dry white'},
        {'id': 'fr-graves', 'why': 'Historic Bordeaux dry white appellation south of the city'},
    ],
    'producers': {
        'tiers': [],
        'note': (
            'The Conseil des Vins du Médoc reports 28 estates claiming the inaugural 2025 vintage across all '
            'tiers of the peninsula; no separate official producer ranking exists for Médoc blanc.'
        ),
    },
}


def make_medoc_blanc():
    # 1. Read parent fr-medoc to inherit verified official geographic bounds & boundary file
    parent_p = ROOT / 'data/regions/fr-medoc.json'
    parent = json.loads(parent_p.read_text('utf8'))

    # Wire parent -> child
    parent['children'] = sorted(set(parent.get('children', [])) | {'fr-medoc-blanc'})
    parent_p.write_text(json.dumps(parent, ensure_ascii=False, indent=1), 'utf8')

    # 2. Write data/regions/fr-medoc-blanc.json
    reg = {
        'id': 'fr-medoc-blanc',
        'name': {
            'local': 'Médoc blanc',
            'en': None,
            'alt': ['AOC Médoc blanc', 'AOP Médoc blanc'],
        },
        'country': 'FR',
        'parent': 'fr-medoc',
        'children': [],
        'classification': {
            'scheme': 'EU PDO/PGI (Reg. (EU) 2024/1143 & 1308/2013)',
            'level': 'AOC/AOP',
            'eu_type': 'PDO',
            'register_id': 'PDO-FR-A0730',
            'status': 'registered',
            'year_created': {
                'value': 2025,
                'unit': 'year',
                'sources': [SRC_CDC, SRC_INAO, SRC_CVM],
                'note': (
                    'Homologated by Ministerial Order of 31 July 2025 (AGRT2518121A, published in the '
                    'Journal officiel on 5 August 2025 and BO Agri n°32 on 7 August 2025); first vintage 2025.'
                ),
            },
            'governing_body': 'ODG Médoc, Haut-Médoc et Listrac-Médoc / Conseil des Vins du Médoc',
            'status_note': (
                'Single white AOC/AOP covering the geographic area of the eight red Médoc appellations '
                '(Médoc, Haut-Médoc, Listrac-Médoc, Moulis-en-Médoc, Margaux, Saint-Julien, Pauillac, Saint-Estèphe).'
            ),
            'spec_version': {
                'text': 'Cahier des charges de l’AOC Médoc, order of 31 July 2025 (AGRT2518121A)',
                'year': 2025,
                'sources': [SRC_CDC, SRC_INAO],
                'note': 'Published in the Bulletin officiel of the French Ministry of Agriculture (BO n°32, 7 August 2025).',
            },
        },
        'identity_sources': [SRC_CDC, SRC_INAO, SRC_CVM],
        'completeness': 'curated',
        'location': {
            'boundary_file': parent['location']['boundary_file'],
            'boundary_source_tier': parent['location']['boundary_source_tier'],
            'approx': False,
            'resolution': parent['location'].get('resolution', 'parcel'),
            'centroid': parent['location']['centroid'],
            'bbox': parent['location']['bbox'],
            'sources': parent['location']['sources'],
            'boundary_note': (
                'Covers the official delimited area of the eight red Médoc appellations on the Médoc peninsula '
                '(INAO parcel delimitation shared with AOC Médoc).'
            ),
        },
        'grapes': {
            'permitted': list(WHITE_GRAPES),
            'unresolved': [],
            'note': (
                'Bordeaux white varieties (Sauvignon Blanc, Sémillon, Sauvignon Gris, Muscadelle) plus '
                'climate-adaptation varieties permitted under the 31 July 2025 cahier des charges.'
            ),
            'sources': [SRC_CDC, SRC_CVM],
        },
        'styles': {
            'eu_categories': ['Wine'],
            'rules': {
                'max_yield_hl_ha': 65.0,
                'min_planting_density_vines_ha': 5000.0,
                'yields': [
                    {
                        'wine': 'Blanc',
                        'wine_en': 'Dry white wine',
                        'base_hl_ha': 55.0,
                        'ceiling_hl_ha': 65.0,
                    }
                ],
                'yields_source': SRC_CDC,
                'min_alcohol_pct': 11.0,
                'ageing': [
                    {
                        'term': 'Médoc blanc',
                        'rule': (
                            'Aged until 31 March of the year after the harvest, at least 30% of the volume '
                            'in wood for three months or more, and sold from 15 April'
                        ),
                    }
                ],
                'note': (
                    'Dry still white wine. Minimum 5,000 vines/ha; base yield 55 hl/ha (ceiling 65 hl/ha). '
                    'Minimum 11.0% vol. natural alcohol; maximum 13.0% vol. total alcohol if enriched; '
                    'maximum 4 g/L fermentable sugar, 18 meq/L volatile acidity, and 180 mg/L total SO₂.'
                ),
            },
            'sources': [SRC_CDC, SRC_CVM],
        },
        'official_texts': {
            'wine': {
                'text': (
                    'Médoc blanc covers dry still white wines across the area of the eight red Médoc '
                    'appellations. Natural alcohol is at least 11.0% vol.; if the must is enriched, total '
                    'alcohol is at most 13.0% vol. Fermentable sugar (glucose and fructose) is at most 4 g/L, '
                    'volatile acidity at most 18 meq/L, and total sulphur dioxide at most 180 mg/L.\n\n'
                    'Wines are aged at least until 31 March of the year after the harvest, with at least 30% '
                    'of the volume aged in wood for three months or more, and released for sale from 15 April. '
                    'They are golden, fresh, and mineral, with exotic fruit, citrus, acacia, and apricot notes, '
                    'a long finish, and ageing potential of up to 10 years.'
                ),
                'lang': 'fr',
                'machine_translated': False,
                'sources': [SRC_CDC, SRC_CVM],
            },
        },
        'gaps': {
            'items': [],
            'checks': [],
            'checked': ACC,
        },
        'history': {
            'text': (
                'White wine has been produced in the Médoc since at least the early 18th century (reaching '
                '16,000 hl in 1929 before declining to 1,800 hl in 1969), historically sold under regional '
                'Bordeaux Blanc. Following an ODG initiative begun in 2018 and filed with INAO in December '
                '2023, Médoc blanc was homologated as a single white AOC covering all eight red Médoc '
                'appellations by Ministerial Order of 31 July 2025 (published 5 August 2025), with its '
                'inaugural harvest in 2025 (63 ha across 28 estates, roughly 200,000 bottles).'
            ),
            'key_dates': [
                {'year': 2018, 'event': 'Médoc growers initiate the AOC Médoc blanc dossier with the ODG'},
                {'year': 2023, 'event': 'Cahier des charges dossier filed with INAO (December)'},
                {'year': 2025, 'event': 'Homologated by Ministerial Order of 31 July 2025 (AGRT2518121A, published 5 August 2025); first vintage harvested'},
            ],
            'sources': [SRC_CDC, SRC_INAO, SRC_CVM],
        },
    }
    (ROOT / 'data/regions/fr-medoc-blanc.json').write_text(
        json.dumps(reg, ensure_ascii=False, indent=1), 'utf8'
    )

    # 3. Update data/web/regions.json
    rp = ROOT / 'data/web/regions.json'
    rj = json.loads(rp.read_text('utf8'))
    by_r = {x['id']: x for x in rj}
    pe = by_r['fr-medoc']
    pe['kids'] = sorted(set(pe.get('kids', [])) | {'fr-medoc-blanc'})

    entry = {
        'id': 'fr-medoc-blanc',
        'local': 'Médoc blanc',
        'en': None,
        'tr': None,
        'alt': ['AOC Médoc blanc', 'AOP Médoc blanc'],
        'c': 'FR',
        'lvl': 'AOC/AOP',
        'eu': 'PDO',
        'st': 'registered',
        'parent': 'fr-medoc',
        'kids': [],
        'xy': pe['xy'],
        'bbox': pe['bbox'],
        'bsrc': 'official',
        'tile': None,
        'in': pe.get('in'),
        'bs': pe.get('bs', ['aquitaine']),
        'rk': 599,
    }
    if 'fr-medoc-blanc' in by_r:
        rj[rj.index(by_r['fr-medoc-blanc'])] = entry
    else:
        rj.append(entry)
    rj.sort(key=lambda x: x['id'])
    rp.write_text(json.dumps(rj, ensure_ascii=False, separators=(',', ':')), 'utf8')

    # 4. Update data/web/search.json
    sp = ROOT / 'data/web/search.json'
    sj = json.loads(sp.read_text('utf8'))
    by_s = {(x['k'], x['id']): x for x in sj}
    # Remove 'medoc blanc' from fr-medoc's aliases so search resolves directly to fr-medoc-blanc
    if ('region', 'fr-medoc') in by_s:
        m_se = by_s['region', 'fr-medoc']
        m_se['n'] = [a for a in m_se.get('n', []) if a != 'medoc blanc']
    se = {
        'k': 'region',
        'id': 'fr-medoc-blanc',
        't': 'Médoc blanc',
        's': 'AOC/AOP · France',
        'n': list(dict.fromkeys(b11.norm(a) for a in ['Médoc blanc', 'Medoc blanc', 'AOC Médoc blanc', 'AOP Médoc blanc'])),
    }
    if ('region', 'fr-medoc-blanc') in by_s:
        sj[sj.index(by_s['region', 'fr-medoc-blanc'])] = se
    else:
        sj.append(se)
    sp.write_text(json.dumps(sj, ensure_ascii=False, separators=(',', ':')), 'utf8')

    # 5. Update data/web/facets.json
    fp = ROOT / 'data/web/facets.json'
    fj = json.loads(fp.read_text('utf8'))
    pf = fj.get('fr-medoc', {})
    f_entry = {
        'lvl': 'AOC/AOP',
        'w': 'old',
        'g': list(WHITE_GRAPES),
        'sk': ['grey/pink', 'white'],
        'cat': ['Wine'],
    }
    for k in ('gdd', 'hi', 'gst', 'rain', 'kop', 'alt', 'alt_src', 'slope', 'soil'):
        if k in pf:
            f_entry[k] = pf[k]
    fj['fr-medoc-blanc'] = f_entry
    fp.write_text(json.dumps(fj, ensure_ascii=False, separators=(',', ':')), 'utf8')

    # 6. Wire fr-medoc-blanc into data/grapes/*.json and data/web/grapes.json
    for gid in WHITE_GRAPES:
        gp = ROOT / f'data/grapes/{gid}.json'
        if gp.exists():
            gd = json.loads(gp.read_text('utf8'))
            regs = gd.get('regions', [])
            if 'fr-medoc-blanc' not in regs:
                gd['regions'] = sorted(set(regs) | {'fr-medoc-blanc'})
                gp.write_text(json.dumps(gd, ensure_ascii=False, indent=1), 'utf8')

    wgp = ROOT / 'data/web/grapes.json'
    if wgp.exists():
        wg = json.loads(wgp.read_text('utf8'))
        changed = False
        for gid in WHITE_GRAPES:
            gp = ROOT / f'data/grapes/{gid}.json'
            if gp.exists() and gid in wg and isinstance(wg[gid], list) and len(wg[gid]) >= 3:
                cnt = len(json.loads(gp.read_text('utf8')).get('regions', []))
                if wg[gid][2] != cnt:
                    wg[gid][2] = cnt
                    changed = True
        if changed:
            wgp.write_text(json.dumps(wg, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    make_medoc_blanc()
    print('fr-medoc-blanc created and wired under fr-medoc')
