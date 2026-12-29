"""Tier 13, France DGC Pack 37 (Maranges), group 138 (29 Dec 2026): 7 named premier cru climats (2,867 curated total).

Parent: fr-maranges. Curates all 7 official named premier cru climats (7/7 match both directions,
exact spelling 7/7). Still white or red for all 7 (no per-climat colour restriction, cahier III).
Whites: Chardonnay B only (no Pinot Blanc in whites); reds: Pinot Noir N principal, Chardonnay B /
Pinot Blanc B / Pinot Gris G accessories (mixed plantings only, ≤15% total per parcel).
Excluded non-climat entries (2): fr-maranges-premier-cru (generic premier cru level entry) and
fr-maranges-ou-maranges-cote-de-beaune (red-only DGC « Côte de Beaune »).
Run after t13_fr33_g137.py, before build_curated.py. Safe to run again: every value is set, not appended.
All eAmbrosia / BO Agri records cited here were read on 28 December 2026.
"""
import json

import batch11_spain_italy as b11
from batch9_usa import ROOT, load

ACC = "2026-12-28"
S = lambda u, t, p, tier="official": {"url": u, "title": t, "publisher": p, "accessed": ACC, "tier": tier}

CDC_MRG = S(
    "https://ec.europa.eu/geographical-indications-register/eambrosia-public-api/api/v1/attachments/6015",
    "Cahier des charges de l’AOC « Maranges » (décret n° 2011-1703 du 30 novembre 2011, JORF 2 décembre 2011, eAmbrosia attachment 6015)",
    "INAO / Ministère de l’Agriculture, via European Commission eAmbrosia",
)
BO_MRG_2011 = S(
    "https://info.agriculture.gouv.fr/boagri/document_administratif-ad444512-1fcb-4224-9e1f-3dc537bd5b88",
    "BO Agri 5/9 décembre 2011 — Cahier des charges de l’AOC « Maranges » (décret n° 2011-1703)",
    "Ministère de l’Agriculture (BO Agri)",
)

# (region_id, climat_name, name_local, extra_note)
CLIMATS = [
    ('fr-maranges-premier-cru-clos-de-la-boutiere', 'Clos de la Boutière', 'Maranges premier cru Clos de la Boutière', ''),
    ('fr-maranges-premier-cru-clos-de-la-fussiere', 'Clos de la Fussière', 'Maranges premier cru Clos de la Fussière',
     'Separate official climat from La Fussière (tiny subset parcel by usage; do not merge).'),
    ('fr-maranges-premier-cru-la-fussiere', 'La Fussière', 'Maranges premier cru La Fussière',
     'Distinct from Clos de la Fussière; spans Cheilly-lès-Maranges and Dezize-lès-Maranges (superseded 2009 IV table).'),
    ('fr-maranges-premier-cru-le-clos-des-loyeres', 'Le Clos des Loyères', 'Maranges premier cru Le Clos des Loyères',
     'Separate official climat from Le Clos des Rois despite shared Les Loyères lieu-dit element.'),
    ('fr-maranges-premier-cru-le-clos-des-rois', 'Le Clos des Rois', 'Maranges premier cru Le Clos des Rois',
     'Official cahier II name « Le Clos des Rois » prevails; separate from Le Clos des Loyères.'),
    ('fr-maranges-premier-cru-le-croix-moines', 'Le Croix Moines', 'Maranges premier cru Le Croix Moines',
     'Official cahier II spelling « Le Croix Moines » prevails.'),
    ('fr-maranges-premier-cru-les-clos-roussots', 'Les Clos Roussots', 'Maranges premier cru Les Clos Roussots',
     'Spans Cheilly-lès-Maranges and Sampigny-lès-Maranges (superseded 2009 IV table).'),
]


def apply_climat(rid, climat, local_name, extra_note):
    p = f'data/regions/{rid}.json'
    d = load(p)
    srcs = [CDC_MRG, BO_MRG_2011]
    d['classification']['year_created'] = {
        'value': 1989,
        'note': (
            'AOC Maranges initially recognised by decree of 23 May 1989 (cahier I; three communes held AOC in 1937, '
            'premier cru list recognised 1943, parcel area approved 2–3 June 1988, premier cru parcel area '
            '14–15 September 1988). Current cahier homologated by décret n° 2011-1703 of 30 November 2011 '
            '(JORF 2 December 2011). Later amendments not proven absent in 2026-12-28 searches.'
        ),
    }
    d['grapes']['permitted'] = ['pinot-noir', 'chardonnay-blanc', 'pinot-blanc', 'pinot-gris']
    d['grapes']['note'] = (
        'Still white or red (cahier III & V, no per-climat colour restriction): whites Chardonnay B only '
        '(no Pinot Blanc in whites); reds Pinot Noir N principal, Chardonnay B / Pinot Blanc B / Pinot Gris G '
        'accessories (mixed plantings only, ≤15% total per parcel).'
    )
    d['grapes']['sources'] = srcs
    note_part = f' {extra_note}' if extra_note else ''
    d['history'] = {
        'text': (
            f'{climat} is one of 7 official premier cru climats of AOC Maranges (cahier II; 7/7 mapped).{note_part} '
            'AOC Maranges was recognised by decree of 23 May 1989 uniting three communes that held AOC in 1937 '
            '(premier cru list recognised 1943; premier cru parcel area approved 14–15 September 1988), with the '
            'current cahier homologated by décret n° 2011-1703 of 30 November 2011 (JORF 2 December 2011). '
            'Still white or red.'
        ),
        'key_dates': [
            {'year': 1937, 'event': 'Three Maranges communes initially held AOC recognition (cahier X)'},
            {'year': 1943, 'event': 'Premier cru climat list recognised (cahier X)'},
            {'year': 1988, 'event': 'Parcel area (2–3 June) and premier cru parcel area (14–15 September) approved'},
            {'year': 1989, 'event': 'AOC Maranges recognised by decree of 23 May 1989'},
            {'year': 2011, 'event': 'Cahier homologated (décret n° 2011-1703 of 30 November 2011, JORF 2 December 2011)'},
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
    for rid, climat, local_name, _en in CLIMATS:
        e = by['region', rid]
        cands = [local_name, climat]
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in cands) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for rid, climat, local_name, extra_note in CLIMATS:
        apply_climat(rid, climat, local_name, extra_note)
    search_names()
    print(len(CLIMATS), 'regions')
