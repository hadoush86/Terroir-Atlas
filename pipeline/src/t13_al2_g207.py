"""Tier 13, Albania Pack 2 — final 18 UK-registered Albanian Wine PGIs (K–V),
group 207 (1 Jan 2027): +18 curated guides (2,494 curated total; ALBANIA 36/36 100% COMPLETE).

Covers the final 18 Albanian wine geographical indications protected as PGIs on the
DEFRA UK Protected geographical food and drink names register (registered 6 May 2021):
  Kurbin, Lezhë, Librazhd, Lushnjë, Mallakastër, Mat, Mirdite, Peqin, Përmet,
  Pogradec, Pukë, Sarandë, Shkodër, Skrapar, Tepelenë, Tiranë, Tropojë, Vlorë.

Sources (official only, accessed 2027-01-01):
  - DEFRA UK Protected geographical food and drink names register (gov.uk)

Run before build_curated.py. Safe to run again: idempotent.
"""
import json

from batch9_usa import ROOT
import batch11_spain_italy as b11
from t13_al1_g206 import al_srcs

AL_PACK2 = [
    ('al-kurbin', 'Kurbin', 'kurbin', [
        {'id': 'al-lezhe', 'why': 'Neighbouring northwestern Albanian wine PGI'},
        {'id': 'al-kruje', 'why': 'Neighbouring central Albanian wine PGI'},
        {'id': 'al-mat', 'why': 'Fellow northern/central Albanian wine PGI'},
    ], ['Kurbin']),
    ('al-lezhe', 'Lezhë', 'lezhe', [
        {'id': 'al-kurbin', 'why': 'Neighbouring northwestern Albanian wine PGI'},
        {'id': 'al-shkoder', 'why': 'Neighbouring northern Albanian wine PGI'},
        {'id': 'al-mirdite', 'why': 'Neighbouring northern Albanian wine PGI'},
    ], ['Lezhë', 'Lezhe']),
    ('al-librazhd', 'Librazhd', 'librazhd', [
        {'id': 'al-elbasan', 'why': 'Neighbouring central Albanian wine PGI'},
        {'id': 'al-pogradec', 'why': 'Neighbouring eastern Albanian wine PGI'},
        {'id': 'al-gramsh', 'why': 'Fellow central Albanian wine PGI'},
    ], ['Librazhd']),
    ('al-lushnje', 'Lushnjë', 'lushnje', [
        {'id': 'al-fier', 'why': 'Neighbouring coastal Albanian wine PGI'},
        {'id': 'al-peqin', 'why': 'Neighbouring central Albanian wine PGI'},
        {'id': 'al-kucove', 'why': 'Fellow Albanian wine PGI'},
    ], ['Lushnjë', 'Lushnje']),
    ('al-mallakaster', 'Mallakastër', 'mallakaster', [
        {'id': 'al-fier', 'why': 'Neighbouring Albanian wine PGI'},
        {'id': 'al-tepelene', 'why': 'Neighbouring southern Albanian wine PGI'},
        {'id': 'al-berat', 'why': 'Fellow Albanian wine PGI'},
    ], ['Mallakastër', 'Mallakaster']),
    ('al-mat', 'Mat', 'mat', [
        {'id': 'al-mirdite', 'why': 'Neighbouring northern Albanian wine PGI'},
        {'id': 'al-diber', 'why': 'Neighbouring eastern Albanian wine PGI'},
        {'id': 'al-tirane', 'why': 'Fellow central Albanian wine PGI'},
    ], ['Mat']),
    ('al-mirdite', 'Mirdite', 'mirdite', [
        {'id': 'al-lezhe', 'why': 'Neighbouring northern Albanian wine PGI'},
        {'id': 'al-mat', 'why': 'Neighbouring northern Albanian wine PGI'},
        {'id': 'al-puke', 'why': 'Neighbouring northern Albanian wine PGI'},
    ], ['Mirdite', 'Mirditë']),
    ('al-peqin', 'Peqin', 'peqin', [
        {'id': 'al-elbasan', 'why': 'Neighbouring central Albanian wine PGI'},
        {'id': 'al-lushnje', 'why': 'Neighbouring Albanian wine PGI'},
        {'id': 'al-kavaje', 'why': 'Fellow central Albanian wine PGI'},
    ], ['Peqin']),
    ('al-permet', 'Përmet', 'permet', [
        {'id': 'al-tepelene', 'why': 'Neighbouring southern Albanian wine PGI'},
        {'id': 'al-gjirokaster', 'why': 'Neighbouring southern Albanian wine PGI'},
        {'id': 'al-skrapar', 'why': 'Fellow southern Albanian wine PGI'},
    ], ['Përmet', 'Permet']),
    ('al-pogradec', 'Pogradec', 'pogradec', [
        {'id': 'al-korce', 'why': 'Neighbouring southeastern Albanian wine PGI'},
        {'id': 'al-librazhd', 'why': 'Neighbouring eastern Albanian wine PGI'},
        {'id': 'al-devoll', 'why': 'Fellow southeastern Albanian wine PGI'},
    ], ['Pogradec']),
    ('al-puke', 'Pukë', 'puke', [
        {'id': 'al-shkoder', 'why': 'Neighbouring northern Albanian wine PGI'},
        {'id': 'al-mirdite', 'why': 'Neighbouring northern Albanian wine PGI'},
        {'id': 'al-tropoje', 'why': 'Fellow northern Albanian wine PGI'},
    ], ['Pukë', 'Puke']),
    ('al-sarande', 'Sarandë', 'sarande', [
        {'id': 'al-delvine', 'why': 'Neighbouring southern Albanian wine PGI'},
        {'id': 'al-vlore', 'why': 'Neighbouring coastal southern Albanian wine PGI'},
        {'id': 'al-gjirokaster', 'why': 'Fellow southern Albanian wine PGI'},
    ], ['Sarandë', 'Sarande']),
    ('al-shkoder', 'Shkodër', 'shkoder', [
        {'id': 'al-koplik', 'why': 'Neighbouring northern Albanian wine PGI'},
        {'id': 'al-lezhe', 'why': 'Neighbouring northwestern Albanian wine PGI'},
        {'id': 'al-puke', 'why': 'Neighbouring northern Albanian wine PGI'},
    ], ['Shkodër', 'Shkoder']),
    ('al-skrapar', 'Skrapar', 'skrapar', [
        {'id': 'al-berat', 'why': 'Neighbouring Albanian wine PGI'},
        {'id': 'al-permet', 'why': 'Neighbouring southern Albanian wine PGI'},
        {'id': 'al-korce', 'why': 'Fellow southeastern Albanian wine PGI'},
    ], ['Skrapar']),
    ('al-tepelene', 'Tepelenë', 'tepelene', [
        {'id': 'al-gjirokaster', 'why': 'Neighbouring southern Albanian wine PGI'},
        {'id': 'al-permet', 'why': 'Neighbouring southern Albanian wine PGI'},
        {'id': 'al-mallakaster', 'why': 'Neighbouring southern Albanian wine PGI'},
    ], ['Tepelenë', 'Tepelene']),
    ('al-tirane', 'Tiranë', 'tirane', [
        {'id': 'al-durres', 'why': 'Neighbouring central Albanian wine PGI'},
        {'id': 'al-kruje', 'why': 'Neighbouring central Albanian wine PGI'},
        {'id': 'al-elbasan', 'why': 'Neighbouring central Albanian wine PGI'},
    ], ['Tiranë', 'Tirane', 'Tirana']),
    ('al-tropoje', 'Tropojë', 'tropoje', [
        {'id': 'al-has', 'why': 'Neighbouring northeastern Albanian wine PGI'},
        {'id': 'al-puke', 'why': 'Neighbouring northern Albanian wine PGI'},
        {'id': 'al-kukes', 'why': 'Fellow northeastern Albanian wine PGI'},
    ], ['Tropojë', 'Tropoje']),
    ('al-vlore', 'Vlorë', 'vlore', [
        {'id': 'al-fier', 'why': 'Neighbouring coastal Albanian wine PGI'},
        {'id': 'al-sarande', 'why': 'Neighbouring coastal southern Albanian wine PGI'},
        {'id': 'al-mallakaster', 'why': 'Neighbouring southern Albanian wine PGI'},
    ], ['Vlorë', 'Vlore', 'Vlora']),
]


def apply_al2():
    sp = ROOT / 'data/web/search.json'
    sj = json.loads(sp.read_text('utf8'))
    by_s = {(x['k'], x['id']): x for x in sj}

    for (rid, disp, slug, _tl, aliases) in AL_PACK2:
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
    apply_al2()
    print(f'{len(AL_PACK2)} Albania Pack 2 UK-registered wine PGIs updated (ALBANIA 36/36 COMPLETE)')
