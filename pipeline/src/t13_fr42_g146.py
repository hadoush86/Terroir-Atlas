"""Tier 13, France DGC Pack 45 (Touraine), group 146 (29 Dec 2026): 5 DGCs (2,915 curated total).

Parent: fr-touraine. Curates all 5 official geographic denominations (5/5 match both directions, exact spelling
5/5, no generic child needed): Amboise, Azay-le-Rideau, Chenonceaux, Mesland, Oisly. Touraine Noble Joué
(fr-touraine-noble-joue) is a separate AOC, already curated, not a DGC. Current cahier homologated by arrêté
of 27 October 2026 (JORF 29 October 2026, BO Agri 5 November 2026; PDO-FR-A0501).
Run after t13_fr41_g145.py, before build_curated.py. Safe to run again: every value is set, not appended.
All BO Agri and Légifrance records cited here were read on 28 December 2026.
"""
import json

import batch11_spain_italy as b11
from batch9_usa import ROOT, load

ACC = "2026-12-28"
S = lambda u, t, p, tier="official": {"url": u, "title": t, "publisher": p, "accessed": ACC, "tier": tier}

CDC_TOURAINE = S(
    "https://info.agriculture.gouv.fr/boagri/document_administratif-ce906fdf-2e1a-44e0-9165-4eeec5a3162b/telechargement",
    "Cahier des charges de l’AOC « Touraine » (arrêté du 27 octobre 2026, JORF 29 octobre 2026, BO Agri 5 novembre 2026)",
    "Ministère de l’Agriculture (BO Agri) / INAO",
)
ARR_TOURAINE_2026 = S(
    "https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000055023602",
    "Arrêté du 27 octobre 2026 homologuant le cahier des charges de l’AOC « Touraine » (JORF 29 octobre 2026)",
    "Légifrance / Journal officiel",
)

# (region_id, dgc_name, local_name, year_val, year_note, colour, grape_short, grape_list, grapes_note, style_txt, levels_txt, area_txt, taste_txt, tries, aliases)
DGCS = [
    (
        'fr-touraine-amboise',
        'Amboise',
        'Touraine Amboise',
        1955,
        'DGC Amboise recognised in 1955 (cahier X); current Touraine cahier homologated by arrêté of 27 October 2026 (JORF 29 October 2026, BO Agri 5 November 2026).',
        'White, red and rosé',
        'Chenin Blanc, Côt, Gamay',
        ['chenin-blanc', 'cot', 'gamay-noir'],
        'Still white, red and rosé only (cahier III & V): white Chenin B only; red Côt N only; rosé Côt N principal (≥70% of encépagement, majority of blend) + Gamay N accessory.',
        'Still white, red and rosé only (no sparkling). Whites are generally dry (sec ≤8 g/l) and may be demi-sec (>8–18 g/l), moelleux or doux with mandatory label mention; rosé ≤6 g/l; red ≤2 g/l (malic ≤0.3 g/l). Wood pieces banned; DGC name printed after the appellation name (XII.2c).',
        'Touraine Amboise DGC (recognised 1955; parcel area approved 14 February 2019; cahier arrêté 27 October 2026, JORF 29 October 2026): yield white 52 hl/ha, red/rosé 55 hl/ha (ceiling 60); density ≥6,000 vines/ha, parcel load ≤9,000 kg/ha; must sugar dry white 179 g/l (11.0%), demi-sec/moelleux/doux 212 g/l (13.0%), rosé 179 g/l (11.0%), red 189 g/l (11.0%); enrichment capped at 1% (white >8 g/l sugar unenriched), max total alcohol 12.5%; élevage white/red until at least 30 April following harvest and consumer release from 15 May (rosé per D.645-17; ageing before sale).',
        '11 communes across Indre-et-Loire (Amboise, Cangey, Chargé, Limeray, Mosnes, Nazelles-Négron, Pocé-sur-Cisse, Saint-Ouen-les-Vignes, Saint-Règle) and Loir-et-Cher (Chaumont-sur-Loire south of D751/west of thalweg only, Rilly-sur-Loire), on a soft-chalk plateau at 80–100 m (cahier IV.1b, X).',
        'Cahier X describes fruity, fresh rosés; reds with good tannic structure and fairly intense red-fruit aromas; and generally dry whites (sometimes demi-sec, moelleux or doux) whose élevage reinforces aromatic complexity.',
        [
            {'id': 'fr-touraine', 'why': 'Parent regional AOC across 143 communes'},
            {'id': 'fr-touraine-mesland', 'why': 'Neighbouring 1955 Loire-slope DGC'},
            {'id': 'fr-vouvray', 'why': 'Neighbouring chalk-slope Chenin Blanc AOC'},
        ],
        ['Touraine Amboise', 'Amboise'],
    ),
    (
        'fr-touraine-azay-le-rideau',
        'Azay-le-Rideau',
        'Touraine Azay-le-Rideau',
        1953,
        'Oldest Touraine DGC, recognised in 1953 alongside the Touraine name (cahier X); current Touraine cahier homologated by arrêté of 27 October 2026 (JORF 29 October 2026, BO Agri 5 November 2026).',
        'White and rosé',
        'Chenin Blanc, Grolleau Noir',
        ['chenin-blanc', 'grolleau-noir', 'cabernet-franc', 'cabernet-sauvignon', 'cot', 'gamay-noir'],
        'Still white and rosé only (no red; cahier III & V): white Chenin B only; rosé Grolleau N principal (≥60% of encépagement, majority of blend) with accessory Cabernet Franc N, Cabernet Sauvignon N (together ≤10%), Côt N and Gamay N (direct-press).',
        'Still white and rosé only (no red or sparkling). Whites dry (sec ≤9 g/l) or demi-sec (>9–18 g/l), moelleux or doux with mandatory label mention; rosé ≤4 g/l with total acidity >3.5 g/l tartaric. DGC name printed after the appellation name (XII.2c).',
        'Touraine Azay-le-Rideau DGC (recognised 1953; cahier arrêté 27 October 2026, JORF 29 October 2026): yield 55 hl/ha white and rosé (ceiling 66); density ≥4,500 vines/ha, parcel load ≤9,000 kg/ha; must sugar white 162 g/l (10.0%), rosé 153 g/l (9.5% — lowest DGC thresholds); white >18 g/l sugar unenriched; max total alcohol after enrichment white 12.5%, rosé 12.0%; élevage white until at least 31 December of harvest year and consumer release from 15 January following (rosé per D.645-17; ageing before sale).',
        '8 communes in Indre-et-Loire between the Loire and Indre valleys (cahier IV.1c): Artannes-sur-Indre, Azay-le-Rideau, Cheillé, Lignières-de-Touraine, Rivarennes, Saché, Thilouze, Vallères, on sandy-gravel hills and flats.',
        'Cahier X describes elegant, fresh and mineral whites (sometimes with fermentable sugar) and fruity rosés.',
        [
            {'id': 'fr-touraine', 'why': 'Parent regional AOC across 143 communes'},
            {'id': 'fr-chinon', 'why': 'Neighbouring Touraine Cabernet Franc AOC'},
            {'id': 'fr-touraine-amboise', 'why': 'Fellow Chenin-white Touraine DGC upstream'},
        ],
        ['Touraine Azay-le-Rideau', 'Azay-le-Rideau'],
    ),
    (
        'fr-touraine-chenonceaux',
        'Chenonceaux',
        'Touraine Chenonceaux',
        None,
        'Recognition year is not stated in the 2026 Touraine cahier X read (InterLoire cites 2011). Current cahier homologated by arrêté of 27 October 2026 (JORF 29 October 2026, BO Agri 5 November 2026).',
        'White and red',
        'Sauvignon Blanc, Côt, Cabernet Franc',
        ['sauvignon-blanc', 'cot', 'cabernet-franc'],
        'Still white and red only (no rosé; cahier III & V): white Sauvignon B only; red Côt N principal (50–90% of encépagement, 65–80% of blend) + Cabernet Franc N complementary (10–50% of encépagement).',
        'Still dry white and red only (no rosé or sparkling). White ≤4 g/l fermentable sugar with acidity >3.5 g/l tartaric (or ≤6 g/l unenriched at ≥13% actual alcohol); red ≤2 g/l, malolactic complete. Wood pieces and chemical weeding prohibited (VI.2, IX.1d). DGC name printed under the appellation name (XII.2d).',
        'Touraine Chenonceaux DGC (parcel areas approved 9–10 February 2022 and 29–30 June 2023; cahier arrêté 27 October 2026, JORF 29 October 2026): yield white 60 hl/ha (ceiling 66), red 55 hl/ha (ceiling 60); density ≥5,000 vines/ha, parcel load white ≤10,000 / red ≤9,000 kg/ha; must sugar white 179 g/l (11.0%), red 189 g/l (11.0%); max total alcohol after enrichment 12.5%; élevage white until at least 30 April (release 1 May) and red until at least 31 August (release 1 September) following harvest — longest DGC élevage (ageing before sale).',
        '26 communes along both banks of the Cher on flint-rich soils (cahier IV.1d: 8 in Indre-et-Loire and 18 in Loir-et-Cher). The part of Saint-Romain-sur-Cher approved 19 May 2011 is shared with the Oisly commune list.',
        'Cahier X describes intensely floral (hawthorn, acacia) and fruity (citrus, dried fruit) whites gaining roundness from élevage, and structured black-fruit reds developing complex aromas and round, silky tannins.',
        [
            {'id': 'fr-touraine', 'why': 'Parent regional AOC across 143 communes'},
            {'id': 'fr-touraine-oisly', 'why': 'Fellow Sologne/Cher-side DGC sharing part of Saint-Romain-sur-Cher'},
            {'id': 'fr-touraine-amboise', 'why': 'Neighbouring Loire-slope DGC to the north-west'},
        ],
        ['Touraine Chenonceaux', 'Chenonceaux'],
    ),
    (
        'fr-touraine-mesland',
        'Mesland',
        'Touraine Mesland',
        1955,
        'DGC Mesland recognised in 1955 alongside Amboise (cahier X); current Touraine cahier homologated by arrêté of 27 October 2026 (JORF 29 October 2026, BO Agri 5 November 2026).',
        'White, red and rosé',
        'Chenin Blanc, Gamay, Cabernet Franc',
        ['chenin-blanc', 'sauvignon-blanc', 'chardonnay-blanc', 'gamay-noir', 'cabernet-franc', 'cot'],
        'Still white, red and rosé only (cahier III & V): white Chenin B principal (≥60% encépagement, majority of blend) + Sauvignon B (≤30%) and Chardonnay B (≤15% and ≤ Sauvignon share); red Gamay N principal (≥60%, majority of blend) + Cabernet Franc N and Côt N (each 10–30%); rosé Gamay N principal (≥80%) + Cabernet Franc N and Côt N.',
        'Still white, red and rosé only (no sparkling). White and rosé sec (≤9 g/l), demi-sec (>9–18 g/l), moelleux or doux with mandatory label mentions; red ≤2 g/l, malolactic complete. DGC name printed after the appellation name (XII.2c).',
        'Touraine Mesland DGC (recognised 1955; cahier arrêté 27 October 2026, JORF 29 October 2026): yield white 60 hl/ha (ceiling 70), red/rosé 55 hl/ha (ceiling 67 — highest DGC ceilings); density ≥4,500 vines/ha, parcel load white ≤10,500 / red-rosé ≤9,000 kg/ha; must sugar white/rosé 162 g/l (10.0%), red 171 g/l (10.0%); white/rosé >18 g/l sugar unenriched; max total alcohol after enrichment 12.5%; no minimum élevage stated, release per D.645-17.',
        '5 communes in Loir-et-Cher (cahier IV.1e: Mesland, Monteaux, Valencisse [Chambon-sur-Cisse, Molineuf], Valloire-sur-Cisse [Chouzy-sur-Cisse], Veuzain-sur-Loire [Onzain]), on the north-east plateau edge overlooking the Loire with flint and Miocene sands.',
        'Cahier X describes Gamay-led reds and rosés with concentrated small-red-fruit aromas, and whites (sometimes with fermentable sugar) showing complex floral (hawthorn, linden, verbena) and fruity (citrus, pear) notes with a fresh finish.',
        [
            {'id': 'fr-touraine', 'why': 'Parent regional AOC across 143 communes'},
            {'id': 'fr-touraine-amboise', 'why': 'Fellow 1955 Loire-slope DGC across the border'},
            {'id': 'fr-cheverny', 'why': 'Neighbouring Loir-et-Cher AOC to the east'},
        ],
        ['Touraine Mesland', 'Mesland'],
    ),
    (
        'fr-touraine-oisly',
        'Oisly',
        'Touraine Oisly',
        None,
        'Recognition year is not stated in the 2026 Touraine cahier X read (InterLoire cites 2011). Current cahier homologated by arrêté of 27 October 2026 (JORF 29 October 2026, BO Agri 5 November 2026).',
        'White',
        'Sauvignon Blanc',
        ['sauvignon-blanc'],
        'Still dry white only (cahier III & V): Sauvignon B exclusively (100%; no other variety permitted).',
        'Still dry white only (no red, rosé or sparkling): fermentable sugar ≤4 g/l with total acidity >3.5 g/l tartaric (or ≤6 g/l unenriched at ≥13% actual alcohol). Wood pieces banned. DGC name printed under the appellation name (XII.2d).',
        'Touraine Oisly DGC (parcel area approved 9–10 February 2022; cahier arrêté 27 October 2026, JORF 29 October 2026): yield 60 hl/ha (ceiling 66); density ≥5,200 vines/ha, parcel load ≤10,000 kg/ha; must sugar 179 g/l (11.0%); max total alcohol after enrichment 12.5%; élevage until at least 30 April following harvest and consumer release from 1 May (ageing before sale).',
        '9 communes in Loir-et-Cher in the heart of the Sologne viticole (cahier IV.1f: Chémery, Choussy, Le Controis-en-Sologne [Contres, Thenay], Couddes, Méhers, Oisly, Sassay, Soings-en-Sologne, and the part of Saint-Romain-sur-Cher approved 19 May 2011 shared with Chenonceaux), on continental sands, gravels, clays and faluns.',
        'Cahier X describes dry Sauvignon whites with marked freshness and fine, delicate citrus and white-flower aromas, gaining complexity through élevage to 30 April.',
        [
            {'id': 'fr-touraine', 'why': 'Parent regional AOC across 143 communes'},
            {'id': 'fr-touraine-chenonceaux', 'why': 'Neighbouring DGC sharing part of Saint-Romain-sur-Cher'},
            {'id': 'fr-cheverny', 'why': 'Neighbouring Loir-et-Cher appellation to the north'},
        ],
        ['Touraine Oisly', 'Oisly'],
    ),
]


def apply_dgc(rid, dgc, local_name, year_val, year_note, _col, _gs, grape_list, grapes_note, _st, _lv, _at, _tt, _tr, _al):
    p = f'data/regions/{rid}.json'
    d = load(p)
    srcs = [CDC_TOURAINE, ARR_TOURAINE_2026]
    d['classification']['year_created'] = {'value': year_val, 'note': year_note}
    d['grapes']['permitted'] = grape_list
    if isinstance(d['grapes'].get('spec_names'), dict):
        d['grapes']['spec_names'] = {k: v for k, v in d['grapes']['spec_names'].items() if k in grape_list}
    d['grapes']['note'] = grapes_note
    d['grapes']['sources'] = srcs
    dates = [{'year': 1939, 'event': 'AOC Coteaux de Touraine recognised for still wines (decree of 24 December 1939; renamed Touraine 1953)'}]
    if year_val:
        dates.append({'year': year_val, 'event': f'Touraine {dgc} DGC recognised (cahier X)'})
    dates.append({'year': 2026, 'event': 'Current Touraine cahier homologated (arrêté of 27 October 2026, JORF 29 October 2026, BO Agri 5 November 2026)'})
    d['history'] = {
        'text': (
            f'{local_name} is one of 5 official geographic denominations (DGCs) of AOC Touraine (cahier II.2; '
            f'separate AOC Touraine Noble Joué is not a Touraine DGC). {year_note}'
        ),
        'key_dates': dates,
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
