"""Tier 13, France DGC Pack 34 (Clairette du Languedoc), group 135 (29 Dec 2026): 11 commune DGCs (2,843 curated total).

Parent: fr-clairette-du-languedoc. Curates all 11 official named commune DGCs (11/11 match both directions,
exact spelling 11/11, no generic entry). Still white and white liqueur wines only; Clairette B exclusively (100%).
Note: skips bare alias 'cabrieres' on fr-clairette-du-languedoc-cabrieres to avoid colliding with the separate
AOC Languedoc DGC fr-languedoc-cabrieres (red/rosé).
Run after t13_fr30_g134.py, before build_curated.py. Safe to run again: every value is set, not appended.
All BO Agri / Légifrance / eAmbrosia records cited here were read on 28 December 2026.
"""
import json

import batch11_spain_italy as b11
from batch9_usa import ROOT, load

ACC = "2026-12-28"
S = lambda u, t, p, tier="official": {"url": u, "title": t, "publisher": p, "accessed": ACC, "tier": tier}

CDC_CLD = S(
    "https://info.agriculture.gouv.fr/boagri/document_administratif-7b3c14e3-4105-489a-91a6-3e8b7ee78017/telechargement",
    "Cahier des charges de l’AOC « Clairette du Languedoc » (décret n° 2011-1389 du 26 octobre 2011, JORF 29 octobre 2011)",
    "Ministère de l’Agriculture (BO Agri) / INAO",
)
DEC_CLD_2011 = S(
    "https://www.legifrance.gouv.fr/jorf/jo/2011/10/29/0252",
    "JORF n° 0252 du 29 octobre 2011 — Décret n° 2011-1389 du 26 octobre 2011 relatif à l’AOC « Clairette du Languedoc »",
    "Légifrance / Journal officiel",
)
EAMB_CLD_FICHE = S(
    "https://ec.europa.eu/geographical-indications-register/eambrosia-public-api/api/v1/attachments/10621",
    "Single document / fiche technique PDO-FR-A0486 Clairette du Languedoc (eAmbrosia attachment 10621, 12 December 2011)",
    "European Commission, DG AGRI (eAmbrosia)",
)

# (region_id, commune_name, name_local, extra_note)
COMMUNES = [
    ('fr-clairette-du-languedoc-adissan', 'Adissan', 'Clairette du Languedoc Adissan', ''),
    ('fr-clairette-du-languedoc-aspiran', 'Aspiran', 'Clairette du Languedoc Aspiran', ''),
    ('fr-clairette-du-languedoc-cabrieres', 'Cabrières', 'Clairette du Languedoc Cabrières',
     'Distinct from the separate AOC « Languedoc » commune DGC Cabrières (red/rosé) and from Lieuran-Cabrières.'),
    ('fr-clairette-du-languedoc-ceyras', 'Ceyras', 'Clairette du Languedoc Ceyras', ''),
    ('fr-clairette-du-languedoc-fontes', 'Fontès', 'Clairette du Languedoc Fontès', ''),
    ('fr-clairette-du-languedoc-le-bosc', 'Le Bosc', 'Clairette du Languedoc Le Bosc',
     'Article « Le » with capital L is part of the official commune name (cahier IV.1).'),
    ('fr-clairette-du-languedoc-lieuran-cabrieres', 'Lieuran-Cabrières', 'Clairette du Languedoc Lieuran-Cabrières',
     'The hyphenated spelling follows the EU register (eAmbrosia); distinct from both Clairette du Languedoc Cabrières and Languedoc Cabrières.'),
    ('fr-clairette-du-languedoc-nizas', 'Nizas', 'Clairette du Languedoc Nizas', ''),
    ('fr-clairette-du-languedoc-paulhan', 'Paulhan', 'Clairette du Languedoc Paulhan', ''),
    ('fr-clairette-du-languedoc-peret', 'Péret', 'Clairette du Languedoc Péret', ''),
    ('fr-clairette-du-languedoc-saint-andre-de-sangonis', 'Saint-André-de-Sangonis', 'Clairette du Languedoc Saint-André-de-Sangonis', ''),
]

# Skip bare alias 'cabrieres' colliding with AOC Languedoc DGC fr-languedoc-cabrieres
SKIP_BARE = {'fr-clairette-du-languedoc-cabrieres'}


def apply_commune(rid, commune, local_name, extra_note):
    p = f'data/regions/{rid}.json'
    d = load(p)
    srcs = [CDC_CLD, DEC_CLD_2011, EAMB_CLD_FICHE]
    d['classification']['year_created'] = {
        'value': 1948,
        'note': (
            'AOC Clairette du Languedoc initially recognised by decree of 28 September 1948; parcel area approved '
            '3 April 1951 (cahier IV.2). Current cahier homologated by décret n° 2011-1389 of 26 October 2011 '
            '(JORF 29 October 2011). This was last checked on 28 December 2026, so a later amendment may exist.'
        ),
    }
    d['grapes']['permitted'] = ['clairette-blanche']
    d['grapes']['note'] = (
        'Still white and white liqueur wines only (cahier III & V): Clairette B exclusively (100%, no accessory '
        'varieties; clairette rose is not admitted). Enrichment is prohibited (IX.1b).'
    )
    d['grapes']['sources'] = [CDC_CLD, EAMB_CLD_FICHE]
    note_part = f' {extra_note}' if extra_note else ''
    d['history'] = {
        'text': (
            f'{commune} is one of 11 official Hérault commune DGCs whose name may complete AOC Clairette du Languedoc '
            f'for still white and white liqueur wines (cahier II.1, IV.1 & XII).{note_part} AOC Clairette du Languedoc '
            'was recognised by decree of 28 September 1948 (parcel area approved 3 April 1951); current cahier '
            'homologated by décret n° 2011-1389 of 26 October 2011 (JORF 29 October 2011). Still white (dry/moelleux '
            'up to 45 g/l, or Rancio) and white liqueur wines, 100% Clairette B.'
        ),
        'key_dates': [
            {'year': 1948, 'event': 'AOC Clairette du Languedoc initially recognised (decree of 28 September 1948)'},
            {'year': 1951, 'event': 'Parcel area approved (3 April 1951)'},
            {'year': 2011, 'event': 'Cahier homologated (décret n° 2011-1389 of 26 October 2011, JORF 29 October 2011)'},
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
    for rid, commune, local_name, _en in COMMUNES:
        e = by['region', rid]
        cands = [local_name]
        if rid not in SKIP_BARE:
            cands.append(commune)
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in cands) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for rid, commune, local_name, extra_note in COMMUNES:
        apply_commune(rid, commune, local_name, extra_note)
    search_names()
    print(len(COMMUNES), 'regions')
