"""235 American AVA guides that state origin only (owner decision, 29 December 2026).

A federal AVA rule (27 CFR part 9) fixes a name and a boundary. It holds no grape list, taste or quality rule, so these
pages may not show one as an official fact. The ids and the corrected lines are in pipeline/config/us_origin_only.json;
the older text stays in the build sources, so taking an id out of that file and rebuilding brings its old page back.

guide(rid, c)          step of build_curated.py for the guide page
no_planting_figures()  keeps county and state planting figures off these pages (owner decision, 29 December 2026); build_planted.py and
                       build_styles.py leave these areas out of the grape and style pages too (30 December 2026)
history(rid, d)        used by the t13_us steps for the area's short history
"""
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]
IDS = json.loads((ROOT / 'pipeline/config/us_origin_only.json').read_text('utf8'))['ids']
READ = '2026-12-29'

NO_TASTE = 'Not available: the federal rule that creates an AVA fixes its name and boundary, not how its wines taste.'
NO_GRAPES = 'An AVA sets no legal grape list (27 CFR § 4.25).'
BIVB = 'https://www.bourgogne-wines.com/tips-and-tastings/choosing-and-serving-wine/serving-wine/'
TEMP = {'text': 'General guide: 10–12 °C for lively whites, 12–14 °C for fuller whites, 16–17 °C for reds.', 'general': True, 'src': [
    {'url': BIVB + 'what-temperature/serving-temperature-revealing-aromas,3465,17603.html', 'title': 'Serving temperature, revealing aromas (general guide by wine type)', 'publisher': 'BIVB, bourgogne-wines.com', 'accessed': '2026-12-16', 'tier': 'official'}]}
GLASS = {'text': 'General guidance: a stemmed glass that closes in at the top, with a wide bowl for reds and a narrower one for whites; fill it to about a third.', 'general': True, 'src': [
    {'url': BIVB + 'what-kind-of-glass/choosing-the-right-wine-glass-for-an-intense-tasting-experience,3464,17602.html', 'title': 'Choosing the right wine glass (general guide)', 'publisher': 'BIVB, bourgogne-wines.com', 'accessed': '2026-12-16', 'tier': 'official'}]}
S425_TITLE = '27 CFR § 4.25 Appellations of origin'
GRAPE_NOTE = ("An AVA sets no list of grape varieties. How much of a wine must come from grapes grown inside the AVA is set by federal labelling rules, and the wine must be fully finished in the State, "
              'or one of the States, where the AVA lies (27 CFR 4.25(e)(3)).')
TTB_LIST = {'url': 'https://www.ttb.gov/regulated-commodities/beverage-alcohol/wine/established-avas', 'title': 'Established American Viticultural Areas', 'publisher': 'Alcohol and Tobacco Tax and Trade Bureau (TTB), US Department of the Treasury', 'accessed': READ, 'tier': 'official'}
OUTLINES = {'url': 'https://github.com/UCDavisLibrary/ava', 'title': 'American Viticultural Areas, digitised boundaries', 'publisher': 'UC Davis Library, AVA Digitizing Project (CC0)', 'accessed': '2026-12-13', 'tier': 'scholarly'}


def guide(rid, c):
    x = IDS[rid]
    rule = next(s for s in c['area']['src'] if '/section-9.' in s['url'] or '/part-9' in s['url'])
    if rid == 'us-comptche':  # its section number was missing
        rule = {**rule, 'url': rule['url'].split('/part-9')[0] + '/part-9/subpart-C/section-9.292', 'title': '27 CFR § 9.292 Comptche'}
    s425 = next(s for s in c['grapes']['src'] if s['url'].endswith('section-4.25'))
    s425 = {**s425, 'title': S425_TITLE}  # no percentage on these pages, not even in a source title
    where = TTB_LIST if x['nesting'] == 'ttb' else OUTLINES   # what lies inside what: the TTB table, or our measured outlines
    for k in ('wine', 'colour', 'grape', 'style', 'oak', 'try'):
        c.pop(k, None)
    c['foods'] = []  # no food tag: it rested on the grapes
    c['taste'] = {'na': NO_TASTE}
    c['grapes'] = {'text': NO_GRAPES, 'src': [s425]}
    c['levels'] = {'text': x['levels'], 'src': [rule, s425, where] + ([x['rule']] if 'rule' in x else [])}
    c['area'] = {'text': x['area'], 'src': [rule] + ([TTB_LIST] if x['nesting'] == 'ttb' else [])}
    c['temp'], c['glass'] = TEMP, GLASS
    c['origin_only'] = True  # app: neighbours are chosen by place
    if x['try']:
        c['try'] = [{'id': k, 'why': why} for k, why in x['try']]


def no_planting_figures():
    """The app shows an area's planting figures only when its id is in this index. The figures themselves stay in
    data/typical: they are the county's or state's own, and taking an id out of the list brings them back everywhere."""
    p = ROOT / 'data/web/typical.json'
    p.write_text(json.dumps([i for i in json.loads(p.read_text('utf8')) if i not in IDS]), 'utf8')


def history(rid, d):
    if rid in IDS:
        d['grapes']['note'] = GRAPE_NOTE
        d['history']['text'] = IDS[rid]['story']
        if 'rule' in IDS[rid]:  # the final rule that gives the date
            d['history']['sources'] = d['history']['sources'] + [IDS[rid]['rule']]
