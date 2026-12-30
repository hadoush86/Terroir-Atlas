"""Tier 13, France DGC Pack 58 (Entre-deux-Mers Haut-Benauge), group 158 (30 Dec 2026): 1 DGC (1,749 curated total).

Parent: fr-entre-deux-mers (curated; left untouched — note stale white-only parent state flagged for separate fix).
Curates the sole official geographical denomination of AOC Entre-deux-Mers (1/1 match both directions, exact
spelling 1/1): fr-entre-deux-mers-haut-benauge (« Entre-deux-Mers Haut-Benauge »), arrêté of 2 September 2026,
JORF 5 September 2026, BO Agri 10 September 2026. Still dry white only (even though parent now also makes
reds). Authorised in 1955 for nine communes (cahier X; current list has eight commune names).
Follows Entre-deux-Mers white rules (principals Muscadelle B, Sémillon B, Sauvignon B, Sauvignon Gris G;
accessories Colombard B, Ugni Blanc B; Mauzac and Merlot Blanc removed as absent from 2026 cahier).
Bare « Haut-Benauge » alias skipped to avoid collision with Pack 57 Bordeaux Haut-Benauge.
Run after t13_fr53_g157.py, before build_curated.py. Safe to run again: every value is set, not appended.
All BO Agri records cited here were read on 28 December 2026.
"""
import json

import batch11_spain_italy as b11
from batch9_usa import ROOT, load

ACC = "2026-12-28"
S = lambda u, t, p, tier="official": {"url": u, "title": t, "publisher": p, "accessed": ACC, "tier": tier}

CDC_EDM = S(
    "https://info.agriculture.gouv.fr/boagri/document_administratif-2a9b0e7b-bdce-4f51-8b98-41ca7262b288/telechargement",
    "Cahier des charges de l’AOC « Entre-deux-Mers » (arrêté du 2 septembre 2026, JORF 5 septembre 2026, BO Agri 10 septembre 2026)",
    "Ministère de l’Agriculture (BO Agri) / INAO",
)

RID = 'fr-entre-deux-mers-haut-benauge'
LOCAL_NAME = 'Entre-deux-Mers Haut-Benauge'
PERMITTED = ['muscadelle', 'semillon', 'sauvignon-blanc', 'sauvignon-gris', 'colombard', 'trebbiano-toscano']
GRAPE_SHORT = 'Sauvignon Blanc, Sémillon, Muscadelle'
ALIASES = ['Entre-deux-Mers Haut-Benauge', 'Entre-deux-Mers Haut Benauge']


def apply_dgc():
    p = f'data/regions/{RID}.json'
    d = load(p)
    srcs = [CDC_EDM]
    d['classification']['level'] = 'Dénomination géographique'
    d['classification']['year_created'] = {
        'value': 1955,
        'unit': 'year',
        'note': (
            'Use of « Haut-Benauge » under Entre-deux-Mers authorised in 1955 for nine communes (cahier X; '
            'current IV.1b list has eight commune names following mergers including Porte-de-Benauge). Parent '
            'AOC Entre-deux-Mers recognised by decree of 31 July 1937 (1953 reserved it to dry whites; current '
            'cahier arrêté 2 September 2026, JORF 5 September 2026, BO Agri 10 September 2026).'
        ),
        'sources': srcs,
    }
    d['grapes']['permitted'] = PERMITTED
    d['grapes']['note'] = (
        'Still dry white only (cahier II, IV.1b & V): follows Entre-deux-Mers white rules — principals '
        'Muscadelle B, Sémillon B, Sauvignon B and Sauvignon Gris G (≥70% of holding’s appellation vineyard); '
        'accessories Colombard B and Ugni Blanc B (≤30% of blend). Blend: ≥2 principals, none >80%. Mauzac '
        'and Merlot Blanc are absent from the 2026 cahier and removed.'
    )
    d['grapes']['sources'] = srcs
    d['history'] = {
        'text': (
            'Haut-Benauge is the sole official geographical denomination of AOC Entre-deux-Mers (cahier II; '
            '1/1 match), for white wines only even though the 2026 cahier also covers still red Entre-deux-Mers. '
            'Authorised in 1955 for nine communes (cahier X). Parent AOC Entre-deux-Mers was recognised on '
            '31 July 1937; current cahier arrêté 2 September 2026 (JORF 5 September 2026, BO Agri 10 September '
            '2026). Distinct rules from Bordeaux Haut-Benauge (separate appellation; do not merge).'
        ),
        'key_dates': [
            {'year': 1937, 'event': 'AOC Entre-deux-Mers recognised (decree of 31 July 1937, white wines)'},
            {'year': 1953, 'event': 'Entre-deux-Mers reserved to dry whites (cahier X)'},
            {'year': 1955, 'event': '« Haut-Benauge » authorised for nine communes (cahier X)'},
            {'year': 2026, 'event': 'Current cahier homologated (arrêté of 2 September 2026, JORF 5 September 2026)'},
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
    e = by['region', RID]
    e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in ALIASES) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    apply_dgc()
    search_names()
    print(1, 'region')
