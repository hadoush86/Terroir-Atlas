"""106 held-back guides cut down to what their cited official document supports (owner decision, 29 December 2026).

For an EU name the document is its own file in the EU register (or, for five of them, the single document printed in the
Official Journal); for an Australian GI it is the entry in Wine Australia's register, which gives a name, a boundary and a
date and nothing about grapes or taste. The lines are in pipeline/config/doc_only.json; the older text stays in the build
sources, so taking an id out of that file and rebuilding brings its old guide back.

guide(rid, c)   step of build_curated.py for the guide page
history(rid, d) used by the t5 to t12 steps for the area's short history
"""
import json, pathlib
from us_origin import TEMP, GLASS

ROOT = pathlib.Path(__file__).resolve().parents[2]
IDS = json.loads((ROOT / 'pipeline/config/doc_only.json').read_text('utf8'))['ids']
READ = '2026-12-29'
REGISTER = 'https://ec.europa.eu/agriculture/eambrosia/geographical-indications-register/'
AU_LIST = {'url': 'https://wineaustralia.com/labelling/register-of-protected-gis-and-other-terms/geographical-indications',
           'title': 'Register of Protected GIs and Other Terms: Australian geographical indications', 'publisher': 'Wine Australia (Geographical Indications Committee register)', 'accessed': '2026-12-27', 'tier': 'official'}
AU_BLEND = {'url': 'https://www.wineaustralia.com/labelling/further-information/the-blending-rules', 'title': 'The blending rules (Wine Australia Regulations)', 'publisher': 'Wine Australia', 'accessed': '2026-12-27', 'tier': 'official'}


def sources(x):
    if 'register' not in x:
        return [AU_LIST]
    src = [{'url': REGISTER, 'title': x['register'], 'publisher': 'European Commission, DG AGRI (eAmbrosia)', 'accessed': '2026-12-28', 'tier': 'official'}]
    if 'journal' in x:
        src.append({'url': x['journal'][0], 'title': x['journal'][1], 'publisher': 'Official Journal of the European Union (EUR-Lex)', 'accessed': READ, 'tier': 'official'})
    return src


def guide(rid, c):
    x, src = IDS[rid], sources(IDS[rid])
    eu, name = 'register' in x, x['name']
    doc = 'EU document' if eu else "entry in Wine Australia's register"
    for k in ('wine', 'colour', 'grape', 'beginner', 'oak', 'oldvines', 'age_src', 'try'):
        c.pop(k, None)
    for s in c['say']:  # the spelling stays; no source gives a pronunciation
        s['na'], s['src'] = f'Not available: the {doc} gives no pronunciation.', src
    if eu:
        c['kind'] = 'legal'  # the app then says "Official rules" and not "Typical, not a rule"
        c['taste'], c['style'] = ({'text': x[k], 'src': src} for k in ('taste', 'style'))
    else:
        c['taste'] = {'na': "Not available: the register entry fixes the GI's name and boundary, not how its wines taste."}
        c['style'] = {'na': 'Not available: the register entry sets no wine style.'}
    c['grapes'] = {'text': x['grapes'], 'src': src} if eu else {'na': 'Not available: the register entry names no grape varieties.'}
    c['levels'] = {'text': x['levels'], 'src': src + ([] if eu else [AU_BLEND])}
    c['area'] = {'text': x['area'], 'src': src}
    c['decant'] = {'na': f'Not available: the {doc} gives no decanting advice.'}
    c['age'] = {'text': x['age'], 'src': src} if 'age' in x else {'na': f'Not available: the {doc} does not say how long the wines keep.'}
    c['food'] = {'na': f'Not available: the {doc} names no dishes.'}
    c['foods'] = []
    if x.get('serving') == 'all':  # the older line covered white wine only
        c['temp'], c['glass'] = TEMP, GLASS
    if not eu:  # no colour is on record for these, so the glass line covers every colour
        c['glass'] = GLASS
    c['producers'] = {'tiers': [], 'note': f'Not available: the {doc} names no producers and gives no ranking.'}
    c['checked'] = READ
    c['doc_only'] = True  # app: neighbours are chosen by place
    if x['try']:
        c['try'] = [{'id': k, 'why': why} for k, why in x['try']]


def history(rid, d):
    x = IDS.get(rid)
    if not x:
        return
    d['history'] = {'text': x['story'], 'key_dates': [{'year': int(y), 'event': e} for y, e in x['dates']], 'sources': sources(x)}
    if rid == 'es-serra-de-tramuntana-costa-nord':  # one grape under two names: a comma would read as two grapes in Beginner
        d['grapes']['spec_names']['malvasia-dubrovacka'] = 'Malvasia Aromatica (Malvasia de Sitges)'
    if rid == 'it-aglianico-del-taburno':  # the only one whose national date is not in the EU document
        d['classification']['year_created'] = {'value': None, 'note': 'The EU register gives only the date of EU protection; the national creation date (e.g. the AOC or DOC decree) is not in the sources loaded so far.'}
        day = d['classification']['eu_protection_date']
        d['gaps']['items'] = [g for g in d['gaps']['items'] if g.get('what') != 'Year the name was first recognised'] + [{
            'what': 'Year the name was first recognised', 'why': f"Not in the sources loaded so far. The EU register dates its protection from {day}; that is the register's date, often later than the name's own history."}]
