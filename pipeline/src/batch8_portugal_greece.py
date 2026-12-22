"""Batch 8 (Portugal and Greece, 22 Dec 2026): region, wine-list and grape-record facts read from the official texts and wine bodies.

Same job as batch7_germany_austria.py. The machine translations of the Portuguese and Greek official texts are replaced by plain
English ones made for the atlas; the original stays next to them. Portuguese rules follow the rule books published by the IVV.
Safe to run again: every value is set, not appended. Run after build_regions/build_wines and before build_curated.
"""
import json, re, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]
ACC = '2026-12-22'
S = lambda url, title, pub, tier='official': {'url': url, 'title': title, 'publisher': pub, 'accessed': ACC, 'tier': tier}
IVV = lambda f, name: S(f'https://www.ivv.gov.pt/wp-content/uploads/2026/02/DO_{f}.pdf', f'Caderno de Especificações DO “{name}” (rule book, file of February 2026)', 'Instituto da Vinha e do Vinho (IVV)')
IVDP = lambda path, title: S(f'https://www.ivdp.pt/en/{path}/', title, 'Instituto dos Vinhos do Douro e do Porto (IVDP)')
WOP = lambda slug, name: S(f'https://www.winesofportugal.com/en/discover-portugal/wine-regions/{slug}/', f'{name} (wine region)', 'Wines of Portugal (ViniPortugal)')
VV = lambda path, title: S(f'https://www.vinhoverde.pt/en/{path}/', title, 'Comissão de Viticultura da Região dos Vinhos Verdes (CVRVV)')
DAO = lambda path, title: S(f'https://www.cvrdao.pt/pt/{path}/', title, 'Comissão Vitivinícola Regional do Dão')
TAIL = ' Style names are as the specification gives them; the English labels and grape rules are our translation.'
ANY = 'Any grape the specification permits'
RULE = lambda term, rule: {'term': term, 'rule': rule}


def load(p):
    return json.loads((ROOT / p).read_text())


DZ_REG = IVDP('viticulture/region/characteristics-of-the-region', 'Characteristics of the Douro Demarcated Region')
R = {
    'pt-douro': {
        'spec': IVV('Douro', 'Douro'), 'body': 'Instituto dos Vinhos do Douro e do Porto (IVDP)',
        'year': (1907, 'The year the law first recognised Douro as a name for unfortified wine; full rules followed in 1982. The region itself was marked out in 1756, for the wine we now call Port.', None),
        'history': None,  # already read from the rule book in an earlier batch
        'wine': 'White and rosé wines must reach at least 10.5% vol of alcohol, and reds 11%. For wines that the tasting panel judges to be of very good or high quality, the minimum is 11.5% for white and rosé, and 12% for red.\n\nBesides the colour, a label may carry one traditional term. “Novo” (new wine), “Vinho de missa” (altar wine) and the harvest year are open to wines of good quality. “Reserva” is for a single-harvest white, red or rosé of very good quality, with fine aroma and flavour. “Colheita tardia” (late harvest) must also show in the tasting that the grapes were overripe. “Colheita Seleccionada”, “Reserva Especial” and “Grande Reserva” are for single-harvest whites and reds of high quality.',
        'link': 'The Douro lies in the north-east of Portugal, in the basin of the river Douro. Mountains surround it and give it its own soils and climate. The region covers 250,000 hectares in all and has three natural sub-regions.\n\nVines for Douro wine must stand mainly on schist, though patches of granite are allowed. There are two kinds of soil. Some were deeply changed by people, who broke up the rock and built terraces before planting. Others were treated more gently and kept their original profile, apart from the surface.\n\nThe Marão and Montemuro mountains keep out the damp west winds. In the deep, sheltered valleys winters are very cold and summers very hot and dry. Most rain falls in December and January, in some places in March; July and August are the driest months.\n\nSunshine matters a great deal here. The north bank of the river gets dry winds from the south. The south bank faces the colder, damper north winds and gets less sun. The mean yearly temperature lies between 11.8 and 16.5 °C.',
        'styles': {'Douro branco': 'White wine', 'Douro tinto': 'Red wine', 'Douro rosado': 'Rosé wine'},
        'rules': {'min_planting_density_vines_ha': 4000,
                  'ageing': [RULE('Red, good quality', 'On sale 6 months after 15 November of the harvest year at the earliest'), RULE('Red, very good or high quality', 'On sale 12 months after 1 October of the harvest year at the earliest'),
                             RULE('White, very good or high quality', 'On sale 6 months after 1 October of the harvest year at the earliest; other whites have no waiting time'),
                             RULE('Reserva', 'Single harvest (white, red or rosé) of very good quality, as judged by the IVDP tasting panel'), RULE('Colheita Seleccionada, Reserva Especial, Grande Reserva', 'Single-harvest white or red of high quality, with good ageing potential'),
                             RULE('Espumante', 'Second fermentation in the bottle; at least 9 months in bottle, 12 for Reserva')],
                  'note': 'Maximum yield is 55 hl/ha for red and rosé and 65 hl/ha for white. On terraces 3,000 vines per hectare are enough. Douro wine must be bottled inside the region or in Vila Nova de Gaia.'},
        'note': 'Port has a designation of its own (Porto), from the same area. Sparkling wines with 24 or 36 months in bottle are described but not named. Not listed here: Vinho de missa, Novo and Moscatel do Douro Reserva.',
        'summary': None,  # the rule book describes no tastes; the IVDP's words are on the curated page
        'somm_notes': 'The rule book sets steps by tasting grade, not by label name. The alcohol figures are the actual minimums; for sparkling wine, before the final dosage.',
    },
    'pt-dao': {
        'spec': IVV('Dao', 'Dão'), 'body': 'Comissão Vitivinícola Regional do Dão',
        'year': (1908, 'The region was set up by a law of 18 September 1908; its rules followed on 25 May 1910.', [DAO('regiao-demarcada', 'Região Demarcada')]),
        'history': ('Wine was grown here before Portugal existed as a country. A law of 18 September 1908 marked out the region and a decree of 25 May 1910 gave it rules. The Dão commission calls it the first Portuguese region for unfortified wine to be both marked out and regulated. In the 1960s and 1970s cooperatives ruled the market and volume came before quality. From the mid-1990s small growers bottling wine from their own estates (quintas) led a revival.',
                    [(1908, 'Law of 18 September marks out the Dão region'), (1910, 'Decree of 25 May sets the rules for its wine'), (1993, 'Decree-Law 376/93 of 5 November, still the base of today’s rules')], [DAO('regiao-demarcada', 'Região Demarcada'), IVV('Dao', 'Dão')]),
        'wine': 'Reds, rosés and whites must reach at least 11% vol of alcohol. Two label terms have limits of their own. A wine labelled “Nobre” needs at least 12% vol if it is red, and 11.5% if it is white. A wine labelled “Novo” (new wine) needs at least 10.5% vol.\n\nThe same minimums apply to sparkling wine.',
        'link': 'Vines for Dão wine must stand mainly on granite soils, with some on schist.\n\nMountains ring the region and shield it: the Caramulo in the west, the Buçaco in the south, the Nave in the north and the Serra da Estrela in the east. They hold back damp air from the coast and harsh winds from inland. The two main rivers, the Dão and the Mondego, run side by side through the granite. Winters are cold and wet, summers very hot and dry.\n\nReds are bright ruby and full-bodied, with delicate aroma and flavour. They age superbly and become soft and velvety. Whites are light and fresh, lemon yellow, gently scented and fruity. Rosés are clear and pink, with simple fruit and a touch of flowers, fresh and lasting. Sparkling wines have fine, lasting bubbles and fresh, fruity flavours.\n\nThe ring of mountains and the broken land create many small climates, which matter greatly for the quality of the wines. The winding, deep valleys are a basic feature of the landscape. Rain weathers the soil easily, which makes it suit the vine. Together with small plots and the way the vines are trained, this gives balanced, scented, very elegant whites, and reds and rosés with both power and finesse.',
        'styles': {'Dão tinto': 'Red wine', 'Dão branco': 'White wine', 'Dão rosado': 'Rosé wine', 'Dão espumante': 'Sparkling wine, aged at least 9 months', 'Clarete': 'Light red, aged at least 6 months',
                   'Nobre': 'Wine of outstanding quality: red aged at least 36 months, white 12; minimum 12% vol (red) or 11.5% (white)'},
        'rules': {'max_yield_hl_ha': 80.0, 'min_planting_density_vines_ha': 3000,
                  'ageing': [RULE('Basic red', 'At least 8 months'), RULE('Reserva', 'Red at least 24 months, white 6 months'), RULE('Garrafeira', 'Red at least 36 months, 12 of them in bottle; white 12 months, 6 of them in bottle'), RULE('Nobre', 'Red at least 36 months, white 12 months'),
                             RULE('Nobre Reserva', 'Red at least 42 months, white 12 months'), RULE('Nobre Garrafeira', 'Red at least 48 months, 18 of them in bottle; white 18 months, 9 of them in bottle')],
                  'varieties_note': 'Vineyards planted or replanted since 5 November 1993 count for Dão only if they hold the first-choice grapes. Red: Alfrocheiro, Alvarelhão, Aragonez, Bastardo, Jaen, Rufete, Tinto Cão, Touriga Nacional and Trincadeira. White: Barcelo, Bical, Cerceal Branco, Encruzado, Malvasia Fina, Rabo de Ovelha, Terrantez, Uva Cão and Verdelho.',
                  'note': 'Maximum yield is 80 hl/ha for red and rosé and 100 hl/ha for white and sparkling wine.'},
        'note': 'The rules tie no wine type to particular grapes. A Nobre wine must be of outstanding quality, be entered in a special register and show its harvest year.',
        'summary': None,
        'ladder': {**{f'{n} (red)': {'min_natural_alcohol': 13} for n in ('Nobre', 'Nobre Reserva', 'Nobre Garrafeira')}, **{f'{n} (white)': {'min_natural_alcohol': 12} for n in ('Nobre', 'Nobre Reserva', 'Nobre Garrafeira')}},
        'somm_notes': 'The 11% vol minimum is actual alcohol in the finished wine. Nobre wines need riper grapes: at least 13% natural alcohol for red and 12% for white. Reserva and Garrafeira follow the general 11% minimum; the Nobre wines have the higher Nobre minimum. Not in the list: Novo (10.5% vol) and Clarete (aged 6 months).',
    },
    'pt-vinho-verde': {
        'spec': IVV('Vinho-Verde', 'Vinho Verde'), 'body': 'Comissão de Viticultura da Região dos Vinhos Verdes (CVRVV)',
        'year': (1908, 'The region was marked out by a law of 18 September 1908.', [VV('region/history-of-the-region', 'History of the Region'), IVV('Vinho-Verde', 'Vinho Verde')]),
        'history': ('Wine has been made in the north-west of the peninsula for over two thousand years. The first Portuguese wines to be exported left from here in the 14th century. Red wine made the region’s name; whites began to attract notice only in the late 19th century and took over in the second half of the 20th. Research in the 1960s and 1970s on local white grapes such as Loureiro, Trajadura, Arinto and Alvarinho turned farming for the household into a modern export business.',
                    [(1908, 'Law of 18 September marks out the region'), (1926, 'The Vinho Verde commission (CVRVV) is created'), (1959, 'Seal of origin introduced')], [VV('region/history-of-the-region', 'History of the Region'), VV('region/designation-of-origin-vinho-verde', 'Designation of Origin Vinho Verde')]),
        'wine': ('Whites are pale lemon to slightly golden. They run from light and fresh, with fruit or flowers depending on the grape, to fuller, mineral wines with honey and ripe or dried fruit. Rosés are pale pink to light ruby, with red berries. Reds are ruby to very dark red, with wild berries, or ripe and dried fruit in the fuller wines.\n\nTotal alcohol lies between 8.5 and 14% vol. Actual alcohol is at least 8% vol: at least 9% with a sub-region on the label and 11.5% for Alvarinho. It may not pass 11.5%, except for wines that name a grape, a sub-region or a quality term. Fixed acidity is at least 4.5 g/l.',
                 'Brancos: Límpidos ou ligeiramente opalinos. Com cor entre citrino descorado e ligeiramente dourado. Desde leves e frescos, com aromas frutados ou florais (dependendo da casta) e com acidez equilibrada, até mais estruturados e persistentes, minerais, com aromas melados, a frutos maduros ou secos […]. Rosados: […] Com cor entre rosado claro e rubi claro/rosado carregado. Desde leves e frescos, com aromas a frutos vermelhos […]. Tintos: […] Com cor entre rubi e vermelho retinto […]. Desde vinosos, com aromas a frutos silvestres, até estruturados e persistentes, com aromas a frutos maduros ou secos […].'),
        'link': 'The Vinho Verde region is one of the oldest in Portugal. It was first marked out by a law of 18 September 1908 and covers the whole north-west of the country, below 700 metres. The river Minho is its northern limit and the Atlantic its western one. In the south it ends at the river Douro and the Freita, Arada and Montemuro hills, in the east at the Peneda, Gerês, Cabreira and Marão. These mountains divide it from the drier, more Mediterranean inland.\n\nRain is heavy, about 1,200 mm a year, and falls mostly in winter and spring. The warmest months are the driest. Temperatures are never extreme, so the climate is mild. The valleys of the main rivers run from east to west and let the sea winds in.\n\nMost soils come from granite; two narrow strips of schist cross the region from south-east to north-west. The soils are usually shallow and vary a lot, so growers choose the ones that suit the vine: fairly deep, well drained and only moderately acid.',
        'styles': {'Vinho Verde branco': 'White wine', 'Vinho Verde rosado': 'Rosé wine', 'Vinho Verde tinto': 'Red wine'},
        'rules': {'max_yield_kg_ha': 10666,
                  'varieties_note': 'The rule book lists other grapes for each of the nine sub-regions: Amarante, Ave, Baião, Basto, Cávado, Lima, Monção e Melgaço, Paiva and Sousa. With a sub-region on the label, only Monção e Melgaço may also name Alvarinho.',
                  'note': 'Growers who meet extra conditions may harvest up to 13,500 kg/ha of Alvarinho or 15,000 kg/ha of other grapes. Wine with a sub-region on the label must be grown and made there. White wine may come only from white grapes, except the base wine for sparkling.'},
        'note': 'An Alvarinho wine must have at least 11.5% vol. Since the latest rule book the sparkling wines include quality sparkling wine (Espumante de Qualidade).',
        'summary': 'Whites are light, fresh and fruity or floral, with moderate alcohol; fuller ones turn mineral and honeyed. Rosés show red berries. Reds are deep in colour, with wild berries and lively acidity. Sparkling wines are fermented a second time in the bottle.',
        'somm_notes': 'Alcohol figures: total alcohol for the basic wine (its actual minimum is 8% vol), actual alcohol for sub-region wines and Alvarinho. Late-harvest wine also needs overripe grapes and at least 45 g/l of sugar.',
        'ladder': {'Vinho Verde Alvarinho': {'min_natural_alcohol': 11.5, 'src': 'e de 11,5% vol. no caso dos mostos de vinho com indicação de casta Alvarinho'}},
        'add': {'tempranillo-tinto': 'Aragonez (Tinta Roriz)', 'tinta-barroca': 'Tinta Barroca'},
    },
}
LANG = {'pt': 'Portuguese', 'gr': 'Greek'}


def apply(rid, x):
    """One region: founding year, body, history, plain-English official texts, rules, wine list, service notes."""
    p = f'data/regions/{rid}.json'
    d = load(p)
    cl, ot, sp, lang = d['classification'], d['official_texts'], x['spec'], LANG[rid[:2]]
    y, note, src = x['year']
    cl['year_created'] = {'value': y, **({'unit': 'year'} if y else {}), 'sources': src or d['history']['sources'], 'note': note}
    cl['governing_body'] = x['body']
    if x['history']:
        text, dates, src = x['history']
        d['history'] = {'text': text, 'key_dates': [{'year': a, 'event': b} for a, b in dates], 'sources': src}
    for k in ('wine', 'link'):
        en, orig = x[k] if isinstance(x[k], tuple) else (x[k], None)
        ot[k].update(text=en, translated_by='editorial')
        if orig:  # quoted from the current rule book instead of the older single document
            ot[k]['original'] = orig
            ot[k]['sources'] = [{**sp, 'note': f'Translated for this atlas from the official {lang} text; the original is shown alongside.'}]
        for s in ot[k]['sources']:
            if s.get('note'):
                s['note'] = re.sub(rf'Machine translation \(Argos Translate, offline\) of the official {lang} text;', f'Translated for this atlas from the official {lang} text;', s['note'])
    d['styles']['rules'] = {**{k: v for k, v in (d['styles'].get('rules') or {}).items() if k.startswith(('max_yield', 'min_'))}, **x['rules']}
    d['styles']['sources'] = [sp] + [s for s in d['styles'].get('sources', []) if s['url'] != sp['url']]
    g = d['grapes']
    for i, n in (x.get('add') or {}).items():
        if i not in g['permitted']:
            g['permitted'] = sorted(g['permitted'] + [i])
        g['spec_names'][i] = n
        if sp['url'] not in [s['url'] for s in g['sources']]:
            g['sources'] = [sp] + g['sources']
    d['gaps']['items'] = [i for i in d['gaps']['items'] if i['what'] != 'Year the name was first recognised']
    d['gaps']['checked'] = ACC
    (ROOT / p).write_text(json.dumps(d, ensure_ascii=False, indent=1))

    p = f'data/wines/{rid}.json'
    w = load(p)
    st = w['styles']
    for s in st['list']:
        s['name_en'] = x['styles'].get(s['name'], s.get('name_en'))
        s['grapes_rule'] = s.get('grapes_rule') or ANY
        assert s['name_en'], (rid, s['name'])
    st['note'] = x['note'] + TAIL
    st['sources'] = [sp] + [s for s in st['sources'] if s['url'] != sp['url']]
    (ROOT / p).write_text(json.dumps(w, ensure_ascii=False, separators=(',', ':')))

    p = f'data/somm/{rid}.json'
    s = load(p)
    s['summary'] = x['summary'] or s['summary']
    s['notes'] = x['somm_notes']
    for r in s.get('ladder') or []:
        r.update((x.get('ladder') or {}).get(r['term'], {}))
    (ROOT / p).write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')))
    if x.get('add'):
        grape_indexes(rid, x['add'])


def grape_indexes(rid, added):
    """Grapes a newer rule book adds: list the region on their pages and in the web indexes too."""
    compact = lambda p, o: (ROOT / p).write_text(json.dumps(o, ensure_ascii=False, separators=(',', ':')))
    web, fam, fac = load('data/web/grapes.json'), load('data/web/families.json'), load('data/web/facets.json')
    for gid in added:
        p = f'data/grapes/{gid}.json'
        g = load(p)
        if rid not in g['regions']:
            g['regions'] = sorted(g['regions'] + [rid])
            (ROOT / p).write_text(json.dumps(g, ensure_ascii=False, indent=1))
        web[gid][2] = len(g['regions'])
        for f in fam['families']:
            for m in f['members']:
                if m['id'] == gid and rid not in m['regions']:
                    m['regions'] = sorted(m['regions'] + [rid])
        if gid not in fac[rid]['g']:
            fac[rid]['g'].append(gid)
    compact('data/web/grapes.json', web)
    compact('data/web/families.json', fam)
    compact('data/web/facets.json', fac)


if __name__ == '__main__':
    for rid, x in R.items():
        apply(rid, x)
    print(len(R), 'regions')
