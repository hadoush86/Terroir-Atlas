"""Tier 13, France DGC Pack 59 (Arbois Pupillin), group 159 (30 Dec 2026): 1 DGC (1,750 curated total).

Parent: fr-arbois (curated; left untouched — stale 2011 decree / Savagnin-only vin jaune / mousseux flags noted).
Curates the sole official DGC of AOC Arbois (1/1 match both directions, exact spelling 1/1):
fr-arbois-pupillin (« Arbois Pupillin »), arrêté of 2 September 2022, JORF 9 September 2022, BO du MASA
15 September 2022 (AGRT2221731A). Still white, red and rosé (no Pupillin-only colour restriction).
Single commune Pupillin, Jura (harvest, vinification, elaboration and élevage on Pupillin alone; parcel area
approved 1–2 June 1989). Classic 5 varieties kept in permitted; convention adaptation varieties noted in text
with their 5% planting / <10% blend caps (not presented as ordinary permitted grapes).
Pupillin creation/recognition date not stated in cahier read (year_created stays null).
Run after t13_fr54_g158.py, before build_curated.py. Safe to run again: every value is set, not appended.
All BO Agri records cited here were read on 28 December 2026.
"""
import json

import batch11_spain_italy as b11
from batch9_usa import ROOT, load

ACC = "2026-12-28"
S = lambda u, t, p, tier="official": {"url": u, "title": t, "publisher": p, "accessed": ACC, "tier": tier}

CDC_ARBOIS = S(
    "https://info.agriculture.gouv.fr/boagri/document_administratif-f3ff41c6-ac5a-4378-aec8-0837f4d9d8d6/telechargement",
    "Cahier des charges de l’AOP « Arbois » (arrêté du 2 septembre 2022, AGRT2221731A, JORF 9 septembre 2022, BO du MASA 15 septembre 2022)",
    "Ministère de l’Agriculture (BO Agri) / INAO",
)

RID = 'fr-arbois-pupillin'
LOCAL_NAME = 'Arbois Pupillin'
PERMITTED = ['chardonnay-blanc', 'savagnin-blanc', 'pinot-noir', 'poulsard-noir', 'trousseau-noir']
GRAPE_SHORT = 'Poulsard, Savagnin, Chardonnay'
ALIASES = ['Arbois Pupillin', 'Arbois-Pupillin']


def apply_dgc():
    p = f'data/regions/{RID}.json'
    d = load(p)
    srcs = [CDC_ARBOIS]
    d['classification']['year_created'] = {
        'value': None,
        'note': (
            'Creation/recognition date of the Pupillin DGC is not stated in the checked Arbois cahier '
            '(arrêté of 2 September 2022, AGRT2221731A, JORF 9 September 2022, BO du MASA 15 September 2022; '
            'Pupillin parcel area approved 1–2 June 1989). Parent AOC Arbois recognised by decree of '
            '15 May 1936.'
        ),
        'sources': srcs,
    }
    d['grapes']['permitted'] = PERMITTED
    d['grapes']['note'] = (
        'Still white, red and rosé (cahier III & V.1): white principals Chardonnay B and Savagnin B, accessories '
        'Pinot Noir N, Poulsard N (locally Ploussard) and Trousseau N; red/rosé principals Pinot Noir N, '
        'Poulsard N and Trousseau N, accessories Chardonnay B and Savagnin B. Principals ≥80% of plantings; '
        'blends majority principal varieties, never accessories alone. Convention adaptation varieties (≤5% of '
        'plantings, <10% of each marketed blend): Aligoté B, Chenin B, Enfariné N, Marsanne B, Roussane B and '
        'Sacy B (white); Béclan N, Enfariné N, Franc Noir de Haute-Saône N and Gamay N (red/rosé).'
    )
    d['grapes']['sources'] = srcs
    d['history'] = {
        'text': (
            'Pupillin is the sole official complementary geographical denomination (DGC) of AOC Arbois (cahier '
            'II.3; 1/1 match). Harvest, vinification, elaboration and élevage must take place on the commune of '
            'Pupillin alone (IV.1b; parcel area approved 1–2 June 1989). Parent AOC Arbois was recognised by '
            'decree of 15 May 1936; current cahier arrêté 2 September 2022 (AGRT2221731A, JORF 9 September 2022, '
            'BO du MASA 15 September 2022).'
        ),
        'key_dates': [
            {'year': 1936, 'event': 'AOC Arbois recognised (decree of 15 May 1936)'},
            {'year': 1989, 'event': 'Pupillin parcel area approved (1–2 June 1989, cahier IV.2)'},
            {'year': 2022, 'event': 'Current Arbois cahier homologated (arrêté of 2 September 2022, JORF 9 September 2022)'},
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
