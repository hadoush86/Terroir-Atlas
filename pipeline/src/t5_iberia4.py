"""Tier 5, fourth list, group 17 (26 Dec 2026): nine Iberian DOC/DOP appellations across Spain and Portugal.

Vinos de Madrid, Costers del Segre, Bizkaiko Txakolina, Cigales, Arribes, Binissalem (Spain);
DO Tejo, Trás-os-Montes, Bucelas (Portugal).

Run after t5_italy4.py, before build_curated.py. Safe to run again: every value is set, not appended.
All BOE, MAPA, Diário da República, CVR Tejo, CVR Lisboa and IVV pages cited here were read on 26 December 2026.
"""
import json

import batch11_spain_italy as b11
from batch9_usa import ROOT, load

S = lambda url, title, pub, tier='official': {'url': url, 'title': title, 'publisher': pub, 'accessed': '2026-12-26', 'tier': tier}

MAD_BOE = S('https://www.boe.es/diario_boe/txt.php?id=BOE-A-1990-30081',
            'Orden de 19 de noviembre de 1990 — Reglamento D.O. Vinos de Madrid (in Spanish)',
            'Boletín Oficial del Estado (BOE)')
COS_BOE = S('https://www.boe.es/diario_boe/txt.php?id=BOE-A-2007-49',
            'Orden APA/4026/2006 — D.O. Costers del Segre (citing 1986 and 1988 orders, in Spanish)',
            'Boletín Oficial del Estado (BOE)')
BIZ_BOE = S('https://www.boe.es/diario_boe/txt.php?id=BOE-A-1994-24852',
            'Orden de 2 de noviembre de 1994 — Reglamento D.O. Chacolí de Bizkaia-Bizkaiko Txakolina (in Spanish)',
            'Boletín Oficial del Estado (BOE)')
CIG_BOE = S('https://www.boe.es/diario_boe/txt.php?id=BOE-A-1991-6773',
            'Orden de 9 de marzo de 1991 — Reconocimiento D.O. Cigales (in Spanish)',
            'Boletín Oficial del Estado (BOE)')
CIG_MAPA = S('https://www.mapa.gob.es/dam/mapa/contenido/alimentacion/temas/calidad-agroalimentaria/2017-calidad-diferenciada/nuevo_denominaciones/pliegos-de-condiciones/pliego-condiciones-vinos/dops/cigales_2022_03_25.pdf',
             'Pliego de Condiciones de la DOP Cigales (in Spanish)',
             'Ministerio de Agricultura, Pesca y Alimentación (MAPA)')
ARR_BOE = S('https://www.boe.es/diario_boe/txt.php?id=BOE-A-2008-9914',
            'Resolución D.O. Arribes (citing Orden AYG/1264/2007 of 11 July 2007, in Spanish)',
            'Boletín Oficial del Estado (BOE)')
BIN_BOE = S('https://www.boe.es/diario_boe/txt.php?id=BOE-A-2009-11649',
            'Reglamento D.O. Binissalem (citing Decreto 84/1990 of 20 September 1990, in Spanish)',
            'Boletín Oficial del Estado (BOE)')
BIN_MAPA = S('https://www.mapa.gob.es/dam/mapa/contenido/alimentacion/temas/calidad-agroalimentaria/2017-calidad-diferenciada/nuevo_denominaciones/pliegos-de-condiciones/pliego-condiciones-vinos/dops/binissalem_2026_04_27.pdf',
             'Pliego de Condiciones de la DOP Binissalem (in Spanish)',
             'Ministerio de Agricultura, Pesca y Alimentación (MAPA)')
DOTEJO_DR = S('https://files.diariodarepublica.pt/1s/2010/03/04500/0062000625.pdf',
              'Portaria n.º 140/2010 (5 March 2010): Ribatejo DOC renamed DO Tejo (in Portuguese)',
              'Diário da República')
DOTEJO_DL = S('https://diariodarepublica.pt/dr/detalhe/decreto-lei/45-2000-515387',
              'Decreto-Lei n.º 45/2000 (21 March 2000): Ribatejo / DO Tejo sub-regions (in Portuguese)',
              'Diário da República')
DOTEJO_TER = S('https://www.cvrtejo.pt/terroir',
               'Terroir — Vinhos do Tejo (Bairro, Campo, Charneca, Serras, in Portuguese)',
               'Comissão Vitivinícola Regional do Tejo (CVR Tejo)')
TOM_DR = S('https://diariodarepublica.pt/dr/detalhe/portaria/1204-2006-546039',
           'Portaria n.º 1204/2006 (9 November 2006): DO Trás-os-Montes and sub-regions (in Portuguese)',
           'Diário da República')
TOM_DR20 = S('https://diariodarepublica.pt/dr/detalhe/portaria/223-2020-143437626',
             'Portaria n.º 223/2020 (22 September 2020): DO Trás-os-Montes regulation (in Portuguese)',
             'Diário da República')
BUC_VL = S('https://www.vinhosdelisboa.com/pages/territorio/bucelas',
           'Bucelas — Denominação de Origem desde 1911 (in Portuguese)',
           'Comissão Vitivinícola da Região de Lisboa (CVR Lisboa)')
BUC_DR = S('https://diariodarepublica.pt/dr/detalhe/decreto-lei/377-1993-665161',
           'Decreto-Lei n.º 377/93 (5 November 1993): DOC Bucelas (citing 1911 demarcation, in Portuguese)',
           'Diário da República')

IBERIA4 = {
    'es-vinos-de-madrid': {
        'history': ('Following its precursor Denominación Específica approved in 1986, Denominación de Origen Vinos de Madrid and its Consejo Regulador were formally ratified by ministerial order on 19 November 1990 (EU PDO registered 15 November 1996), uniting four distinct subzones around the Spanish capital: Arganda, Navalcarnero, San Martín de Valdeiglesias and El Molar.',
                    [(1990, 'D.O. Vinos de Madrid ratified by ministerial order (19 November)')],
                    [MAD_BOE]),
        'year': (1990, 'Ratified by Orden of 19 November 1990 (BOE-A-1990-30081).', MAD_BOE),
        'search': ['do vinos de madrid', 'madrid wine'],
    },
    'es-costers-del-segre': {
        'history': ('Created in 1986 in Catalonia’s inland Lleida province and ratified nationally in 1988, Costers del Segre pioneered modern mosaic-style Catalan viticulture across scattered continental subzones from the Ebro basin up into the Pyrenean foothills.',
                    [(1986, 'D.O. Costers del Segre founded in Catalonia'), (1988, 'D.O. Costers del Segre ratified nationally')],
                    [COS_BOE]),
        'year': (1986, 'Founded in 1986 and ratified in 1988 (cited in BOE-A-2007-49).', COS_BOE),
        'search': ['do costers del segre', 'lleida wine'],
    },
    'es-bizkaiko-txakolina': {
        'history': ('Reviving centuries-old Atlantic coastal viticulture in Biscay (Bizkaia), Denominación de Origen Bizkaiko Txakolina / Chacolí de Bizkaia was definitively recognised by Basque ministerial order on 1 March 1994 and ratified nationally by BOE order on 2 November 1994.',
                    [(1994, 'D.O. Bizkaiko Txakolina recognised (1 March) and ratified in BOE (2 November)')],
                    [BIZ_BOE]),
        'year': (1994, 'Recognised by Basque Orden of 1 March 1994 and ratified by Orden of 2 November 1994 (BOE-A-1994-24852).', BIZ_BOE),
        'search': ['txakoli de bizkaia', 'chacoli de bizkaia', 'bizkaiko txakolina do'],
    },
    'es-cigales': {
        'history': ('Historically famed across Castilla y León for pale, refreshing claretes and rosados from the Pisuerga valley north of Valladolid, Cigales was recognised as a Denominación de Origen by ministerial order on 9 March 1991 and today also produces structured oak-aged Tempranillo reds, whites and sparkling wines.',
                    [(1991, 'D.O. Cigales recognised by ministerial order (9 March)')],
                    [CIG_BOE, CIG_MAPA]),
        'year': (1991, 'Recognised by Orden of 9 March 1991 (BOE-A-1991-6773).', CIG_BOE),
        'search': ['do cigales', 'cigales rosado', 'cigales clarete'],
    },
    'es-arribes': {
        'history': ('Set along the steep granite canyons carved by the River Duero between southwestern Zamora and northwestern Salamanca, Arribes was recognised as a Denominación de Origen by Castilla y León Orden AYG/1264/2007 on 11 July 2007 (published in BOE in 2008), safeguarding rare local varieties led by Juan García.',
                    [(2007, 'D.O. Arribes recognised by Orden AYG/1264/2007 (11 July)')],
                    [ARR_BOE]),
        'year': (2007, 'Recognised by Orden AYG/1264/2007 of 11 July 2007 (published in BOE-A-2008-9914).', ARR_BOE),
        'search': ['do arribes', 'arribes del duero'],
    },
    'es-binissalem': {
        'history': ('Mallorca’s oldest Denominación de Origen, Binissalem was established by Balearic Decree 84/1990 on 20 September 1990 (ratified nationally in January 1991), centring on indigenous island varieties Manto Negro and Moll (Prensal Blanco) in the shelter of the Serra de Tramuntana.',
                    [(1990, 'D.O. Binissalem established by Balearic Decree 84/1990 (20 September)')],
                    [BIN_BOE, BIN_MAPA]),
        'year': (1990, 'Established by Decreto 84/1990 of 20 September 1990 (cited in BOE-A-2009-11649; nationally ratified 1991).', BIN_BOE),
        'search': ['do binissalem', 'binissalem mallorca'],
    },
    'pt-dotejo': {
        'history': ('Formerly protected as DOC Ribatejo across six historic sub-regions (Almeirim, Cartaxo, Chamusca, Coruche, Santarém and Tomar, codified by Decreto-Lei n.º 45/2000), the appellation was formally renamed DO Tejo by Portaria n.º 140/2010 on 5 March 2010.',
                    [(2000, 'Six Ribatejo DOC sub-regions codified by Decreto-Lei n.º 45/2000 (21 March)'), (2010, 'DOC Ribatejo formally renamed DO Tejo (5 March)')],
                    [DOTEJO_DR, DOTEJO_DL, DOTEJO_TER]),
        'year': (2010, 'DO Tejo recognised by Portaria n.º 140/2010 of 5 March 2010, renaming the former DOC Ribatejo.', DOTEJO_DR),
        'search': ['do tejo', 'tejo doc', 'ribatejo doc'],
    },
    'pt-tras-os-montes': {
        'history': ('Occupying Portugal’s mountainous northeastern corner above the Douro, DO Trás-os-Montes and its three sub-regions — Chaves, Planalto Mirandês and Valpaços — were codified under Portaria n.º 1204/2006 on 9 November 2006 and updated by Portaria n.º 223/2020 on 22 September 2020.',
                    [(2006, 'DO Trás-os-Montes and its three sub-regions codified by Portaria n.º 1204/2006 (9 November)'), (2020, 'DO Trás-os-Montes regulation updated by Portaria n.º 223/2020 (22 September)')],
                    [TOM_DR, TOM_DR20]),
        'year': (2006, 'Codified by Portaria n.º 1204/2006 of 9 November 2006 (updated by Portaria n.º 223/2020).', TOM_DR),
        'search': ['tras os montes doc', 'do tras os montes', 'valpacos', 'planalto mirandes'],
    },
    'pt-bucelas': {
        'history': ('Demarcated in 1911 just north of Lisbon, Bucelas is Portugal’s historic white-only Denominação de Origem — famed for centuries as “Bucellas” or “Charneco” at the English court for its crisp, age-worthy Arinto wines grown on shell-fossil limestone soils.',
                    [(1911, 'Bucelas demarcated as a Denominação de Origem'), (1993, 'DOC Bucelas statute updated by Decreto-Lei n.º 377/93 (5 November)')],
                    [BUC_VL, BUC_DR]),
        'year': (1911, 'Demarcated as a Denominação de Origem in 1911 (CVR Lisboa; cited in Decreto-Lei n.º 377/93).', BUC_VL),
        'search': ['doc bucelas', 'bucellas'],
    },
}


def apply(rid, x):
    p = f'data/regions/{rid}.json'
    d = load(p)
    text, dates, src = x['history']
    d['history'] = {'text': text, 'key_dates': [{'year': a, 'event': b} for a, b in dates], 'sources': src}
    if x['year']:
        y, note, s = x['year']
        d['classification']['year_created'] = {'value': y, 'unit': 'year', 'sources': [s], 'note': note}
        if isinstance(d.get('gaps'), dict) and isinstance(d['gaps'].get('items'), list):
            d['gaps']['items'] = [g for g in d['gaps']['items'] if g.get('what') != 'Year the name was first recognised']
    d['completeness']['missing'] = [m for m in d['completeness']['missing'] if m in ('boundary', 'hierarchy')] + ['sommelier layer', 'soil units from an official soil map']
    (ROOT / p).write_text(json.dumps(d, ensure_ascii=False, indent=1), 'utf8')


def search_names():
    s = load('data/web/search.json')
    by = {(e['k'], e['id']): e for e in s}
    for rid, x in IBERIA4.items():
        e = by['region', rid]
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in x['search']) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')



def clean_dotejo():
    for rel in ('data/regions/pt-dotejo.json', 'data/wines/pt-dotejo.json', 'data/somm/pt-dotejo.json'):
        fp = ROOT / rel
        raw = fp.read_text('utf8')
        fixed = raw.replace('DO DoTejo', 'DO Tejo').replace('DoTejo', 'DO Tejo')
        if fixed != raw:
            fp.write_text(fixed, 'utf8')

if __name__ == '__main__':
    for rid, x in IBERIA4.items():
        apply(rid, x)
    clean_dotejo()
    search_names()
    print(len(IBERIA4), 'regions')
