"""Tier 13, France DGC Pack 52 (Roussette du Bugey), group 153 (29 Dec 2026): 2 DGCs (1,742 curated total).

Parent: fr-roussette-du-bugey (withdrawn in ta-v10-343; left untouched).
Curates both official geographic denominations (2/2 match both directions, exact spelling 2/2, no generic
entry): Montagnieu, Virieu-le-Grand. Still white only, 100% Altesse B exclusively (arrêté of 1 September 2025,
JORF 3 September 2025, BO Agri 11 September 2025; PDO-FR-A0588).
Bare 'montagnieu' alias skipped (shared with Pack 51 fr-bugey-montagnieu).
Run after t13_fr48_g152.py, before build_curated.py. Safe to run again: every value is set, not appended.
All BO Agri / Légifrance records cited here were read on 28 December 2026.
"""
import json

import batch11_spain_italy as b11
from batch9_usa import ROOT, load

ACC = "2026-12-28"
S = lambda u, t, p, tier="official": {"url": u, "title": t, "publisher": p, "accessed": ACC, "tier": tier}

CDC_RDB = S(
    "https://info.agriculture.gouv.fr/boagri/document_administratif-777a879a-9cf2-4fc8-903c-157aee529b2f/telechargement",
    "Cahier des charges de l’AOC « Roussette du Bugey » (arrêté du 1er septembre 2025, JORF 3 septembre 2025, BO Agri 11 septembre 2025)",
    "Ministère de l’Agriculture (BO Agri) / INAO",
)
JO_RDB_2025 = S(
    "https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000052180568",
    "Arrêté du 1er septembre 2025 homologuant le cahier des charges de l’AOC « Roussette du Bugey » (JORF 3 septembre 2025)",
    "Légifrance / Journal officiel",
)

# (region_id, dgc_name, local_name, communes_txt, site_taste_txt, hist_extra, aliases)
DGCS = [
    (
        'fr-roussette-du-bugey-montagnieu',
        'Montagnieu',
        'Roussette du Bugey Montagnieu',
        '3 communes in Ain (cahier IV.1b, 2024 code): Briord, Montagnieu and Seillonnaz.',
        (
            'Cahier X places Montagnieu (about 8 ha, undated cahier figure) on steep south-facing shallow '
            'clay-limestone slopes at the foot of Jurassic limestone by the Rhône, bedrock sometimes outcropping; '
            'deep yellow with silver reflections, expressive minerality and freshness on nose and palate, and '
            'white-truffle aromas that may appear during élevage. Distinct from Bugey Montagnieu (red and sparkling).'
        ),
        'Same 3 communes as Bugey Montagnieu (still Mondeuse red and sparkling white); do not merge.',
        ['Roussette du Bugey Montagnieu', 'Roussette Montagnieu'],
    ),
    (
        'fr-roussette-du-bugey-virieu-le-grand',
        'Virieu-le-Grand',
        'Roussette du Bugey Virieu-le-Grand',
        'Sole commune of Virieu-le-Grand, Ain (cahier IV.1c, 2024 code).',
        (
            'Cahier X places Virieu-le-Grand (about 1.2 ha, undated cahier figure) in an east-facing amphitheatre '
            'at the foot of high limestone massifs on clay-limestone marls; generally deep colour, ample round '
            'mouth, white-fruit aromas and sometimes fresh truffle on nose and palate.'
        ),
        'Cahier X notes a grafting school established at Virieu-le-Grand in 1888.',
        ['Roussette du Bugey Virieu-le-Grand', 'Roussette Virieu-le-Grand', 'Virieu-le-Grand'],
    ),
]


def apply_dgc(rid, dgc, local_name, _ct, _st, hist_extra, _aliases):
    p = f'data/regions/{rid}.json'
    d = load(p)
    srcs = [CDC_RDB, JO_RDB_2025]
    d['classification']['year_created'] = {
        'value': None,
        'note': (
            'Roussette du Bugey initially recognised as VDQS by arrêté of 11 July 1958 and as AOC by Décret '
            'n° 2009-1275 of 20 October 2009 (parcel areas approved 26–27 February 2003; current cahier arrêté '
            '1 September 2025, JORF 3 September 2025, BO Agri 11 September 2025). Per-DGC creation year is not '
            'separately stated in the checked cahier.'
        ),
    }
    d['grapes']['permitted'] = ['altesse']
    d['grapes']['note'] = (
        'Still white only (cahier III & V): Altesse B exclusively (100%), locally called roussette for the '
        'russet colour of ripe berries.'
    )
    d['grapes']['sources'] = srcs
    d['history'] = {
        'text': (
            f'{dgc} is one of 2 official geographic denominations (DGCs) of AOC Roussette du Bugey (cahier II; '
            f'2/2 mapped in repo). {hist_extra} Roussette du Bugey was recognised as VDQS by arrêté of 11 July 1958 '
            'and as AOC on 20 October 2009 (parcel approvals 26–27 February 2003; current cahier homologated by '
            'arrêté of 1 September 2025, JORF 3 September 2025, BO Agri 11 September 2025).'
        ),
        'key_dates': [
            {'year': 1958, 'event': 'Roussette du Bugey VDQS recognised (arrêté of 11 July 1958)'},
            {'year': 2009, 'event': 'AOC Roussette du Bugey recognised (Décret n° 2009-1275 of 20 October 2009)'},
            {'year': 2025, 'event': 'Current cahier homologated (arrêté of 1 September 2025, JORF 3 September 2025)'},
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
