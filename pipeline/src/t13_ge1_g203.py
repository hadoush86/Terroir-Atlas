"""Tier 13, Georgia Pack 1 — 12 Sakpatenti Protected Designations of Origin (A–O),
group 203 (1 Jan 2027): +12 curated guides (2,443 curated total; 12 of 24 remaining Georgian PDOs done).

Covers the first 12 uncurated Georgian PDOs registered with Sakpatenti and published by
the National Wine Agency of Georgia (wine.gov.ge/En/Wine):
  Akhasheni, Akhmeta (Akhmetis Mtsvane), Akhoebi, Asuretuli Shala, Bolnisi, Kardenakhi,
  Kisi of Magraani (Magraanis Kisi), Kotekhi, Kvareli, Lechkhumi, Obcha, Okami.

Sources (official only, accessed 2027-01-01):
  - National Wine Agency of Georgia (LEPL, Ministry of Environmental Protection and Agriculture): wine.gov.ge/En/Wine
  - DEFRA UK Protected geographical food and drink names register (gov.uk) where protected under the UK–Georgia agreement

Run before build_curated.py. Safe to run again: idempotent.
"""
import json

from batch9_usa import ROOT
import batch11_spain_italy as b11

ACC = '2027-01-01'
NWA_PUB = 'National Wine Agency of Georgia (LEPL, Ministry of Environmental Protection and Agriculture)'
UK_PUB = 'Department for Environment, Food & Rural Affairs (DEFRA), GOV.UK'


def ge_srcs(nwa_url, disp, uk_url=None):
    srcs = [
        {
            'url': 'https://wine.gov.ge/En/Wine',
            'title': 'Protected Designations of Origin (PDO) of Georgia',
            'publisher': NWA_PUB,
            'accessed': ACC,
            'tier': 'official',
        },
        {
            'url': nwa_url,
            'title': f'National Wine Agency of Georgia: {disp}',
            'publisher': NWA_PUB,
            'accessed': ACC,
            'tier': 'official',
        },
    ]
    if uk_url:
        srcs.append({
            'url': uk_url,
            'title': f'Protected geographical food and drink names: {disp} (GOV.UK)',
            'publisher': UK_PUB,
            'accessed': ACC,
            'tier': 'official',
        })
    return srcs


# Each entry:
#   rid, disp, local_ge, reg_id, year, reg_date, nwa_url, uk_url, area_note, try_list, aliases
GE_PACK1 = [
    (
        'ge-akhasheni', 'Akhasheni', 'ახაშენი', 'Sakpatenti AO No. 4', 2005, '30 August 2005',
        'https://wine.gov.ge/En/Wine/4',
        'https://www.gov.uk/protected-food-drink-names/axasheni-akhasheni',
        'Registered Georgian Appellation of Origin listed under Kakheti (descriptive viticultural region, not a legal unit) by the National Wine Agency. Also protected in the UK (31 December 2020, UK–Georgia agreement).',
        [
            {'id': 'ge-mukuzani', 'why': 'Neighbouring Kakheti PDO registered with Sakpatenti'},
            {'id': 'ge-gurjaani', 'why': 'Neighbouring Kakheti PDO'},
            {'id': 'ge-kindzmarauli', 'why': 'Well-known Kakheti PDO in eastern Georgia'},
        ],
        ['Akhasheni', 'Axasheni', 'ახაშენი'],
    ),
    (
        'ge-akhmeta', 'Akhmeta (Akhmetis Mtsvane)', 'ახმეტა (ახმეტის მწვანე)', 'Sakpatenti AO No. 979', 2020, '11 May 2020',
        'https://wine.gov.ge/En/Wine/1023',
        None,
        'Registered Georgian Appellation of Origin listed under Kakheti (descriptive viticultural region, not a legal unit) by the National Wine Agency.',
        [
            {'id': 'ge-tsinandali', 'why': 'Kakheti PDO in eastern Georgia'},
            {'id': 'ge-manavi', 'why': 'Kakheti PDO registered with Sakpatenti'},
            {'id': 'ge-akhoebi', 'why': 'Fellow Kakheti PDO registered in 2020'},
        ],
        ['Akhmeta', 'Akhmetis Mtsvane', 'ახმეტა', 'ახმეტის მწვანე'],
    ),
    (
        'ge-akhoebi', 'Akhoebi', 'ახოები', 'Sakpatenti AO No. 980', 2020, '29 May 2020',
        'https://wine.gov.ge/En/Wine/1025',
        None,
        'Registered Georgian Appellation of Origin listed under Kakheti (descriptive viticultural region, not a legal unit) by the National Wine Agency.',
        [
            {'id': 'ge-kardenakhi', 'why': 'Fellow Kakheti PDO'},
            {'id': 'ge-akhmeta', 'why': 'Fellow Kakheti PDO registered in 2020'},
            {'id': 'ge-tsinandali', 'why': 'Historic Kakheti PDO'},
        ],
        ['Akhoebi', 'ახოები'],
    ),
    (
        'ge-asuretuli-shala', 'Asuretuli Shala', 'ასურეთული შალა', 'Sakpatenti AO No. 984', 2022, '24 November 2022',
        'https://wine.gov.ge/En/Wine/1029',
        None,
        'Registered Georgian Appellation of Origin (Sakpatenti AO No. 984) published by the National Wine Agency of Georgia.',
        [
            {'id': 'ge-bolnisi', 'why': 'Neighbouring Georgian PDO registered in 2019'},
            {'id': 'ge-okami', 'why': 'Fellow Georgian PDO registered in 2022'},
            {'id': 'ge-atenuri', 'why': 'Fellow Georgian PDO in central/eastern Georgia'},
        ],
        ['Asuretuli Shala', 'ასურეთული შალა'],
    ),
    (
        'ge-bolnisi', 'Bolnisi', 'ბოლნისი', 'Sakpatenti AO No. 976', 2019, '4 March 2019',
        'https://wine.gov.ge/En/Wine/22',
        None,
        'Registered Georgian Appellation of Origin (Sakpatenti AO No. 976) published by the National Wine Agency of Georgia.',
        [
            {'id': 'ge-asuretuli-shala', 'why': 'Fellow Georgian PDO registered in 2022'},
            {'id': 'ge-atenuri', 'why': 'Georgian PDO in Kartli'},
            {'id': 'ge-manavi', 'why': 'Georgian PDO registered with Sakpatenti'},
        ],
        ['Bolnisi', 'ბოლნისი'],
    ),
    (
        'ge-kardenakhi', 'Kardenakhi', 'კარდენახი', 'Sakpatenti AO No. 795', 2007, '10 December 2007',
        'https://wine.gov.ge/En/Wine/8',
        'https://www.gov.uk/protected-food-drink-names/kardenaxi-kardenakhi',
        'Registered Georgian Appellation of Origin listed under Kakheti (descriptive viticultural region, not a legal unit) by the National Wine Agency. Also protected in the UK (31 December 2020, UK–Georgia agreement).',
        [
            {'id': 'ge-gurjaani', 'why': 'Neighbouring Kakheti PDO'},
            {'id': 'ge-akhasheni', 'why': 'Fellow Kakheti PDO protected in the UK'},
            {'id': 'ge-kotekhi', 'why': 'Fellow Kakheti PDO registered in 2007'},
        ],
        ['Kardenakhi', 'Kardenaxi', 'კარდენახი'],
    ),
    (
        'ge-kisi-magraani', 'Magraanis Kisi', 'მაღრაანის ქისი', 'Sakpatenti AO No. 981', 2021, '31 May 2021',
        'https://wine.gov.ge/En/Wine/1026',
        None,
        'Registered Georgian Appellation of Origin listed under Kakheti (descriptive viticultural region, not a legal unit) by the National Wine Agency.',
        [
            {'id': 'ge-akhmeta', 'why': 'Fellow Kakheti PDO'},
            {'id': 'ge-tsinandali', 'why': 'Historic Kakheti PDO'},
            {'id': 'ge-napareuli', 'why': 'Fellow Kakheti PDO'},
        ],
        ['Magraanis Kisi', 'Kisi Magraani', 'მაღრაანის ქისი'],
    ),
    (
        'ge-kotekhi', 'Kotekhi', 'კოტეხი', 'Sakpatenti AO No. 799', 2007, '12 October 2007',
        'https://wine.gov.ge/En/Wine/20',
        'https://www.gov.uk/protected-food-drink-names/kotexi-kotekhi',
        'Registered Georgian Appellation of Origin listed under Kakheti (descriptive viticultural region, not a legal unit) by the National Wine Agency. Also protected in the UK (31 December 2020, UK–Georgia agreement).',
        [
            {'id': 'ge-gurjaani', 'why': 'Neighbouring Kakheti PDO'},
            {'id': 'ge-kardenakhi', 'why': 'Fellow Kakheti PDO registered in 2007'},
            {'id': 'ge-mukuzani', 'why': 'Fellow Kakheti PDO'},
        ],
        ['Kotekhi', 'Kotexi', 'კოტეხი'],
    ),
    (
        'ge-kvareli', 'Kvareli', 'ყვარელი', 'Sakpatenti AO No. 798', 2007, '10 December 2007',
        'https://wine.gov.ge/En/Wine/17',
        'https://www.gov.uk/protected-food-drink-names/qvareli-kvareli',
        'Registered Georgian Appellation of Origin listed under Kakheti (descriptive viticultural region, not a legal unit) by the National Wine Agency. Also protected in the UK (31 December 2020, UK–Georgia agreement).',
        [
            {'id': 'ge-kindzmarauli', 'why': 'Neighbouring Kakheti PDO'},
            {'id': 'ge-napareuli', 'why': 'Fellow Kakheti PDO'},
            {'id': 'ge-mukuzani', 'why': 'Fellow Kakheti PDO'},
        ],
        ['Kvareli', 'Qvareli', 'ყვარელი'],
    ),
    (
        'ge-lechkhumi', 'Lechkhumi', 'ლეჩხუმი', 'Sakpatenti AO No. 987', 2025, '7 April 2025',
        'https://wine.gov.ge/En/Wine/1032',
        None,
        'Registered Georgian Appellation of Origin (Sakpatenti AO No. 987, registered 7 April 2025) published by the National Wine Agency of Georgia.',
        [
            {'id': 'ge-khvanchkara', 'why': 'Well-known western Georgian PDO in neighbouring Racha'},
            {'id': 'ge-okami', 'why': 'Fellow recently registered Georgian PDO'},
            {'id': 'ge-obcha', 'why': 'Fellow recently registered western Georgian PDO'},
        ],
        ['Lechkhumi', 'ლეჩხუმი'],
    ),
    (
        'ge-obcha', 'Obcha', 'ობჩა', 'Sakpatenti AO No. 986', 2024, '19 December 2024',
        'https://wine.gov.ge/En/Wine/1031',
        None,
        'Registered Georgian Appellation of Origin (Sakpatenti AO No. 986, registered 19 December 2024) published by the National Wine Agency of Georgia.',
        [
            {'id': 'ge-lechkhumi', 'why': 'Fellow recently registered Georgian PDO'},
            {'id': 'ge-khvanchkara', 'why': 'Western Georgian PDO'},
            {'id': 'ge-okami', 'why': 'Fellow recently registered Georgian PDO'},
        ],
        ['Obcha', 'ობჩა'],
    ),
    (
        'ge-okami', 'Okami', 'ოკამი', 'Sakpatenti AO No. 985', 2022, '12 December 2022',
        'https://wine.gov.ge/En/Wine/1030',
        None,
        'Registered Georgian Appellation of Origin (Sakpatenti AO No. 985, registered 12 December 2022) published by the National Wine Agency of Georgia.',
        [
            {'id': 'ge-atenuri', 'why': 'Fellow Kartli-area Georgian PDO'},
            {'id': 'ge-asuretuli-shala', 'why': 'Fellow Georgian PDO registered in 2022'},
            {'id': 'ge-bolnisi', 'why': 'Fellow Georgian PDO registered in 2019'},
        ],
        ['Okami', 'ოკამი'],
    ),
]


def apply_ge1():
    sp = ROOT / 'data/web/search.json'
    sj = json.loads(sp.read_text('utf8'))
    by_s = {(x['k'], x['id']): x for x in sj}

    for (rid, disp, local_ge, reg_id, year, reg_date, nwa_url, uk_url, area_note, _tl, aliases) in GE_PACK1:
        p = ROOT / f'data/regions/{rid}.json'
        d = json.loads(p.read_text('utf8'))
        srcs = ge_srcs(nwa_url, disp, uk_url)

        d['history'] = {
            'text': (
                f'{disp} ({local_ge}) is a Protected Designation of Origin (Appellation of Origin) '
                f'in Georgia, registered with Sakpatenti as {reg_id} on {reg_date}.'
            ),
            'key_dates': [
                {'year': year, 'event': f'Registered with Sakpatenti as {reg_id} ({reg_date})'},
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
    apply_ge1()
    print(f'{len(GE_PACK1)} Georgia Pack 1 Sakpatenti PDOs updated (12 of 24 remaining done)')
