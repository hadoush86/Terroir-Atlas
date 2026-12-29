"""Tier 13, France DGC Pack 48 (Roussette de Savoie), group 149 (29 Dec 2026): 4 DGCs (1,729 curated total).

Parent: fr-roussette-de-savoie (withdrawn in ta-v10-343; left untouched).
Curates all 4 official geographic denominations (4/4 match both directions, exact spelling 4/4, no generic
entry needed): Frangy, Marestel, Monterminod, Monthoux. Still dry white only, 100% Altesse B exclusively
(arrêté of 24 August 2021, JORF 31 August 2021, BO Agri 7 October 2021; PDO-FR-A0173).
Bare 'marestel' alias skipped because it collides with grape 'altesse'.
Run after t13_fr44_g148.py, before build_curated.py. Safe to run again: every value is set, not appended.
All BO Agri records cited here were read on 28 December 2026.
"""
import json

import batch11_spain_italy as b11
from batch9_usa import ROOT, load

ACC = "2026-12-28"
S = lambda u, t, p, tier="official": {"url": u, "title": t, "publisher": p, "accessed": ACC, "tier": tier}

CDC_RDS = S(
    "https://info.agriculture.gouv.fr/boagri/document_administratif-6439ab55-354d-4ff9-80b9-9aa41578f181/telechargement",
    "Cahier des charges de l’AOC « Roussette de Savoie » (arrêté du 24 août 2021, JORF 31 août 2021, BO Agri 7 octobre 2021)",
    "Ministère de l’Agriculture (BO Agri) / INAO",
)
BO_RDS_2021 = S(
    "https://info.agriculture.gouv.fr/boagri/historique/07-10-2021",
    "Bulletin officiel du Ministère de l’Agriculture — sommaire du 7 octobre 2021 (cahier des charges Roussette de Savoie)",
    "Ministère de l’Agriculture (BO Agri)",
)

# (region_id, dgc_name, local_name, communes_txt, site_txt, taste_txt, hist_extra, aliases)
DGCS = [
    (
        'fr-roussette-de-savoie-frangy',
        'Frangy',
        'Roussette de Savoie Frangy',
        '3 communes in Haute-Savoie (cahier IV.1b): Chaumont, Desingy, Frangy.',
        'Cahier X.1 places Frangy on Tertiary molasse.',
        'Cahier X.2 groups Frangy (with Monterminod and Monthoux) as a dry white dominated on the nose by floral notes; parent Roussette de Savoie generally offers a fresh attack with white fruit and honey.',
        '',
        ['Roussette de Savoie Frangy', 'Frangy'],
    ),
    (
        'fr-roussette-de-savoie-marestel',
        'Marestel',
        'Roussette de Savoie Marestel',
        '2 communes in Savoie (cahier IV.1b): Jongieux and Lucey (distinct from Vin de Savoie Jongieux).',
        'Cahier X.1 places Marestel (with Monthoux) on locally outcropping Upper Jurassic marl and limestone.',
        'Cahier X.2 describes Marestel as showing greater gustatory amplitude linked to more advanced grape maturity, distinct from the dry floral profile of the other three DGCs.',
        'Cahier X.1b links the Marestel name to Claude Mareste’s ennoblement in 1563 and notes Altesse was first established on terraced slopes at Jongieux and Lucey.',
        ['Roussette de Savoie Marestel', 'Roussette Marestel'],
    ),
    (
        'fr-roussette-de-savoie-monterminod',
        'Monterminod',
        'Roussette de Savoie Monterminod',
        'Sole commune of Saint-Alban-Leysse, Savoie (cahier IV.1b).',
        'Cahier X.1 places Monterminod on post-glacial scree at the foot of reliefs.',
        'Cahier X.2 groups Monterminod (with Frangy and Monthoux) as a dry white dominated on the nose by floral notes; parent Roussette de Savoie generally offers a fresh attack with white fruit and honey.',
        '',
        ['Roussette de Savoie Monterminod', 'Monterminod'],
    ),
    (
        'fr-roussette-de-savoie-monthoux',
        'Monthoux',
        'Roussette de Savoie Monthoux',
        'Sole commune of Saint-Jean-de-Chevelu, Savoie (cahier IV.1b).',
        'Cahier X.1 places Monthoux (with Marestel) on locally outcropping Upper Jurassic marl and limestone.',
        'Cahier X.2 groups Monthoux (with Frangy and Monterminod) as a dry white dominated on the nose by floral notes; parent Roussette de Savoie generally offers a fresh attack with white fruit and honey.',
        '',
        ['Roussette de Savoie Monthoux', 'Monthoux'],
    ),
]


def apply_dgc(rid, dgc, local_name, _ct, site_txt, _tt, hist_extra, _aliases):
    p = f'data/regions/{rid}.json'
    d = load(p)
    srcs = [CDC_RDS, BO_RDS_2021]
    d['classification']['year_created'] = {
        'value': None,
        'note': (
            'AOC Roussette de Savoie initially recognised by decree of 4 September 1973 (cahier I). DGC creation '
            'year is not separately stated in the checked 2021 cahier (parcel approvals 1988, 1990, 2003, 2009; '
            'current cahier homologated by arrêté of 24 August 2021, JORF 31 August 2021, BO Agri 7 October 2021).'
        ),
    }
    d['grapes']['permitted'] = ['altesse']
    d['grapes']['note'] = (
        'Still white only (cahier III, V & II.2): Altesse B exclusively (100%); appellation name may also be '
        'completed by the grape indication. Fermentable sugar ≤ total acidity (g/l tartaric) + 2, capped at 8 g/l.'
    )
    d['grapes']['sources'] = srcs
    he_part = f' {hist_extra}' if hist_extra else ''
    d['history'] = {
        'text': (
            f'{dgc} is one of 4 official geographic denominations (DGCs) of AOC Roussette de Savoie (cahier II; '
            f'4/4 mapped). {site_txt}{he_part} AOC Roussette de Savoie was initially recognised by decree of '
            '4 September 1973 (parcel approvals 1988–2009; cahier homologated by arrêté of 24 August 2021, '
            'JORF 31 August 2021, BO Agri 7 October 2021).'
        ),
        'key_dates': [
            {'year': 1973, 'event': 'AOC Roussette de Savoie initially recognised (decree of 4 September 1973)'},
            {'year': 2021, 'event': 'Current cahier homologated (arrêté of 24 August 2021, JORF 31 August 2021, BO Agri 7 October 2021)'},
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
    for rid, _dgc, _ln, _ct, _st, _tt, _he, aliases in DGCS:
        e = by['region', rid]
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in aliases) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for row in DGCS:
        apply_dgc(*row)
    search_names()
    print(len(DGCS), 'regions')
