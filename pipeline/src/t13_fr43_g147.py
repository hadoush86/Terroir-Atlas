"""Tier 13, France DGC Pack 46 (Côtes d'Auvergne), group 147 (29 Dec 2026): 5 DGCs (1,722 curated total).

Parent: fr-cotes-d-auvergne (withdrawn in ta-v10-343; left untouched per owner instruction).
Curates all 5 official geographic denominations (5/5 identity match; spelling fixed to official Châteaugay and
Madargue singular in name.local while keeping existing repo IDs and aliasing Chateaugay / Madargues for search):
Boudes, Chanturgue, Châteaugay, Madargue (all still red only) and Corent (still rosé only).
Current cahier homologated by arrêté of 11 January 2024 (AGRT2329963A, JORF 19 January 2024, BO MASA 25 January
2024; PDO-FR-A0925).
Run after t13_fr42_g146.py, before build_curated.py. Safe to run again: every value is set, not appended.
All BO Agri and INAO records cited here were read on 28 December 2026.
"""
import json

import batch11_spain_italy as b11
from batch9_usa import ROOT, load

ACC = "2026-12-28"
S = lambda u, t, p, tier="official": {"url": u, "title": t, "publisher": p, "accessed": ACC, "tier": tier}

CDC_AUVERGNE = S(
    "https://info.agriculture.gouv.fr/boagri/document_administratif-bb9d8931-7d5e-4309-8c07-1dcdd9c4a183/telechargement",
    "Cahier des charges de l’AOC « Côtes d’Auvergne » (arrêté du 11 janvier 2024, AGRT2329963A, JORF 19 janvier 2024, BO MASA 25 janvier 2024)",
    "Ministère de l’Agriculture (BO Agri) / INAO",
)
INAO_AUVERGNE_2017 = S(
    "https://extranet.inao.gouv.fr/fichier/CNAOV-2017-212-CotesD-Auvergne-Delim.pdf",
    "Délimitation parcellaire — Dénominations géographiques complémentaires de l’AOC Côtes d’Auvergne (rapport 2017-CN212, 3 mai 2017)",
    "INAO",
)

# (region_id, dgc_name, local_name, is_rose, communes_txt, site_txt, extra_note, aliases)
DGCS = [
    (
        'fr-cotes-d-auvergne-boudes',
        'Boudes',
        "Côtes d'Auvergne Boudes",
        False,
        '3 communes in Puy-de-Dôme (cahier IV.1b): Boudes, Chalus, Saint-Hérent.',
        'Cahier X.1a describes Boudes parcels on a vast limestone hill protected at its summit by a basalt flow.',
        '',
        ["Côtes d'Auvergne Boudes", "Cotes d'Auvergne Boudes", 'Boudes'],
    ),
    (
        'fr-cotes-d-auvergne-chanturgue',
        'Chanturgue',
        "Côtes d'Auvergne Chanturgue",
        False,
        '2 communes in Puy-de-Dôme (cahier IV.1b): Cébazat (part, shared with Châteaugay) and Clermont-Ferrand.',
        'Cahier X.1a describes Chanturgue as an emblematic Côtes d’Auvergne vineyard occupying steep slopes (>25%) of a basalt plateau.',
        '',
        ["Côtes d'Auvergne Chanturgue", "Cotes d'Auvergne Chanturgue", 'Chanturgue'],
    ),
    (
        'fr-cotes-d-auvergne-chateaugay',
        'Châteaugay',
        "Côtes d'Auvergne Châteaugay",
        False,
        '3 communes in Puy-de-Dôme (cahier IV.1b): Cébazat (part, shared with Chanturgue), Châteaugay, Ménétrol.',
        'Cahier X.1a describes Châteaugay parcels on the flanks of an old basalt flow fragmented into several small plateaux.',
        'Official cahier II spelling carries the circumflex « Châteaugay ».',
        ["Côtes d'Auvergne Châteaugay", "Cotes d'Auvergne Chateaugay", 'Châteaugay', 'Chateaugay'],
    ),
    (
        'fr-cotes-d-auvergne-corent',
        'Corent',
        "Côtes d'Auvergne Corent",
        True,
        '4 communes in Puy-de-Dôme (cahier IV.1b): Corent, Les Martres-de-Veyre, La Sauvetat, Veyre-Monton.',
        'Cahier X.1a notes Corent takes its name from a puy formed in the last eruptions, with dark soils rich in volcanic colluvium.',
        'Sole rosé-only DGC of AOC Côtes d’Auvergne (cahier III.3; no red or white under this name).',
        ["Côtes d'Auvergne Corent", "Cotes d'Auvergne Corent", 'Corent'],
    ),
    (
        'fr-cotes-d-auvergne-madargues',
        'Madargue',
        "Côtes d'Auvergne Madargue",
        False,
        'Sole commune of Riom, Puy-de-Dôme (cahier IV.1b).',
        'Cahier X.1a describes Madargue on Riom commune as a white marly wine-growing hill (« butte viticole marneuse de couleur blanche »).',
        'Official cahier II spelling is singular « Madargue » (not Madargues).',
        ["Côtes d'Auvergne Madargue", "Cotes d'Auvergne Madargue", "Côtes d'Auvergne Madargues", "Cotes d'Auvergne Madargues", 'Madargue', 'Madargues'],
    ),
]


def apply_dgc(rid, dgc, local_name, is_rose, _ct, site_txt, extra_note, _aliases):
    p = f'data/regions/{rid}.json'
    d = load(p)
    srcs = [CDC_AUVERGNE, INAO_AUVERGNE_2017]
    d['name']['local'] = local_name
    d['classification']['year_created'] = {
        'value': 1977,
        'note': (
            'AOC Côtes d’Auvergne initially recognised as VDQS on 17 May 1951 (cahier I); the 5 DGCs were '
            'distinguished in the VDQS arrêté of 14 March 1977 (INAO 2017). AOC recognised by decree of 25 '
            'October 2011; DGC parcel delimitations approved 3 May 2017 and 17 June 2020; current cahier '
            'homologated by arrêté of 11 January 2024 (JORF 19 January 2024, BO MASA 25 January 2024).'
        ),
    }
    d['grapes']['permitted'] = ['gamay-noir', 'pinot-noir']
    if is_rose:
        d['grapes']['note'] = (
            'Still dry rosé only (cahier III.3 & V.1b): Gamay N (principal, ≥50% of encépagement) and Pinot Noir N '
            '(accessory); no white or red under this DGC name (oenological charcoal banned for rosé).'
        )
        col_txt = 'Still dry rosé only'
    else:
        d['grapes']['note'] = (
            'Still dry red only (cahier III.2 & V.1b): Gamay N (principal, ≥50% of encépagement) and Pinot Noir N '
            '(accessory); no white or rosé under this DGC name.'
        )
        col_txt = 'Still dry red only'
    d['grapes']['sources'] = srcs
    en_part = f' {extra_note}' if extra_note else ''
    d['history'] = {
        'text': (
            f'{dgc} is one of 5 official geographic denominations (DGCs, locally called “crus”) of AOC Côtes '
            f'd’Auvergne (cahier II; 5/5 identity match). {col_txt}.{en_part} {site_txt} Distinguished in the '
            'VDQS arrêté of 14 March 1977 (VDQS recognised 17 May 1951; AOC 25 October 2011; parcel delimitations '
            '3 May 2017 / 17 June 2020; current cahier arrêté of 11 January 2024, JORF 19 January 2024).'
        ),
        'key_dates': [
            {'year': 1951, 'event': 'Côtes d’Auvergne initially recognised as VDQS (arrêté of 17 May 1951)'},
            {'year': 1977, 'event': 'The 5 DGCs distinguished in the VDQS arrêté (14 March 1977)'},
            {'year': 2011, 'event': 'AOC Côtes d’Auvergne recognised (decree of 25 October 2011)'},
            {'year': 2017, 'event': 'Definitive DGC parcel delimitations approved (3 May 2017)'},
            {'year': 2024, 'event': 'Current cahier homologated (arrêté of 11 January 2024, JORF 19 January 2024)'},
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
    for rid, _dgc, local_name, _ir, _ct, _st, _en, aliases in DGCS:
        e = by['region', rid]
        e['t'] = local_name
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in aliases) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for row in DGCS:
        apply_dgc(*row)
    search_names()
    print(len(DGCS), 'regions')
