"""Tier 13, France DGC Pack 35 (Auxey-Duresses), group 136 (29 Dec 2026): 9 named premier cru climats (2,852 curated total).

Parent: fr-auxey-duresses. Curates all 9 official named premier cru climats (9/9 match both directions,
exact spelling 9/9). Still white or red for all 9 (no per-climat colour restriction, cahier III).
Excluded non-climat entries (2): fr-auxey-duresses-premier-cru (generic premier cru level entry) and
fr-auxey-duresses-ou-auxey-duresses-cote-de-beaune (red-only DGC « Côte de Beaune »).
Note: skips bare alias 'la chapelle' on fr-auxey-duresses-premier-cru-la-chapelle to avoid colliding with
fr-chassagne-montrachet-premier-cru-la-chapelle.
Run after t13_fr31_g135.py, before build_curated.py. Safe to run again: every value is set, not appended.
All eAmbrosia / Légifrance records cited here were read on 28 December 2026.
"""
import json

import batch11_spain_italy as b11
from batch9_usa import ROOT, load

ACC = "2026-12-28"
S = lambda u, t, p, tier="official": {"url": u, "title": t, "publisher": p, "accessed": ACC, "tier": tier}

CDC_AXD = S(
    "https://ec.europa.eu/geographical-indications-register/eambrosia-public-api/api/v1/attachments/5441",
    "Cahier des charges de l’AOC « Auxey-Duresses » (décret n° 2011-1776 du 5 décembre 2011, JORF 7 décembre 2011, eAmbrosia attachment 5441)",
    "INAO / Ministère de l’Agriculture, via European Commission eAmbrosia",
)
DEC_AXD_2011 = S(
    "https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000024926335/2011-12-07",
    "Décret n° 2011-1776 du 5 décembre 2011 relatif à l’AOC « Auxey-Duresses » (JORF n° 0283 du 7 décembre 2011)",
    "Légifrance / Journal officiel",
)
EAMB_AXD_FICHE = S(
    "https://ec.europa.eu/geographical-indications-register/eambrosia-public-api/api/v1/attachments/11574",
    "Single document / fiche technique PDO-FR-A0647 Auxey-Duresses (eAmbrosia attachment 11574)",
    "European Commission, DG AGRI (eAmbrosia)",
)

# (region_id, climat_name, name_local, extra_note)
CLIMATS = [
    ('fr-auxey-duresses-premier-cru-bas-des-duresses', 'Bas des Duresses', 'Auxey-Duresses premier cru Bas des Duresses',
     'Separate official climat from Les Duresses despite the shared element; do not merge or nest.'),
    ('fr-auxey-duresses-premier-cru-climat-du-val', 'Climat du Val', 'Auxey-Duresses premier cru Climat du Val',
     'Named in cahier VI.1a/XI among climats where 3,000 vines/ha minimum density and lyre training may apply (vs general 9,000/ha).'),
    ('fr-auxey-duresses-premier-cru-clos-du-val', 'Clos du Val', 'Auxey-Duresses premier cru Clos du Val',
     'Separate official climat from Climat du Val (superseded 2009 cahier IV lists lieu-dit « Climat du Val (en partie) »).'),
    ('fr-auxey-duresses-premier-cru-la-chapelle', 'La Chapelle', 'Auxey-Duresses premier cru La Chapelle',
     'Shares lieu-dit names with Les Bréterins and Reugne in the superseded 2009 cahier IV table; separate official climat.'),
    ('fr-auxey-duresses-premier-cru-les-breterins', 'Les Bréterins', 'Auxey-Duresses premier cru Les Bréterins', ''),
    ('fr-auxey-duresses-premier-cru-les-duresses', 'Les Duresses', 'Auxey-Duresses premier cru Les Duresses',
     'Cahier X notes Les Duresses straddles Auxey-Duresses and Monthélie territories while IV.1 lists Auxey-Duresses only; separate from Bas des Duresses.'),
    ('fr-auxey-duresses-premier-cru-les-ecussaux', 'Les Ecussaux', 'Auxey-Duresses premier cru Les Ecussaux',
     'Official cahier II spelling is « Les Ecussaux » (no accent, one s after Ecu-).'),
    ('fr-auxey-duresses-premier-cru-les-grands-champs', 'Les Grands Champs', 'Auxey-Duresses premier cru Les Grands Champs', ''),
    ('fr-auxey-duresses-premier-cru-reugne', 'Reugne', 'Auxey-Duresses premier cru Reugne', ''),
]

# Skip bare alias 'la chapelle' colliding with fr-chassagne-montrachet-premier-cru-la-chapelle
SKIP_BARE = {'fr-auxey-duresses-premier-cru-la-chapelle'}
EXTRA_ALIASES = {
    'fr-auxey-duresses-premier-cru-les-ecussaux': ['Auxey-Duresses premier cru Les Écusseaux', 'Les Écusseaux'],
}


def apply_climat(rid, climat, local_name, extra_note):
    p = f'data/regions/{rid}.json'
    d = load(p)
    srcs = [CDC_AXD, DEC_AXD_2011, EAMB_AXD_FICHE]
    d['classification']['year_created'] = {
        'value': 1937,
        'note': (
            'AOC Auxey-Duresses initially recognised by decree of 31 July 1937; first premier cru climat list '
            'recognised 1943 (cahier X); parcel and premier cru parcel areas approved 4–5 November 1981 (IV.2). '
            'Current cahier homologated by décret n° 2011-1776 of 5 December 2011 (JORF 7 December 2011). '
            'Later amendments not proven absent in 2026-12-28 searches.'
        ),
    }
    d['grapes']['permitted'] = ['pinot-noir', 'chardonnay-blanc', 'pinot-blanc', 'pinot-gris']
    d['grapes']['note'] = (
        'Still white or red (cahier III & V, no per-climat colour restriction): whites Chardonnay B and Pinot Blanc B '
        '(no roles stated); reds Pinot Noir N principal, Chardonnay B / Pinot Blanc B / Pinot Gris G accessories '
        '(mixed plantings only, ≤15% total per parcel).'
    )
    d['grapes']['sources'] = [CDC_AXD, EAMB_AXD_FICHE]
    note_part = f' {extra_note}' if extra_note else ''
    d['history'] = {
        'text': (
            f'{climat} is one of 9 official premier cru climats of AOC Auxey-Duresses (cahier II; '
            f'9/9 mapped).{note_part} AOC Auxey-Duresses was recognised by decree of 31 July 1937 (first premier cru '
            'list 1943; parcel areas approved 4–5 November 1981), with the current cahier homologated by décret '
            'n° 2011-1776 of 5 December 2011 (JORF 7 December 2011). Still white or red.'
        ),
        'key_dates': [
            {'year': 1937, 'event': 'AOC Auxey-Duresses initially recognised (decree of 31 July 1937)'},
            {'year': 1943, 'event': 'First premier cru climat list recognised (cahier X)'},
            {'year': 1981, 'event': 'Parcel and premier cru parcel areas approved (4–5 November 1981)'},
            {'year': 2011, 'event': 'Cahier homologated (décret n° 2011-1776 of 5 December 2011, JORF 7 December 2011)'},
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
        cands = [local_name]
        if rid not in SKIP_BARE:
            cands.append(climat)
        cands.extend(EXTRA_ALIASES.get(rid, []))
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in cands) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for rid, climat, local_name, extra_note in CLIMATS:
        apply_climat(rid, climat, local_name, extra_note)
    search_names()
    print(len(CLIMATS), 'regions')
