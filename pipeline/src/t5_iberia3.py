"""Tier 5, third list, group 10 (26 Dec 2026): nine Iberian wine regions across Spain and Portugal.

Toro, Ribeiro, Lanzarote, Valle de La Orotava, Terra Alta (Spain);
Tejo, Beira Interior, Colares, Pico (Portugal).

Run after t5_italy3.py, before build_curated.py. Safe to run again: every value is set, not appended.
All Consejo Regulador, BOE, BOCYL, Diário da República, CVR, IVV and UNESCO pages cited here were read
on 26 December 2026. Existing EU rule-book texts stay as they are; history, recognition years (removing
stale gap flags), the Expert-only scheduled 30 Dec 2026 Toro regulation note, clarified producer
source/date notes and search names are set here.
"""
import json

import batch11_spain_italy as b11
from batch9_usa import ROOT, load

S = lambda url, title, pub, tier='official': {'url': url, 'title': title, 'publisher': pub, 'accessed': '2026-12-26', 'tier': tier}

TORO_LEG = S('https://www.dotoro.com/el-consejo-regulador/legislacion-y-reglamentacion/',
             'Legislación y reglamentación — D.O. Toro (Orden de 25 de mayo de 1987, in Spanish)',
             'Consejo Regulador de la Denominación de Origen Toro')
TORO_GRAPE = S('https://www.dotoro.com/grapes/tinta-de-toro/',
               'Tinta de Toro — D.O. Toro',
               'Consejo Regulador de la Denominación de Origen Toro')
TORO_BOCYL = S('https://bocyl.jcyl.es/boletin.do?fechaBoletin=10/12/2026',
               'Orden AGR/1351/2026, de 3 de diciembre (BOCYL nº 237/2026, 10 December 2026, in Spanish)',
               'Boletín Oficial de Castilla y León (Junta de Castilla y León)')

RIB_TX = S('https://www.ribeiro.wine/types-of-grapes/treixadura-en',
           'Treixadura — D.O. Ribeiro',
           'Consello Regulador da Denominación de Orixe Ribeiro')
RIB_90 = S('https://www.ribeiro.wine/es/la-do-ribeiro-resulta-doblemente-premiada-esta-semana',
           'La D.O. Ribeiro resulta doblemente premiada (Galicia’s oldest DO, 1932, in Spanish)',
           'Consello Regulador da Denominación de Orixe Ribeiro')

LNZ_BOE = S('https://www.boe.es/diario_boe/txt.php?id=BOE-A-2011-13740',
            'Resolución de 20 de julio de 2011 — Reglamento D.O. Lanzarote (citing Orden de 14 de diciembre de 1993, in Spanish)',
            'Boletín Oficial del Estado (BOE)')
LNZ_CR = S('https://dolanzarote.com/en/bodegas/bodega-la-geria/',
           'D.O. Lanzarote — La Geria and Malvasía Volcánica',
           'Consejo Regulador de la Denominación de Origen Vinos de Lanzarote')

ORO_BOE = S('https://www.boe.es/diario_boe/txt.php?id=BOE-A-1995-25944',
            'Orden de 15 de noviembre de 1995 — Reglamento D.O. Valle de La Orotava (in Spanish)',
            'Boletín Oficial del Estado (BOE)')
ORO_CT = S('https://dovalleorotava.com/historia-del-cordon-trenzado/',
           'El cordón trenzado del Valle de La Orotava (in Spanish)',
           'Consejo Regulador de la D.O.P. Valle de La Orotava')
ORO_VAR = S('https://dovalleorotava.com/variedades/',
            'Variedades de uva — D.O.P. Valle de La Orotava (in Spanish)',
            'Consejo Regulador de la D.O.P. Valle de La Orotava')

TA_BOE = S('https://www.boe.es/diario_boe/txt.php?id=BOE-A-2006-21397',
           'Reglamento D.O. Terra Alta (citing 1982 regulation, in Spanish)',
           'Boletín Oficial del Estado (BOE)')

TEJO_TER = S('https://www.cvrtejo.pt/terroir',
             'Terroir — Vinhos do Tejo (Bairro, Campo, Charneca, Serras, in Portuguese)',
             'Comissão Vitivinícola Regional do Tejo (CVR Tejo)')
TEJO_DR = S('https://files.diariodarepublica.pt/1s/2010/03/04500/0062000625.pdf',
            'Portaria n.º 140/2010 (5 March 2010): Ribatejo to DO Tejo (in Portuguese)',
            'Diário da República')

BI_DR = S('https://diariodarepublica.pt/dr/detalhe/decreto-lei/442-1999-694222',
          'Decreto-Lei n.º 442/99, de 2 de novembro — Beira Interior DOC (in Portuguese)',
          'Diário da República')
BI_CVR = S('https://www.cvrbi.pt/',
           'Comissão Vitivinícola Regional da Beira Interior (CVRBI, in Portuguese)',
           'Comissão Vitivinícola Regional da Beira Interior')

COL_VL = S('https://www.vinhosdelisboa.com/pages/territorio/colares',
           'Colares — Denominação de Origem desde 1908 (in Portuguese)',
           'Comissão Vitivinícola da Região de Lisboa (CVR Lisboa)')

PICO_UN = S('https://whc.unesco.org/en/list/1117/',
            'Landscape of the Pico Island Vineyard Culture (inscribed 2004)',
            'UNESCO World Heritage Centre')
PICO_IVV = S('https://www.ivv.gov.pt/regioes-vitivinicolas/mapa-das-regioes/acores/',
             'Açores — Arinto dos Açores, Verdelho e Terrantez do Pico (in Portuguese)',
             'Instituto da Vinha e do Vinho (IVV)')

IBERIA3 = {
    'es-toro': {
        'history': ('Deeply coloured, durable Toro wines were documented for centuries and shipped on early voyages to the Americas. Denominación de Origen Toro and its Consejo Regulador were formally recognised by ministerial order on 25 May 1987 (with EU PDO protection recorded from 7 October 1989).',
                    [(1987, 'D.O. Toro and its Consejo Regulador recognised (25 May)')],
                    [TORO_LEG, TORO_GRAPE]),
        'year': (1987, 'Recognised by Orden of 25 May 1987 (D.O. Toro Consejo Regulador).', TORO_LEG),
        'expert_rule_note': (
            'Scheduled regulatory update (not yet in force as of 26 December 2026): Orden AGR/1351/2026 of 3 December 2026 (published in BOCYL nº 237/2026 on 10 December 2026) approves a revised Regulation for DOP Toro and its Consejo Regulador covering governance, vineyard and winery registries, operator self-control and back-label rules, without changing the wine product specification (pliego de condiciones). It is scheduled to enter into force 20 days after publication, on 30 December 2026.',
            TORO_BOCYL,
        ),
        'search': ['do toro', 'tinta de toro'],
    },
    'es-ribeiro': {
        'history': ('Recognised in 1932, Ribeiro is Galicia’s oldest Denominación de Origen, rooted in the river valleys around Ribadavia in Ourense province and shaped around indigenous Atlantic varieties led by Treixadura.',
                    [(1932, 'D.O. Ribeiro recognised, Galicia’s oldest Denominación de Origen')],
                    [RIB_90, RIB_TX]),
        'year': (1932, 'Recognised in 1932 as Galicia’s oldest Denominación de Origen (Consello Regulador D.O. Ribeiro).', RIB_90),
        'search': ['do ribeiro', 'ribeiro galicia'],
    },
    'es-lanzarote': {
        'history': ('Following the 18th-century volcanic eruptions that blanketed much of Lanzarote in black volcanic lapilli (picón), growers devised stone-walled hollows (hoyos) in La Geria to trap moisture and shield vines from trade winds. Denominación de Origen Lanzarote was established by Canary Islands order on 14 December 1993.',
                    [(1993, 'D.O. Lanzarote established (14 December)')],
                    [LNZ_BOE, LNZ_CR]),
        'year': (1993, 'Established by Orden of 14 December 1993 (cited in BOE-A-2011-13740).', LNZ_BOE),
        'search': ['do lanzarote', 'la geria'],
    },
    'es-valle-de-la-orotava': {
        'history': ('On the volcanic northern slopes of Tenerife, growers developed the unique cordón trenzado — long braided vine canes stretched across the hillside — adapted to mild temperatures, volcanic soils and humid trade winds. Denominación de Origen Valle de La Orotava was ratified by ministerial order on 15 November 1995.',
                    [(1995, 'D.O. Valle de La Orotava ratified (15 November)')],
                    [ORO_BOE, ORO_CT]),
        'year': (1995, 'Ratified by Orden of 15 November 1995 (BOE-A-1995-25944).', ORO_BOE),
        'search': ['valle de la orotava', 'orotava', 'cordon trenzado'],
    },
    'es-terra-alta': {
        'history': ('High in southern Catalonia’s inland hills west of the Ebro, Terra Alta has long been a stronghold of Garnatxa Blanca. Its Denominación de Origen regulation was approved in 1982 (published in DOGC in 1984 and subsequently updated).',
                    [(1982, 'D.O. Terra Alta regulation approved')],
                    [TA_BOE]),
        'year': (1982, 'D.O. Terra Alta regulation approved in 1982 (cited in BOE-A-2006-21397).', TA_BOE),
        'search': ['do terra alta', 'garnatxa blanca terra alta'],
    },
    'pt-tejo': {
        'history': ('Long known as Ribatejo along the banks of the Tagus river north-east of Lisbon, the region’s appellation was renamed Tejo (PGI Tejo registered in the EU from 8 August 2009; DOC Ribatejo renamed DO Tejo by Portaria n.º 140/2010 on 5 March 2010), spanning the distinct Bairro, Campo, Charneca and Serra zones.',
                    [(2009, 'PGI Tejo registered in the EU (8 August)'), (2010, 'DOC Ribatejo formally renamed DO Tejo (5 March)')],
                    [TEJO_DR, TEJO_TER]),
        'year': (2009, 'PGI Tejo EU protection date 8 August 2009; DOC Ribatejo renamed DO Tejo by Portaria n.º 140/2010 (5 March 2010).', TEJO_DR),
        'search': ['vinho regional tejo', 'dotejo', 'ribatejo'],
    },
    'pt-beira-interior': {
        'history': ('Situated in Portugal’s mountainous eastern interior bordering Spain, Beira Interior DOC was created by Decreto-Lei n.º 442/99 on 2 November 1999, uniting the three historic sub-regions of Castelo Rodrigo, Cova da Beira and Pinhel under the Comissão Vitivinícola Regional da Beira Interior (CVRBI).',
                    [(1999, 'Beira Interior DOC established uniting Castelo Rodrigo, Cova da Beira and Pinhel (2 November)')],
                    [BI_DR, BI_CVR]),
        'year': (1999, 'Established by Decreto-Lei n.º 442/99 of 2 November 1999 (Diário da República).', BI_DR),
        'search': ['beira interior doc', 'cova da beira', 'pinhel'],
    },
    'pt-colares': {
        'history': ('Demarcated in 1908 on the Atlantic coast west of Sintra, Colares is famed for ungrafted (pé franco) Ramisco and Malvasia vines planted deep through wind-blown coastal sand (chão de areia) into underlying clay, which protected them from phylloxera.',
                    [(1908, 'Colares demarcated as a Denominação de Origem')],
                    [COL_VL]),
        'year': (1908, 'Denominação de Origem demarcated in 1908 (CVR Lisboa).', COL_VL),
        'search': ['doc colares', 'colares ramisco'],
    },
    'pt-pico': {
        'history': ('Viticulture on the volcanic basalt lava fields of Pico Island in the Azores began with 15th-century settlers who built thousands of dry-stone rectangular enclosures (currais) to shield vines from Atlantic wind and salt spray. EU PDO protection dates from 15 November 1996, and UNESCO inscribed the 987 ha Pico Island Vineyard Culture landscape as a World Heritage Site in 2004.',
                    [(1996, 'PDO Pico protected at EU level (15 November)'), (2004, 'Pico Island Vineyard Culture inscribed as a UNESCO World Heritage Site')],
                    [PICO_UN, PICO_IVV]),
        'year': (1996, 'EU PDO protection recorded from 15 November 1996 (eAmbrosia PDO-PT-A1445); UNESCO World Heritage landscape inscribed in 2004.', PICO_UN),
        'search': ['pico azores', 'acores pico', 'currais'],
    },
}

# Clarified source & date notes for the three existing official-sourced producer lists
SHORT = {
    'es-toro': 'Five wineries from the undated Bodegas directory of the Consejo Regulador de la D.O. Toro, read in December 2026. This is a small selection, not a ranking.',
    'es-ribeiro': 'Five wineries from the undated Wineries directory of the Consello Regulador D.O. Ribeiro, read in December 2026. This is a small selection, not a ranking.',
    'pt-colares': 'Five producers from the undated Vinhos de Lisboa (CVR Lisboa) directory, read in December 2026. That directory covers all Lisboa DOCs; not a ranking.',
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
    if x.get('expert_rule_note'):
        rnote, rsrc = x['expert_rule_note']
        st = d.setdefault('styles', {})
        st.setdefault('rules', {})['note'] = rnote
        srcs = st.setdefault('sources', [])
        srcs[:] = [s for s in srcs if s.get('url') != rsrc['url']] + [rsrc]
    d['completeness']['missing'] = [m for m in d['completeness']['missing'] if m in ('boundary', 'hierarchy')] + ['sommelier layer', 'soil units from an official soil map']
    (ROOT / p).write_text(json.dumps(d, ensure_ascii=False, indent=1), 'utf8')


def wines_and_producers():
    for rid, note in SHORT.items():
        p = ROOT / f'data/wines/{rid}.json'
        w = json.loads(p.read_text('utf8'))
        w['producers']['selection_note'] = note
        p.write_text(json.dumps(w, ensure_ascii=False, separators=(',', ':')), 'utf8')


def search_names():
    s = load('data/web/search.json')
    by = {(e['k'], e['id']): e for e in s}
    for rid, x in IBERIA3.items():
        e = by['region', rid]
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in x['search']) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for rid, x in IBERIA3.items():
        apply(rid, x)
    wines_and_producers()
    search_names()
    print(len(IBERIA3), 'regions')
