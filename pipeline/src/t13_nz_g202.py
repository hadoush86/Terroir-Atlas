"""Tier 13, New Zealand — final 4 IPONZ Geographical Indications,
group 202 (31 Dec 2026): +4 curated guides (2,431 curated total; NEW ZEALAND 22/22 100% COMPLETE).

Covers the final 4 uncurated New Zealand wine GIs registered by IPONZ under the
Geographical Indications (Wine and Spirits) Registration Act 2006:
  - Auckland (IPONZ IP 1018, Registered GI, 2018; parent of Kumeu, Matakana, Waiheke Island)
  - Central Hawke's Bay (IPONZ IP 1020, Registered GI, 2019; within Hawke's Bay)
  - North Island (IPONZ IP 1002, Enduring GI by statute, 2017)
  - South Island (IPONZ IP 1003, Enduring GI by statute, 2017)

Run before build_curated.py. Safe to run again: idempotent.
"""
import json

from batch9_usa import ROOT
import batch11_spain_italy as b11

ACC = '2026-12-31'
IPONZ_URL = 'https://www.iponz.govt.nz/get-ip/geographical-indications/register/downloadExport'
IPONZ_TITLE = 'New Zealand Geographical Indications Register (export)'
IPONZ_PUB = 'Intellectual Property Office of New Zealand (IPONZ)'


def nz_srcs():
    return [
        {
            'url': IPONZ_URL,
            'title': IPONZ_TITLE,
            'publisher': IPONZ_PUB,
            'accessed': ACC,
            'tier': 'official',
        }
    ]


NZ_FINAL4 = [
    (
        'nz-auckland', 'Auckland', 'Registered GI', 'IPONZ IP 1018', 2018,
        'Registered New Zealand wine geographical indication covering the Auckland region on the North Island, encompassing the registered sub-regions of Kumeu, Matakana, and Waiheke Island.',
        [
            {'id': 'nz-kumeu', 'why': 'Registered GI sub-region within Auckland'},
            {'id': 'nz-matakana', 'why': 'Registered GI sub-region in northern Auckland'},
            {'id': 'nz-waiheke-island', 'why': 'Registered island GI sub-region within Auckland'},
        ],
        ['Auckland', 'Auckland GI'],
    ),
    (
        'nz-central-hawke-s-bay', "Central Hawke's Bay", 'Registered GI', 'IPONZ IP 1020', 2019,
        "Registered New Zealand wine geographical indication located within the larger Hawke's Bay GI (parent derived by spatial containment of official IPONZ boundaries, >= 90% of area within nz-hawke-s-bay).",
        [
            {'id': 'nz-hawke-s-bay', 'why': "Parent registered GI encompassing Central Hawke's Bay"},
            {'id': 'nz-gimblett-gravels', 'why': "Neighbouring winegrowing area in Hawke's Bay"},
            {'id': 'nz-north-island', 'why': 'Enduring North Island statutory GI'},
        ],
        ["Central Hawke's Bay", 'Central Hawkes Bay', "Central Hawke's Bay GI"],
    ),
    (
        'nz-north-island', 'North Island', 'Enduring GI (statute)', 'IPONZ IP 1002', 2017,
        'Enduring New Zealand wine geographical indication established directly by statute under the Geographical Indications (Wine and Spirits) Registration Act 2006, covering the entire North Island.',
        [
            {'id': 'nz-hawke-s-bay', 'why': 'Major registered North Island GI'},
            {'id': 'nz-auckland', 'why': 'Registered North Island GI'},
            {'id': 'nz-south-island', 'why': 'Companion enduring South Island statutory GI'},
        ],
        ['North Island', 'North Island GI'],
    ),
    (
        'nz-south-island', 'South Island', 'Enduring GI (statute)', 'IPONZ IP 1003', 2017,
        'Enduring New Zealand wine geographical indication established directly by statute under the Geographical Indications (Wine and Spirits) Registration Act 2006, covering the entire South Island.',
        [
            {'id': 'nz-central-otago', 'why': 'Registered South Island GI'},
            {'id': 'nz-canterbury', 'why': 'Registered South Island GI'},
            {'id': 'nz-north-island', 'why': 'Companion enduring North Island statutory GI'},
        ],
        ['South Island', 'South Island GI'],
    ),
]


def apply_nz():
    sp = ROOT / 'data/web/search.json'
    sj = json.loads(sp.read_text('utf8'))
    by_s = {(x['k'], x['id']): x for x in sj}
    srcs = nz_srcs()

    for (rid, disp, lvl, reg_id, year, area_desc, _tl, aliases) in NZ_FINAL4:
        p = ROOT / f'data/regions/{rid}.json'
        d = json.loads(p.read_text('utf8'))
        d['history'] = {
            'text': (
                f'{disp} is {"an" if lvl[0] in "AEIOU" else "a"} {lvl} ({reg_id}) on the New Zealand Geographical Indications Register '
                f'(IPONZ), registered in {year} under the Geographical Indications (Wine and Spirits) '
                f'Registration Act 2006.'
            ),
            'key_dates': [
                {'year': year, 'event': f'Registered as {lvl} ({reg_id}) with IPONZ under the 2006 Act'},
            ],
            'sources': srcs,
        }
        p.write_text(json.dumps(d, ensure_ascii=False, indent=1), 'utf8')

        if ('region', rid) in by_s:
            se = by_s['region', rid]
            norms = list(se.get('n', []))
            for a in aliases:
                na = b11.norm(a)
                if na not in norms:
                    norms.append(na)
            se['n'] = norms

    sp.write_text(json.dumps(sj, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    apply_nz()
    print(f'{len(NZ_FINAL4)} New Zealand IPONZ GI appellations updated (NEW ZEALAND 22/22 COMPLETE)')
