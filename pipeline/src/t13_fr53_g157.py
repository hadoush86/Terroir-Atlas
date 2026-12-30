"""Tier 13, France DGC Pack 57 (Bordeaux Haut-Benauge), group 157 (30 Dec 2026): 1 DGC (1,748 curated total).

Pack 56 (Marsannay colour-split entries fr-marsannay-rose, fr-marsannay-rouge-et-blanc) skipped: 0 official DGCs
(cahier II « Pas de disposition particulière »; pending 14-climat premier-cru request not yet homologated; parent
fr-marsannay withdrawn in ta-v10-343).

Parent: fr-bordeaux (curated; left untouched).
Curates the sole official geographical denomination of AOC Bordeaux (1/1 match both directions, exact spelling
1/1): fr-bordeaux-haut-benauge (« Bordeaux Haut-Benauge »), arrêté of 13 May 2026, JORF 19 May 2026, BO Agri
21 May 2026. Still white only, dry in effect, exclusively the 4 Bordeaux white principals (Sémillon B,
Sauvignon B, Sauvignon Gris G, Muscadelle B).
Do not transfer Entre-deux-Mers' 1955 date: creation date of Bordeaux Haut-Benauge is unverified in Bordeaux
sources read. Bare « Haut-Benauge » alias skipped to avoid collision with Pack 58 Entre-deux-Mers Haut-Benauge.
Run after t13_fr52_g156.py, before build_curated.py. Safe to run again: every value is set, not appended.
All BO Agri / Légifrance records cited here were read on 28 December 2026.
"""
import json

import batch11_spain_italy as b11
from batch9_usa import ROOT, load

ACC = "2026-12-28"
S = lambda u, t, p, tier="official": {"url": u, "title": t, "publisher": p, "accessed": ACC, "tier": tier}

CDC_BDX = S(
    "https://info.agriculture.gouv.fr/boagri/document_administratif-b4abea2e-df6b-4d43-96b2-ec396770aa24/telechargement",
    "Cahier des charges de l’AOC « Bordeaux » (arrêté du 13 mai 2026, JORF 19 mai 2026, BO Agri 21 mai 2026)",
    "Ministère de l’Agriculture (BO Agri) / INAO",
)
JO_BDX_2026 = S(
    "https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000054110737",
    "Arrêté du 13 mai 2026 homologuant le cahier des charges de l’AOC « Bordeaux » (JORF 19 mai 2026)",
    "Légifrance / Journal officiel",
)

RID = 'fr-bordeaux-haut-benauge'
LOCAL_NAME = 'Bordeaux Haut-Benauge'
PERMITTED = ['semillon', 'sauvignon-blanc', 'sauvignon-gris', 'muscadelle']
GRAPE_SHORT = 'Sémillon, Sauvignon Blanc, Muscadelle'
ALIASES = ['Bordeaux Haut-Benauge', 'Bordeaux Haut Benauge']


def apply_dgc():
    p = f'data/regions/{RID}.json'
    d = load(p)
    srcs = [CDC_BDX, JO_BDX_2026]
    d['classification']['level'] = 'Dénomination géographique'
    d['classification']['year_created'] = {
        'value': None,
        'note': (
            'Creation date of the Bordeaux Haut-Benauge geographical denomination is not stated in the checked '
            'Bordeaux cahier (arrêté of 13 May 2026, JORF 19 May 2026, BO Agri 21 May 2026). Do not transfer '
            'Entre-deux-Mers’ 1955 date without a Bordeaux-side source. Parent AOC Bordeaux recognised by decree '
            'of 14 November 1936.'
        ),
        'sources': srcs,
    }
    d['grapes']['permitted'] = PERMITTED
    d['grapes']['note'] = (
        'Still white only (cahier III.4 & V.1d): exclusively the four Bordeaux white principal varieties — '
        'Sémillon B, Sauvignon B, Sauvignon Gris G and Muscadelle B (no Colombard, Merlot Blanc, Ugni Blanc or '
        'convention adaptation varieties). Distinct from Entre-deux-Mers Haut-Benauge, which allows accessories.'
    )
    d['grapes']['sources'] = srcs
    d['history'] = {
        'text': (
            'Haut-Benauge is the sole official geographical denomination of AOC Bordeaux (cahier II.1; 1/1 match). '
            'Parent AOC Bordeaux was recognised by decree of 14 November 1936; current cahier homologated by '
            'arrêté of 13 May 2026 (JORF 19 May 2026, BO Agri 21 May 2026). Distinct rules apply to '
            'Entre-deux-Mers Haut-Benauge (separate appellation; do not merge).'
        ),
        'key_dates': [
            {'year': 1936, 'event': 'AOC Bordeaux recognised (decree of 14 November 1936)'},
            {'year': 2026, 'event': 'Current Bordeaux cahier homologated (arrêté of 13 May 2026, JORF 19 May 2026)'},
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
