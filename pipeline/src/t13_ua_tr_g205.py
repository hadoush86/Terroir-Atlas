"""Tier 13, Ukraine (2) & Turkey (1) — final 3 statutory GI wine entries,
group 205 (1 Jan 2027): +3 curated guides (2,458 curated total; UA 2/2 & TR 1/1 COMPLETE).

Covers:
  - Ukraine (2 UK-registered PGIs, DEFRA, 31 Dec 2020):
    Novyj Svit (Novy Svet) (ua-novyj-svit-novy-svet)
    Soniachna Dolyna (Soniachna Dolina) (ua-soniachna-dolyna-soniachna-dolina)
  - Turkey (1 TÜRKPATENT Mahreç işareti No. 1735, registered 7 May 2025):
    Avşa Adakarası Şarabı (tr-avsa-adakarasi-sarabi)

Sources (official only, accessed 2027-01-01):
  - DEFRA UK Protected geographical food and drink names register (gov.uk)
  - TÜRKPATENT (Turkish Patent and Trademark Office): ci.turkpatent.gov.tr/cografi-isaretler/7002

Run before build_curated.py. Safe to run again: idempotent.
"""
import json

from batch9_usa import ROOT
import batch11_spain_italy as b11

ACC = '2027-01-01'
UK_PUB = 'Department for Environment, Food & Rural Affairs (DEFRA), GOV.UK'
TR_PUB = 'TÜRKPATENT (Turkish Patent and Trademark Office), geographical indications register'

UA_TR_ENTRIES = [
    (
        'ua-novyj-svit-novy-svet', 'Novyj Svit (Novy Svet)', 'Новий Світ', 'UA',
        'Protected Geographical Indication (PGI) — UK GI register',
        'UK novii-svit-novyj-svit-novy-svet', 2020, '31 December 2020',
        'Новий Світ / Novyj Svit (Novy Svet) is registered at PGI level on the UK Protected Geographical Food and Drink Names register (DEFRA, 31 December 2020).',
        'Geographical indication listed on the UK GI register (DEFRA, 31 December 2020) as Новий Світ Novyj Svit (Novy Svet).',
        None,
        [
            {
                'url': 'https://www.gov.uk/protected-food-drink-names/novii-svit-novyj-svit-novy-svet',
                'title': 'Protected geographical food and drink names: Новий Світ Novyj Svit (Novy Svet) (GOV.UK)',
                'publisher': UK_PUB,
                'accessed': ACC,
                'tier': 'official',
            },
            {
                'url': 'https://www.gov.uk/protected-food-drink-names',
                'title': 'Protected geographical food and drink names register (GOV.UK)',
                'publisher': UK_PUB,
                'accessed': ACC,
                'tier': 'official',
            },
        ],
        [
            {'id': 'ua-soniachna-dolyna-soniachna-dolina', 'why': 'Fellow UK-registered Ukrainian wine PGI'},
        ],
        ['Novyj Svit', 'Novy Svet', 'Новий Світ', 'Novii Svit'],
    ),
    (
        'ua-soniachna-dolyna-soniachna-dolina', 'Soniachna Dolyna (Soniachna Dolina)', 'Сонячна Долина', 'UA',
        'Protected Geographical Indication (PGI) — UK GI register',
        'UK soniachna-dolina-soniachna-dolyna-soniachna-dolina', 2020, '31 December 2020',
        'Сонячна Долина / Soniachna Dolyna (Soniachna Dolina) is registered at PGI level on the UK Protected Geographical Food and Drink Names register (DEFRA, 31 December 2020).',
        'Geographical indication listed on the UK GI register (DEFRA, 31 December 2020) as Сонячна Долина Soniachna Dolyna (Soniachna Dolina).',
        None,
        [
            {
                'url': 'https://www.gov.uk/protected-food-drink-names/soniachna-dolina-soniachna-dolyna-soniachna-dolina',
                'title': 'Protected geographical food and drink names: Сонячна Долина Soniachna Dolyna (Soniachna Dolina) (GOV.UK)',
                'publisher': UK_PUB,
                'accessed': ACC,
                'tier': 'official',
            },
            {
                'url': 'https://www.gov.uk/protected-food-drink-names',
                'title': 'Protected geographical food and drink names register (GOV.UK)',
                'publisher': UK_PUB,
                'accessed': ACC,
                'tier': 'official',
            },
        ],
        [
            {'id': 'ua-novyj-svit-novy-svet', 'why': 'Fellow UK-registered Ukrainian wine PGI'},
        ],
        ['Soniachna Dolyna', 'Soniachna Dolina', 'Сонячна Долина'],
    ),
    (
        'tr-avsa-adakarasi-sarabi', 'Avşa Adakarası Şarabı', 'Avşa Adakarası Şarabı', 'TR',
        'Mahreç işareti (geographical indication) — TÜRKPATENT No. 1735',
        'TÜRKPATENT 1735', 2025, '7 May 2025 (protected from 20 June 2022)',
        'Avşa Adakarası Şarabı is Turkey’s only nationally registered wine geographical indication (mahreç işareti No. 1735, registered 7 May 2025 under Industrial Property Law No. 6769; application C2022/000191). Registrant: Erdek Chamber of Commerce (Erdek Ticaret Odası). Product: dry red wine made from the Avşa Adakarası grape.',
        'Geographical area: Avşa Island, Marmara district, Balıkesir province, Turkey.',
        'Avşa Adakarası (dry red wine registered under TÜRKPATENT No. 1735).',
        [
            {
                'url': 'https://ci.turkpatent.gov.tr/cografi-isaretler/7002',
                'title': 'Avşa Adakarası Şarabı, mahreç işareti No. 1735 (TÜRKPATENT)',
                'publisher': TR_PUB,
                'accessed': ACC,
                'tier': 'official',
            },
        ],
        [],
        ['Avşa Adakarası Şarabı', 'Avsa Adakarasi Sarabi', 'Avşa Adakarası wine', 'Avşa Adakarası'],
    ),
]


def apply_ua_tr():
    sp = ROOT / 'data/web/search.json'
    sj = json.loads(sp.read_text('utf8'))
    by_s = {(x['k'], x['id']): x for x in sj}

    for (rid, disp, local_name, _cc, lvl, reg_id, year, reg_date, story, area_desc, _gn, srcs, _tl, aliases) in UA_TR_ENTRIES:
        p = ROOT / f'data/regions/{rid}.json'
        d = json.loads(p.read_text('utf8'))
        d['history'] = {
            'text': story,
            'key_dates': [
                {'year': year, 'event': f'Registered as {lvl} ({reg_id}) on {reg_date}'},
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
    apply_ua_tr()
    print(f'{len(UA_TR_ENTRIES)} Ukraine & Turkey statutory GI entries updated (UA & TR COMPLETE)')
