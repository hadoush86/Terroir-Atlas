"""Tier 5, second list, group 3 (25 Dec 2026): nine wine areas of Portugal and Spain, from Porto to Empordà.

Run after t5_usa2.py, before build_curated.py. Safe to run again: every value is set, not appended.
The official wine sites used here were read twice, on 25 December 2026; a figure that did not match both times is left out.
The texts of the EU rule books on these pages stay as they are; only history, year of creation, producers and search names are set here.
"""
import json

import batch11_spain_italy as b11
from batch9_usa import ROOT, load

S = lambda url, title, pub, tier='official': {'url': url, 'title': title, 'publisher': pub, 'accessed': '2026-12-25', 'tier': tier}
IVDP = lambda path, title: S(f'https://www.ivdp.pt/{path}/', title, 'Instituto dos Vinhos do Douro e do Porto (IVDP)')
CVR = 'Comissão Vitivinícola Regional da Península de Setúbal (CVRPS)'
JZ = lambda path, title: S(f'https://www.sherry.wine/{path}', title, 'Consejo Regulador Jerez-Xérès-Sherry and Manzanilla')
MM = lambda path, title: S(f'https://www.montillamoriles.es/en/{path}/', title, 'Consejo Regulador de la D.O.P. Montilla-Moriles')
FWS = lambda path, title: S(f'https://www.foodswinesfromspain.com/{path}', title, 'Foods and Wines from Spain (ICEX)')
NAV = lambda path, title: S(f'https://navarrawine.com/en/{path}/', title, 'Consejo Regulador D.O. Navarra')
CAR = lambda path, title: S(f'https://carinenawines.com/en/{path}/', title, 'Consejo Regulador D.O.P. Cariñena')
RIB = lambda path, title: S(f'https://ribeirasacra.org/{path}', title, 'Consejo Regulador D.O. Ribeira Sacra')
EMP = lambda path, title: S(f'https://www.doemporda.cat/{path}', title, 'Consell Regulador DO Empordà')
EUR = lambda pid: S('https://ec.europa.eu/agriculture/eambrosia/geographical-indications-register/', f'eAmbrosia single document {pid}', 'European Commission, eAmbrosia (EU geographical indications register)')
EU = lambda n, name: S(f'https://ec.europa.eu/geographical-indications-register/eambrosia-public-api/api/v1/attachments/{n}', f'Technical file {name}', 'European Commission, DG AGRI (eAmbrosia)')

PO_SERVE = IVDP('en/wines/port-wines/choose-and-enjoy', 'Port: choose and enjoy')
PO_CAT = IVDP('pt/vinhos/vinhos-do-porto/categorias-especiais', 'Vinhos do Porto: categorias especiais')
PO_MAKE = IVDP('en/wines/port-wines/the-winemaking', 'Port: the winemaking')
PO_HIST = IVDP('pt/vinhos/vinhos-do-porto/historia', 'Vinhos do Porto: história')
PO_LAND = IVDP('en/viticulture/region/characteristics-of-the-region', 'Characteristics of the region')
SE_PRO = S('https://profissionais.vinhosdesetubal.pt/en/region/moscatel-de-setubal/', 'Moscatel de Setúbal (pages for professionals)', CVR)
SE_REG = S('https://vinhosdesetubal.pt/en/region/setubal-peninsula/', 'The Setúbal Peninsula', CVR)
SE_ORI = S('https://vinhosdapeninsuladesetubal.org/en/moscatel-de-setubal/origin/', 'Moscatel de Setúbal: origin', CVR)
MZ_A = JZ('sherry-wine/dry-sherry-wines/manzanilla', 'Manzanilla: tasting, production and food pairings')
MZ_N = JZ('news/jerez-dedicates-its-grape-harvest-festival-sanlucar-home-manzanilla-sherry-part-2', 'Sanlúcar, home of Manzanilla, part 2')
MZ_R = JZ('recent-regulatory-changes', 'Recent regulatory changes')
MM_H, MM_T, MM_S = MM('regulating-council/history', 'History of the council'), MM('territory', 'The region'), MM('territory/soil-types', 'Soil types')
MM_F, MM_A, MM_O = MM('wines/montilla-moriles-fino-wine', 'Montilla-Moriles Fino'), MM('wines/amontillado-wine-montilla-moriles', 'Montilla-Moriles Amontillado'), MM('wines/montilla-moriles-oloroso-wine', 'Montilla-Moriles Oloroso')
MM_X, MM_J = MM('wines/pximenez-montilla-moriles-wine', 'Montilla-Moriles Pedro Ximénez'), MM('wines/tinaja', 'Tinaja')
MM_PF, MM_PA = MM('pairings/fino-wine', 'Food with Fino'), MM('pairings/amontillado-wine', 'Food with Amontillado')
MM_P = S('https://cata.montillamoriles.es/bodegas/', 'XL Cata del Vino Montilla-Moriles: bodegas', 'Consejo Regulador de la D.O.P. Montilla-Moriles')
FW_MA = FWS('en/wine/regions/andalusia/malaga---sierras-de-malaga-do', 'Málaga and Sierras de Málaga DO')
FW_GEN = FWS('en/wine/articles/2025/july/generous-spanish-wines', 'Spain’s fortified wines')
FW_SEA = FWS('en/wine/articles/2021/october/wine-country-two-seas', 'Wine country between two seas')
FW_CHEAT = FWS('en/wine/articles/2020/august/spanish-wine-summer-pairing-cheatsheet', 'Spanish wine summer pairing cheatsheet')
FW_XMAS = FWS('en/wine/articles/2024/december/surprising-pairings-for-your-special-occasions', 'Surprising pairings for your special occasions')
FW_12 = FWS('en/wine/articles/2025/twelve-grapes-for-2026--spanish-wine-spiration-for-the-holidays-', 'Twelve grapes for 2026')
FW_GAR = FWS('en/wine/articles/2025/april/best-spanish-garnacha-wines', 'Spanish Garnacha')
FW_SWEET = FWS('en/wine/articles/2018/december/spanish-dessert-wines-old-and-new', 'Spanish dessert wines, old and new')
FW_ARA = FWS('en/wine/articles/2023/may/aragon-wines-carinena-calatayud-campo-de-borja-somontano', 'Aragón: Cariñena, Calatayud, Campo de Borja and Somontano')
FW_NA = FWS('content/icex-foodswines/en/wine/regions/green-spain/navarra-do.html', 'Navarra DO')
FW_CA = FWS('en/wine/regions/ebro-river-valley/Carinena_DO', 'Cariñena DO')
FW_RS = FWS('content/icex-foodswines/en/wine/regions/green-spain/ribeira-sacra-do.html', 'Ribeira Sacra DO')
FW_MM = FWS('content/icex-foodswines/en/wine/regions/andalusia/montilla-moriles-do.html', 'Montilla-Moriles DO')
NA_D, NA_F = NAV('d-o-navarra', 'D.O. Navarra'), NAV('datos-basicos', 'Basic data 2023')
CA_H, CA_R, CA_G, CA_B = CAR('history', 'History'), CAR('the-region', 'The region'), CAR('grape-varieties', 'Grape varieties'), CAR('bodegas', 'Wineries')
RS_D, RS_G = RIB('datos-consejo-regulador/es', 'Datos del Consejo Regulador'), RIB('media/documentos/guia_Rs_2016_web.pdf', 'Guide: the taste of a landscape (2016)')
RS_P, RS_B = RIB('media/documentos/DOGA05082020_Pliego.pdf', 'Rule book, Diario Oficial de Galicia, 5 August 2020'), RIB('bodegas/es', 'Buscador de bodegas')
EM_D = EMP('downloads_public.php?file=dossier-premsa-do-emporda_cat.pdf', 'Press dossier of the DO Empordà')
EM_S, EM_V, EM_B, EM_C = EMP('ca/els-sols.html', 'Els sòls'), EMP('en/the-wines.html', 'The wines'), EMP('ca/els-cellers.html', 'Els cellers'), EMP('ca/el-consell-regulador.html', 'El Consell Regulador')
EM_P, EM_F = EMP('uploads/pdf/PLEC-DE-CONDICIONS-DOP-EMPORDA_WEB.pdf', 'Rule book of the DO Empordà'), EMP('ca/gastronomia.html', 'Gastronomia')
NA_S = dict(NA_D, url='https://navarrawine.com/en/?p=2004', title='Navarra D.O. Wines Selection 2023')

IBERIA2 = {
    'pt-porto': {
        'history': ('A customs record of 1678 is the first to use the name “vinho do Porto”, though sales were already growing. The Methuen Treaty of 1703 lowered the duty on Portuguese wine in England, and trade with British merchants became steady. On 10 September 1756 a state company, the Companhia, was created to set the rules for the vineyards of the Alto Douro. Phylloxera, an insect that kills vines, arrived around 1863 and ruined many vineyards. A reform in 1907 and 1908 set new limits for the region and named the ports from which the wine could leave. The Port wine institute dates from 1933.',
                    [(1678, 'First record of the name “vinho do Porto”'), (1703, 'The Methuen Treaty helps sales in England'), (1756, 'The Companhia is created to rule the vineyards'), (1933, 'The Port wine institute is founded'), (2001, 'UNESCO lists the Douro as World Heritage'), (2003, 'The present institute, IVDP, is created')], [PO_HIST]),
        'year': None, 'search': [],
    },
    'pt-setubal': {
        'history': ('Nobody knows when the Moscatel grape first came here. The growers’ body thinks that Phoenicians and Greeks, who traded on the Sado river, helped wine to spread. It says that Richard II of England was a frequent buyer in the second half of the 14th century, and that Louis XIV served the wine at Versailles. In the 15th and 16th centuries it sailed to India. Some barrels came home again after months in the heat and tasted better for it. Such wines are called “Torna Viagem”, the return journey. The area was marked out by law in 1907.',
                    [(1907, 'Setúbal becomes an official wine area, the second oldest in Portugal')], [SE_ORI, SE_REG]),
        'year': (1907, 'Marked out by law as a wine area.', SE_REG), 'search': ['moscatel de setubal', 'moscatel roxo'],
    },
    'es-manzanilla-de-sanlucar': {
        'history': ('The council that watches over the wine gives no founding date for Manzanilla. In the past the grapes came mostly from the vineyards around Sanlúcar itself. Today they may come from the whole sherry area, but the wine must age in Sanlúcar. Late in the 20th century fashion asked for a very pale, light Manzanilla. The European Union has protected the name since 1986. In October 2022 the regional government set a minimum age of seven years for “Manzanilla Pasada”, the longer-aged kind.',
                    [(1986, 'The name is protected in the European Union'), (2022, 'Manzanilla Pasada must be at least seven years old')], [MZ_N, MZ_R, EUR('PDO-ES-A1482')]),
        'year': None, 'search': ['manzanilla sherry'],
    },
    'es-montilla-moriles': {
        'history': ('Wines from this area were sold as Montilla from the middle of the 19th century. The Madrid Agreement of 1891 began to give the name protection. In 1912 the town of Zapateros took the name Moriles, which wine lovers already knew. Spain’s Wine Statute of 1932 protected both names by law. The civil war delayed the council, which began to work in December 1944. Its rules were approved in October 1945.',
                    [(1891, 'The Madrid Agreement begins to protect the name'), (1912, 'The town of Zapateros becomes Moriles'), (1932, 'The Wine Statute protects both names'), (1944, 'The council begins its work'), (1945, 'The first rules are approved')], [MM_H]),
        'year': None, 'search': ['montilla', 'moriles'],
    },
    'es-malaga': {
        'history': ('Wine has been one of Málaga’s main products since the Phoenicians, says the rule book of the area. For centuries the name stood for sweet, fortified wine from Moscatel and Pedro Ximénez grapes. The European Union has protected it since 1986. A newer name, Sierras de Málaga, covers the lighter wines of the same land.',
                    [(1986, 'The name is protected in the European Union')], [EU(27145, 'Málaga'), FW_MA, EUR('PDO-ES-A1481')]),
        'year': None, 'search': ['malaga wine', 'moscatel de malaga'],
    },
    'es-navarra': {
        'history': ('Garnacha is first recorded in Navarra in 1746. It became important late in the 19th century, because it stood up well to powdery mildew, a disease of the vine. Until the 1980s the area was best known for its rosé. Then growers planted Chardonnay, Cabernet Sauvignon and Merlot, and pulled out many old Garnacha vines. Today some of the old Garnacha vineyards are being brought back, for example around San Martín de Unx.',
                    [(1746, 'First written record of Garnacha in Navarra'), (1986, 'The name is protected in the European Union')], [NA_D, FW_GAR, FW_NA, EUR('PDO-ES-A0127')]),
        'year': None, 'search': ['navarre'],
    },
    'es-carinena': {
        'history': ('People grew vines here in the 3rd century BC, and later the Romans did so around the town of Carae. When King Philip II came in 1585, the town welcomed him with two fountains of wine, one red and one white. A local law of 1696, the Statute of the Vine, set rules for planting. The French traveller Alexandre de Laborde praised the wine, “known by the name of Garnacha”, in 1809. A railway to Zaragoza opened in 1887. In 1932 Cariñena became one of the first official wine areas in Spain, and it is the oldest in Aragon.',
                    [(1585, 'Two fountains of wine for King Philip II'), (1696, 'The Statute of the Vine sets rules for planting'), (1887, 'The railway to Zaragoza opens'), (1932, 'Cariñena becomes an official wine area')], [CA_H, FW_ARA]),
        'year': (1932, 'One of the first official wine areas in Spain.', CA_H), 'search': ['carinena wine'],
    },
    'es-ribeira-sacra': {
        'history': ('The vine probably came here with the Romans, says the council’s guide. In the Middle Ages Benedictine and above all Cistercian monks changed the way the land was farmed. The name goes back to a charter of 1124, which speaks of a place called “Rovoyra Sacrata”. The regional government of Galicia approved the official wine area on 3 September 1996.',
                    [(1124, 'A charter names “Rovoyra Sacrata”'), (1996, 'Ribeira Sacra becomes an official wine area')], [RS_G, RS_D]),
        'year': (1996, 'Order of the Galician government of 3 September 1996.', RS_D), 'search': [],
    },
    'es-emporda': {
        'history': ('Greeks brought wine to this coast around the 6th century BC, through their colony of Empúries, which gave Empordà its name. In the Middle Ages vines grew around monasteries such as Sant Pere de Rodes. In 1879 phylloxera, an insect that kills vines, was found at Rabós. It ruined the trade, and the vineyard never grew back to its old size. Growers set up shared wineries around 1930. The official area dates from 1975, under the name Empordà-Costa Brava. New rules followed in 2006.',
                    [(1879, 'Phylloxera is found at Rabós'), (1975, 'Empordà-Costa Brava becomes an official wine area'), (2006, 'New rules are approved')], [EM_D, EM_C]),
        'year': (1975, 'Created as Empordà-Costa Brava.', EM_C), 'search': ['ampurdan', 'emporda costa brava'],
    },
}

# every winery name on the source's own list, in its order
PRODUCERS = {
    'es-montilla-moriles': (['Grupo Pérez Barquero', 'Cooperativa La Unión Montilla', 'Cooperativa Vitivinícola Local SCA', 'Bodegas Navarro & Pilicrim', 'Lagar Blanco', 'Bodegas del Pino', 'Alvear', 'Cooperativa La Aurora', 'San Acacio y Asunción SCA'], MM_P,
                            'Wineries that the council of Montilla-Moriles names for its wine tasting fair in Córdoba in April 2026, read in December 2026. They are not all the wineries of the area. One more name on that page is left off, because its spelling could not be confirmed.'),
    'es-carinena': (['Bodega Familia Navascués', 'Bodegas Esteban Martín', 'Bodegas Luis Marín', 'Bodegas Paniza', 'Bodegas y Viñedos Pablo', 'Bodem Bodegas', 'CARE', 'Francisco Sanz Soguero', 'Grandes Vinos', 'Hacienda Molleda', 'Heredad Ansón', 'Ignacio Marín', 'Libre y Salvaje', 'Manuel Moneva', 'Roberto Zazurca', 'Romeo Yrisarri'], CA_B,
                    'The 16 wineries on the list of the council of Cariñena, read in December 2026; the list itself carries no date. In alphabetical order.'),
    'es-ribeira-sacra': (['A Man de Prado S.L.U.', 'Aborixe', 'Adega Algueira', 'Adega Cachín', 'Adega Damm', 'Adega do Mollón', 'Adega Ponte da Boga', 'Adega Saiñas', 'Adega Tear', 'Adega Vella Xeracións', 'Adegas e Viñedos Lareu', 'Adegas e Viñedos Vía Romana', 'Adegas Guimaro', 'Adegas Moure', 'Adegas Salvadur', 'Albarduxe', 'Alma das Donas', 'Alouviño', 'Amedo', 'Atrium Vitis', 'Bodega Losada Fernández', 'Bodega Ribada', 'Bodega Soutelo', 'Bodegas CastroCandaz', 'Bodegas Costoya', 'Bodegas de Rectoral de Amandi', 'Bodegas de Santa María de Nogueira', 'Bodegas Petrón', 'Cabo do Mundo', 'Casa Moreiras', 'D´Fran', 'Dominio do Bibei', 'Don Bernardino', 'ED V 2015', 'Envínate', 'Fento Wines', 'Finca Míllara Bodegas y Viñedos', 'Finca y Bodega A Figueira', 'Fructuoso-Hobbs', 'Grupo Peago', 'Leirabella', 'Marcelino Tierra y Vinos', 'Os Pacios', 'Pazo de la Cuesta', 'Pereimos 2007', 'Pilares de Belesar', 'Pincelo', 'Régoa', 'Rabelas Renovables', 'Rectoral de Gundivós', 'Regina Viarum', 'Ronsel do Sil', 'S.A.T. Virxen dos Remedios', 'Spanish Wines by Carlos Rodríguez', 'Teijeiro Lemos', 'Terrazas de Outeiro', 'Tolo do Xisto', 'Val de Quiroga', 'Viñas de Belesar'], RS_B,
                         'Wineries on the list of the council of Ribeira Sacra, read in December 2026; the list itself carries no date. Growers registered there only under their own private names are left off.'),
    'es-emporda': (['Lavinyeta', 'Agrícola de Garriguella i Rabós SCCL', 'Aldea de Buscarós', 'AV Bodeguers', 'Bodegues Trobat', 'Celler Arché Pagès', 'Celler Brugarol', 'Celler Cooperatiu d’Espolla', 'Celler Esclanyà', 'Celler Hugas de Batlle', 'Celler Marià Pagès', 'Celler Martí Fabra', 'Celler Martín Faixó', 'Celler Mas Anglada', 'Celler Mas Patiràs', 'Celler Mas Pòlit', 'Celler Mas Romeu', 'Celler Pujol Cargol Masarac', 'Celler Viníric', 'Clos d’Agon', 'Empordàlia', 'Espelt Viticultors', 'Mas Estela', 'Mas Geli', 'Mas Llunes', 'Mas Oller', 'Mas Vida Celler', 'Masetplana', 'Oliveda, S.A.', 'Oliver Conti, S.L.', 'Pere Guardiola', 'Perelada', 'Roig Parals', 'Sota els Àngels', 'Terra Remota', 'Tocat de l’Ala', 'Vinyes d’Olivardots', 'Vinyes dels Aspres'], EM_B,
                   'The 38 wineries on the list of the council of Empordà, read in December 2026; the list itself carries no date.'),
    'es-navarra': (['Bodegas Príncipe de Viana', 'Nekeas', 'Bodega de Sada', 'Finca Albret', 'Bodegas San Martín', 'Castillo de Monjardín', 'Pagos de Araiz', 'Bodegas Olimpia', 'Valdelares Bodega y Viñas', 'Bodegas Ochoa'], NA_S,
                   'The ten wineries whose wines a tasting jury picked for the council’s Navarra selection of 2023. The council’s full list of wineries could not be read, so this is only a small part of them.'),
}

# three areas keep the short lists they had, each name with its own official source; only the words above them change
SHORT = {'pt-porto': 'A selection of Port houses from an official list. Each name shows its own source.',
         'pt-setubal': 'A selection of wineries from official lists. Each name shows its own source.',
         'es-manzanilla-de-sanlucar': 'A selection of wineries named by the council of the sherry area. Each name shows its own source.'}


def apply(rid, x):
    p = f'data/regions/{rid}.json'
    d = load(p)
    text, dates, src = x['history']
    d['history'] = {'text': text, 'key_dates': [{'year': a, 'event': b} for a, b in dates], 'sources': src}
    if x['year']:
        y, note, s = x['year']
        d['classification']['year_created'] = {'value': y, 'unit': 'year', 'sources': [s], 'note': note}
    d['completeness']['missing'] = [m for m in d['completeness']['missing'] if m in ('boundary', 'hierarchy')] + ['sommelier layer', 'soil units from an official soil map']
    (ROOT / p).write_text(json.dumps(d, ensure_ascii=False, indent=1), 'utf8')


def producers():
    """Only the producers are set; the wine styles in the same files stay as they are."""
    ix = load('data/web/wines.json')
    for rid, (names, src, note) in PRODUCERS.items():
        assert len(names) == len(set(names)), rid
        p = ROOT / f'data/wines/{rid}.json'
        w = json.loads(p.read_text('utf8'))
        old = {e['name']: e for e in (w.get('producers') or {}).get('list', [])}
        s = {k: src[k] for k in ('url', 'title', 'publisher', 'accessed')}
        w['producers'] = {'list': [{'name': n, 'website': old.get(n, {}).get('website'), 'photo': old.get(n, {}).get('photo'), 'source': s} for n in names], 'selection_note': note, 'note': None}
        p.write_text(json.dumps(w, ensure_ascii=False, separators=(',', ':')), 'utf8')
        ix[rid] = {**ix.get(rid, {'s': 0}), 'p': len(names)}
    for rid, note in SHORT.items():
        p = ROOT / f'data/wines/{rid}.json'
        w = json.loads(p.read_text('utf8'))
        w['producers']['selection_note'] = note
        p.write_text(json.dumps(w, ensure_ascii=False, separators=(',', ':')), 'utf8')
    (ROOT / 'data/web/wines.json').write_text(json.dumps(dict(sorted(ix.items())), ensure_ascii=False, separators=(',', ':')), 'utf8')


def search_names():
    s = load('data/web/search.json')
    by = {(e['k'], e['id']): e for e in s}
    for rid, x in IBERIA2.items():
        e = by['region', rid]
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in x['search']) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for rid, x in IBERIA2.items():
        apply(rid, x)
    producers()
    search_names()
    print(len(IBERIA2), 'regions')
