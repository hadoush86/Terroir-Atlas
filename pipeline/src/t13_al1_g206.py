"""Tier 13, Albania Pack 1 — 18 UK-registered Albanian Wine PGIs (A–K),
group 206 (1 Jan 2027): +18 curated guides (2,476 curated total; 18 of 36 Albanian entries done).

Covers the first 18 Albanian wine geographical indications protected as PGIs on the
DEFRA UK Protected geographical food and drink names register (registered 6 May 2021):
  Berat, Bulqizë, Delvinë, Devoll, Dibër, Durrës, Elbasan, Fier, Gjirokastër, Gramsh,
  Has, Kavajë, Kolonjë, Koplik, Korçë, Krujë, Kuçovë, Kukës.

Sources (official only, accessed 2027-01-01):
  - DEFRA UK Protected geographical food and drink names register (gov.uk)

Run before build_curated.py. Safe to run again: idempotent.
"""
import json

from batch9_usa import ROOT
import batch11_spain_italy as b11

ACC = '2027-01-01'
UK_PUB = 'Department for Environment, Food & Rural Affairs (DEFRA), GOV.UK'
UK_BASE = 'https://www.gov.uk/protected-food-drink-names'


def al_srcs(slug, disp):
    return [
        {
            'url': f'{UK_BASE}/{slug}',
            'title': f'Protected geographical food and drink names: {disp} (Wines PGI, registered 6 May 2021)',
            'publisher': UK_PUB,
            'accessed': ACC,
            'tier': 'official',
        },
        {
            'url': UK_BASE,
            'title': 'Protected geographical food and drink names register (Wines, Albania)',
            'publisher': UK_PUB,
            'accessed': ACC,
            'tier': 'official',
        },
    ]


# Each entry: rid, disp, slug, try_list, aliases
AL_PACK1 = [
    ('al-berat', 'Berat', 'berat', [
        {'id': 'al-kucove', 'why': 'Neighbouring Albanian wine PGI'},
        {'id': 'al-fier', 'why': 'Fellow Albanian wine PGI'},
        {'id': 'al-gjirokaster', 'why': 'Fellow southern Albanian wine PGI'},
    ], ['Berat']),
    ('al-bulqize', 'Bulqizë', 'bulqize', [
        {'id': 'al-diber', 'why': 'Neighbouring eastern Albanian wine PGI'},
        {'id': 'al-kukes', 'why': 'Fellow northeastern Albanian wine PGI'},
        {'id': 'al-berat', 'why': 'Fellow Albanian wine PGI'},
    ], ['Bulqizë', 'Bulqize']),
    ('al-delvine', 'Delvinë', 'delvine', [
        {'id': 'al-gjirokaster', 'why': 'Neighbouring southern Albanian wine PGI'},
        {'id': 'al-berat', 'why': 'Fellow Albanian wine PGI'},
        {'id': 'al-korce', 'why': 'Fellow southeastern Albanian wine PGI'},
    ], ['Delvinë', 'Delvine']),
    ('al-devoll', 'Devoll', 'devoll', [
        {'id': 'al-korce', 'why': 'Neighbouring southeastern Albanian wine PGI'},
        {'id': 'al-kolonje', 'why': 'Fellow southeastern Albanian wine PGI'},
        {'id': 'al-berat', 'why': 'Fellow Albanian wine PGI'},
    ], ['Devoll']),
    ('al-diber', 'Dibër', 'diber', [
        {'id': 'al-bulqize', 'why': 'Neighbouring eastern Albanian wine PGI'},
        {'id': 'al-kukes', 'why': 'Fellow northeastern Albanian wine PGI'},
        {'id': 'al-has', 'why': 'Fellow northern Albanian wine PGI'},
    ], ['Dibër', 'Diber']),
    ('al-durres', 'Durrës', 'durres', [
        {'id': 'al-kavaje', 'why': 'Neighbouring coastal Albanian wine PGI'},
        {'id': 'al-kruje', 'why': 'Neighbouring central Albanian wine PGI'},
        {'id': 'al-berat', 'why': 'Fellow Albanian wine PGI'},
    ], ['Durrës', 'Durres']),
    ('al-elbasan', 'Elbasan', 'elbasan', [
        {'id': 'al-gramsh', 'why': 'Neighbouring central Albanian wine PGI'},
        {'id': 'al-berat', 'why': 'Fellow Albanian wine PGI'},
        {'id': 'al-durres', 'why': 'Fellow central Albanian wine PGI'},
    ], ['Elbasan']),
    ('al-fier', 'Fier', 'fier', [
        {'id': 'al-berat', 'why': 'Neighbouring Albanian wine PGI'},
        {'id': 'al-kucove', 'why': 'Fellow Albanian wine PGI'},
        {'id': 'al-kavaje', 'why': 'Fellow coastal Albanian wine PGI'},
    ], ['Fier']),
    ('al-gjirokaster', 'Gjirokastër', 'gjirokaster', [
        {'id': 'al-delvine', 'why': 'Neighbouring southern Albanian wine PGI'},
        {'id': 'al-berat', 'why': 'Fellow Albanian wine PGI'},
        {'id': 'al-kolonje', 'why': 'Fellow southern Albanian wine PGI'},
    ], ['Gjirokastër', 'Gjirokaster']),
    ('al-gramsh', 'Gramsh', 'gramsh', [
        {'id': 'al-elbasan', 'why': 'Neighbouring central Albanian wine PGI'},
        {'id': 'al-korce', 'why': 'Fellow Albanian wine PGI'},
        {'id': 'al-berat', 'why': 'Fellow Albanian wine PGI'},
    ], ['Gramsh']),
    ('al-has', 'Has', 'has', [
        {'id': 'al-kukes', 'why': 'Neighbouring northeastern Albanian wine PGI'},
        {'id': 'al-diber', 'why': 'Fellow northern Albanian wine PGI'},
        {'id': 'al-koplik', 'why': 'Fellow northern Albanian wine PGI'},
    ], ['Has']),
    ('al-kavaje', 'Kavajë', 'kavaje', [
        {'id': 'al-durres', 'why': 'Neighbouring coastal Albanian wine PGI'},
        {'id': 'al-fier', 'why': 'Fellow coastal Albanian wine PGI'},
        {'id': 'al-elbasan', 'why': 'Fellow central Albanian wine PGI'},
    ], ['Kavajë', 'Kavaje']),
    ('al-kolonje', 'Kolonjë', 'kolonje', [
        {'id': 'al-korce', 'why': 'Neighbouring southeastern Albanian wine PGI'},
        {'id': 'al-devoll', 'why': 'Fellow southeastern Albanian wine PGI'},
        {'id': 'al-gjirokaster', 'why': 'Fellow southern Albanian wine PGI'},
    ], ['Kolonjë', 'Kolonje']),
    ('al-koplik', 'Koplik', 'koplik', [
        {'id': 'al-has', 'why': 'Fellow northern Albanian wine PGI'},
        {'id': 'al-kukes', 'why': 'Fellow northern Albanian wine PGI'},
        {'id': 'al-kruje', 'why': 'Fellow Albanian wine PGI'},
    ], ['Koplik']),
    ('al-korce', 'Korçë', 'korce', [
        {'id': 'al-devoll', 'why': 'Neighbouring southeastern Albanian wine PGI'},
        {'id': 'al-kolonje', 'why': 'Neighbouring southeastern Albanian wine PGI'},
        {'id': 'al-gramsh', 'why': 'Fellow Albanian wine PGI'},
    ], ['Korçë', 'Korce']),
    ('al-kruje', 'Krujë', 'kruje', [
        {'id': 'al-durres', 'why': 'Neighbouring central Albanian wine PGI'},
        {'id': 'al-elbasan', 'why': 'Fellow central Albanian wine PGI'},
        {'id': 'al-berat', 'why': 'Fellow Albanian wine PGI'},
    ], ['Krujë', 'Kruje']),
    ('al-kucove', 'Kuçovë', 'kucove', [
        {'id': 'al-berat', 'why': 'Neighbouring Albanian wine PGI'},
        {'id': 'al-fier', 'why': 'Neighbouring Albanian wine PGI'},
        {'id': 'al-elbasan', 'why': 'Fellow central Albanian wine PGI'},
    ], ['Kuçovë', 'Kucove']),
    ('al-kukes', 'Kukës', 'kukes', [
        {'id': 'al-has', 'why': 'Neighbouring northeastern Albanian wine PGI'},
        {'id': 'al-diber', 'why': 'Neighbouring eastern Albanian wine PGI'},
        {'id': 'al-bulqize', 'why': 'Fellow eastern Albanian wine PGI'},
    ], ['Kukës', 'Kukes']),
]


def apply_al1():
    sp = ROOT / 'data/web/search.json'
    sj = json.loads(sp.read_text('utf8'))
    by_s = {(x['k'], x['id']): x for x in sj}

    for (rid, disp, slug, _tl, aliases) in AL_PACK1:
        p = ROOT / f'data/regions/{rid}.json'
        d = json.loads(p.read_text('utf8'))
        srcs = al_srcs(slug, disp)

        d['history'] = {
            'text': (
                f'{disp} is protected as a wine Protected Geographical Indication (PGI) on the '
                f'UK Protected Geographical Food and Drink Names register (DEFRA, registered 6 May 2021).'
            ),
            'key_dates': [
                {'year': 2021, 'event': f'Registered as a wine PGI ({disp}) on the UK GI register (DEFRA, 6 May 2021)'},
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
    apply_al1()
    print(f'{len(AL_PACK1)} Albania Pack 1 UK-registered wine PGIs updated (18 of 36 done)')
