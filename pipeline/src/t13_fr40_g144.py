"""Tier 13, France DGC Pack 43 (Vougeot), group 144 (29 Dec 2026): 4 premier cru climats (2,905 curated total).

Parent: fr-vougeot. Curates all 4 official premier cru climats (4/4 match both directions, exact spelling 4/4;
generic fr-vougeot-premier-cru excluded as flagged non-climat entry): Clos de la Perrière, Le Clos Blanc,
Les Crâs, Les Petits Vougeots. Still dry white or red at village and premier cru alike (décret n° 2011-1456
of 4 November 2011, JORF 8 November 2011; sole commune Vougeot, Côte-d'Or; separate red-only Grand Cru AOC
Clos de Vougeot is not merged).
Run after t13_fr39_g143.py, before build_curated.py. Safe to run again: every value is set, not appended.
All eAmbrosia, Légifrance and INAO records cited here were read on 28 December 2026.
"""
import json

import batch11_spain_italy as b11
from batch9_usa import ROOT, load

ACC = "2026-12-28"
S = lambda u, t, p, tier="official": {"url": u, "title": t, "publisher": p, "accessed": ACC, "tier": tier}

CDC_VOUGEOT = S(
    "https://ec.europa.eu/geographical-indications-register/eambrosia-public-api/api/v1/attachments/2699",
    "Cahier des charges de l’AOC « Vougeot » (décret n° 2011-1456 du 4 novembre 2011, JORF 8 novembre 2011, PDO-FR-A0176)",
    "INAO / Ministère de l’Agriculture, via European Commission eAmbrosia",
)
DEC_VOUGEOT_2011 = S(
    "https://www.legifrance.gouv.fr/jorf/jo/2011/11/08/0259",
    "JORF n° 0259 du 8 novembre 2011 — Décret n° 2011-1456 du 4 novembre 2011 relatif à l’AOC « Vougeot »",
    "Légifrance / Journal officiel",
)
INAO_VOUGEOT_CLP = S(
    "https://www.inao.gouv.fr/node/2229/printable/pdf",
    "Vougeot premier cru Clos de la Perrière blanc — fiche produit INAO",
    "INAO",
)

# (region_id, climat_name, local_name, hist_extra, style_extra, bare_ok, extra_aliases)
# bare_ok=False for Clos de la Perrière (collides with Fixin) and Les Crâs (collides with Chambolle-Musigny).
# Bare 'Clos Blanc' (Pommard) is also avoided; 'Le Clos Blanc' does not collide.
CLIMATS = [
    (
        'fr-vougeot-premier-cru-clos-de-la-perriere',
        'Clos de la Perrière',
        'Vougeot premier cru Clos de la Perrière',
        (
            'Cahier X and the INAO product sheet note that Clos de la Perrière is planted entirely in the monks’ '
            'former quarry (ancienne carrière des moines).'
        ),
        'Distinct from Fixin premier cru Clos de la Perrière; cahier III permits both red and white (INAO product sheet also lists a blanc form).',
        False,
        ['Vougeot 1er cru Clos de la Perrière', 'Vougeot Clos de la Perrière'],
    ),
    (
        'fr-vougeot-premier-cru-le-clos-blanc',
        'Le Clos Blanc',
        'Vougeot premier cru Le Clos Blanc',
        (
            'Cahier X and the INAO product sheet note that the lieu-dit La Vigne Blanche has traditionally been '
            'planted to Chardonnay B for white wine (former abbey mass wine) and accounts for most Vougeot white volume.'
        ),
        'Tradition is white, but cahier III/V legally permit both white and red; official cahier II spelling is « Le Clos Blanc » (distinct from Pommard Clos Blanc).',
        True,
        ['Vougeot 1er cru Le Clos Blanc', 'Vougeot Le Clos Blanc', 'Vougeot Clos Blanc', 'Le Clos Blanc de Vougeot'],
    ),
    (
        'fr-vougeot-premier-cru-les-cras',
        'Les Crâs',
        'Vougeot premier cru Les Crâs',
        '',
        'Official cahier II spelling carries the circumflex « Les Crâs »; distinct from Chambolle-Musigny premier cru Les Cras.',
        False,
        ['Vougeot 1er cru Les Crâs', 'Vougeot Les Crâs', 'Vougeot Les Cras'],
    ),
    (
        'fr-vougeot-premier-cru-les-petits-vougeots',
        'Les Petits Vougeots',
        'Vougeot premier cru Les Petits Vougeots',
        '',
        'Distinct climat from adjacent Clos de la Perrière.',
        True,
        ['Vougeot 1er cru Les Petits Vougeots', 'Vougeot Les Petits Vougeots', 'Petits Vougeots'],
    ),
]


def apply_climat(rid, climat, local_name, hist_extra, style_extra, _bare_ok, _aliases):
    p = f'data/regions/{rid}.json'
    d = load(p)
    srcs = [CDC_VOUGEOT, DEC_VOUGEOT_2011] + (
        [INAO_VOUGEOT_CLP] if rid in ('fr-vougeot-premier-cru-clos-de-la-perriere', 'fr-vougeot-premier-cru-le-clos-blanc') else []
    )
    d['classification']['year_created'] = {
        'value': 1936,
        'note': (
            'AOC Vougeot initially recognised by decree of 8 December 1936 (cahier I; note cahier X states 11 '
            'September 1936); premier cru climat list established in 1943 (X). Parcel areas approved 1–2 June 1988 '
            '(IV.2); cahier homologated by décret n° 2011-1456 of 4 November 2011 (JORF 8 November 2011).'
        ),
    }
    d['grapes']['permitted'] = ['pinot-noir', 'chardonnay-blanc', 'pinot-blanc', 'pinot-gris']
    d['grapes']['note'] = (
        'Still dry white or red (cahier III & V): white uses Chardonnay B and Pinot Blanc B; red uses Pinot Noir N '
        '(principal) with accessory Chardonnay B, Pinot Blanc B and Pinot Gris G permitted only interplanted in the '
        'vines, ≤15% in total per parcel.'
    )
    d['grapes']['sources'] = srcs
    h_part = f' {hist_extra}' if hist_extra else ''
    s_part = f' {style_extra}' if style_extra else ''
    d['history'] = {
        'text': (
            f'{climat} is one of 4 official premier cru climats of AOC Vougeot (cahier II; 4/4 mapped), all in the '
            f'sole commune of Vougeot north of separate red-only Grand Cru AOC Clos de Vougeot.{h_part}{s_part} '
            'AOC Vougeot was recognised by decree of 8 December 1936 (cahier I; cahier X notes 11 September 1936) '
            'and its premier cru list established in 1943 (parcel areas approved 1–2 June 1988; cahier décret '
            'n° 2011-1456 of 4 November 2011, JORF 8 November 2011).'
        ),
        'key_dates': [
            {'year': 1936, 'event': 'AOC Vougeot initially recognised (decree of 8 December 1936 per cahier I; cahier X notes 11 September 1936)'},
            {'year': 1943, 'event': 'Vougeot premier cru climat list established'},
            {'year': 1988, 'event': 'Village and premier cru parcel areas approved (1–2 June 1988)'},
            {'year': 2011, 'event': 'Cahier homologated (décret n° 2011-1456 of 4 November 2011, JORF 8 November 2011)'},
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
    for row in CLIMATS:
        apply_climat(*row)
    search_names()
    print(len(CLIMATS), 'regions')
