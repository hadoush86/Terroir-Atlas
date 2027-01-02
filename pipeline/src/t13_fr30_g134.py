"""Tier 13, France DGC Pack 33 (Chablis), group 134 (29 Dec 2026): 10 mapped premier cru climats (2,832 curated total).

Parent: fr-chablis. Curates all 10 named premier cru climats currently in the repo (4 sole, 4 principal,
2 subordinate), all still dry white only, 100% Chardonnay B exclusively (cahier III/V/IX.1a).
Excluded non-climat entry: fr-chablis-premier-cru (generic premier cru level entry).
Note: 30 of 40 official cahier II climats are absent repo-wide (9 principal, 21 subordinate); do NOT claim
complete premier cru coverage.
Run after t13_fr29_g133.py, before build_curated.py. Safe to run again: every value is set, not appended.
All BO Agri / Légifrance / EUR-Lex records cited here were read on 28 December 2026.
"""
import json

import batch11_spain_italy as b11
from batch9_usa import ROOT, load

ACC = "2026-12-28"
S = lambda u, t, p, tier="official": {"url": u, "title": t, "publisher": p, "accessed": ACC, "tier": tier}

CDC_CHB = S(
    "https://info.agriculture.gouv.fr/boagri/document_administratif-567c3bd8-0c51-425b-a397-05e3b4b23cf0/telechargement",
    "Cahier des charges de l’AOC « Chablis » (arrêté du 10 septembre 2025, JORF 12 septembre 2025, BO Agri 18 septembre 2025)",
    "Ministère de l’Agriculture (BO Agri) / INAO",
)
ARR_CHB_2025 = S(
    "https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000052235330",
    "Arrêté du 10 septembre 2025 homologuant le cahier des charges de l’AOC « Chablis » (JORF 12 septembre 2025)",
    "Légifrance / Ministère de l’Agriculture",
)
EURL_CHB_AM02 = S(
    "https://eur-lex.europa.eu/eli/C/2026/744/oj/eng",
    "EU standard amendment communication, ‘Chablis’ PDO-FR-A0736-AM02 (6 November 2025, C/2026/744)",
    "European Commission, EUR-Lex / eAmbrosia",
)

# (region_id, climat_name, name_local, role_note)
CLIMATS = [
    ('fr-chablis-premier-cru-chaume-de-talvat', 'Chaume de Talvat', 'Chablis premier cru Chaume de Talvat',
     'Sole climat of its cahier II group.'),
    ('fr-chablis-premier-cru-cote-de-jouan', 'Côte de Jouan', 'Chablis premier cru Côte de Jouan',
     'Sole climat of its cahier II group.'),
    ('fr-chablis-premier-cru-fourchaume', 'Fourchaume', 'Chablis premier cru Fourchaume',
     "Principal climat of its cahier II group: the name « Fourchaume » may also be given to wines from Côte de Fontenay, L'Homme Mort, Vaulorent, and Vaupulent (II.4)."),
    ('fr-chablis-premier-cru-les-beauregards', 'Les Beauregards', 'Chablis premier cru Les Beauregards',
     'Principal climat of its cahier II group: the name « Les Beauregards » may also be given to wines from Côte de Cuisy (II.4).'),
    ('fr-chablis-premier-cru-les-fourneaux', 'Les Fourneaux', 'Chablis premier cru Les Fourneaux',
     'Principal climat of its cahier II group: the name « Les Fourneaux » may also be given to wines from Côte des Prés-Girots and Morein (II.4).'),
    ('fr-chablis-premier-cru-mont-de-milieu', 'Mont de Milieu', 'Chablis premier cru Mont de Milieu',
     'Sole climat of its cahier II group.'),
    ('fr-chablis-premier-cru-vaucoupin', 'Vaucoupin', 'Chablis premier cru Vaucoupin',
     'Sole climat of its cahier II group.'),
    ('fr-chablis-premier-cru-vaugiraut', 'Vaugiraut', 'Chablis premier cru Vaugiraut',
     'Subordinate climat in the « Vosgros » group (II.4): wines may be labelled « Vaugiraut » or with the principal name « Vosgros ».'),
    ('fr-chablis-premier-cru-vaupulent', 'Vaupulent', 'Chablis premier cru Vaupulent',
     'Subordinate climat in the « Fourchaume » group (II.4): wines may be labelled « Vaupulent » or with the principal name « Fourchaume ».'),
    ('fr-chablis-premier-cru-vosgros', 'Vosgros', 'Chablis premier cru Vosgros',
     'Principal climat of its cahier II group: the name « Vosgros » may also be given to wines from Vaugiraut (II.4).'),
]

# Skip bare alias colliding with Mercurey premier cru Les Fourneaux
SKIP_BARE = {'fr-chablis-premier-cru-les-fourneaux'}


def apply_climat(rid, climat, local_name, role_note):
    p = f'data/regions/{rid}.json'
    d = load(p)
    srcs = [CDC_CHB, ARR_CHB_2025, EURL_CHB_AM02]
    d['classification']['year_created'] = {
        'value': 1978,
        'note': (
            'AOC Chablis initially recognised by decree of 13 January 1938; premier cru parcel area approved '
            '31 January 1978 (cahier IV.2). Current cahier homologated by arrêté of 10 September 2025 '
            '(JORF 12 September 2025; EU amendment PDO-FR-A0736-AM02, 6 November 2025).'
        ),
    }
    d['grapes']['permitted'] = ['chardonnay-blanc']
    d['grapes']['note'] = (
        'Still dry white only (cahier III, V & IX.1a): Chardonnay B exclusively (100%, no accessory varieties). '
        'Finished wine ≤3 g/l fermentable sugar (or ≤4 g/l if total acidity ≥55.10 meq/l).'
    )
    d['grapes']['sources'] = [CDC_CHB, ARR_CHB_2025]
    d['history'] = {
        'text': (
            f'{climat} is one of 40 official premier cru climats in 17 principal-name groups under AOC Chablis '
            f'(cahier II; all 40 official climats have individual pages in this atlas). {role_note} AOC Chablis was '
            'recognised by decree of 13 January 1938 (premier cru parcel area approved 31 January 1978), and the '
            'current cahier was homologated by arrêté of 10 September 2025 (JORF 12 September 2025; EU AM02 '
            '6 November 2025). Still dry white only, 100% Chardonnay.'
        ),
        'key_dates': [
            {'year': 1938, 'event': 'AOC Chablis initially recognised (decree of 13 January 1938)'},
            {'year': 1978, 'event': 'Chablis and premier cru parcel areas approved (31 January 1978)'},
            {'year': 2025, 'event': 'Current cahier homologated (arrêté of 10 September 2025; EU AM02 6 November 2025)'},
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
    for rid, climat, local_name, _rn in CLIMATS:
        e = by['region', rid]
        cands = [local_name]
        if rid not in SKIP_BARE:
            cands.append(climat)
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in cands) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for rid, climat, local_name, role_note in CLIMATS:
        apply_climat(rid, climat, local_name, role_note)
    search_names()
    print(len(CLIMATS), 'regions')
