"""Tier 5-2 (24 Dec 2026): nine villages of Burgundy's Côte d'Or, read from the French rule books in force.

Run after clean_english.py and t5_bordeaux_rhone.py, before build_curated.py. Safe to run again: every value is set, not appended.
Four of the nine rule books are newer than the ones our pages used (Vosne-Romanée and Nuits-Saint-Georges, December 2024;
Volnay, February 2026; Meursault, June 2026). Their figures for alcohol, sugar, yield, density and dates of sale are those of 2011.
The other five still have their rule book of 2011. The wine and land texts come from pipeline/text/clean.
"""
import json

import batch8_portugal_greece as b8
import batch11_spain_italy as b11
import batch15_france_italy as b15
from batch9_usa import ROOT, RULE, load
from t3_france import OLD, edit
from t5_bordeaux_rhone import BO, NEW, S

b8.LANG.update({'fr': 'French'})
style, STILL = b11.style, b11.STILL
EU = lambda n, name: S(f'https://ec.europa.eu/geographical-indications-register/eambrosia-public-api/api/v1/attachments/{n}', f'Cahier des charges: {name}, 2011 (in French)', 'INAO / French Ministry of Agriculture, via European Commission eAmbrosia')
IN = lambda slug, name: S(f'https://www.inao.gouv.fr/produit/{slug}', f'{name} (in French)', 'INAO')

GE_CC, CH_CC, BE_CC = EU(2697, 'Gevrey-Chambertin'), EU(6884, 'Chambolle-Musigny'), EU(6891, 'Beaune')
PO_CC, PU_CC = EU(2743, 'Pommard'), EU(4419, 'Puligny-Montrachet')
VR_CC = BO('boagri', 'aa3dec41-6530-42d2-b806-f02074478fba', 'Vosne-Romanée', '24 December 2024')
NU_CC = BO('boagri', 'b1623bde-4ee9-46cb-806e-556ec29a84a4', 'Nuits-Saint-Georges', '24 December 2024')
VO_CC = BO('boagri', '3c0ee7f6-d1d2-4a6f-b5ef-592027ddaf01', 'Volnay', '20 February 2026')
ME_CC = BO('boagri', 'f14f68d0-cb2a-49ca-9fa5-edd6b2828624', 'Meursault', '4 June 2026')

GE_IN, CH_IN, VR_IN = IN('gevrey-chambertin-7700', 'Gevrey-Chambertin'), IN('chambolle-musigny-7683', 'Chambolle-Musigny'), IN('vosne-romanee-22145', 'Vosne-Romanée')
NU_IN, BE_IN, PO_IN = IN('nuits-saint-georges-rouge-22276', 'Nuits-Saint-Georges'), IN('beaune-7696', 'Beaune'), IN('pommard-7702', 'Pommard')
VO_IN, ME_IN = IN('volnay-24736', 'Volnay'), IN('meursault-premier-cru-les-cras-rouge-25247', 'Meursault premier cru')
PU_IN = IN('puligny-montrachet-premier-cru-blanc-8088', 'Puligny-Montrachet premier cru')

PN, CH, PB, PG = ('pinot-noir', 'Pinot Noir'), ('chardonnay-blanc', 'Chardonnay'), ('pinot-blanc', 'Pinot Blanc'), ('pinot-gris', 'Pinot Gris')
ALI, MEL, SAC, CES = ('aligote', 'Aligoté'), ('melon', 'Melon'), ('sacy', 'Sacy'), ('cesar', 'César')
RED_G = 'Pinot Noir. Chardonnay, Pinot Blanc and Pinot Gris may only be mixed in among the vines, at most 15% of a plot'
WHITE_G = 'Chardonnay and Pinot Blanc; the rule book sets no share for each'
TRIAL = 'may be grown under an agreement with INAO, on at most 10% of an estate’s vines and at most 1 hectare'

RED_Y = [{'wine': 'rouge', 'wine_en': 'red', 'base_hl_ha': 50.0, 'ceiling_hl_ha': 58.0}, {'wine': 'premier cru rouge', 'wine_en': 'red, premier cru', 'base_hl_ha': 48.0, 'ceiling_hl_ha': 56.0}]
WHITE_Y = [{'wine': 'blanc', 'wine_en': 'white', 'base_hl_ha': 57.0, 'ceiling_hl_ha': 64.0}, {'wine': 'premier cru blanc', 'wine_en': 'white, premier cru', 'base_hl_ha': 55.0, 'ceiling_hl_ha': 62.0}]
RED_M = [{'term': 'Red: minimum grape sugar', 'value': 180, 'unit': 'g/L sugar'}, {'term': 'Red, premier cru: minimum grape sugar', 'value': 189, 'unit': 'g/L sugar'}]
WHITE_M = [{'term': 'White: minimum grape sugar', 'value': 178, 'unit': 'g/L sugar'}, {'term': 'White, premier cru: minimum grape sugar', 'value': 187, 'unit': 'g/L sugar'}]
JUNE, MARCH = ('15 June', '30 June'), ('15 March', '31 March')
MIX_SRC = 'Leur proportion totale est limitée à 15 % au sein de chaque parcelle.'
RED_SHARE = {'wine': 'red wines', 'grapes': [{'name': 'Pinot Noir', 'role': 'principal'}, {'name': 'Chardonnay', 'role': 'accessory'}, {'name': 'Pinot Blanc', 'role': 'accessory'}, {'name': 'Pinot Gris', 'role': 'accessory'}],
             'others': 'the accessory grapes only mixed in among the vines, at most 15% together in each plot', 'basis': 'vineyard', 'src': MIX_SRC}


def area(name, spec, version, premier, year, history, climats, dates=JUNE, white=False, white_first=False, grapes_note='', extra='', white_g=WHITE_G, **more):
    """One village. The nine rule books share their figures; what differs is given here."""
    order = (lambda a, b: b + a) if white_first else (lambda a, b: a + b)
    reds = [style(f'{name} rouge' if white else name, 'Dry red wine', 'red', STILL, RED_G, [PN]), style(f'{name} premier cru rouge' if white else f'{name} premier cru', 'Dry red wine from a named premier cru site', 'red', STILL, RED_G, [PN])]
    whites = [style(f'{name} blanc', 'Dry white wine', 'white', STILL, white_g, [CH, PB]), style(f'{name} premier cru blanc', 'Dry white wine from a named premier cru site', 'white', STILL, white_g, [CH, PB])] if white else []
    aged, sold = dates
    colour = 'Red and white' if white else 'Red'
    red_role = ('rouges' if white else '', 'red wines' if white else 'all wines', [PN], [CH, PB, PG] + more.pop('red_trial', []))
    white_role = [('blancs', 'white wines', [CH, PB], more.pop('white_trial', []))] if white else []
    return {
        'spec': spec, 'body': None, 'version': version, 'year': (year[0], f'The protected name was created by a decree of {year[1]}.', [spec]), 'history': (*history, [spec]),
        'list': order(reds, whites), 'styles': {}, 'roles': order([red_role], white_role), 'dates': dates,
        'rules': {**({'min_alcohol': '10.5% for reds and 11% for whites; 11% and 11.5% for premier cru'} if white else {'min_alcohol': '10.5%; 11% for premier cru'}),
                  'must_weight': order(RED_M, WHITE_M if white else []),
                  'ageing': [RULE(colour, f'Aged at least until {aged} of the year after the harvest, and sold from {sold}')],
                  'note': f'{"Red and white wine" if white else "Red wine only"}. At least 9,000 vines per hectare. The figures for premier cru cover {climats} named sites. If the must is enriched, total alcohol is at most 13.5%, or 14% for premier cru. Wood chips and watering the vines are banned.{extra}'},
        'yields': order(RED_Y, WHITE_Y if white else []), 'max': 64.0 if white else 58.0, 'density': 9000.0,
        'grapes_note': grapes_note, 'principal': [i for i, _ in order([PN], [CH] if white else [])],
        'note': NEW(version) if spec in (VR_CC, NU_CC, VO_CC, ME_CC) else OLD, 'summary': None, 'decree': None if premier is None else premier, **more,
    }


R = {
    'fr-gevrey-chambertin': area('Gevrey-Chambertin', GE_CC, '25 October 2011', '2011-1381', (1936, '11 September 1936'),
        ('Vines have grown here for close to 2,000 years: traces of a vineyard of the 1st century were found in the village in 2008. The abbey of Bèze had a walled vineyard here in 640, and the monks of Cluny built a castle in 1257 that was also their cellar. In the 18th century the merchant Claude Jobert, who took the name Jobert de Chambertin, made the wines known across Europe. The village added Chambertin to its name in 1847.',
         [(640, 'A walled vineyard of the abbey of Bèze is recorded'), (1257, 'Cluny builds a castle that is also its cellar'), (1847, 'The village adds Chambertin to its name'), (1936, 'The AOC is created (11 September)'), (1943, 'The premier cru sites are listed')]),
        26, grapes_note='The main grape is Pinot Noir. The other three grapes may only be mixed in among them.',
        somm_notes='Red only. The rule book lists 26 premier cru sites. The grands crus have rule books of their own.'),
    'fr-chambolle-musigny': area('Chambolle-Musigny', CH_CC, '14 November 2011', '2011-1545', (1936, '11 September 1936'),
        ('Monks and lords shaped the vineyard in the Middle Ages, and many of the site names were already in use in the 14th century. Writers from 1779 to 1855 all praised the wines and set them apart for their elegance and refinement. Courts fixed the borders in 1929 and 1930. The name became protected in 1936, for red wine only.',
         [(1930, 'An appeal court confirms the borders'), (1936, 'The AOC is created (11 September)'), (1943, 'The premier cru sites are listed')]),
        24, grapes_note='The main grape is Pinot Noir. The other three grapes may only be mixed in among them.',
        somm_notes='Red only. The rule book lists 24 premier cru sites. The rare white of the village is the grand cru Musigny, which has its own rule book.'),
    'fr-vosne-romanee': area('Vosne-Romanée', VR_CC, '24 December 2024', None, (1936, '11 September 1936'),
        ('The monks of Saint-Vivant, an abbey founded around 890, had vines and a cellar here, and the cellar buildings still stand. The abbey of Cîteaux held Flagey-Echézeaux from the 12th century. The Prince of Conti later owned the vineyard that carries his name. In 1866 the village added “la Romanée” to its name. The name became protected in 1936.',
         [(890, 'The abbey of Saint-Vivant is founded (about 890)'), (1866, 'Vosne becomes Vosne-Romanée'), (1936, 'The AOC is created (11 September)'), (1943, 'The premier cru sites are listed')]),
        14, grapes_note='The main grape is Pinot Noir. The other three grapes may only be mixed in among them.',
        somm_notes='Red only. The area covers the villages of Vosne-Romanée and Flagey-Echézeaux. The rule book lists 14 premier cru sites; the grands crus have rule books of their own.'),
    'fr-nuits-saint-georges': area('Nuits-Saint-Georges', NU_CC, '24 December 2024', None, (1936, '11 September 1936'),
        ('The Saint-Georges vineyard is said to have been planted around the year 1000. In the 18th century the town became the second centre of the Burgundy wine trade, after Beaune. In 1892 it added the name of its best vineyard to its own. The Confrérie des Chevaliers du Tastevin, a brotherhood that promotes Burgundy wine, was founded here in 1934. In 1971 the crew of Apollo 15 left a Nuits-Saint-Georges label on the Moon.',
         [(1892, 'The town adds Saint-Georges to its name'), (1934, 'The Confrérie des Chevaliers du Tastevin is founded'), (1936, 'The AOC is created (11 September)'), (1943, 'The premier cru sites are listed'), (1971, 'Apollo 15 leaves a Nuits-Saint-Georges label on the Moon')]),
        41, white=True, grapes_note='Pinot Noir covers nearly all of the vineyard. Chardonnay is about 2% of it, mostly in Premeaux-Prissey.',
        shares=[RED_SHARE],
        somm_notes='The area covers Nuits-Saint-Georges and Premeaux-Prissey. The rule book lists 41 premier cru sites. The approved list of vineyard plots dates from June 2024.'),
    'fr-beaune': area('Beaune', BE_CC, '2 December 2011', '2011-1751', (1936, '11 September 1936'),
        ('Vineyards near Beaune were already described in the early 4th century. In the Middle Ages dukes, lords and the Church owned the vines, and “wine of Beaune” came to mean the wine of the whole slope. The first merchant houses opened in the 18th century and made the town the centre of the Burgundy wine trade. The name became protected in 1936.',
         [(1936, 'The AOC is created (11 September)'), (1943, 'The premier cru sites are listed')]),
        42, white=True, white_g='Chardonnay and Pinot Blanc, with at most 10% Pinot Gris', white_trial=[PG],
        grapes_note='About 85% of the wine is red, from Pinot Noir. Whites come from Chardonnay and Pinot Blanc.',
        somm_notes='The rule book lists 42 premier cru sites.'),
    'fr-pommard': area('Pommard', PO_CC, '10 November 2011', '2011-1510', (1936, '11 September 1936'),
        ('Growers, abbeys and lords made wine here in the Middle Ages. From the 15th century it was sold across Europe as “wine of Beaune”, but Pommard stood out as darker and firmer, and the English liked it. In 1860 a committee ranked the vineyards, with 113 hectares in the first class. The growers formed a union in 1922, and the courts then kept the name for wine from the village.',
         [(1860, 'A committee ranks the vineyards'), (1922, 'The growers form a union'), (1936, 'The AOC is created (11 September)'), (1943, 'The premier cru sites are listed')]),
        28, grapes_note='The main grape is Pinot Noir. The other three grapes may only be mixed in among them.',
        somm_notes='Red only. The rule book lists 28 premier cru sites.'),
    'fr-volnay': area('Volnay', VO_CC, '20 February 2026', None, (1937, '9 September 1937'),
        ('The village grew in the Middle Ages around a castle whose owners already had vines there; the dukes of Burgundy kept them. In 1778 the abbé Courtépée wrote that Volnay made the finest wine around Beaune. Writers of the 19th century singled out two sites, Caillerets and Santenots. The name became protected in 1937.',
         [(1778, 'Courtépée calls Volnay the finest wine around Beaune'), (1937, 'The AOC is created (9 September)'), (1943, 'The premier cru sites are listed')]),
        29, extra=' Weedkillers are banned in the premier cru vineyards.',
        grapes_note='The main grape is Pinot Noir. The other three grapes may only be mixed in among them.',
        somm_notes='Red only. The area covers Volnay and a small part of Meursault. The rule book lists 29 premier cru sites. It says that wines are usually aged for at least 8 months.'),
    'fr-meursault': area('Meursault', ME_CC, '4 June 2026', None, (1937, '31 July 1937'),
        ('In 1098 Duke Eudes I gave his vineyard here to the new abbey of Cîteaux, and vaulted cellars of the 12th century still stand. In 1778 the abbé Courtépée named the best sites: Charmes, Perrières, Genevrières and Goutte d’Or. Since 1923 the growers have held the Paulée, a feast that ends the harvest. Some growers began to bottle their own wine in the 1940s, and that is now the main way it is sold.',
         [(1098, 'Duke Eudes I gives vines to the abbey of Cîteaux'), (1923, 'The Paulée feast begins'), (1937, 'The AOC is created (31 July)'), (1943, 'The premier cru sites are listed'), (2026, 'The rule book in force lets growers try four more grapes (4 June)')]),
        19, dates=MARCH, white=True, white_first=True, white_trial=[ALI, MEL, SAC], red_trial=[CES], add=dict([ALI, MEL, SAC, CES]),
        extra=f' Aligoté, Melon, Sacy and César {TRIAL}. Vines may also be planted further apart, down to 5,000 per hectare, on the same terms.',
        white_g=f'Chardonnay and Pinot Blanc. Aligoté, Melon and Sacy {TRIAL}',
        grapes_note='About 98% of the wine is white, from Chardonnay above all. Four other grapes may be tried on small areas under an agreement with INAO.',
        somm_notes='The rule book lists 19 premier cru sites; some are for white wine only. Reds may add “Côte de Beaune” to the name. It says that wines are usually aged for at least 6 months.'),
    'fr-puligny-montrachet': area('Puligny-Montrachet', PU_CC, '12 October 2011', '2011-1298', (1937, '31 July 1937'),
        ('A charter of 1094 records the village and its gift to the monks of Cluny. The upper slopes were still planted with red grapes in 1685; Chardonnay took over in the 18th century. In 1878 the village added Montrachet, its most famous vineyard, to its name. The name became protected in 1937.',
         [(1094, 'A charter records the village'), (1878, 'The village adds Montrachet to its name'), (1937, 'The AOC is created (31 July)'), (1943, 'The premier cru sites are listed')]),
        17, white=True, white_first=True, grapes_note='About 99% of the wine is white, from Chardonnay above all. Pinot Noir covers about 1% of the vineyard.',
        somm_notes='The rule book lists 17 premier cru sites. The grands crus have rule books of their own. It says that wines are usually aged for at least 8 months.'),
}
R['fr-gevrey-chambertin']['history'] = (*R['fr-gevrey-chambertin']['history'][:2], [GE_CC, GE_IN])   # the year 1847 is INAO's
NAMES = {'fr-gevrey-chambertin': ['gevrey chambertin'], 'fr-chambolle-musigny': ['chambolle musigny'], 'fr-vosne-romanee': ['vosne romanee'], 'fr-nuits-saint-georges': ['nuits saint georges', 'nuits st georges'],
         'fr-beaune': ['beaune rouge', 'beaune blanc'], 'fr-meursault': ['meursault blanc', 'meursault rouge'], 'fr-puligny-montrachet': ['puligny montrachet']}


def keep():
    """The clear English and the tasting words already on the page stay; their figures were checked against the rule books in force."""
    for rid, x in R.items():
        ot = load(f'data/regions/{rid}.json')['official_texts']
        for k in ('wine', 'link'):
            assert ot[k]['translated_by'] == 'editorial', (rid, k)
            x[k] = ot[k]['text']
        s = load(f'data/somm/{rid}.json')
        aged, sold = x['dates']
        x['tasting'] = s['wines']
        x['steps'] = [{**r, 'release': f'from {sold} of the year after the harvest (aged at least until {aged})'} for r in s['ladder']]
        x.setdefault('shares', s.get('shares'))


def rest(rid, x):
    """What the shared code does not set: the version of the rule book, limits, and the text's own source."""
    spec, day, fresh = x['spec'], x['version'], not x['decree']

    def region(d):
        d['classification']['spec_version'] = {'text': f'Cahier des charges set by an order of {day}' if fresh else f'Cahier des charges set by decree n° {x["decree"]} of {day}', 'year': int(day[-4:]), 'sources': [spec],
                                               'note': 'Published in the official bulletin of the French Ministry of Agriculture; checked on 24 December 2026.' if fresh else 'No newer version was found on 24 December 2026.'}
        ru = d['styles']['rules']
        ru.update(max_yield_hl_ha=x['max'], min_planting_density_vines_ha=x['density'], yields=x['yields'], yields_source={**spec, 'note': f'Version of {day}.'},
                  irrigation='prohibited', irrigation_rule='prohibited', irrigation_source=spec)
        d['gaps']['items'] = [i for i in d['gaps']['items'] if i['what'] != 'Wine colour']
        if fresh:
            for t in ('wine', 'link'):
                src = [s for s in d['official_texts'][t]['sources'] if s['url'] != spec['url']]
                d['official_texts'][t]['sources'] = [{**spec, 'note': 'The figures in the English were checked against this version. The French shown is from the older EU document below.'}] + src
                d['official_texts'][t]['original_older'] = True
    edit(rid, region)


def web():
    ix = load('data/web/somm.json')
    for rid in R:
        if 't' not in ix['regions'][rid]:
            ix['regions'][rid] = 't' + ix['regions'][rid]
            ix['counts']['tasting'] += 1
        has, flags = bool(load(f'data/somm/{rid}.json').get('shares')), ix['regions'][rid]
        if has != ('s' in flags):
            ix['regions'][rid] = 'ts' + flags[1:] if has else flags.replace('s', '')
            ix['counts']['shares'] += 1 if has else -1
    s = load('data/web/search.json')
    by = {(e['k'], e['id']): e for e in s}
    for rid, ns in NAMES.items():
        e = by['region', rid]
        e['n'] += [k for k in (b11.norm(n) for n in ns) if k not in e['n']]
    for name, o in (('somm', ix), ('search', s)):
        (ROOT / f'data/web/{name}.json').write_text(json.dumps(o, ensure_ascii=False, separators=(',', ':')))


if __name__ == '__main__':
    keep()
    shares = {rid: load(f'data/regions/{rid}.json')['grapes'].get('proportion_rules') for rid in R}
    b15.run(R)
    for rid, x in R.items():
        if shares[rid]:
            edit(rid, lambda d: d['grapes'].update(proportion_rules=shares[rid]))
        rest(rid, x)
    web()
    print(len(R), 'regions')
