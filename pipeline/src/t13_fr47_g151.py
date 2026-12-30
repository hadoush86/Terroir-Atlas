"""Tier 13, France DGC Pack 50 (Côtes de Bordeaux), group 151 (29 Dec 2026): 4 DGCs (1,737 curated total).

Parent: fr-cotes-de-bordeaux (curated; left untouched to avoid unintended drift).
Curates all 4 mapped official geographic denominations (4 of 5 official DGCs in cahier II; Sainte-Foy has no
fr-cotes-de-bordeaux-sainte-foy region entry and is flagged missing/duplicate against former fr-sainte-foy-bordeaux;
separate AOC Côtes de Bordeaux-Saint-Macaire is not a DGC of this appellation): Blaye, Cadillac, Castillon, Francs.
Cahier homologated by arrêté of 4 June 2026 (AGRT2605255A, JORF 7 June 2026, BO Agri 11 June 2026; PDO-FR-A0987).
Red yield-ceiling (rendement butoir) numeral was not legible in the PDF text extraction read, so it is omitted.
Bare 'blaye' and 'cadillac' aliases skipped to avoid collisions with separate AOCs fr-blaye and fr-cadillac.
Run after t13_fr46_g150.py, before build_curated.py. Safe to run again: every value is set, not appended.
All BO Agri / Légifrance records cited here were read on 28 December 2026.
"""
import json

import batch11_spain_italy as b11
from batch9_usa import ROOT, load

ACC = "2026-12-28"
S = lambda u, t, p, tier="official": {"url": u, "title": t, "publisher": p, "accessed": ACC, "tier": tier}

CDC_CDB = S(
    "https://info.agriculture.gouv.fr/boagri/document_administratif-93c9cf03-448c-4a5e-88aa-60456dd707e6/telechargement",
    "Cahier des charges de l’AOC « Côtes de Bordeaux » (arrêté du 4 juin 2026, AGRT2605255A, JORF 7 juin 2026, BO Agri 11 juin 2026)",
    "Ministère de l’Agriculture (BO Agri) / INAO",
)
JO_CDB_2026 = S(
    "https://www.legifrance.gouv.fr/jorf/jo/2026/06/07/0132",
    "JORF n°0132 du 7 juin 2026 (arrêté du 4 juin 2026 homologuant le cahier des charges « Côtes de Bordeaux »)",
    "Légifrance / Journal officiel",
)

RED_IDS = ['merlot-noir', 'cabernet-sauvignon', 'cabernet-franc', 'cot', 'carmenere', 'verdot-petit']
WHITE_IDS = ['sauvignon-blanc', 'sauvignon-gris', 'semillon', 'muscadelle', 'colombard', 'trebbiano-toscano']

RED_GRAPES_TXT = (
    'Red (cahier V.1a, V.2a, IX.1b): principals Cabernet Sauvignon N, Cabernet Franc N, Cot N (Malbec) and '
    'Merlot N; accessories Carmenère N (<10% of holding) and Petit Verdot N (≤15%). In red blends Cot N must '
    'be blended with another principal variety and accessories together ≤15% of the blend.'
)
WHITE_GRAPES_TXT = (
    'White (cahier V.1b, V.2b): principals Sauvignon B, Sauvignon Gris G, Sémillon B and Muscadelle B; '
    'accessories Colombard B and Ugni Blanc B (together ≤15% of holding).'
)

# (region_id, dgc_name, local_name, colour, permitted_ids, grape_short, grapes_txt, style_txt, levels_txt,
#  communes_txt, taste_txt, age_dict, foods, former_year, former_event, hist_extra, aliases)
DGCS = [
    (
        'fr-cotes-de-bordeaux-blaye',
        'Blaye',
        'Côtes de Bordeaux Blaye',
        'Red and white',
        RED_IDS + WHITE_IDS,
        'Merlot, Cabernet Sauvignon, Sauvignon Blanc',
        f'{RED_GRAPES_TXT} {WHITE_GRAPES_TXT}',
        (
            'Still red and still dry white only (cahier III; no moelleux or liquoreux Blaye). Malolactic '
            'fermentation compulsory on reds (malic acid ≤0.3 g/l); dry white fermentable sugar ≤4 g/l. '
            'Distinct from separate AOC Blaye (fr-blaye).'
        ),
        (
            'Côtes de Bordeaux DGC (parent AOC recognised 29 October 2009; cahier arrêté 4 June 2026, '
            'AGRT2605255A, JORF 7 June 2026, BO Agri 11 June 2026): density ≥4,500 vines/ha; max pruning '
            '12 buds/vine (DGC red). DGC red: yield 52 hl/ha (base 55; the red yield ceiling is not available: '
            'the table in the official document could not be read with certainty), parcel load ≤8,500 kg/ha / 15 bunches per vine, must sugar ≥198 g/l Merlot / ≥189 g/l '
            'others (≥11.5% natural), max alcohol after enrichment 13.5%, élevage at least until 15 March of '
            'year after harvest, release from 31 March. Dry white: yield 62 hl/ha (ceiling 72), parcel load '
            '≤9,500 kg/ha, sugar ≥178 g/l Sauvignon/Sauvignon Gris / ≥170 g/l others (≥10.5% natural), max '
            'alcohol after enrichment 13.0%, release under rural code D.645-17.'
        ),
        '41 communes in Gironde (cahier IV.1b, 2025 Official Geographic Code), incl. Blaye, Braud-et-Saint-Louis, Saint-Ciers-sur-Gironde and Val-de-Livenne (parcel approvals 1991, 1992, 2013, 2017 and 12 February 2026).',
        'Cahier X.2 describes Blaye reds as elegant and refined with deep intense colour, fruit, fine bouquet and good ageing aptitude; dry whites most often show broom, citrus and yellow-fruit aromas.',
        {'na': 'Not available: cahier X.2 notes good ageing aptitude for Blaye reds without stating years (minimum red élevage until 15 March is not a keeping duration).'},
        ['meat', 'seafood', 'cheese'],
        1936,
        'Former Premières Côtes de Blaye AOC recognised (11 September 1936)',
        'Former Premières Côtes de Blaye AOC (11 September 1936).',
        ['Côtes de Bordeaux Blaye', 'Blaye Côtes de Bordeaux'],
    ),
    (
        'fr-cotes-de-bordeaux-cadillac',
        'Cadillac',
        'Côtes de Bordeaux Cadillac',
        'Red',
        RED_IDS,
        'Merlot, Cabernet Sauvignon, Cabernet Franc',
        f'Still red only (cahier III; no white under this DGC). {RED_GRAPES_TXT}',
        (
            'Still red only (cahier III; malolactic fermentation compulsory, malic acid ≤0.3 g/l). '
            'Distinct from separate sweet-white AOC Cadillac (fr-cadillac).'
        ),
        (
            'Côtes de Bordeaux DGC (parent AOC recognised 29 October 2009; cahier arrêté 4 June 2026, '
            'AGRT2605255A, JORF 7 June 2026, BO Agri 11 June 2026): density ≥4,500 vines/ha; max pruning '
            '12 buds/vine. DGC red: yield 52 hl/ha (base 55; the yield ceiling for Cadillac red is not available: '
            'the table in the official document could not be read with certainty), '
            'parcel load ≤8,500 kg/ha / 15 bunches per vine, must sugar ≥198 g/l Merlot / ≥189 g/l others '
            '(≥11.5% natural), max alcohol after enrichment 13.5%, élevage at least until 15 March of year '
            'after harvest, release from 31 March.'
        ),
        '39 communes in Gironde (cahier IV.1c, 2025 Official Geographic Code), incl. Cadillac-sur-Garonne, Langoiran, Loupiac and Sainte-Croix-du-Mont (transitional parcels to 2030 harvest, XI.1a).',
        'Cahier X.2 describes a sustained, almost black robe, great aromatic finesse and a round structured palate, drinkable young on the fruit or aged as the structure softens.',
        {'text': 'Cahier X.2 character statement: can be drunk young on the fruit, or aged between 4 and 10 years or more as the structure softens (minimum élevage until 15 March is separate).', 'src': [CDC_CDB]},
        ['meat', 'poultry', 'cheese'],
        1937,
        'Former Premières Côtes de Bordeaux AOC recognised (31 July 1937; updated 10 August 1973)',
        'Former Premières Côtes de Bordeaux AOC (31 July 1937, 10 August 1973).',
        ['Côtes de Bordeaux Cadillac', 'Cadillac Côtes de Bordeaux'],
    ),
    (
        'fr-cotes-de-bordeaux-castillon',
        'Castillon',
        'Côtes de Bordeaux Castillon',
        'Red',
        RED_IDS,
        'Merlot, Cabernet Franc, Cabernet Sauvignon',
        f'Still red only (cahier III; white Castillon discontinued per X.1b). {RED_GRAPES_TXT}',
        (
            'Still red only (cahier III; no white Castillon DGC; malolactic fermentation compulsory, '
            'malic acid ≤0.3 g/l).'
        ),
        (
            'Côtes de Bordeaux DGC (parent AOC recognised 29 October 2009; cahier arrêté 4 June 2026, '
            'AGRT2605255A, JORF 7 June 2026, BO Agri 11 June 2026): density ≥5,000 vines/ha (higher than '
            '4,500 elsewhere; lower-density transitional parcels to 2030 harvest, XI.2b–c,e); max pruning '
            '12 buds/vine. DGC red: yield 52 hl/ha (base 55; the red yield ceiling is not available: '
            'the table in the official document could not be read with certainty), '
            'parcel load ≤8,500 kg/ha / 15 bunches per vine, must sugar ≥198 g/l Merlot / ≥189 g/l others '
            '(≥11.5% natural), max alcohol after enrichment 13.5%, élevage at least until 15 March of year '
            'after harvest, release from 31 March.'
        ),
        '9 communes or parts in Gironde (cahier IV.1d): Belvès-de-Castillon, Castillon-la-Bataille, Gardegan-et-Tourtirac, Les Salles-de-Castillon, Puisseguin (Monbadon part only), Sainte-Colombe, Saint-Genès-de-Castillon, Saint-Magne-de-Castillon and Saint-Philippe-d’Aiguille.',
        'Cahier X.2 describes a dark ruby colour, concentrated deep bouquet (often prune, leather, game, sometimes fresh undergrowth and ripe small red fruit), and a fruity, well-structured, powerful palate with great ageing aptitude.',
        {'na': 'Not available: cahier X.2 notes great ageing aptitude for Castillon without stating years (minimum red élevage until 15 March is not a keeping duration).'},
        ['meat', 'poultry', 'cheese'],
        1955,
        'Former Bordeaux-Côtes de Castillon AOC recognised (15 July 1955; Côtes de Castillon 9 February 1989)',
        'Former Bordeaux-Côtes de Castillon AOC (15 July 1955), renamed Côtes de Castillon (9 February 1989).',
        ['Côtes de Bordeaux Castillon', 'Castillon Côtes de Bordeaux', 'Castillon'],
    ),
    (
        'fr-cotes-de-bordeaux-francs',
        'Francs',
        'Côtes de Bordeaux Francs',
        'Red and white',
        RED_IDS + WHITE_IDS,
        'Merlot, Cabernet Franc, Sauvignon Blanc',
        f'{RED_GRAPES_TXT} {WHITE_GRAPES_TXT}',
        (
            'Still red, still dry white and still sweet white « liquoreux » (cahier III; no moelleux Francs — '
            'moelleux is Sainte-Foy only). Reds: malolactic fermentation compulsory (malic acid ≤0.3 g/l). '
            'Dry white: fermentable sugar ≤4 g/l. Liquoreux: noble rot and/or passerillage, hand-picked in '
            'successive passes, fermentable sugar >51 g/l, no enrichment.'
        ),
        (
            'Côtes de Bordeaux DGC (parent AOC recognised 29 October 2009; cahier arrêté 4 June 2026, '
            'AGRT2605255A, JORF 7 June 2026, BO Agri 11 June 2026): density ≥4,500 vines/ha; max pruning '
            '12 buds/vine (DGC red). DGC red: yield 52 hl/ha (base 55; the red yield ceiling is not available: '
            'the table in the official document could not be read with certainty), load ≤8,500 kg/ha / 15 bunches, sugar ≥198 g/l Merlot / ≥189 g/l others (≥11.5% '
            'natural), max alcohol 13.5%, élevage until 15 March / release 31 March. Dry white: yield 62 hl/ha '
            '(ceiling 72), load ≤9,500 kg/ha, sugar ≥178 g/l Sauvignon/Sauvignon Gris / ≥170 g/l others '
            '(≥10.5% natural), max alcohol 13.0%, release D.645-17. Liquoreux: yield 37 hl/ha (ceiling 40), '
            'load ≤8,000 kg/ha, sugar ≥238 g/l, ≥14.5% natural / ≥12.0% acquired, no enrichment, élevage '
            'until 15 March / release 31 March.'
        ),
        '3 communes in Gironde (cahier IV.1e): Francs, Saint-Cibard and Tayac (parcel approvals 3 June 1983 / 9 June 2015).',
        'Cahier X.2 describes rich-coloured, full-bodied reds with roundness; lively dry whites evolving with fat and elegance; and residual-sugar whites often showing honey and citrus.',
        {'na': 'Not available: no checked source states how many years Francs keeps (minimum red/liquoreux élevage until 15 March is not a keeping duration).'},
        ['meat', 'seafood', 'dessert'],
        1967,
        'Former Bordeaux-Côtes de Francs AOC recognised (26 May 1967)',
        'Former Bordeaux-Côtes de Francs AOC (26 May 1967).',
        ['Côtes de Bordeaux Francs', 'Francs Côtes de Bordeaux', 'Francs'],
    ),
]


def apply_dgc(rid, dgc, local_name, _col, permitted_ids, _gs, grapes_txt, _st, _lv, _ct, _tt, _age, _foods,
              former_year, former_event, hist_extra, _aliases):
    p = f'data/regions/{rid}.json'
    d = load(p)
    srcs = [CDC_CDB, JO_CDB_2026]
    d['classification']['year_created'] = {
        'value': 2009,
        'unit': 'year',
        'note': (
            f'AOC Côtes de Bordeaux recognised by decree of 29 October 2009 (cahier I; X.1b also cites '
            f'homologation decree of 31 October 2009). {hist_extra} Current cahier homologated by arrêté '
            'of 4 June 2026 (JORF 7 June 2026, BO Agri 11 June 2026).'
        ),
        'sources': srcs,
    }
    d['grapes']['permitted'] = permitted_ids
    d['grapes']['note'] = grapes_txt
    d['grapes']['sources'] = srcs
    d['history'] = {
        'text': (
            f'{dgc} is one of 5 official geographic denominations (DGCs) of AOC Côtes de Bordeaux (cahier II; '
            f'this atlas has pages for 4 of the 5, not for Côtes de Bordeaux Sainte-Foy). {hist_extra} United into AOC Côtes de '
            'Bordeaux by decree of 29 October 2009 (cahier homologated by arrêté of 4 June 2026, JORF '
            '7 June 2026, BO Agri 11 June 2026).'
        ),
        'key_dates': [
            {'year': former_year, 'event': former_event},
            {'year': 2009, 'event': 'AOC Côtes de Bordeaux recognised (decree of 29 October 2009)'},
            {'year': 2026, 'event': 'Current cahier homologated (arrêté of 4 June 2026, JORF 7 June 2026)'},
        ],
        'sources': srcs,
    }
    d['completeness']['missing'] = [
        m for m in d['completeness']['missing'] if m in ('boundary', 'hierarchy')
    ] + ['sommelier layer', 'soil units from an official soil map']
    (ROOT / p).write_text(json.dumps(d, ensure_ascii=False, indent=1), 'utf8')


def search_names():
    s = load('data/web/search.json')
    by = {(e['k'], e['id']): e for e in s}
    for row in DGCS:
        rid, aliases = row[0], row[-1]
        e = by['region', rid]
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in aliases) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for row in DGCS:
        apply_dgc(*row)
    search_names()
    print(len(DGCS), 'regions')
