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
EU = lambda n, name: S(f'https://ec.europa.eu/geographical-indications-register/eambrosia-public-api/api/v1/attachments/{n}', f'Technical file {name}', 'European Commission, DG AGRI (eAmbrosia)')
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
        'history': ('A royal charter of 10 September 1756 set up a company to run the vineyards of the upper Douro. The rule book calls the Douro the first wine region in the world to be marked out and regulated. At first this was for Port. The name Douro for unfortified wine was recognised in law in 1907, and full rules followed in 1982.',
                    [(1756, 'Royal charter; the region is marked out'), (1907, 'Douro is recognised by law for unfortified wine'), (1982, 'Full rules for Douro wine')],
                    [{'url': 'https://ec.europa.eu/geographical-indications-register/eambrosia-public-api/api/v1/attachments/109033', 'title': 'Caderno de especificações DO Douro (AM01, alteração menor), eAmbrosia PDO-PT-A1539', 'publisher': 'Instituto dos Vinhos do Douro e do Porto (IVDP), via European Commission eAmbrosia', 'accessed': '2026-12-11', 'tier': 'official'}]),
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
    # ---- chunk 2 ----
    'pt-alentejo': {
        'spec': IVV('Alentejo', 'Alentejo'), 'body': 'Comissão Vitivinícola Regional Alentejana (CVRA)',
        'year': (None, 'The rule book dates the first protected names of the Alentejo to 1988, but does not say when “Alentejo” itself became one.', [IVV('Alentejo', 'Alentejo')]),
        'history': ('Phoenicians and Romans already made wine here, and some cellars still use clay jars and amphorae (talhas). The Moors grew vines too. After the Christian reconquest vineyards spread; records of this go back to 1143. Trade with England brought a high point in the late 17th century. The first protected names of the Alentejo were regulated in 1988, which led to its wine commission a year later.',
                    [(1143, 'First records of vineyards spreading after the reconquest'), (1988, 'First protected wine names of the Alentejo are regulated'), (1989, 'The regional wine commission (CVRA) is created')], [IVV('Alentejo', 'Alentejo')]),
        'wine': ('Alentejo wines must have at least this much alcohol: red and rosé 12% vol, white 11.5%, sparkling 11% and fortified 17.5%.\n\nReds are ruby to very dark red and turn garnet and brownish with age. Rosés are pink to salmon. Whites are pale lemon to slightly golden. Young wines smell and taste of fruit or flowers; with age they gain more complex aromas.\n\nSparkling wine shows fine to medium bubbles. Fortified wine from white grapes is slightly golden to topaz; from red grapes it has the colours of red wine. A wine with a quality term on the label must stand out for its structure and balance.',
                 'Os vinhos DO Alentejo devem ter um Título Alcoométrico Adquirido Mínimo de: Vinho tinto e rosado – mínimo de 12% vol.; Vinho branco - mínimo de 11,5 % vol.; Vinho espumante - mínimo de 11% vol.; Vinho licoroso – mínimo de 17,5% vol. […] o vinho tinto deve apresentar cor entre o rubi e vermelho retinto evoluindo para cor própria de acordo com o ano de colheita, granada e acastanhado. O vinho rosé deve apresentar cor entre o rosado e o salmão. O vinho branco deve apresentar cor entre citrino descorado e ligeiramente dourado. Quanto ao aroma e sabor, o vinho deve apresentar aroma e sabor jovem frutado e/ou floral quando novo, evoluindo com a idade para aromas terciários mais complexos […]. O vinho espumante […] deve apresentar no exame visual bolha fina a média […]. O vinho licoroso com origem em uvas brancas deve apresentar cor entre ligeiramente dourado e topázio. […] O vinho com designativo de qualidade deve apresentar […] características organolépticas destacadas, nomeadamente na estrutura e no equilíbrio aromático e gustativo […].'),
        'link': ('The Alentejo is a flat land. With few hills in the way, moist sea air does not turn into rain, so the Atlantic has little influence. The few hills there are give each sub-region its own character.\n\nThe climate is temperate, both Mediterranean and continental, with warm, dry springs and summers. Rain falls mostly in winter: 550–650 mm a year, but 750–850 mm in Borba and 900–1,000 mm in Portalegre. The mean yearly temperature is 15.5–16 °C. About 3,000 hours of sun a year help the grapes build sugar and colour.\n\nSoils differ from one sub-region to the next: mostly marble-like limestone in Borba, granite in Portalegre, igneous rock with some schist in Redondo and Reguengos, limestone and clay in Moura. Vineyards on river soils and on heavy black clays are left out.\n\nMany local grapes give the wines a strong regional character. Others arrived more recently and have adapted well.',
                 'A planura característica do Alentejo e a correspondente falta de barreiras orográficas impedem a condensação da humidade vinda do mar, reduzindo a expressão atlântica no Alentejo. Mas são precisamente os poucos acidentes orográficos da paisagem alentejana que condicionam e individualizam as diferentes sub-regiões […]. O clima da região é temperado e com características mediterrânicas e continentais, com primaveras e verões quentes e secos. A precipitação concentra-se sobretudo nos meses do Inverno e a média anual é de 550-650 mm, sendo exceção a região de Borba (750-850 mm) e Portalegre (900-1000 mm). A temperatura média anual é de 15,5 – 16ºC e os valores relativos às horas de sol anuais são muito elevados (aproximadamente 3000 horas) […]. a) Borba - solos dominantemente derivados, direta ou indiretamente, de calcários cristalinos […]; d) Moura - solos calcários pardos e vermelhos; barros calcários […]; e) Portalegre - solos dominantemente de origem granítica […]; f) Redondo - solos dominantemente derivados de rochas eruptivas […]; g) Reguengos - solos dominantemente derivados de rochas eruptivas […]. São de excluir […] as vinhas instaladas ou a instalar em solos do tipo aluviossolos, coluviosolos, barros pretos e barros castanho-avermelhados não calcários. […] Para além das muitas castas autóctones que imprimem um forte carácter regional, […] existem outras variedades de introdução relativamente recente […].'),
        'styles': {'Vinho tinto': 'Red wine', 'Vinho rosé': 'Rosé wine', 'Vinho branco': 'White wine', 'Vinho espumante': 'Sparkling wine, fermented a second time in the bottle', 'Vinho licoroso branco': 'Fortified wine from white grapes', 'Vinho licoroso tinto': 'Fortified wine from red grapes'},
        'rules': {'max_yield_hl_ha': 75, 'max_yield_kg_ha': 10000, 'varieties_note': 'Each sub-region has rules of its own on which grapes may be combined and in what shares. The rule book points to them without printing them.',
                  'note': 'Maximum yield is 65 hl/ha (8,500 kg/ha) for red wine and 75 hl/ha (10,000 kg/ha) for white. The wine may leave Portugal only bottled and labelled.'},
        'note': 'A label may add one of eight sub-regions: Borba, Évora, Granja-Amareleja, Moura, Portalegre, Redondo, Reguengos or Vidigueira. The recommended grapes and their shares are set in a separate regional rule.',
        'summary': None,
        'somm_notes': 'Finished-wine figures are actual alcohol. Rosé shares the 12% minimum with red. Wines with a quality term need 66 points or more from the tasting panel, others 60. The rule book sets no ageing times for Reserva or Garrafeira.',
    },
    'pt-madeira': {
        'spec': IVV('Madeira', 'Madeira'), 'body': 'Instituto do Vinho, do Bordado e do Artesanato da Madeira (IVBAM)',
        'year': (None, 'The rule book lists laws on Madeira wine from 1913 onwards, but does not say which one first protected the name.', [IVV('Madeira', 'Madeira')]),
        'history': ('Madeira was long exported to England, France, Flanders and the United States, where leading families in Boston, New York and Philadelphia competed for the best lots. In England it rivalled Port at court. The island set up its own wine institute in 1979; since 2006 it has been part of IVBAM, which also looks after embroidery and crafts.',
                    [(1979, 'The Madeira Wine Institute is created'), (2006, 'It becomes part of IVBAM')], [WOP('madeira', 'Madeira'), S('https://ivbam.madeira.gov.pt/historico', 'Histórico', 'Instituto do Vinho, do Bordado e do Artesanato da Madeira (IVBAM)')]),
        'wine': ('Madeira is a fortified wine. The label tells how sweet it is, measured in degrees Baumé: extra dry up to 0.5; dry (Sercial) under 1.5; medium dry (Verdelho) and Rainwater 1 to 2.5; medium sweet (Boal) 2.5 to 3.5; sweet (Malvasia) above 3.5. Actual alcohol lies between 17 and 22% vol and total alcohol is at least 17.5%. With special permission a wine may be shipped with 15.5% vol.\n\nWines under five years old may be extra dry, dry, medium dry, medium sweet or sweet. The drier ones are clear and bright, from very pale to topaz and golden. The sweeter ones run from topaz to dark amber. They typically smell of nuts and dried fruit, and of wood.',
                 'O «Vinho da Madeira» é um vinho licoroso […]. Baumé: Extra-seco até 0,5; Seco/Sercial inferior a 1,5; Meio-seco/Verdelho e Rainwater 1 a 2,5; Meio-doce/Boal 2,5 a 3,5; Doce/Malvasia superior a 3,5. Título alcoométrico volúmico adquirido (% vol.): 17 a 22; total: 17,5. […] A título excepcional, mediante autorização do IVBAM, I.P., poderá admitir-se a expedição/exportação do Vinho da Madeira com um título alcoométrico volúmico adquirido mínimo de 15,5 % vol. […] VINHO COM IDADE INFERIOR A CINCO ANOS: Pode apresentar-se nos seguintes tipos: extra-seco; seco; meio-seco; meio-doce e doce. Fase visual: enquanto os vinhos extra-seco, seco e meio-seco apresentam-se límpidos e brilhantes, com uma cor entre o muito pálido, pálido, topázio e dourado, os vinhos meio-doce e doce apresentam-se límpidos e com uma cor entre o topázio, dourado, meio escuro e escuro ou âmbar. Fase olfactiva: possuem notas típicas a frutos secos e madeira.'),
        'link': 'Small terraces called “poios” mark the landscape. People built them against the steep slopes so that the land could be farmed. The soils come mostly from basalt and are acid. This gives grapes and wines the high acidity that is typical of Madeira and explains its famous long life. Temperatures vary little during the growing season and are usually mild while the grapes ripen.\n\nMadeira is a unique fortified wine known all over the world. It comes from the mix of grapes, soil, climate and a way of making wine that rests on fortifying and ageing. There are many kinds: they differ in the way they are aged (canteiro or estufagem), in age and in sweetness.\n\nFarmland is scarce, so growers often add organic matter to the soil. The plots are tiny and steep, and almost all work is done by hand. Height and direction give each plot a climate of its own. Vines are trained on pergolas (latada), on wires or close to the ground.',
        'styles': {'Solera': 'Outstanding wine from a solera, paler or darker with age', 'Rainwater': 'Light, dry or medium dry'},
        'rule': {k: 'Any grape on the Madeira list' for k in ('Vinho com idade inferior a cinco anos', 'Rainwater', 'Solera', 'Cinco anos', 'Dez anos', 'Quinze anos', 'Vinte, trinta ou mais de quarenta anos', 'Garrafeira ou Frasqueira', 'Colheita')},
        'rules': {'max_yield_hl_ha': 80, 'ageing': [RULE('Canteiro', 'Fortified, then at least 2 years in wood; on sale 36 months after the last fortification at the earliest'), RULE('Estufagem', 'Fortified, then heated to no more than 50 °C for at least 90 days; on sale 12 months later at the earliest, and never before 31 October of the second year after the harvest')],
                  'note': 'Grape spirit of at least 96% vol is added during or after fermentation. The juice needs at least 9% natural alcohol.'},
        'note': 'All styles are fortified with grape spirit and aged by canteiro or by estufagem. Colours run from very pale to amber, so the rule book does not call them white or red. Boal and Terrantez are named as styles but do not appear in its grape list.',
        'summary': None,
        'somm_notes': 'Total alcohol is at least 17.5% vol, actual alcohol 17 to 22%. The age on a label (5, 10, 15, 20, 30 or over 40 years) is a standard set by the tasting panel, not a stated minimum time in cask, so it is not a rung on the ladder.',
    },
    'gr-santorini': {
        'spec': EU('10656', 'PDO-GR-A1065 (Santorini)'), 'body': None,
        'year': (1971, 'Royal Decree 539 of 4 August 1971.', [EU('10656', 'PDO-GR-A1065 (Santorini)')]),
        'history': ('Wine on Santorini goes back to the third millennium BC. Digs at Akrotiri found charred vine wood, storage jars and grapes painted on pots. A huge eruption around 1650 BC wiped out life on the island for about three centuries. Much later its strong wines were shipped to Alexandria, Constantinople and Taganrog; exports to Russia are known from 1786 and ended with the Russian Revolution. Phylloxera, the pest that destroyed vineyards elsewhere, never got a hold in the sandy volcanic soil.',
                    [(1786, 'Exports to Russia are on record'), (1971, 'Royal Decree 539 creates the protected name')], [EU('10656', 'PDO-GR-A1065 (Santorini)')]),
        'wine': ('The dry white has at least 12% vol of alcohol and at most 4 g/l of sugar, with at least 5.5 g/l of acidity. It is a bright greenish yellow. It smells of yellow fruit, orange and lemon peel, with a typical mineral note. The taste is rich, with acidity that gives it balance, backbone and a fresh finish.\n\nThe naturally sweet wine comes from grapes dried in the sun. They hold at least 15% natural alcohol before drying and 21% after it. The finished wine has at least 9% vol of actual alcohol. It is orange-yellow with golden glints that turn brown with age.',
                 'Οίνος Λευκός Ξηρός: Ελάχιστος φυσικός αλκοολικός τίτλος: 12,0 % vol. […] Περιεκτικότητα σε ολικά σάκχαρα: 0-4 g/l. Ολική οξύτητα έκφραση σε τρυγικό οξύ (g/l): Ελάχιστη 5,5 […]. 1. Όψη: Λαμπερό πρασινοκίτρινο χρώμα. 2. Οσμή: Σύνθετη μύτη με αρώματα κίτρινων φρούτων νότες φλούδας πορτοκαλιού και λεμονιού και τη χαρακτηριστική μεταλλικότητα στο φόντο. 3. Γεύση: Πλούσια γεύση με οξύτητα που το ισορροπεί και του δίνει σκελετό, εξασφαλίζοντάς του δροσερή επίγευση. Οίνος Λευκός Φυσικώς Γλυκύς Λιαστός: Ελάχιστος φυσικός πριν το λιάσιμο αλκοολικός τίτλος: 15,0% vol. Ελάχιστος φυσικός μετά το λιάσιμο αλκοολικός τίτλος: 21,0% vol. […] Ελάχιστος αποκτημένος αλκοολικός τίτλος: 9,0 % vol […]. 1. Όψη: Πορτοκαλοκίτρινο με χρυσαφί ανταύγειες, που με τη διάρκεια της παλαίωσης οι ανταύγειες γίνονται καφέ.'),
        'link': ('Santorini has one of the oldest vineyards in the world: vines have been grown here for at least 3,500 years. The vineyard covers about 1,300 hectares, from the sea up to terraces at 300 metres.\n\nThe climate is typically Mediterranean, with much sun, hot, dry summers and mild winters. Only 300–370 mm of rain falls in a year. Almost the whole island is volcanic ash, pumice and lava. The soil is sandy, with very little clay and few nutrients; it is rich in potassium, but the vines can take up little of it, and this keeps the acidity of the wines high.\n\nIn summer, sea mist rises over the crater rim and eases the drought. Strong north winds, the meltemia, dry the grapes by day; at night the volcanic soil takes in moisture. Growers prune the vines low, in the shape of a wreath, so that the grapes grow inside it, safe from the wind. The vines stand on their own roots, because phylloxera never harmed them here.',
                 'Η Σαντορίνη διαθέτει έναν από τους πιο παλιούς αμπελώνες σε όλο το κόσμο που έχει τις ρίζες του από τα προϊστορικά χρόνια. Η παράδοση στην αμπελουργία, υφίσταται εδώ και τουλάχιστον 3.500 χρόνια. […] Η έκταση του αμπελώνα είναι περίπου 13.000 στρέμματα. Ξεκινά ομαλά από τη θάλασσα και καταλήγει με αναβαθμίδες μέχρι ύψος 300 μέτρα. Το κλίμα της περιοχής είναι το τυπικό μεσογειακό με έντονη ηλιοφάνεια, με ζεστά και ξηρά καλοκαίρια και ήπιους χειμώνες. […] Το συνολικό ύψος ετήσιας βροχόπτωσης είναι 300 - 370 mm. Το σύνολο σχεδόν της Σαντορίνης αποτελείται από τριτογενείς αποθέσεις θηραϊκής γης, κίσηρη και λάβα. Το έδαφος της Σαντορίνης είναι αμμώδες […]. Είναι επίσης φτωχό σε οργανική ουσία […]. […] τις ανάγκες των φυτών σε νερό ανακουφίζουν οι ομίχλες που δημιουργούνται από την εξάτμιση της θάλασσας και σκεπάζουν το νησί, ανεβαίνοντας από την καλντέρα. Παράλληλα όμως το νησί μαστιγώνεται ανελέητα και από τους βόρειους ανέμους, τα μελτέμια, που εμποδίζουν τη συσσώρευση υγρασίας πάνω στα σταφύλια μέσα στην ημέρα. […] οι σαντορινιοί κλαδεύουν τα αμπέλια με έναν τέτοιο τρόπο, ώστε να παίρνουν το σχήμα στεφανιού και τα σταφύλια να μεγαλώνουν στο εσωτερικό του. […] Τα πρέμνα του αμπελώνα είναι αυτόριζα, δεν είναι εμβολιασμένα σε αμερικάνικα υποκείμενα αμπέλου.'),
        'grapes_note': 'Every variety the rule book permits. It names two of them, Assyrtiko and Roditis, as main grapes, but dry Santorini must be at least 75% Assyrtiko.',
        'styles': {'Οίνος Λευκός Ξηρός': 'Dry white wine', 'Οίνος Λικέρ Από Λιασμένα Σταφύλια (Vinsanto)': 'Vinsanto, fortified: sweet wine from sun-dried grapes, aged at least 24 months in oak', 'Οίνος Λευκός Φυσικώς Γλυκύς Λιαστός (Vinsanto)': 'Vinsanto, naturally sweet: from sun-dried grapes, aged at least 24 months in oak', 'Νυχτέρι': 'Nykteri: a traditional label term the rule book lists without describing'},
        'rule': {'Νυχτέρι': 'Not stated for this term'},
        'rules': {'max_yield_hl_ha': 60, 'max_yield_kg_ha': 8000,
                  'ageing': [RULE('Réserve (Epilegmenos)', 'Dry white: at least 1 year, with 6 months in oak barrels and 3 in bottle'), RULE('Grande Réserve (Eidika Epilegmenos)', 'Dry white: at least 2 years, with 12 months in oak barrels and 6 in bottle'), RULE('Vinsanto', 'At least 24 months in oak barrels, on Thira or Thirasia only; longer ageing is shown as 4, 8, 12 or 16 years and so on')],
                  'vineyard_practice': 'Traditional low bush vines, woven into a wreath or basket, or rows on wires.', 'note': 'Maximum yield is 60 hl/ha (8,000 kg/ha). The zone covers the islands of Thira and Thirasia.'},
        'note': 'Vinsanto covers both the naturally sweet wine from sun-dried grapes and the fortified one. Nykteri is only listed as a traditional term.',
        'summary': None,
        'somm_notes': 'For the naturally sweet wine the natural alcohol shown is the minimum before drying (15% vol); after drying it is 21%. The rule book names Vinsanto and Nykteri among the traditional terms and describes only the first.',
    },
    # ---- chunk 3 ----
    'gr-nemea': {
        'spec': EU('10693', 'PDO-GR-A1573 (Nemea)'), 'body': None,
        'year': (1971, 'Royal Decree 539 of 4 August 1971. The rule book also mentions a law of 1932 on the first Greek names of origin.', [EU('10693', 'PDO-GR-A1573 (Nemea)')]),
        'history': ('In ancient times this was the land of Phlius, a city that put symbols of Dionysus, the god of wine, on its coins. Visitors to the Nemean Games drank its wine. Later the main village was called Agios Georgios (Saint George), and both the wine and the grape became “Agiorgitiko”. Travellers in the 18th and 19th centuries praised this dark, strong wine. The village took the name Nemea in 1923.',
                    [(1923, 'The village of Agios Georgios is renamed Nemea'), (1971, 'Royal Decree 539 creates the protected name')], [EU('10693', 'PDO-GR-A1573 (Nemea)')]),
        'wine': ('Dry and semi-sweet reds need at least 11% vol of alcohol and 3.5 g/l of acidity. The dry wine has at most 4 g/l of sugar, the semi-sweet 17.5 to 45 g/l.\n\nThe dry red is bright and deep in colour, with purple and violet glints when young and brick or brown tones after long ageing. Young wines smell strongly of fresh red fruit, above all redcurrant. Wines matured in barrel smell of plum jam and fig, with black pepper, clove and allspice. The taste is balanced, soft and rich, with a long finish.\n\nThe fortified sweet wines have 15 to 22% vol. The naturally sweet wine comes from dried grapes and has at least 9% vol. These wines are deep red with brick and brown tones. They smell of sour cherry preserve, dried figs and plums, raisins, cinnamon and clove.',
                 '1. Οίνος Ερυθρός Ξηρός - Ελάχιστος φυσικός αλκοολικός τίτλος: 11.0 % vol […] Περιεκτικότητα σε ολικά σάκχαρα: Μέγιστη 4,0 g/l. Ολική οξύτητα έκφραση σε τρυγικό οξύ (g/l): Ελάχιστη 3,5 […]. 2. Οίνος Ερυθρός Ημίγλυκος […] Περιεκτικότητα σε ολικά σάκχαρα: 17,5 – 45,0 gr/l […]. Όψη: φωτεινό, βαθύχρωμο ερυθρό με πορφυρές, ιώδεις και κυανές ανταύγειες στους φρέσκους οίνους και σπανιότερα με κεραμιδί ή καφέ αποχρώσεις, όταν ο οίνος έχει παλαιώσει επί μακρύ χρονικό διάστημα. Οσμή: […] Τα νεαρά κρασιά από αγιωργίτικο έχουν έντονα αρώματα φρέσκων κόκκινων φρούτων με πιο εμφανές το Φραγκοστάφυλο. Τα κρασιά που έχουν ωριμάσει σε βαρέλι έχουν βαθύ χρώμα, ενώ η μύτη τους αποκαλύπτει συμπυκνωμένα και πολυσύνθετα αρώματα κόκκινων φρούτων που παραπέμπουν σε μαρμελάδα δαμάσκηνο, σύκο αλλά και αρώματα μπαχαρικών με επικρατέστερα το μαύρο πιπέρι, το γαρύφαλλο και το μπαχάρι. Γεύση: αρμονικά ισορροπημένη γεύση, με μαλακό και πλούσιο σώμα και αρωματική επίγευση μακράς διάρκειας. […] Οίνοι Λικέρ […] Αποκτημένος αλκοολικός τίτλος: 15,0 – 22,0 % vol. […] Οίνος από λιασμένα σταφύλια […] Αποκτημένος αλκοολικός τίτλος: 9.0 % vol. […] fruit confit (ξερά σύκα, ξερά δαμάσκηνα, σταφίδες) και μπαχαρικά όπως κανέλα & γαρίφαλο.'),
        'link': ('The vineyards lie between 200 and 850 metres, most of them on slopes. The climate is typically Mediterranean, with a yearly mean of 17 °C and 750 mm of rain. Soils are moderately alkaline and fairly rich in limestone.\n\nThe zone falls into three height bands: the plain (200–320 m), the slopes (320–550 m) and the mountains (550–850 m). The plain is picked from about mid-September. The slopes follow, and the mountains come 20 to 25 days later. Colour and acidity change from band to band, so each suits different kinds of wine.\n\nThe rule book calls Agiorgitiko the noblest grape of southern Greece. High mountains surround the plateau, and until 1960 there were no roads for vehicles. For a long time the grape grew almost nowhere else.\n\nEvery vintage goes before an official tasting panel. Wines that fail may not be sold as Nemea.',
                 'Η ζώνη παραγωγής είναι αρκετά εκτεταμένη αρχίζοντας από υψόμετρο 200 μέτρων και φθάνοντας μέχρι τα 850 μέτρα. Οι περισσότεροι αμπελώνες της περιοχής εκτείνονται σε πλαγιές. Το κλίμα της περιοχής είναι το τυπικό μεσογειακό κλίμα, με μέση ετήσια θερμοκρασία 17°C, και μέση ετήσια βροχόπτωση 750mm. Τα εδάφη των αμπελώνων είναι μέσης περιεκτικότητας σε οργανική ουσία, με μέτρια αλκαλικά pH, και με σχετικά υψηλή περιεκτικότητα σε ανθρακικό ασβέστιο. […] Στη πρώτη ζώνη (ορεινή) κατατάσσονται αμπελώνες που βρίσκονται σε υψόμετρο 550-850 μέτρα. […] Η δεύτερη ζώνη (ημιορεινή) περιλαμβάνει τις πλαγιές και εκτείνεται σε υψόμετρο 320-550 μέτρα ενώ η τρίτη ζώνη (πεδινή) περιλαμβάνει αμπελώνες σε υψόμετρο 200-320 μέτρα. Ο τρυγητός ξεκινάει περίπου μετά τα μέσα του Σεπτέμβρη στην πεδινή ζώνη […]. Η ποικιλία Αγιωργίτικο θεωρείται ως η ευγενέστερη ποικιλία της Νοτίου Ελλάδας. […] οι οίνοι κάθε χρονιάς υποβάλλονται σε οργανοληπτική εξέταση από θεσμοθετημένη επιτροπή. Οίνοι που δεν ανταποκρίνονται στις σχετικές προδιαγραφές, δεν μπορούν να διατεθούν ως οίνοι Π.Ο.Π. ΝΕΜΕΑ.'),
        'styles': {'Οίνος Ερυθρός Ξηρός': 'Dry red wine'},
        'rules': {'max_yield_hl_ha': 96, 'max_yield_kg_ha': 12000, 'ageing': [RULE('Réserve (Epilegmenos)', 'Dry red: at least 2 years, with 12 months in oak barrels and 6 in bottle'), RULE('Grande Réserve (Eidika Epilegmenos)', 'Dry red: at least 4 years, with 18 months in oak barrels and 18 in bottle')],
                  'vineyard_practice': 'Bush vines or rows on wires, pruned short.',
                  'note': 'All wines may use up to 12,000 kg of grapes per hectare. That gives at most 96 hl/ha of still wine, 114.4 hl/ha of fortified wine (99 for vin doux naturel) and 75.6 hl/ha of wine from dried grapes.'},
        'note': 'Agiorgitiko is the only grape in the rule book. Terms such as “Old Reserve” (Palaiotheis Epilegmenos) are listed without a definition and are left out.',
        'summary': None,
        'somm_notes': 'No grape shares are stated; Agiorgitiko is the only variety listed. Sun-dried wine: natural alcohol 14% vol before drying, 17.6% after. Dry wine is fermented below 30 °C.',
    },
    'gr-naousa': {
        'spec': EU('11098', 'PDO-GR-A1610 (Naoussa)'), 'body': None,
        'year': (1971, 'Royal Decree 502 of 16 July 1971.', [EU('11098', 'PDO-GR-A1610 (Naoussa)')]),
        'history': ('A tax register of 1528 already lists vineyards here. A French traveller wrote in 1831 that Naoussa wine was to Macedonia what Burgundy was to France. Around 1900 it travelled to central and eastern Europe and to Alexandria. Then phylloxera, the vine pest, and two world wars destroyed the vineyards. Replanting began in the late 1960s, and in 1971 Naoussa became a protected name.',
                    [(1528, 'Tax register lists Naoussa as a place of vineyards'), (1831, 'Cousinéry compares its wine with Burgundy'), (1971, 'Royal Decree 502 creates the protected name'), (1987, 'Naoussa is named an International City of Vine and Wine')],
                    [EU('11098', 'PDO-GR-A1610 (Naoussa)'), S('https://www.winesofnaoussa.com/en/region.html', 'The Naoussa PDO zone: history, Vermio, climate, soils', 'Winemakers and Winegrowers Association of Naoussa')]),
        'wine': ('Naoussa is always red. It may be dry (up to 4 g/l of sugar), semi-dry (4.5 to 17.5 g/l) or semi-sweet (17.5 to 45 g/l). Each needs at least 11% vol of alcohol and 3.5 g/l of acidity.\n\nA classic dry Naoussa has high acidity, medium colour and a quiet scent of tomato paste and olive. Its tannins are hard at first and need time to soften. Some sites give deeper colour, more fruit and a softer feel.\n\nIn short: ruby to deep red, with brown glints when old. The nose joins tomato and olive to red fruit, spice, dried plum, smoke and nuts. The body is full, with structure and finesse, and the wine can age for a long time.',
                 'Οίνος ερυθρός ξηρός, ημίξηρος, ημίγλυκος. […] Μια περιγραφή η οποία χαρακτηρίζει μια κλασσική Νάουσα είναι ότι πρόκειται για οίνο με υψηλή οξύτητα, μέτριας έντασης χρώμα, διακριτικό άρωμα που κυριαρχείται από φυτικούς χαρακτήρες (ντοματοπολτός, ελιά), σκληρές και πολλές φορές επιθετικές τανίνες, που απαιτούν περισσότερο χρόνο παλαίωσης για να «μαλακώσουν». […] Όψη: έντονο κόκκινο, ρουμπινί έως και βαθυκόκκινο χρώμα, καστανές ανταύγειες στην παλαίωση. Οσμή: πολύπλοκα αρώματα που συνδυάζουν τους τυπικούς χαρακτήρες ντοματοπολτού και ελιάς με αυτά των κόκκινων φρούτων και μπαχαρικών, αποξηραμένου δαμάσκηνου, καπνού και ξηρών καρπών ενώ κατά την παλαίωση αναπτύσσεται σύνθετο μπουκέτο. Γεύση: σώμα γεμάτο, με δομή, φινέτσα και αρωματική ένταση που διαρκεί, μεγάλη επιδεκτικότητα στην παλαίωση.'),
        'link': ('The name of the grape means “sour-black”, and it fits: the wine has much acidity and much tannin. The grapes are rather poor in colour, so the tannins do most of the work. They make the wine sturdy and let it age for many years. With time it gains scents of plum, jam and honey.\n\nThe climate is Mediterranean with a continental touch. About 650 mm of rain falls a year, mostly in autumn and winter. A soil and climate study split the zone into 13 soil areas and six climate areas. The warmest lies at Trilofos and Stenimachos, at 100–150 metres. The coldest lies at Fytia and in the hills above Naoussa, over 350 metres up, where the vines bud late.\n\nThe soils are mostly medium to heavy and hold water well. Beneath them lie many kinds of rock, among them limestone, marl, schist, serpentine and river gravel. Most soils are neutral to alkaline; a few in the Polla Nera area are acid.',
                 'Τα υφιστάμενα επιστημονικά δεδομένα για την ποικιλία τεκμηριώνουν την άποψη ότι η ονομασία της «ξινό-μαύρο» συνάδει με τα βασικά χαρακτηριστικά των σταφυλιών και των οίνων της. […] Ο έντονα τανικός χαρακτήρας της ποικιλίας προσδιορίζει το «ρωμαλέο» χαρακτήρα των οίνων της και καθιστά δυνατή τη μακρόχρονη παλαίωσή τους. […] Τα εδάφη της περιοχής είναι κυρίως μέσης ως βαριάς μηχανικής σύστασης με μεγάλη υδατοχωρητικότητα […]. Τα εδάφη της ζώνης είναι στην πλειονότητά τους ουδέτερης ως αλκαλικής αντίδρασης (με εξαίρεση κάποιες περιοχές των Πολλών Νερών […]). Η μελέτη όλων των διαθέσιμων χαρακτηριστικών του εδάφους, επέτρεψε τη διάκριση της ζώνης σε 13 υποπεριοχές. […] Το κλίμα της περιοχής χαρακτηρίζεται […] ως εύκρατο μεσογειακό, με τάσεις ηπειρωτικού κλίματος. Οι βροχοπτώσεις φθάνουν τα 650 mm, και κατανέμονται κυρίως στη διάρκεια του φθινοπώρου-χειμώνα […]. […] συνηγορούν στη διάκριση της αμπελουργικής ζώνης σε 6 «κλιματικές» περιοχές.'),
        'styles': {'Οίνος Ερυθρός Ξηρός': 'Dry red wine'},
        'rules': {'max_yield_hl_ha': 80, 'max_yield_kg_ha': 10000, 'ageing': [RULE('Réserve (Epilegmenos)', 'Dry red: at least 2 years, with 12 months in oak barrels and 6 in bottle'), RULE('Grande Réserve (Eidika Epilegmenos)', 'Dry red: at least 4 years, with 18 months in oak barrels and 18 in bottle')],
                  'vineyard_practice': 'Bush vines or rows on wires, pruned short.', 'note': 'Maximum yield is 80 hl/ha (10,000 kg/ha). The rules set no minimum ageing for standard Naoussa.'},
        'note': 'Xinomavro is the only grape in the rule book. “Old Reserve” (Palaiotheis Epilegmenos) is listed without a definition and is left out. Rosé, white and sparkling wines from the area cannot be called Naoussa.',
        'summary': None,
        'somm_notes': 'Semi-dry and semi-sweet wines also need 11% vol natural alcohol. No grape shares are stated; Xinomavro is the only variety listed. Fermentation stays below 30 °C.',
    },
    'gr-kriti': {
        'spec': EU('11872', 'PGI-GR-A1605 (Crete)'), 'body': None,
        'year': (1989, 'Ministerial decision of 1 September 1989.', [EU('11872', 'PGI-GR-A1605 (Crete)'), S('https://www.winesofcrete.gr/en/crete/pgi-crete/', 'P.G.I. Crete', 'Wines of Crete (Winemakers’ Network of Crete)')]),
        'history': ('Vines have been grown on Crete for about 4,000 years. The oldest known grape press, more than 3,500 years old, was found at Vathypetro. The laws of ancient Gortyn already had rules for vineyards. In Roman times sweet Cretan wine was shipped far and wide: a jar found in Pompeii is marked “excellent Cretan wine” in Latin. Exports peaked under Venice, with over 20,000 barrels a year by 1415, and fell after the Ottoman conquest of 1669.',
                    [(1415, 'More than 20,000 barrels exported each year'), (1669, 'Ottoman conquest; wine exports decline'), (1989, 'Crete becomes a protected regional wine name')], [EU('11872', 'PGI-GR-A1605 (Crete)')]),
        'wine': ('Crete makes white, red and rosé wine from dry to sweet, plus fortified wine and wine from sun-dried grapes. A dry white needs at least 10.5% vol of alcohol, a dry rosé 11% and a dry red 11.5%.\n\nWhites are bright and pale yellow, with lively scents of flowers and citrus and a fresh, fruity taste. Reds are bright purple-red and smell of sweet spice, plum and redcurrant; they feel round and lively. Rosés smell of rose, strawberry, pomegranate and cherry.\n\nFortified wines have 15 to 22% vol and smell of dried fruit. Wine from sun-dried grapes is deep red with brown glints, sweet and full, with at least 10% vol.',
                 '1. Οίνος λευκός ξηρός - Ελάχιστος αποκτημένος αλκοολικός τίτλος: 10.5% Vol. […] Λευκοκίτρινο λαμπερό χρώμα. Ντελικάτα και ζωηρά αρώματα λουλουδιών με νότες εσπεριδοειδών […]. Στόμα με φρουτώδη φρεσκάδα και ευχάριστη δροσιά. 1. Οίνος Ερυθρός ξηρός - Ελάχιστος αποκτημένος αλκοολικός τίτλος: 11.5 % Vol. […] Λαμπερό πορφυρό χρώμα. Αρώματα γλυκών μπαχαρικών, δαμάσκηνου και φραγκοστάφυλου. […] 1. Οίνος Ερυθρωπός ξηρός - Ελάχιστος αποκτημένος αλκοολικός τίτλος: 11,0 % Vol. […] Λαμπερό ροζέ χρώμα. Ελκυστικές ευωδίες τριαντάφυλλου συνδυασμένες με αρώματα φράουλας, ροδιού, κερασιού και νύξεις μπανάνας. […] Οίνοι λικέρ: Aποκτημένος αλκοολικός τίτλος: 15.0 – 22,0 % Vol. […] Οίνος Λιαστός: Βαθύ ερυθρό χρώμα με καφέ ανταύγειες. […] Ισορροπημένη γεύση, γλυκιά, με γεμάτο στόμα και αρωματική επίγευση με διάρκεια.'),
        'link': ('Most vineyards lie on the north side of the island, where sea winds from the north and north-east cool them. They stand on plains and high plateaus, up to 1,000 metres. Most vines now grow in rows, but many old bush vines remain.\n\nThree mountain ranges, the White Mountains, Ida and Dikti, cross Crete from west to east. They form large plateaus and gorges, and with them an endless variety of vineyard sites.\n\nThe climate is very hot and dry. The sun shines on 70% of the days in a year, and less than 50 mm of rain falls in summer. The seas to the north and south soften the heat, and so does height.\n\nHot, sunny weather at the end of summer is ideal for drying grapes. Fortified wines and wines from sun-dried grapes make up 10–15% of the island’s output.',
                 'Οι αμπελώνες στην Κρήτη εντοπίζονται κυρίως στη βόρεια πλευρά, η οποία δέχεται την ευνοϊκή επίδραση των βόρειων-βορειοανατολικών θαλασσινών ανέμων. Έτσι συγκεντρώνονται κυρίως σε πεδινές εκτάσεις και οροπέδια, σε υψόμετρο έως και 1.000μ. και είναι πλέον διαμορφωμένοι σε γραμμικά σχήματα, αν και διατηρούνται ακόμη πολλά παραδοσιακά κύπελλα. Οι οροσειρές των Λευκών Ορέων, της Ίδης και της Δίκτυς, με πολλές δεκάδες κορυφές, διατρέχουν την Κρήτη, από δύση προς ανατολή, σχηματίζοντας μεγάλα οροπέδια και χαράδρες και δημιουργώντας μια ατελείωτη ποικιλομορφία από αμπελοτόπια. Το ιδιαίτερα ξηροθερμικό κλίμα της Κρήτης, με την ηλιοφάνεια να καλύπτει το 70% των ημερών του έτους και την ελάχιστη θερινή βροχόπτωση (μικρότερη από 50mm), μετριάζεται από τη γειτνίαση με το Κρητικό πέλαγος στο βορρά και το Λυβικό στο νότο […] και από το υψόμετρο […]. […] Σήμερα η παραγωγή τους αντιπροσωπεύει το 10 – 15% της συνολικής παραγωγής οίνων της περιοχής.'),
        'eu_categories': ['Wine', 'Liqueur Wine', 'Wine From Raisined Grapes'],
        'add': {'assyrtiko': 'Assyrtiko', 'cabernet-sauvignon': 'Cabernet Sauvignon'},
        'grapes_note': 'Every variety the rule book permits. It names two of them, Assyrtiko and Cabernet Sauvignon, as main grapes.',
        'styles': {'Οίνος λευκός ξηρός': 'Dry white wine', 'Οίνος λευκός ημίξηρος': 'Semi-dry white wine', 'Οίνος λευκός ημίγλυκος': 'Semi-sweet white wine', 'Οίνος λευκός γλυκός': 'Sweet white wine',
                   'Οίνος Ερυθρός ξηρός': 'Dry red wine', 'Οίνος Ερυθρός ημίξηρος': 'Semi-dry red wine', 'Οίνος Ερυθρός ημίγλυκος': 'Semi-sweet red wine', 'Οίνος Ερυθρός γλυκός': 'Sweet red wine',
                   'Οίνος Ερυθρωπός ξηρός': 'Dry rosé wine', 'Οίνος Ερυθρωπός ημίξηρος': 'Semi-dry rosé wine', 'Οίνος Ερυθρωπός ημίγλυκος': 'Semi-sweet rosé wine', 'Οίνος Ερυθρωπός γλυκός': 'Sweet rosé wine',
                   'Οίνος λικέρ': 'Fortified wine: white, red or from sun-dried grapes'},
        'rules': {'note': 'Maximum yields differ by grape. The rule book points to separate ministerial decisions and prints no figures.', 'vineyard_practice': 'Whatever training is usual in the area.'},
        'note': 'The rule book lists the permitted grapes but does not tie them to wine types. It names Assyrtiko and Cabernet Sauvignon as main grapes; many local varieties, such as Vidiano, Vilana, Kotsifali and Liatiko, are permitted too.',
        'summary': None, 'somm_notes': None,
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
            ot[k].update(original=orig, lang={'pt': 'pt', 'gr': 'el'}.get(rid[:2], rid[:2]), machine_translated=True)
            ot[k]['sources'] = [{**sp, 'note': f'Translated for this atlas from the official {lang} text; the original is shown alongside.'}]
        for s in ot[k]['sources']:
            if s.get('note'):
                s['note'] = re.sub(rf'Machine translation \(Argos Translate, offline\) of the official {lang} text;', f'Translated for this atlas from the official {lang} text;', s['note'])
    if not d.get('styles'):  # Crete: no rules record yet
        d['styles'] = {'eu_categories': x['eu_categories'], 'rules': {}, 'sources': []}
    d['styles']['rules'] = {**{k: v for k, v in (d['styles'].get('rules') or {}).items() if k.startswith(('max_yield', 'min_', 'irrigation', 'yields'))}, **x['rules']}
    d['styles']['sources'] = [sp] + [s for s in d['styles'].get('sources', []) if s['url'] != sp['url']]
    g = d['grapes']
    for i, n in (x.get('add') or {}).items():
        if i not in g['permitted']:
            g['permitted'] = sorted(g['permitted'] + [i])
        g['spec_names'][i] = n
        if sp['url'] not in [s['url'] for s in g['sources']]:
            g['sources'] = [sp] + g['sources']
    if x.get('grapes_note'):
        g['note'] = x['grapes_note']
    d['gaps']['items'] = [i for i in d['gaps']['items'] if i['what'] != 'Year the name was first recognised']
    d['gaps']['checked'] = ACC
    (ROOT / p).write_text(json.dumps(d, ensure_ascii=False, indent=1))

    p = f'data/wines/{rid}.json'
    w = load(p)
    st = w['styles']
    for s in st['list']:
        s['name_en'] = x['styles'].get(s['name'], s.get('name_en'))
        s['grapes_rule'] = (x.get('rule') or {}).get(s['name']) or s.get('grapes_rule') or ANY
        assert s['name_en'], (rid, s['name'])
    st['note'] = x['note'] + TAIL
    st['sources'] = [sp] + [s for s in st['sources'] if s['url'] != sp['url']]
    (ROOT / p).write_text(json.dumps(w, ensure_ascii=False, separators=(',', ':')))

    p = f'data/somm/{rid}.json'
    if not (ROOT / p).exists():  # Crete has no service record
        if x.get('add'):
            grape_indexes(rid, x['add'])
        return
    s = load(p)
    s['summary'] = x['summary'] or s.get('summary')
    s['notes'] = x['somm_notes']
    for r in s.get('ladder') or []:
        r.update((x.get('ladder') or {}).get(r['term'], {}))
        if rid == 'pt-madeira' and r.get('src'):  # the PDF's symbol font came out as £ and ³
            r['src'] = r['src'].replace('£', '≤').replace('³', '≥')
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



# names as the official files and wine bodies print them in English ("Νάουσα (Naoussa)"; "PGI Crete")
ENGLISH = {'gr-naousa': 'Naoussa', 'gr-kriti': 'Crete'}


def english_names():
    web, search = load('data/web/regions.json'), load('data/web/search.json')
    for rid, n in ENGLISH.items():
        p = f'data/regions/{rid}.json'
        d = load(p)
        d['name']['alt'] = [n]
        (ROOT / p).write_text(json.dumps(d, ensure_ascii=False, indent=1))
        next(r for r in web if r['id'] == rid)['alt'] = [n]
        e = next(s for s in search if s['k'] == 'region' and s['id'] == rid)
        if n.lower() not in e['n']:
            e['n'].append(n.lower())
    for f, o in (('regions', web), ('search', search)):
        (ROOT / f'data/web/{f}.json').write_text(json.dumps(o, ensure_ascii=False, separators=(',', ':')))


if __name__ == '__main__':
    for rid, x in R.items():
        apply(rid, x)
    english_names()
    print(len(R), 'regions')
