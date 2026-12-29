"""Tier 13, France DGC Pack 42 (Fixin), group 143 (29 Dec 2026): 6 premier cru climats (2,901 curated total).

Parent: fr-fixin. Curates all 6 official premier cru climats (6/6 match both directions, exact spelling 6/6;
generic fr-fixin-premier-cru excluded as flagged non-climat entry): Arvelets, Clos de la Perrière,
Clos du Chapitre, Clos Napoléon, Hervelets, Les Meix Bas. Still white or red at village and premier cru alike
(arrêté of 19 November 2024, JORF 21 November 2024, BO Agri 28 November 2024; EU PDO-FR-A0642-AM01 22.12.2025).
Run after t13_fr38_g142.py, before build_curated.py. Safe to run again: every value is set, not appended.
All BO Agri, Légifrance and INAO records cited here were read on 28 December 2026.
"""
import json

import batch11_spain_italy as b11
from batch9_usa import ROOT, load

ACC = "2026-12-28"
S = lambda u, t, p, tier="official": {"url": u, "title": t, "publisher": p, "accessed": ACC, "tier": tier}

CDC_FIXIN = S(
    "https://info.agriculture.gouv.fr/boagri/document_administratif-5ae322f4-9fc0-4255-8b45-7f40385e17f6/telechargement",
    "Cahier des charges de l’AOC « Fixin » (arrêté du 19 novembre 2024, JORF 21 novembre 2024, BO Agri 28 novembre 2024)",
    "Ministère de l’Agriculture (BO Agri) / INAO",
)
ARR_FIXIN_2024 = S(
    "https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000050627173",
    "Arrêté du 19 novembre 2024 homologuant le cahier des charges de l’AOC « Fixin » (JORF n° 0275, 21 novembre 2024)",
    "Légifrance / Journal officiel",
)
INAO_FIXIN_CN = S(
    "https://www.inao.gouv.fr/node/33918/printable/pdf",
    "Fixin premier cru Clos Napoléon blanc — fiche produit INAO",
    "INAO",
)

# (region_id, climat_name, local_name, hist_extra, style_extra, bare_ok, extra_aliases)
# bare_ok=False for Clos du Chapitre (collides with Gevrey-Chambertin Clos du Chapitre).
# Bare 'Les Arvelets' (Pommard) and 'La Perrière' (Gevrey-Chambertin) are also avoided.
CLIMATS = [
    (
        'fr-fixin-premier-cru-arvelets',
        'Arvelets',
        'Fixin premier cru Arvelets',
        '',
        'Official cahier II spelling is « Arvelets » without « Les ».',
        True,
        ['Fixin 1er cru Arvelets', 'Fixin Arvelets', 'Fixin Les Arvelets'],
    ),
    (
        'fr-fixin-premier-cru-clos-de-la-perriere',
        'Clos de la Perrière',
        'Fixin premier cru Clos de la Perrière',
        (
            'Cahier X.1b/X.3 notes that Clos de la Perrière, including a former quarry and manor above Clos du '
            'Chapitre, was a property of Cîteaux abbey attested from 1177 and sold in 1622 to the Bouhier family; '
            'Jullien (1816) classed « La Perrière » in the first class.'
        ),
        '',
        True,
        ['Fixin 1er cru Clos de la Perrière', 'Fixin Clos de la Perrière'],
    ),
    (
        'fr-fixin-premier-cru-clos-du-chapitre',
        'Clos du Chapitre',
        'Fixin premier cru Clos du Chapitre',
        (
            'Cahier X.1b notes that the Chapter of Langres held seigneury at Fixin with a wine estate remembered '
            'in the lieu-dit « Clos du Chapitre ».'
        ),
        'Distinct from Gevrey-Chambertin premier cru Clos du Chapitre.',
        False,
        ['Fixin 1er cru Clos du Chapitre', 'Fixin Clos du Chapitre'],
    ),
    (
        'fr-fixin-premier-cru-clos-napoleon',
        'Clos Napoléon',
        'Fixin premier cru Clos Napoléon',
        '',
        'INAO product naming includes « Fixin premier cru Clos Napoléon blanc », confirming white production alongside red.',
        True,
        ['Fixin 1er cru Clos Napoléon', 'Fixin Clos Napoléon'],
    ),
    (
        'fr-fixin-premier-cru-hervelets',
        'Hervelets',
        'Fixin premier cru Hervelets',
        '',
        'Official cahier II spelling is « Hervelets » without « Les ».',
        True,
        ['Fixin 1er cru Hervelets', 'Fixin Hervelets', 'Fixin Les Hervelets', 'Les Hervelets'],
    ),
    (
        'fr-fixin-premier-cru-les-meix-bas',
        'Les Meix Bas',
        'Fixin premier cru Les Meix Bas',
        '',
        'Official cahier II spelling uses plural « Les Meix Bas ».',
        True,
        ['Fixin 1er cru Les Meix Bas', 'Fixin Les Meix Bas', 'Fixin Le Meix Bas', 'Le Meix Bas'],
    ),
]


def apply_parent():
    p = 'data/regions/fr-fixin.json'
    d = load(p)
    d['classification']['year_created'] = {
        'value': 1936,
        'note': (
            'AOC Fixin initially recognised by decree of 8 December 1936 (cahier I, X.1b); premier cru climat list '
            'recognised in 1943. Village and premier cru parcel areas approved 25 June 2024; current cahier '
            'homologated by arrêté of 19 November 2024 (JORF 21 November 2024, BO Agri 28 November 2024).'
        ),
    }
    (ROOT / p).write_text(json.dumps(d, ensure_ascii=False, indent=1), 'utf8')


def apply_climat(rid, climat, local_name, hist_extra, style_extra, _bare_ok, _aliases):
    p = f'data/regions/{rid}.json'
    d = load(p)
    srcs = [CDC_FIXIN, ARR_FIXIN_2024] + ([INAO_FIXIN_CN] if 'clos-napoleon' in rid else [])
    d['classification']['year_created'] = {
        'value': 1936,
        'note': (
            'AOC Fixin recognised by decree of 8 December 1936; premier cru climat list recognised in 1943 (cahier '
            'I, X.1b). Premier cru parcel areas approved 25 June 2024; current cahier homologated by arrêté of '
            '19 November 2024 (JORF 21 November 2024, BO Agri 28 November 2024).'
        ),
    }
    d['grapes']['permitted'] = ['pinot-noir', 'chardonnay-blanc', 'pinot-blanc', 'pinot-gris']
    d['grapes']['note'] = (
        'Still white or red (cahier III & V): white uses Chardonnay B and Pinot Blanc B; red uses Pinot Noir N '
        '(principal) with accessory Chardonnay B, Pinot Blanc B and Pinot Gris G permitted only as mixed plantings '
        'in the vines, ≤15% in total per parcel.'
    )
    d['grapes']['sources'] = srcs
    h_part = f' {hist_extra}' if hist_extra else ''
    s_part = f' {style_extra}' if style_extra else ''
    d['history'] = {
        'text': (
            f'{climat} is one of 6 official premier cru climats of AOC Fixin (cahier II; 6/6 mapped).{h_part}{s_part} '
            'AOC Fixin was recognised by decree of 8 December 1936 and its premier cru list in 1943 (parcel areas '
            'approved 25 June 2024; current cahier homologated 19 November 2024, JORF 21 November 2024). Still dry '
            'white or red; per-climat commune within Brochon and Fixin is not stated in the 2024 cahier.'
        ),
        'key_dates': [
            {'year': 1936, 'event': 'AOC Fixin initially recognised (decree of 8 December 1936)'},
            {'year': 1943, 'event': 'Fixin premier cru climat list recognised'},
            {'year': 2024, 'event': 'Parcel areas approved (25 June 2024) and current cahier homologated (arrêté of 19 November 2024, JORF 21 November 2024)'},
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
    for rid, climat, local_name, _he, _se, bare_ok, extra_aliases in CLIMATS:
        e = by['region', rid]
        cands = [local_name] + ([climat] if bare_ok else []) + extra_aliases
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in cands) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    apply_parent()
    for row in CLIMATS:
        apply_climat(*row)
    search_names()
    print(len(CLIMATS), 'regions')
