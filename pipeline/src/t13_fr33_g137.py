"""Tier 13, France DGC Pack 36 (Pernand-Vergelesses), group 137 (29 Dec 2026): 8 named premier cru climats (2,860 curated total).

Parent: fr-pernand-vergelesses. Curates all 8 official named premier cru climats (8/8 match both directions,
exact spelling 8/8): 3 white-only (Clos Berthet, Sous Frétille, Village de Pernand — Pinot Noir removed from
permitted list) and 5 white or red (Creux de la Net, En Caradeux, Ile des Vergelesses, Les Fichots, Vergelesses).
Excluded non-climat entry: fr-pernand-vergelesses-premier-cru (generic premier cru level entry).
Missing official entry flagged: red-only DGC « Côte de Beaune » (cahier II.4/III) has no repo child.
Run after t13_fr32_g136.py, before build_curated.py. Safe to run again: every value is set, not appended.
All eAmbrosia / Légifrance records cited here were read on 28 December 2026.
"""
import json

import batch11_spain_italy as b11
from batch9_usa import ROOT, load

ACC = "2026-12-28"
S = lambda u, t, p, tier="official": {"url": u, "title": t, "publisher": p, "accessed": ACC, "tier": tier}

CDC_PVG = S(
    "https://ec.europa.eu/geographical-indications-register/eambrosia-public-api/api/v1/attachments/5478",
    "Cahier des charges de l’AOC « Pernand-Vergelesses » (décret n° 2011-1790 du 5 décembre 2011, JORF 7 décembre 2011, eAmbrosia attachment 5478)",
    "INAO / Ministère de l’Agriculture, via European Commission eAmbrosia",
)
DEC_PVG_2011 = S(
    "https://www.legifrance.gouv.fr/jorf/jo/2011/12/07/0283",
    "JORF n° 0283 du 7 décembre 2011 — Décret n° 2011-1790 du 5 décembre 2011 relatif à l’AOC « Pernand-Vergelesses »",
    "Légifrance / Journal officiel",
)
EAMB_PVG_FICHE = S(
    "https://ec.europa.eu/geographical-indications-register/eambrosia-public-api/api/v1/attachments/11372",
    "Single document / fiche technique PDO-FR-A0643 Pernand-Vergelesses (eAmbrosia attachment 11372)",
    "European Commission, DG AGRI (eAmbrosia)",
)

# (region_id, climat_name, name_local, white_only, extra_note)
CLIMATS = [
    ('fr-pernand-vergelesses-premier-cru-clos-berthet', 'Clos Berthet', 'Pernand-Vergelesses premier cru Clos Berthet', True,
     'Still white only (cahier III); official spelling « Clos Berthet » prevails.'),
    ('fr-pernand-vergelesses-premier-cru-creux-de-la-net', 'Creux de la Net', 'Pernand-Vergelesses premier cru Creux de la Net', False, ''),
    ('fr-pernand-vergelesses-premier-cru-en-caradeux', 'En Caradeux', 'Pernand-Vergelesses premier cru En Caradeux', False, ''),
    ('fr-pernand-vergelesses-premier-cru-ile-des-vergelesses', 'Ile des Vergelesses', 'Pernand-Vergelesses premier cru Ile des Vergelesses', False,
     'Official cahier II spelling « Ile des Vergelesses » (no accent on Ile); separate from Vergelesses climat.'),
    ('fr-pernand-vergelesses-premier-cru-les-fichots', 'Les Fichots', 'Pernand-Vergelesses premier cru Les Fichots', False, ''),
    ('fr-pernand-vergelesses-premier-cru-sous-fretille', 'Sous Frétille', 'Pernand-Vergelesses premier cru Sous Frétille', True,
     'Still white only (cahier III); spans multiple lieux-dits in the superseded 2009 cahier IV table.'),
    ('fr-pernand-vergelesses-premier-cru-vergelesses', 'Vergelesses', 'Pernand-Vergelesses premier cru Vergelesses', False,
     'Separate from Ile des Vergelesses and from Savigny-lès-Beaune Vergelesses climats.'),
    ('fr-pernand-vergelesses-premier-cru-village-de-pernand', 'Village de Pernand', 'Pernand-Vergelesses premier cru Village de Pernand', True,
     'Still white only (cahier III); official cahier II name « Village de Pernand » prevails.'),
]


def apply_climat(rid, climat, local_name, white_only, extra_note):
    p = f'data/regions/{rid}.json'
    d = load(p)
    srcs = [CDC_PVG, DEC_PVG_2011, EAMB_PVG_FICHE]
    d['classification']['year_created'] = {
        'value': 1936,
        'note': (
            'AOC Pernand-Vergelesses initially recognised by decree of 8 December 1936 (cahier I; cahier X '
            'cites 1937); premier cru climat list recognised 1943 (X); parcel and premier cru parcel areas '
            'approved 5–6 September 2001 (IV.2). Current cahier homologated by décret n° 2011-1790 of '
            '5 December 2011 (JORF 7 December 2011). This was last checked on 28 December 2026, so a later amendment may exist.'
        ),
    }
    if white_only:
        d['grapes']['permitted'] = ['chardonnay-blanc', 'pinot-blanc', 'pinot-gris']
        d['grapes']['note'] = (
            'Still white only (cahier III per-climat row): Chardonnay B and Pinot Blanc B principal, '
            'Pinot Gris G accessory (≤10% of encépagement, ≤30% of assemblage, V/IX.1a). No red wine under this climat.'
        )
    else:
        d['grapes']['permitted'] = ['chardonnay-blanc', 'pinot-noir', 'pinot-blanc', 'pinot-gris']
        d['grapes']['note'] = (
            'Still white or red (cahier III & V): whites Chardonnay B and Pinot Blanc B principal, Pinot Gris G '
            'accessory (≤10% encépagement, ≤30% assemblage); reds Pinot Noir N principal, Chardonnay B / Pinot Blanc B / '
            'Pinot Gris G accessories (mixed plantings only, ≤15% total per parcel).'
        )
    d['grapes']['sources'] = [CDC_PVG, EAMB_PVG_FICHE]
    note_part = f' {extra_note}' if extra_note else ''
    col_phrase = 'Still white only.' if white_only else 'Still white or red.'
    d['history'] = {
        'text': (
            f'{climat} is one of 8 official premier cru climats of AOC Pernand-Vergelesses (cahier II).'
            f'{note_part} AOC Pernand-Vergelesses was recognised by decree of 8 December 1936 '
            '(cahier X cites 1937; commune added Vergelesses in 1922; premier cru list 1943; parcel areas '
            'approved 5–6 September 2001), with the current cahier homologated by décret n° 2011-1790 of '
            f'5 December 2011 (JORF 7 December 2011). {col_phrase}'
        ),
        'key_dates': [
            {'year': 1922, 'event': 'Commune of Pernand added Vergelesses to its name (cahier X)'},
            {'year': 1936, 'event': 'AOC Pernand-Vergelesses initially recognised (decree of 8 December 1936; cahier X cites 1937)'},
            {'year': 1943, 'event': 'Premier cru climat list recognised (cahier X)'},
            {'year': 2001, 'event': 'Parcel and premier cru parcel areas approved (5–6 September 2001)'},
            {'year': 2011, 'event': 'Cahier homologated (décret n° 2011-1790 of 5 December 2011, JORF 7 December 2011)'},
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
    for rid, climat, local_name, _wo, _en in CLIMATS:
        e = by['region', rid]
        cands = [local_name, climat]
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in cands) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for rid, climat, local_name, white_only, extra_note in CLIMATS:
        apply_climat(rid, climat, local_name, white_only, extra_note)
    search_names()
    print(len(CLIMATS), 'regions')
