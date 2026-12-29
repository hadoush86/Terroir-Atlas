"""Tier 13, France DGC Pack 51 (Bugey), group 152 (29 Dec 2026): 3 DGCs (1,740 curated total).

Parent: fr-bugey (curated; left untouched).
Curates all 3 official geographic denominations (3/3 match both directions, exact spelling 3/3, no generic
entry): Cerdon, Manicle, Montagnieu. Cahier homologated by arrêté of 1 September 2025 (JORF 5 September 2025,
BO Agri 11 September 2025; PDO-FR-A0174).
Bare 'cerdon' alias skipped (collides with parent fr-bugey); bare 'montagnieu' skipped (shared with Pack 52
Roussette du Bugey Montagnieu).
Run after t13_fr47_g151.py, before build_curated.py. Safe to run again: every value is set, not appended.
All BO Agri / Légifrance records cited here were read on 28 December 2026.
"""
import json

import batch11_spain_italy as b11
from batch9_usa import ROOT, load

ACC = "2026-12-28"
S = lambda u, t, p, tier="official": {"url": u, "title": t, "publisher": p, "accessed": ACC, "tier": tier}

CDC_BUGEY = S(
    "https://info.agriculture.gouv.fr/boagri/document_administratif-93ead857-66d1-4ff8-8cf0-ea5e3f1833e5/telechargement",
    "Cahier des charges de l’AOC « Bugey » (arrêté du 1er septembre 2025, JORF 5 septembre 2025, BO Agri 11 septembre 2025)",
    "Ministère de l’Agriculture (BO Agri) / INAO",
)
JO_BUGEY_2025 = S(
    "https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000052194292",
    "Arrêté du 1er septembre 2025 homologuant le cahier des charges de l’AOC « Bugey » (JORF 5 septembre 2025)",
    "Légifrance / Journal officiel",
)

# (region_id, dgc_name, local_name, colour, permitted_ids, grape_short, grapes_txt, style_txt, levels_txt,
#  communes_txt, taste_txt, temp_txt, glass_txt, foods, aliases)
DGCS = [
    (
        'fr-bugey-cerdon',
        'Cerdon',
        'Bugey Cerdon',
        'Rosé',
        ['gamay-noir', 'poulsard-noir'],
        'Gamay, Poulsard',
        'Quality sparkling rosé only (cahier III.4, V & IX.1a): Gamay N and Poulsard N only (never Poulsard alone).',
        (
            'Quality sparkling rosé of aromatic type only, with obligatory mention « méthode ancestrale » '
            '(cahier II.2, III.4, IX.1c & IX.2c). Partially fermented must ≥40 g/l sugar at bottling; no tirage '
            'or expedition liqueur; finished wine 22–80 g/l fermentable sugar, pressure ≥3 bar at 20 °C.'
        ),
        (
            'Bugey DGC (VDQS 11 July 1958; AOC 20 October 2009; parcel area approved 26–27 February 2003; '
            'cahier arrêté 1 September 2025, JORF 5 September 2025, BO Agri 11 September 2025): density ≥5,000 '
            'vines/ha (4,500 on contour plantings), parcel load ≤13,000 kg/ha; yield 75 hl/ha (ceiling 78); '
            'must sugar ≥136 g/l (≥8.5% natural, ≥6.5% acquired; generally 7–9% in X); max alcohol after '
            'enrichment 11.5%; at least 2 months on lees in bottle before release (minimum before sale, not '
            'a keeping duration).'
        ),
        (
            '10 communes in Ain (cahier IV.1d, 2024 code, harvest to packaging): L’Abergement-de-Varey, '
            'Bohas-Meyriat-Rignat, Boyeux-Saint-Jérôme, Cerdon, Jujurieux, Mérignat, Poncin, Saint-Alban, '
            'Saint-Jean-le-Vieux and Saint-Martin-du-Mont. Transitional vinification/packaging in '
            'Ambérieu-en-Bugey, Druillat and Journans to 2038 harvest (XI.1).'
        ),
        (
            'Cahier X places Cerdon on steep south/south-east marl-limestone slopes (altitude sometimes over '
            '500 m) and describes abundant fine mousse, pale to deep pink colour, red-fruit aromas '
            '(redcurrant, cherry, apple, mango) and an expressive, lively, refreshing finish.'
        ),
        'General guide: 8–10 °C for aromatic sparkling rosés.',
        'General guidance: a stemmed tulip-shaped sparkling glass; fill to about two-thirds.',
        ['dessert', 'cheese', 'seafood'],
        ['Bugey Cerdon', 'Bugey-Cerdon'],
    ),
    (
        'fr-bugey-manicle',
        'Manicle',
        'Bugey Manicle',
        'Red and white',
        ['chardonnay-blanc', 'pinot-noir'],
        'Chardonnay, Pinot Noir',
        (
            'Still white and still red only (cahier II.3, III.2, V & IX.1a): white is 100% Chardonnay B; '
            'red is 100% Pinot Noir N (completed by the variety indication « Pinot noir »).'
        ),
        (
            'Still dry white and still dry red only (cahier III.2, IX.1b–c). White finished sugar ≤ total '
            'acidity + 2 (capped at 6 g/l); red finished sugar ≤2 g/l, malic acid ≤0.4 g/l.'
        ),
        (
            'Bugey DGC (VDQS 11 July 1958; AOC 20 October 2009; parcel area approved 26–27 February 2003; '
            'cahier arrêté 1 September 2025, JORF 5 September 2025, BO Agri 11 September 2025): density ≥5,000 '
            'vines/ha (4,500 on contour plantings). White: yield 63 hl/ha (ceiling 69), load ≤11,000 kg/ha, '
            'must sugar ≥162 g/l (≥10.0% natural). Red: yield 53 hl/ha (ceiling 61), load ≤10,000 kg/ha, '
            'must sugar ≥171 g/l (≥10.0% natural). Max alcohol after enrichment 13.0% both colours; release '
            'per rural code D.645-17 (no cahier minimum élevage date).'
        ),
        '2 communes in Ain (cahier IV.1b, 2024 code): Chazey-Bons (former Pugieu part only) and Cheignieu-la-Balme.',
        (
            'Cahier X places Manicle on a small perched limestone-rubble shelf below a limestone cliff with '
            'steep sheltered slopes; red shows deeper colour, red fruit with brioche/vanilla notes and an '
            'ample, round mouth. Per-DGC white profile is not separately stated in cahier X.'
        ),
        'General guide: 10–12 °C for lively dry whites; 16–17 °C for reds.',
        'General guidance: a stemmed glass that closes in at the top, with a wide bowl for reds and a narrower one for whites; fill it to about a third.',
        ['poultry', 'meat', 'cheese'],
        ['Bugey Manicle', 'Bugey-Manicle', 'Manicle'],
    ),
    (
        'fr-bugey-montagnieu',
        'Montagnieu',
        'Bugey Montagnieu',
        'Red and white',
        ['mondeuse-noire', 'altesse', 'chardonnay-blanc', 'gamay-noir', 'jacquere', 'molette', 'pinot-noir'],
        'Mondeuse, Altesse, Chardonnay',
        (
            'Still red and quality sparkling/pétillant white only (cahier II.3, III.3 & V; no still white). '
            'Red: 100% Mondeuse N (with « Mondeuse » indication). Sparkling/pétillant white: principals '
            'Altesse B, Chardonnay B and Mondeuse N (≥70% of planting); accessories Gamay N, Jacquère B, '
            'Molette B and Pinot Noir N.'
        ),
        (
            'Still dry red and quality sparkling/pétillant white only (cahier III.3, VII.1b & IX.2b; no still '
            'white). Sparkling grapes hand-harvested; second fermentation in bottle. Distinct from still '
            'Altesse white AOC Roussette du Bugey Montagnieu.'
        ),
        (
            'Bugey DGC (VDQS 11 July 1958; AOC 20 October 2009; parcel area approved 26–27 February 2003; '
            'cahier arrêté 1 September 2025, JORF 5 September 2025, BO Agri 11 September 2025): density ≥5,000 '
            'vines/ha (4,500 on contour plantings). Red: yield 53 hl/ha (ceiling 61), load ≤10,000 kg/ha, '
            'must sugar ≥162 g/l (≥9.5% natural), max alcohol after enrichment 12.5%, release D.645-17. '
            'Sparkling/pétillant white: yield 75 hl/ha (ceiling 78), load ≤13,000 kg/ha, base sugar ≥144 g/l '
            '(≥9.0% natural), max base alcohol 12.0%, at least 12 months on lees / élevage before release '
            '(minimum before sale, not a keeping duration).'
        ),
        '3 communes in Ain (cahier IV.1c, 2024 code): Briord, Montagnieu and Seillonnaz.',
        (
            'Cahier X places Montagnieu on steep south-facing shallow clay-limestone slopes by the Rhône: '
            'deep violet-tinted red with spice and black fruit, ample with supple tannins; golden-yellow '
            'sparkling white with white flowers, mineral, brioche and vanilla, round yet lively and silky.'
        ),
        'General guide: 16–17 °C for reds; 8–10 °C for sparkling whites.',
        'General guidance: a stemmed glass with a wide bowl for reds, or a tulip glass for sparkling whites.',
        ['meat', 'seafood', 'cheese'],
        ['Bugey Montagnieu', 'Bugey-Montagnieu'],
    ),
]


def apply_dgc(rid, dgc, local_name, _col, permitted_ids, _gs, grapes_txt, _st, _lv, _ct, _tt, _tp, _gl, _fd, _al):
    p = f'data/regions/{rid}.json'
    d = load(p)
    srcs = [CDC_BUGEY, JO_BUGEY_2025]
    d['classification']['year_created'] = {
        'value': None,
        'note': (
            'Bugey initially recognised as VDQS by arrêté of 11 July 1958 and as AOC by Décret n° 2009-1275 of '
            '20 October 2009 (parcel areas approved 26–27 February 2003; current cahier arrêté 1 September 2025, '
            'JORF 5 September 2025, BO Agri 11 September 2025). Per-DGC creation year is not separately stated '
            'in the checked cahier.'
        ),
    }
    d['grapes']['permitted'] = permitted_ids
    d['grapes']['note'] = grapes_txt
    d['grapes']['sources'] = srcs
    d['history'] = {
        'text': (
            f'{dgc} is one of 3 official geographic denominations (DGCs) of AOC Bugey (cahier II.1; 3/3 mapped '
            'in repo). Bugey was recognised as VDQS by arrêté of 11 July 1958 and as AOC on 20 October 2009 '
            '(parcel approvals 26–27 February 2003; current cahier homologated by arrêté of 1 September 2025, '
            'JORF 5 September 2025, BO Agri 11 September 2025).'
        ),
        'key_dates': [
            {'year': 1958, 'event': 'Bugey VDQS recognised (arrêté of 11 July 1958)'},
            {'year': 2009, 'event': 'AOC Bugey recognised (Décret n° 2009-1275 of 20 October 2009)'},
            {'year': 2025, 'event': 'Current cahier homologated (arrêté of 1 September 2025, JORF 5 September 2025)'},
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
