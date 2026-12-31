"""Tier 13, Georgia Pack 2 — final 12 Sakpatenti Protected Designations of Origin (O–Z),
group 204 (1 Jan 2027): +12 curated guides (2,455 curated total; GEORGIA 33/33 100% COMPLETE).

Covers the final 12 uncurated Georgian PDOs registered with Sakpatenti and published by
the National Wine Agency of Georgia (wine.gov.ge/En/Wine):
  Okureshis Usakhelouri, Racha, Salkhinos Ojaleshi, Khashmis Saperavi, Sazanos Otskhanuri,
  Sviri, Teliani, Tibaani, Tsarapi, Tvishi, Vazisubani, Zegaani.

Sources (official only, accessed 2027-01-01):
  - National Wine Agency of Georgia (LEPL, Ministry of Environmental Protection and Agriculture): wine.gov.ge/En/Wine
  - DEFRA UK Protected geographical food and drink names register (gov.uk) where protected under the UK–Georgia agreement

Run before build_curated.py. Safe to run again: idempotent.
"""
import json

from batch9_usa import ROOT
import batch11_spain_italy as b11
from t13_ge1_g203 import ge_srcs

# Each entry:
#   rid, disp, local_ge, reg_id, year, reg_date, nwa_url, uk_url, area_note, try_list, aliases
GE_PACK2 = [
    (
        'ge-okureshis-usakhelouri', 'Okureshis Usakhelouri', 'ოყურეშის უსახელოური', 'Sakpatenti AO No. 983', 2022, '30 August 2022',
        'https://wine.gov.ge/En/Wine/1028',
        None,
        'Registered Georgian Appellation of Origin (Sakpatenti AO No. 983, registered 30 August 2022) published by the National Wine Agency of Georgia.',
        [
            {'id': 'ge-lechkhumi', 'why': 'Fellow western Georgian PDO registered in 2025'},
            {'id': 'ge-tvishi', 'why': 'Fellow Racha-Lechkhumi area PDO'},
            {'id': 'ge-khvanchkara', 'why': 'Well-known western Georgian PDO in neighbouring Racha'},
        ],
        ['Okureshis Usakhelouri', 'Okureshi', 'ოყურეშის უსახელოური'],
    ),
    (
        'ge-racha', 'Racha', 'რაჭა', 'Sakpatenti AO No. 989', 2025, '7 April 2025',
        'https://wine.gov.ge/En/Wine/1033',
        None,
        'Registered Georgian Appellation of Origin (Sakpatenti AO No. 989, registered 7 April 2025) published by the National Wine Agency of Georgia.',
        [
            {'id': 'ge-khvanchkara', 'why': 'Historic PDO within Racha'},
            {'id': 'ge-lechkhumi', 'why': 'Companion PDO registered on the same date (7 April 2025)'},
            {'id': 'ge-tvishi', 'why': 'Fellow Racha-Lechkhumi area PDO'},
        ],
        ['Racha', 'რაჭა'],
    ),
    (
        'ge-salkhino-ojaleshi', 'Salkhinos Ojaleshi', 'სალხინოს ოჯალეში', 'Sakpatenti AO No. 977', 2020, '30 March 2020',
        'https://wine.gov.ge/En/Wine/1022',
        None,
        'Registered Georgian Appellation of Origin (Sakpatenti AO No. 977, registered 30 March 2020) published by the National Wine Agency of Georgia.',
        [
            {'id': 'ge-okureshis-usakhelouri', 'why': 'Fellow western Georgian single-variety PDO'},
            {'id': 'ge-racha', 'why': 'Fellow western Georgian PDO'},
            {'id': 'ge-sviri', 'why': 'Fellow western Georgian PDO'},
        ],
        ['Salkhinos Ojaleshi', 'Salkhino Ojaleshi', 'სალხინოს ოჯალეში'],
    ),
    (
        'ge-saperavi-khashmi', 'Khashmis Saperavi', 'ხაშმის საფერავი', 'Sakpatenti AO No. 975', 2018, '6 April 2018',
        'https://wine.gov.ge/En/Wine/21',
        None,
        'Registered Georgian Appellation of Origin listed under Kakheti (descriptive viticultural region, not a legal unit) by the National Wine Agency.',
        [
            {'id': 'ge-manavi', 'why': 'Neighbouring Kakheti PDO'},
            {'id': 'ge-mukuzani', 'why': 'Fellow Kakheti PDO'},
            {'id': 'ge-akhasheni', 'why': 'Fellow Kakheti PDO'},
        ],
        ['Khashmis Saperavi', 'Saperavi Khashmi', 'Khashmi Saperavi', 'ხაშმის საფერავი'],
    ),
    (
        'ge-sazanos-otskhanuri', 'Sazanos Otskhanuri', 'საზანოს ოცხანური', 'Sakpatenti AO No. 990', 2025, '30 September 2025',
        'https://wine.gov.ge/En/Wine/1034',
        None,
        'Registered Georgian Appellation of Origin (Sakpatenti AO No. 990, registered 30 September 2025) published by the National Wine Agency of Georgia.',
        [
            {'id': 'ge-obcha', 'why': 'Fellow recently registered western Georgian PDO'},
            {'id': 'ge-sviri', 'why': 'Fellow western Georgian PDO'},
            {'id': 'ge-lechkhumi', 'why': 'Fellow 2025 Georgian PDO'},
        ],
        ['Sazanos Otskhanuri', 'საზანოს ოცხანური'],
    ),
    (
        'ge-sviri', 'Sviri', 'სვირი', 'Sakpatenti AO No. 793', 2007, '10 December 2007',
        'https://wine.gov.ge/En/Wine/13',
        'https://www.gov.uk/protected-food-drink-names/sviri-sviri',
        'Registered Georgian Appellation of Origin listed under Imereti (descriptive viticultural region, not a legal unit) by the National Wine Agency. Also protected in the UK (31 December 2020, UK–Georgia agreement).',
        [
            {'id': 'ge-obcha', 'why': 'Fellow Imereti-area Georgian PDO'},
            {'id': 'ge-sazanos-otskhanuri', 'why': 'Fellow recently registered western Georgian PDO'},
            {'id': 'ge-tvishi', 'why': 'Fellow western Georgian PDO protected in the UK'},
        ],
        ['Sviri', 'სვირი'],
    ),
    (
        'ge-teliani', 'Teliani', 'თელიანი', 'Sakpatenti AO No. 791', 2007, '10 December 2007',
        'https://wine.gov.ge/En/Wine/7',
        'https://www.gov.uk/protected-food-drink-names/teliani-teliani',
        'Registered Georgian Appellation of Origin listed under Kakheti (descriptive viticultural region, not a legal unit) by the National Wine Agency. Also protected in the UK (31 December 2020, UK–Georgia agreement).',
        [
            {'id': 'ge-tsinandali', 'why': 'Neighbouring Kakheti PDO'},
            {'id': 'ge-mukuzani', 'why': 'Fellow Kakheti PDO'},
            {'id': 'ge-vazisubani', 'why': 'Fellow Kakheti PDO protected in the UK'},
        ],
        ['Teliani', 'თელიანი'],
    ),
    (
        'ge-tibaani', 'Tibaani', 'ტიბაანი', 'Sakpatenti AO No. 796', 2007, '10 December 2007',
        'https://wine.gov.ge/En/Wine/15',
        'https://www.gov.uk/protected-food-drink-names/tibaani-tibaani',
        'Registered Georgian Appellation of Origin listed under Kakheti (descriptive viticultural region, not a legal unit) by the National Wine Agency. Also protected in the UK (31 December 2020, UK–Georgia agreement).',
        [
            {'id': 'ge-kardenakhi', 'why': 'Fellow Kakheti PDO registered in 2007'},
            {'id': 'ge-gurjaani', 'why': 'Fellow Kakheti PDO'},
            {'id': 'ge-tsarapi', 'why': 'Fellow Kakheti PDO'},
        ],
        ['Tibaani', 'ტიბაანი'],
    ),
    (
        'ge-tsarapi', 'Tsarapi', 'წარაფი', 'Sakpatenti AO No. 978', 2020, '11 May 2020',
        'https://wine.gov.ge/En/Wine/1024',
        None,
        'Registered Georgian Appellation of Origin listed under Kakheti (descriptive viticultural region, not a legal unit) by the National Wine Agency.',
        [
            {'id': 'ge-kardenakhi', 'why': 'Neighbouring Kakheti PDO'},
            {'id': 'ge-akhmeta', 'why': 'Fellow Kakheti PDO registered on 11 May 2020'},
            {'id': 'ge-akhoebi', 'why': 'Fellow Kakheti PDO registered in May 2020'},
        ],
        ['Tsarapi', 'წარაფი'],
    ),
    (
        'ge-tvishi', 'Tvishi', 'ტვიში', 'Sakpatenti AO No. 797', 2007, '10 December 2007',
        'https://wine.gov.ge/En/Wine/14',
        'https://www.gov.uk/protected-food-drink-names/tvishi-tvishi',
        'Registered Georgian Appellation of Origin listed under Racha-Lechkhumi (descriptive viticultural region, not a legal unit) by the National Wine Agency. Also protected in the UK (31 December 2020, UK–Georgia agreement).',
        [
            {'id': 'ge-lechkhumi', 'why': 'Fellow Lechkhumi-area PDO registered in 2025'},
            {'id': 'ge-okureshis-usakhelouri', 'why': 'Fellow Lechkhumi-area PDO'},
            {'id': 'ge-khvanchkara', 'why': 'Well-known neighbouring Racha PDO'},
        ],
        ['Tvishi', 'ტვიში'],
    ),
    (
        'ge-vazisubani', 'Vazisubani', 'ვაზისუბანი', 'Sakpatenti AO No. 794', 2007, '10 December 2007',
        'https://wine.gov.ge/En/Wine/6',
        'https://www.gov.uk/protected-food-drink-names/vazisubani-vazisubani',
        'Registered Georgian Appellation of Origin listed under Kakheti (descriptive viticultural region, not a legal unit) by the National Wine Agency. Also protected in the UK (31 December 2020, UK–Georgia agreement).',
        [
            {'id': 'ge-mukuzani', 'why': 'Neighbouring Kakheti PDO'},
            {'id': 'ge-teliani', 'why': 'Fellow Kakheti PDO registered in 2007'},
            {'id': 'ge-gurjaani', 'why': 'Fellow Kakheti PDO'},
        ],
        ['Vazisubani', 'ვაზისუბანი'],
    ),
    (
        'ge-zegaani', 'Zegaani', 'ზეგაანი', 'Sakpatenti AO No. 982', 2022, '30 August 2022',
        'https://wine.gov.ge/En/Wine/1027',
        None,
        'Registered Georgian Appellation of Origin (Sakpatenti AO No. 982, registered 30 August 2022) published by the National Wine Agency of Georgia.',
        [
            {'id': 'ge-mukuzani', 'why': 'Fellow Kakheti-area Georgian PDO'},
            {'id': 'ge-akhasheni', 'why': 'Fellow Kakheti-area Georgian PDO'},
            {'id': 'ge-okureshis-usakhelouri', 'why': 'Companion PDO registered on 30 August 2022'},
        ],
        ['Zegaani', 'ზეგაანი'],
    ),
]


def apply_ge2():
    sp = ROOT / 'data/web/search.json'
    sj = json.loads(sp.read_text('utf8'))
    by_s = {(x['k'], x['id']): x for x in sj}

    for (rid, disp, local_ge, reg_id, year, reg_date, nwa_url, uk_url, _area_note, _tl, aliases) in GE_PACK2:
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
    apply_ge2()
    print(f'{len(GE_PACK2)} Georgia Pack 2 Sakpatenti PDOs updated (GEORGIA 33/33 COMPLETE)')
