"""Entre-deux-Mers makes dry red wine too (30 December 2026).

The page still followed the older EU document, which knows only the dry white. Dry red joined the appellation with the
rule book set by the order of 16 August 2023 (JORF 25 August 2023); the rule book in force, order of 2 September 2026
(JORF 5 September 2026, BO Agri 10 September 2026), keeps both colours. The white list no longer names Mauzac and Merlot Blanc.
Both documents were read in full at the ministry's bulletin on 30 December 2026. Haut-Benauge stays white only (t13_fr54_g158).
Same method as t5_bordeaux_rhone.py. The English of the official wine text is in pipeline/text/clean/fr_10.txt.
Run after clean_english.py, t5_france4.py and t13_fr54_g158.py, before build_curated.py. Safe to run again.
"""
import json

import batch11_spain_italy as b11
import batch15_france_italy as b15
from batch9_usa import ROOT, RULE, load
from t3_france import edit
from t5_bordeaux_rhone import CAR, CFR, COT, CSV, MER, MUS, PVE, SAU, SEM, SGR, STILL, YES, style, wine

RID, ACC, DAY = 'fr-entre-deux-mers', '2026-12-30', '2 September 2026'
B = 'https://info.agriculture.gouv.fr/boagri/document_administratif-'
S = lambda i, t: {'url': f'{B}{i}/telechargement', 'title': t, 'publisher': 'French Ministry of Agriculture, Bulletin officiel', 'accessed': ACC, 'tier': 'official'}
CDC = S('2a9b0e7b-bdce-4f51-8b98-41ca7262b288', 'Cahier des charges: Entre-deux-Mers, order of 2 September 2026 (in French)')
CDC23 = S('65434af2-3cc4-4a54-9fb7-f1e13ed9252e', 'Cahier des charges: Entre-deux-Mers, order of 16 August 2023 (in French)')
COL, UGN = ('colombard', 'Colombard'), ('trebbiano-toscano', 'Ugni Blanc')
WP, WA, RP, RA = [MUS, SEM, SAU, SGR], [COL, UGN], [MER, CSV, CFR, COT, PVE], [CAR]
GONE = ('mauzac-blanc', 'merlot-blanc')   # in the older document, not in the rule book in force
BLEND = 'at least two of these main grapes, none above 80% of the blend'
W_RULE = f'Muscadelle, Sémillon, Sauvignon Blanc and Sauvignon Gris: {BLEND}. Colombard and Ugni Blanc: together at most 30%'
R_RULE = f'Merlot, Cabernet Sauvignon, Cabernet Franc, Cot (Malbec) and Petit Verdot: {BLEND}. Carmenère: at most 30%'
RED, WHITE = 'Entre-deux-Mers (vin rouge)', 'Entre-deux-Mers (vin blanc sec)'
part = lambda main, minor: [{'name': n, 'max': 80, 'role': 'principal'} for _, n in main] + [{'name': n, 'max': 30, 'role': 'accessory'} for _, n in minor]

R = {RID: {
    'spec': CDC, 'body': None, 'version': DAY,
    'year': (1937, 'AOC recognised by decree of 31 July 1937. Dry red wine joined it with the order of 16 August 2023, published on 25 August 2023.', [CDC, CDC23]),
    'history': ('The name means the land between two tides: the tidal Garonne and Dordogne rivers. Entre-deux-Mers became an appellation on 31 July 1937. In 1953, at the growers’ own request, it was kept for dry whites only, and in 1955 nine villages were allowed to add the name Haut-Benauge. '
                'Red vines spread here all the same and were the majority by the 2000s. In August 2023 the appellation opened to dry reds as well.',
                [(1937, 'Entre-deux-Mers recognised as an AOC (31 July)'), (1953, 'Kept for dry whites only, at the growers’ request'), (1955, 'The name Haut-Benauge is allowed for nine villages'),
                 (2023, 'Dry red wine joins the appellation (order of 16 August, published 25 August)'), (2026, 'The rule book in force is set (order of 2 September, published 5 September)')], [CDC, CDC23]),
    'styles': {RED: 'Dry red wine', WHITE: 'Dry white wine'},
    'list': [style(WHITE, 'Dry white wine', 'white', STILL, W_RULE, WP + WA), style(RED, 'Dry red wine', 'red', STILL, R_RULE, RP + RA)],
    'roles': [('blanc', 'white', WP, WA), ('rouge', 'red', RP, RA)],
    'add': dict([MER, CSV, CFR, COT, PVE, CAR]),
    'rules': {'min_alcohol': '12% for reds, 10.5% for whites (natural alcohol)',
              'must_weight': [{'term': 'Red: minimum grape sugar', 'value': 200, 'unit': 'g/L sugar'}, {'term': 'White: minimum grape sugar', 'value': 170, 'unit': 'g/L sugar'}],
              'ageing': [RULE('White', 'Kept on its lees at least until 15 November of the harvest year'), RULE('Red', 'Sold from 1 January of the second year after the harvest')],
              'note': 'The red joined the rules with the order of 16 August 2023. At least 4,500 vines per hectare. The main grapes cover at least 70% of an estate’s vines. '
                      'A hectare may carry at most 10,000 kg of white grapes or 8,500 kg of red, less if watered. Watering the vines may be authorised in a lasting drought. If the must is enriched, total alcohol is at most 13%.'},
    'yields': [{'wine': 'rouge', 'wine_en': 'red', 'base_hl_ha': 55.0, 'ceiling_hl_ha': 65.0}, {'wine': 'blanc', 'wine_en': 'white', 'base_hl_ha': 65.0, 'ceiling_hl_ha': 75.0}],
    'max': 75.0, 'density': 4500.0,
    'grapes_note': 'Every variety the rule book in force permits, with its part in the white and in the red. It no longer names Mauzac and Merlot Blanc, which an older version allowed for the white.',
    'principal': [i for i, _ in WP + RP],
    'note': f'Read from the French rule book in force, set by an order of {DAY}. Dry red wine has been part of the appellation since August 2023; before that it was white only.',
    'summary': 'Dry whites, straw yellow with green tints, lively then round, with white flowers, citrus and exotic fruit. Dry reds, deep in colour, with red fruit when young and undergrowth with age; fresh, structured and supple.',
    'tasting': [wine(WHITE, 'White, dry', 'white', 'still', 'straw yellow with yellow-green tints', 'white flowers such as acacia, with citrus and exotic fruit', 'lively at first, then full and round', 'Ils sont généralement vifs à l’attaque et ensuite amples et ronds.'),
                wine(RED, 'Red', 'red', 'still', 'deep: purple when young, ruby at its peak, then garnet', 'mostly red fruit when young, with fine notes of oak; with age undergrowth, sometimes a little truffle or mint', 'fresh, structured and supple, though the tannins are typical', 'La bouche est fraîche, structurée et souple, malgré la trame tannique caractéristique.')],
    'shares': [{'wine': 'white', 'grapes': part(WP, WA), 'basis': 'blend', 'src': 'La proportion d’un cépage principal n’est pas supérieure à 80% dans l’assemblage des vins'},
               {'wine': 'red', 'grapes': part(RP, RA), 'basis': 'blend', 'src': 'La proportion d’un cépage principal n’est pas supérieure à 80% dans l’assemblage des vins'}],
    'steps': [{'term': 'Entre-deux-Mers (white)', 'min_natural_alcohol': 10.5, 'min_must_weight': {'value': 170, 'unit': 'g/l sugar'}, 'src': 'Les vins blancs présentent un titre alcoométrique volumique naturel minimum de 10,5 %'},
              {'term': 'Entre-deux-Mers (red)', 'min_natural_alcohol': 12, 'min_must_weight': {'value': 200, 'unit': 'g/l sugar'}, 'release': 'from 1 January of the second year after the harvest', 'src': 'Les vins rouges présentent un titre alcoométrique volumique naturel minimum de 12%'}],
    'somm_notes': 'Each blend holds at least two main grapes, none above 80%. The minor grapes together make up at most 30%. The rule book sets no shortest ageing time for the red.',
}}
OLDER = 'This older EU document knows only the dry white. Dry red joined with the order of 16 August 2023, and the rule book in force is set by an order of 2 September 2026.'


def rest():
    """What the shared code does not set (as rest() in t5_bordeaux_rhone.py), and the two grapes that are no longer named."""
    def region(d):
        d['classification']['spec_version'] = {'text': f'Cahier des charges set by an order of {DAY}', 'year': 2026, 'sources': [CDC],
                                               'note': 'Published in the official journal on 5 September 2026 and in the official bulletin of the French Ministry of Agriculture on 10 September 2026; checked on 30 December 2026.'}
        ru = d['styles']['rules']
        for k in ('irrigation', 'irrigation_rule', 'irrigation_source', 'max_yield_kg_ha'):   # the limit by weight differs by colour: in the note
            ru.pop(k, None)
        x = R[RID]
        ru.update(max_yield_hl_ha=x['max'], min_planting_density_vines_ha=x['density'], yields=x['yields'], yields_source={**CDC, 'note': f'Version of {DAY}.'},
                  irrigation='allowed', irrigation_rule=YES, irrigation_source=CDC)
        d['styles']['sources'] = [CDC]
        g = d['grapes']
        g['permitted'] = sorted(i for i in g['permitted'] if i not in GONE)
        g['spec_names'] = {i: dict(WP + WA + RP + RA)[i] for i in g['permitted']}
        g['spec_names_source'] = 'Variety names as written in the French rule book in force'
        g['sources'], g['note'] = [CDC], x['grapes_note']
        w = d['official_texts']['wine']
        w['sources'] = [{**CDC, 'note': 'The English follows this version. The French shown is from the older EU document below.'}] + [s for s in w['sources'] if s['url'] != CDC['url']]
        w['original_older'] = OLDER
        d['gaps']['checked'] = ACC
    edit(RID, region)
    edit(RID, lambda w: w['styles'].update(main_grapes=[{'id': i, 'name': n} for i, n in WP + RP]), 'wines')


def web():
    names = [i for i, _ in WP + WA + RP + RA]
    web, fam, fac = load('data/web/grapes.json'), load('data/web/families.json'), load('data/web/facets.json')
    s, y, ix, gi = load('data/web/search.json'), load('data/web/styles.json'), load('data/web/somm.json'), load('data/grapes/index.json')
    by = {(e['k'], e['id']): e for e in s}
    for gid in [*names, *GONE]:
        p = ROOT / f'data/grapes/{gid}.json'
        raw = p.read_text('utf8')
        g = json.loads(raw)
        want = sorted({*g['regions'], RID} if gid in names else {*g['regions']} - {RID})
        if want != g['regions']:
            g['regions'] = want
            p.write_text(json.dumps(g, ensure_ascii=False, indent=1) + ('\n' if raw.endswith('\n') else ''), 'utf8')
        web[gid][2] = len(want)
        if 'w' in by['grape', gid]:
            by['grape', gid]['w'] = len(want)
        next(e for e in gi if e['id'] == gid)['n_regions'] = len(want)
        for f in fam['families']:
            for m in f['members']:
                if m['id'] == gid:
                    m['regions'] = sorted({*m['regions'], RID} if gid in names else {*m['regions']} - {RID})
    fac[RID].update(g=sorted(names), sk=['black', 'grey/pink', 'white'])
    e = by['region', RID]
    e['n'] += [k for k in map(b11.norm, ['entre-deux-mers rouge']) if k not in e['n']]
    for st in y['styles']:
        if st['key'] == 'red':
            st['ids'] = sorted({*st['ids'], RID})
    raw = (ROOT / 'data/grapes/index.json').read_text('utf8')
    (ROOT / 'data/grapes/index.json').write_text(json.dumps(gi, ensure_ascii=False, separators=(',', ':')) + ('\n' if raw.endswith('\n') else ''), 'utf8')
    for name, o in (('grapes', web), ('families', fam), ('facets', fac), ('search', s), ('styles', y)):
        (ROOT / f'data/web/{name}.json').write_text(json.dumps(o, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    ot = load(f'data/regions/{RID}.json')['official_texts']
    for k in ('wine', 'link'):   # the clear English stays; it is changed in pipeline/text/clean
        assert ot[k]['translated_by'] == 'editorial', k
        R[RID][k] = ot[k]['text']
    b15.run(R)
    rest()
    web()
    print('1 region')
