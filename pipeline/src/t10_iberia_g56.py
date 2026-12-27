"""Tier 10, tenth list (Non-Italy EU 186), group 56 (27 Dec 2026): Iberia II — final 12 Spain + 4 Portugal PDOs (944 curated total — completes all Iberia data/somm regions).

Run after t10_es_g55.py, before build_curated.py. Safe to run again: every value is set, not appended.
All EU eAmbrosia records cited here were read on 27 December 2026.
"""
import json

import batch11_spain_italy as b11
from batch9_usa import ROOT, load

S = lambda url, title, pub, tier='official': {'url': url, 'title': title, 'publisher': pub, 'accessed': '2026-12-27', 'tier': tier}

EAMB = lambda code, title: S(
    'https://ec.europa.eu/agriculture/eambrosia/geographical-indications-register/',
    f'{title} ({code}, EU eAmbrosia register)',
    'European Commission, DG AGRI (eAmbrosia)'
)

EU_ARI = EAMB('PDO-ES-A0183', 'Pago de Arínzano')
EU_OTA = EAMB('PDO-ES-A0184', 'Pago de Otazu')
EU_FLO = EAMB('PDO-ES-A0057', 'Pago Florentino')
EU_PLL = EAMB('PDO-ES-A1038', 'Pla i Llevant')
EU_PDI = EAMB('PDO-ES-A0182', 'Prado de Irache')
EU_RDJ = EAMB('PDO-ES-A0049', 'Ribera del Júcar')
EU_TAC = EAMB('PDO-ES-A0115', 'Tacoronte-Acentejo')
EU_TVZ = EAMB('PDO-ES-A0634', 'Tierra del Vino de Zamora')
EU_VDG = EAMB('PDO-ES-A0980', 'Valle de Güímar')
EU_VDB = EAMB('PDO-ES-A0646', 'Valles de Benavente')
EU_VAL = EAMB('PDO-ES-A0747', 'Valtiendas')
EU_YDI = EAMB('PDO-ES-A0114', 'Ycoden-Daute-Isora')
EU_ARR = EAMB('PDO-PT-A1471', 'Arruda')
EU_LAG = EAMB('PDO-PT-A1454', 'Lagos')
EU_POR = EAMB('PDO-PT-A1452', 'Portimão')
EU_TAV = EAMB('PDO-PT-A1449', 'Tavira')

IB_G56 = {
    'es-pago-de-arinzano': {
        'year': None,
        'history': (
            'Pago de Arínzano is a single-estate Vino de Pago PDO in the Ega valley of Navarra (EU PDO-ES-A0183). Atlantic-cooled valley slopes produce young and barrel-aged Chardonnay whites alongside Tempranillo, Merlot and Cabernet Sauvignon reds.',
            [('EU PDO', 'Spanish Vino de Pago registered on EU eAmbrosia (PDO-ES-A0183)')],
            [EU_ARI]
        ),
        'search': ['Pago de Arinzano', 'Pago de Arínzano', 'Arinzano'],
    },
    'es-pago-de-otazu': {
        'year': None,
        'history': (
            'Pago de Otazu is a northern Navarra single-estate Vino de Pago PDO southwest of Pamplona (EU PDO-ES-A0184). Cool sub-Atlantic breezes shape crisp Chardonnay whites and structured Cabernet Sauvignon, Merlot and Tempranillo reds.',
            [('EU PDO', 'Spanish Vino de Pago registered on EU eAmbrosia (PDO-ES-A0184)')],
            [EU_OTA]
        ),
        'search': ['Pago de Otazu', 'Otazu'],
    },
    'es-pago-florentino': {
        'year': None,
        'history': (
            'Pago Florentino is a red-only single-estate Vino de Pago PDO in Malagón, Ciudad Real, Castilla-La Mancha (EU PDO-ES-A0057). Stony hillside soils yield estate-aged dry reds from Cencibel (Tempranillo), Syrah and Petit Verdot.',
            [('EU PDO', 'Spanish Vino de Pago registered on EU eAmbrosia (PDO-ES-A0057)')],
            [EU_FLO]
        ),
        'search': ['Pago Florentino', 'Florentino'],
    },
    'es-pla-i-llevant': {
        'year': None,
        'history': (
            'Pla i Llevant is an eastern Mallorca DO in the Balearic Islands (EU PDO-ES-A1038). Warm Mediterranean slopes and sea breezes yield dry whites, rosés, reds, fortified and sparkling wines blending native Callet, Fogoneu, Manto Negro and Prensal Blanc with international grapes.',
            [('EU PDO', 'Spanish DO registered on EU eAmbrosia (PDO-ES-A1038)')],
            [EU_PLL]
        ),
        'search': ['Pla i Llevant', 'DO Pla i Llevant', 'Pla i Llevant Mallorca'],
    },
    'es-prado-de-irache': {
        'year': None,
        'history': (
            'Prado de Irache is a red-only single-estate Vino de Pago PDO near Ayegui in Tierra Estella, Navarra (EU PDO-ES-A0182). Calcareous-clay foothill slopes yield dry reds from Tempranillo, Garnacha, Graciano, Mazuelo, Cabernet Sauvignon and Merlot.',
            [('EU PDO', 'Spanish Vino de Pago registered on EU eAmbrosia (PDO-ES-A0182)')],
            [EU_PDI]
        ),
        'search': ['Prado de Irache', 'Pago Prado de Irache'],
    },
    'es-ribera-del-jucar': {
        'year': None,
        'history': (
            'Ribera del Júcar is a southern Cuenca DO along the Júcar river in Castilla-La Mancha (EU PDO-ES-A0049). Pebble-strewn clay terraces produce Tempranillo, Bobal, Cabernet Sauvignon and Syrah reds alongside crisp Sauvignon Blanc and Verdejo whites and rosés.',
            [('EU PDO', 'Spanish DO registered on EU eAmbrosia (PDO-ES-A0049)')],
            [EU_RDJ]
        ),
        'search': ['Ribera del Jucar', 'Ribera del Júcar', 'DO Ribera del Jucar'],
    },
    'es-tacoronte-acentejo': {
        'year': None,
        'history': (
            'Tacoronte-Acentejo is a northern Tenerife volcanic DO facing the Atlantic trade winds in the Canary Islands (EU PDO-ES-A0115). Steep volcanic slopes yield savoury Listán Negro reds alongside crisp Listán Blanco and Malvasía whites, rosés, fortified and sparkling wines.',
            [('EU PDO', 'Spanish DO registered on EU eAmbrosia (PDO-ES-A0115)')],
            [EU_TAC]
        ),
        'search': ['Tacoronte-Acentejo', 'Tacoronte Acentejo', 'DO Tacoronte-Acentejo'],
    },
    'es-tierra-del-vino-de-zamora': {
        'year': None,
        'history': (
            'Tierra del Vino de Zamora is a Castilla y León DO south of the Duero river in Zamora and northern Salamanca (EU PDO-ES-A0634). Sandy-clay plains yield structured Tempranillo reds, claretes and rosados, plus Malvasía, Verdejo, Albillo and Godello whites.',
            [('EU PDO', 'Spanish DO registered on EU eAmbrosia (PDO-ES-A0634)')],
            [EU_TVZ]
        ),
        'search': ['Tierra del Vino de Zamora', 'DO Tierra del Vino de Zamora'],
    },
    'es-valle-de-guimar': {
        'year': None,
        'history': (
            'Valle de Güímar is a southeastern Tenerife volcanic DO stretching from coastal terraces up to 1,400 metres in the Canary Islands (EU PDO-ES-A0980). High-altitude volcanic vineyards produce crisp dry, off-dry and sweet Listán Blanco and Malvasía whites alongside volcanic rosés and reds.',
            [('EU PDO', 'Spanish DO registered on EU eAmbrosia (PDO-ES-A0980)')],
            [EU_VDG]
        ),
        'search': ['Valle de Guimar', 'Valle de Güímar', 'DO Valle de Guimar'],
    },
    'es-valles-de-benavente': {
        'year': None,
        'history': (
            'Valles de Benavente is a Vino de Calidad PDO across the river valleys of northern Zamora in Castilla y León (EU PDO-ES-A0646). It is known for crisp Prieto Picudo and Tempranillo rosados alongside structured reds and Verdejo–Malvasía whites.',
            [('EU PDO', 'Spanish Vino de Calidad registered on EU eAmbrosia (PDO-ES-A0646)')],
            [EU_VDB]
        ),
        'search': ['Valles de Benavente', 'VC Valles de Benavente'],
    },
    'es-valtiendas': {
        'year': None,
        'history': (
            'Valtiendas is a high-altitude Vino de Calidad PDO in northern Segovia province immediately south of Ribera del Duero (EU PDO-ES-A0747). Stony limestone slopes around 900 metres yield structured Tempranillo-led reds (joven to gran reserva) and dry rosados.',
            [('EU PDO', 'Spanish Vino de Calidad registered on EU eAmbrosia (PDO-ES-A0747)')],
            [EU_VAL]
        ),
        'search': ['Valtiendas', 'VC Valtiendas'],
    },
    'es-ycoden-daute-isora': {
        'year': None,
        'history': (
            'Ycoden-Daute-Isora is a northwestern Tenerife volcanic DO beneath Mount Teide in the Canary Islands (EU PDO-ES-A0114). Steep volcanic slopes yield mineral Listán Blanco and Malvasía whites, savoury Listán Negro reds, rosés, sweet fortified and quality sparkling wines.',
            [('EU PDO', 'Spanish DO registered on EU eAmbrosia (PDO-ES-A0114)')],
            [EU_YDI]
        ),
        'search': ['Ycoden-Daute-Isora', 'Ycoden Daute Isora', 'DO Ycoden-Daute-Isora'],
    },
    'pt-arruda': {
        'year': None,
        'history': (
            'Arruda is a Lisboa-region DOC on clay-limestone hills around Arruda dos Vinhos north of Lisbon (EU PDO-PT-A1471). Atlantic breezes shape crisp Arinto and Fernão Pires whites alongside structured Castelão, Touriga Nacional and Aragonez reds.',
            [('EU PDO', 'Portuguese DOC registered on EU eAmbrosia (PDO-PT-A1471)')],
            [EU_ARR]
        ),
        'search': ['Arruda', 'DOC Arruda', 'Arruda dos Vinhos'],
    },
    'pt-lagos': {
        'year': None,
        'history': (
            'Lagos is a western Algarve DOC along the sunny southern coast of Portugal (EU PDO-PT-A1454). Warm maritime slopes yield soft, ripe Castelão, Negra Mole and Touriga Nacional reds alongside aromatic Arinto and Síria dry whites.',
            [('EU PDO', 'Portuguese DOC registered on EU eAmbrosia (PDO-PT-A1454)')],
            [EU_LAG]
        ),
        'search': ['Lagos DOC', 'DOC Lagos'],
    },
    'pt-portimao': {
        'year': None,
        'history': (
            'Portimão is a central-western Algarve DOC along southern Portugal’s Atlantic coast (EU PDO-PT-A1452). Sheltered coastal hills produce warm, fruit-driven Castelão, Negra Mole and Syrah reds alongside Arinto, Síria and Rabo de Ovelha dry whites.',
            [('EU PDO', 'Portuguese DOC registered on EU eAmbrosia (PDO-PT-A1452)')],
            [EU_POR]
        ),
        'search': ['Portimao', 'Portimão', 'DOC Portimao'],
    },
    'pt-tavira': {
        'year': None,
        'history': (
            'Tavira is an eastern Algarve DOC bordering the Guadiana coastal plains in southern Portugal (EU PDO-PT-A1449). Sun-drenched slopes yield ripe Castelão, Aragonez, Syrah and Touriga Nacional reds alongside fresh Arinto, Síria and Manteúdo whites.',
            [('EU PDO', 'Portuguese DOC registered on EU eAmbrosia (PDO-PT-A1449)')],
            [EU_TAV]
        ),
        'search': ['Tavira', 'DOC Tavira'],
    },
}


def apply(rid, x):
    p = f'data/regions/{rid}.json'
    d = load(p)
    text, dates, src = x['history']
    d['history'] = {'text': text, 'key_dates': [{'year': a, 'event': b} for a, b in dates], 'sources': src}
    if x['year'] is not None:
        y, note, s = x['year']
        d['classification']['year_created'] = {'value': y, 'unit': 'year', 'sources': [s], 'note': note}
        if isinstance(d.get('gaps'), dict) and isinstance(d['gaps'].get('items'), list):
            d['gaps']['items'] = [g for g in d['gaps']['items'] if g.get('what') != 'Year the name was first recognised']
    d['completeness']['missing'] = [m for m in d['completeness']['missing'] if m in ('boundary', 'hierarchy')] + ['sommelier layer', 'soil units from an official soil map']
    (ROOT / p).write_text(json.dumps(d, ensure_ascii=False, indent=1), 'utf8')


def search_names():
    s = load('data/web/search.json')
    by = {(e['k'], e['id']): e for e in s}
    for rid, x in IB_G56.items():
        e = by['region', rid]
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in x['search']) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for rid, x in IB_G56.items():
        apply(rid, x)
    search_names()
    print(len(IB_G56), 'regions')
