"""Tier 13, Brazil — final 8 INPI Wine Geographical Indications,
group 200 (31 Dec 2026): +8 curated guides (2,423 curated total; BRAZIL 14/14 100% COMPLETE).

Covers the final 8 uncurated Brazilian wine GIs registered by INPI (Lei 9.279/1996,
Portaria INPI 4/2022), grounded in the official INPI technical sheets (fichas técnicas)
and Cadernos de Especificações Técnicas (gov.br/inpi):
  - 7 Indicações de Procedência (IP):
    Altos Montes (BR402012000002-0, 2012, RS), Bituruna (BR402021000001-1, 2022, PR),
    Farroupilha (BR402014000006-9, 2015, RS), Monte Belo (BR402012000006-3, 2013, RS),
    Pinto Bandeira (IG200803, 2010, RS), Vinhos de Inverno Sul de Minas (BR402023000001-7,
    2025, MG), Vale dos Vinhedos IP (IG200002, 2002, RS).
  - 1 Denominação de Origem (DO):
    Vales da Uva Goethe (IG201009, 2012, amended 2025, SC).

Run before build_curated.py. Safe to run again: idempotent.
"""
import json

from batch9_usa import ROOT
import batch11_spain_italy as b11

ACC = '2026-12-31'
INPI_PUB = 'Instituto Nacional da Propriedade Industrial (INPI), Brazil'
INPI_INDEX = 'https://www.gov.br/inpi/pt-br/servicos/indicacoes-geograficas/fichas-tecnicas-de-indicacoes-geograficas'


def br_srcs(ficha_url, caderno_url, reg_id, name):
    return [
        {
            'url': ficha_url,
            'title': f'INPI technical sheet: {name} ({reg_id}, in Portuguese)',
            'publisher': INPI_PUB,
            'accessed': ACC,
            'tier': 'official',
        },
        {
            'url': caderno_url,
            'title': f'INPI Caderno de Especificações Técnicas: {name} ({reg_id}, in Portuguese)',
            'publisher': INPI_PUB,
            'accessed': ACC,
            'tier': 'official',
        },
        {
            'url': INPI_INDEX,
            'title': 'Fichas Técnicas de Indicações Geográficas — INPI Brazil',
            'publisher': INPI_PUB,
            'accessed': ACC,
            'tier': 'official',
        },
    ]


# Each entry:
#   rid, disp, level_short, reg_id, granted, year, state, product, area_desc, applicant,
#   ficha_url, caderno_url, grapes_note, try_list, aliases
BR_FINAL8 = [
    (
        'br-altos-montes', 'Altos Montes', 'IP', 'BR402012000002-0',
        '11 December 2012', 2012, 'Rio Grande do Sul (RS)',
        'Vinhos e espumantes (still wines and sparkling wines)',
        'Delimited continuous area of 173.84 km² spanning Flores da Cunha (66.6%) and Nova Pádua (33.4%) in the Serra Gaúcha highlands of Rio Grande do Sul.',
        'Associação de Produtores dos Vinhos dos Altos Montes (APROMONTES)',
        'https://www.gov.br/inpi/pt-br/servicos/indicacoes-geograficas/arquivos/fichas-tecnicas-de-indicacoes-geograficas/AltosMontes.pdf',
        'https://www.gov.br/inpi/pt-br/servicos/indicacoes-geograficas/arquivos/cadernos-de-especificacoes-tecnicas/AltosMontesR.U.pdf',
        'Not listed on the summary technical sheet; see the linked INPI Caderno de Especificações Técnicas for permitted varieties and production rules.',
        [
            {'id': 'br-serra-gaucha', 'why': 'Overarching Serra Gaúcha wine region of Rio Grande do Sul'},
            {'id': 'br-pinto-bandeira', 'why': 'Fellow Serra Gaúcha IP covering still and sparkling wines'},
            {'id': 'br-monte-belo', 'why': 'Fellow Serra Gaúcha IP in Rio Grande do Sul'},
        ],
        ['Altos Montes', 'IP Altos Montes'],
    ),
    (
        'br-bituruna', 'Bituruna', 'IP', 'BR402021000001-1',
        '18 October 2022', 2022, 'Paraná (PR)',
        'Vinhos (wines)',
        'Delimited area corresponding to the municipality of Bituruna in the state of Paraná.',
        'Associação dos Produtores de Uva e Vinho do Município de Bituruna (APRUVIBI)',
        'https://www.gov.br/inpi/pt-br/servicos/indicacoes-geograficas/arquivos/fichas-tecnicas-de-indicacoes-geograficas/Bituruna.pdf',
        'https://www.gov.br/inpi/pt-br/servicos/indicacoes-geograficas/arquivos/cadernos-de-especificacoes-tecnicas/Bituruna.pdf',
        'Not listed on the summary technical sheet; see the linked INPI Caderno de Especificações Técnicas for permitted varieties and production rules.',
        [
            {'id': 'br-santa-catarina', 'why': 'Neighbouring southern Brazilian wine state'},
            {'id': 'br-serra-gaucha', 'why': 'Major highland wine region further south in Rio Grande do Sul'},
            {'id': 'br-campanha-gaucha', 'why': 'Fellow Brazilian IP wine region'},
        ],
        ['Bituruna', 'IP Bituruna'],
    ),
    (
        'br-farroupilha', 'Farroupilha', 'IP', 'BR402014000006-9',
        '14 July 2015', 2015, 'Rio Grande do Sul (RS)',
        'Vinho branco, espumante e licoroso (white, sparkling, and liqueur/fortified wines)',
        'Delimited continuous area of 379.20 km² centered on the municipality of Farroupilha in Rio Grande do Sul.',
        'Associação Farroupilhense de Produtores de Vinhos, Espumantes, Sucos e Derivados (AFAVIN)',
        'https://www.gov.br/inpi/pt-br/servicos/indicacoes-geograficas/arquivos/fichas-tecnicas-de-indicacoes-geograficas/Farroupilha.pdf',
        'https://www.gov.br/inpi/pt-br/servicos/indicacoes-geograficas/arquivos/cadernos-de-especificacoes-tecnicas/Farroupilha.pdf',
        'Not listed on the summary technical sheet; see the linked INPI Caderno de Especificações Técnicas for permitted varieties and production rules.',
        [
            {'id': 'br-serra-gaucha', 'why': 'Overarching Serra Gaúcha wine region'},
            {'id': 'br-altos-montes', 'why': 'Fellow Serra Gaúcha IP'},
            {'id': 'br-vale-dos-vinhedos', 'why': 'Neighbouring Serra Gaúcha Denominação de Origem'},
        ],
        ['Farroupilha', 'IP Farroupilha'],
    ),
    (
        'br-monte-belo', 'Monte Belo', 'IP', 'BR402012000006-3',
        '1 October 2013', 2013, 'Rio Grande do Sul (RS)',
        'Vinhos e espumantes (still wines and sparkling wines)',
        'Delimited area centered on Monte Belo do Sul in the Serra Gaúcha of Rio Grande do Sul.',
        'Associação dos Vitivinicultores de Monte Belo do Sul (APROBELO)',
        'https://www.gov.br/inpi/pt-br/servicos/indicacoes-geograficas/arquivos/fichas-tecnicas-de-indicacoes-geograficas/MonteBelo.pdf',
        'https://www.gov.br/inpi/pt-br/servicos/indicacoes-geograficas/arquivos/cadernos-de-especificacoes-tecnicas/MonteBelo.pdf',
        'Exclusively Vitis vinifera L. cultivars authorized by the INPI technical sheet: Cabernet Sauvignon, Cabernet Franc, Merlot, Egiodola, Tannat, and Alicante Bouschet (dry red); Riesling Itálico and Chardonnay (dry white); Riesling Itálico, Pinot Noir, Chardonnay, and Prosecco (sparkling white or rosé).',
        [
            {'id': 'br-vale-dos-vinhedos-ip', 'why': 'Neighbouring Serra Gaúcha IP in Bento Gonçalves'},
            {'id': 'br-pinto-bandeira', 'why': 'Fellow Serra Gaúcha IP'},
            {'id': 'br-serra-gaucha', 'why': 'Overarching Serra Gaúcha wine region'},
        ],
        ['Monte Belo', 'Monte Belo do Sul', 'IP Monte Belo'],
    ),
    (
        'br-pinto-bandeira', 'Pinto Bandeira', 'IP', 'IG200803',
        '13 July 2010', 2010, 'Rio Grande do Sul (RS)',
        'Vinho tinto, branco e espumante (red, white, and sparkling wines)',
        'Delimited area totaling 7,960.66 ha in northeastern Rio Grande do Sul, between the Serra Geral and the Planalto dos Campos Gerais.',
        'Associação dos Produtores de Vinhos Finos de Pinto Bandeira (ASPROVINHO)',
        'https://www.gov.br/inpi/pt-br/servicos/indicacoes-geograficas/arquivos/fichas-tecnicas-de-indicacoes-geograficas/PintoBandeira.pdf',
        'https://www.gov.br/inpi/pt-br/servicos/indicacoes-geograficas/arquivos/cadernos-de-especificacoes-tecnicas/PintoBandeira.pdf',
        'Not listed on the summary technical sheet; see the linked INPI Caderno de Especificações Técnicas for permitted varieties and production rules.',
        [
            {'id': 'br-altos-de-pinto-bandeira', 'why': 'Overlapping traditional-method sparkling Denominação de Origem (DO)'},
            {'id': 'br-serra-gaucha', 'why': 'Overarching Serra Gaúcha wine region'},
            {'id': 'br-vale-dos-vinhedos', 'why': 'Neighbouring Serra Gaúcha Denominação de Origem'},
        ],
        ['Pinto Bandeira', 'IP Pinto Bandeira'],
    ),
    (
        'br-sul-de-minas', 'Vinhos de Inverno Sul de Minas', 'IP', 'BR402023000001-7',
        '11 February 2025', 2025, 'Minas Gerais (MG)',
        'Vinhos de inverno (winter-harvest wines made from Vitis vinifera L.)',
        'Delimited area in the state of Minas Gerais registered for winter-harvest wines (vinhos de inverno) produced from Vitis vinifera L. grapes.',
        'Núcleo Regional dos Produtores de Vinho de Inverno do Sul de Minas (NRPROVIN-SM)',
        'https://www.gov.br/inpi/pt-br/servicos/indicacoes-geograficas/arquivos/fichas-tecnicas-de-indicacoes-geograficas/SuldeMinas.pdf',
        'https://www.gov.br/inpi/pt-br/servicos/indicacoes-geograficas/arquivos/cadernos-de-especificacoes-tecnicas/SuldeMinas.pdf',
        'Vitis vinifera L. grapes grown for winter-harvest wines; see the linked INPI Caderno de Especificações Técnicas for the full permitted variety list and double-pruning rules.',
        [
            {'id': 'br-vale-do-sao-francisco', 'why': 'Fellow Brazilian tropical/alternative-cycle IP wine region'},
            {'id': 'br-campanha-gaucha', 'why': 'Fellow Brazilian IP wine region'},
            {'id': 'br-serra-gaucha', 'why': 'Historic core of Brazilian fine wine production'},
        ],
        ['Vinhos de Inverno Sul de Minas', 'Sul de Minas', 'IP Sul de Minas'],
    ),
    (
        'br-vale-dos-vinhedos-ip', 'Vale dos Vinhedos (IP)', 'IP', 'IG200002',
        '19 November 2002', 2002, 'Rio Grande do Sul (RS)',
        'Vinho tinto, branco e espumantes (red, white, and sparkling wines)',
        'Brazil’s first registered wine geographical indication (2002), covering 81.23 km² primarily in Bento Gonçalves and extending into neighbouring municipalities in Rio Grande do Sul.',
        'Associação dos Produtores de Vinhos Finos do Vale dos Vinhedos (APROVALE)',
        'https://www.gov.br/inpi/pt-br/servicos/indicacoes-geograficas/arquivos/fichas-tecnicas-de-indicacoes-geograficas/copy_of_ValedosVinhedosIP.pdf',
        'https://www.gov.br/inpi/pt-br/servicos/indicacoes-geograficas/arquivos/cadernos-de-especificacoes-tecnicas/ValedosVinhedosIP.pdf',
        'Not listed on the summary technical sheet; see the linked INPI Caderno de Especificações Técnicas for permitted varieties and production rules.',
        [
            {'id': 'br-vale-dos-vinhedos', 'why': 'Companion Vale dos Vinhedos Denominação de Origem (DO)'},
            {'id': 'br-monte-belo', 'why': 'Neighbouring Serra Gaúcha IP'},
            {'id': 'br-serra-gaucha', 'why': 'Overarching Serra Gaúcha wine region'},
        ],
        ['Vale dos Vinhedos', 'Vale dos Vinhedos (IP)', 'IP Vale dos Vinhedos'],
    ),
    (
        'br-vales-da-uva-goethe', 'Vales da Uva Goethe', 'DO', 'IG201009',
        '14 February 2012 (amended 10 June 2025)', 2012, 'Santa Catarina (SC)',
        'Dry and semi-dry white wines, light white wines, Champenoise/Charmat sparkling wines, and fortified liqueur wine',
        'Delimited area for Goethe wines (D.O.V.U.G.) anchored in Urussanga and neighbouring municipalities in southern Santa Catarina.',
        'Associação dos Produtores da Uva e do Vinho Goethe (PROGOETHE)',
        'https://www.gov.br/inpi/pt-br/servicos/indicacoes-geograficas/arquivos/fichas-tecnicas-de-indicacoes-geograficas/ValesdaUvaGoethealt..pdf',
        'https://www.gov.br/inpi/pt-br/servicos/indicacoes-geograficas/arquivos/cadernos-de-especificacoes-tecnicas/ValesdaUvaGoethe..pdf',
        'Built around the Goethe grape (D.O.V.U.G.); see the linked INPI Caderno de Especificações Técnicas for full varietal composition and blending rules.',
        [
            {'id': 'br-santa-catarina', 'why': 'Overarching Santa Catarina wine state'},
            {'id': 'br-vale-dos-vinhedos', 'why': 'Fellow Brazilian Denominação de Origem (DO)'},
            {'id': 'br-altos-de-pinto-bandeira', 'why': 'Fellow Brazilian Denominação de Origem (DO)'},
        ],
        ['Vales da Uva Goethe', 'DO Vales da Uva Goethe', 'DOVUG'],
    ),
]


def apply_br():
    sp = ROOT / 'data/web/search.json'
    sj = json.loads(sp.read_text('utf8'))
    by_s = {(x['k'], x['id']): x for x in sj}

    for (rid, disp, lvl, reg_id, granted, year, state, product, area_desc, applicant, ficha_url, caderno_url, _gn, _tl, aliases) in BR_FINAL8:
        p = ROOT / f'data/regions/{rid}.json'
        d = json.loads(p.read_text('utf8'))
        srcs = br_srcs(ficha_url, caderno_url, reg_id, disp)
        lvl_full = 'Denominação de Origem (DO)' if lvl == 'DO' else 'Indicação de Procedência (IP)'

        d['history'] = {
            'text': (
                f'{disp} ({state}) is registered by Brazil’s INPI as a {lvl_full} '
                f'({reg_id}), granted on {granted} under Lei 9.279/1996 and Portaria INPI 4/2022. '
                f'Applicant association: {applicant}. Product: {product}.'
            ),
            'key_dates': [
                {'year': year, 'event': f'Granted INPI {lvl_full} registration ({reg_id}) on {granted}'},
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
    apply_br()
    print(f'{len(BR_FINAL8)} Brazil INPI wine appellations updated (BRAZIL 14/14 COMPLETE)')
