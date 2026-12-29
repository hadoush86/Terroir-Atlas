"""Tier 11, eleventh list (Italy 413), group 73 (27 Dec 2026): Italy X — tenth 25 of 413 remaining Italian PDOs/PGIs (1,347 curated total — Eleventh List 10/17).

Run after t11_it9_g72.py, before build_curated.py. Safe to run again: every value is set, not appended.
All EU eAmbrosia records cited here were read on 27 December 2026.
"""
import json

import batch11_spain_italy as b11
import doc_only
from batch9_usa import ROOT, load

S = lambda url, title, pub, tier='official': {'url': url, 'title': title, 'publisher': pub, 'accessed': '2026-12-27', 'tier': tier}

EAMB = lambda code, title: S(
    'https://ec.europa.eu/agriculture/eambrosia/geographical-indications-register/',
    f'{title} ({code}, EU eAmbrosia register)',
    'European Commission, DG AGRI (eAmbrosia)'
)

EU_MODE = EAMB('PDO-IT-A0347', 'Modena')
EU_MSAR = EAMB('PDO-IT-A1158', 'Monica di Sardegna')
EU_MONR = EAMB('PDO-IT-A0787', 'Monreale')
EU_MCAR = EAMB('PDO-IT-A1421', 'Montecarlo')
EU_MCAS = EAMB('PGI-IT-A1438', 'Montecastelli')
EU_MCCO = EAMB('PDO-IT-A0757', 'Montecompatri Colonna')
EU_MCUC = EAMB('PDO-IT-A1433', 'Montecucco')
EU_MCSG = EAMB('PDO-IT-A1246', 'Montecucco Sangiovese')
EU_MROS = EAMB('PDO-IT-A0461', 'Montello Rosso')
EU_MBRE = EAMB('PGI-IT-A1256', 'Montenetto di Brescia')
EU_MMMA = EAMB('PDO-IT-A1435', 'Monteregio di Massa Marittima')
EU_MSCU = EAMB('PDO-IT-A1437', 'Montescudaio')
EU_MLES = EAMB('PDO-IT-A0462', 'Monti Lessini')
EU_MMON = EAMB('PDO-IT-A1440', 'Moscadello di Montalcino')
EU_MOSA = EAMB('PDO-IT-A1147', 'Moscato di Sardegna')
EU_MSOR = EAMB('PDO-IT-A0909', 'Moscato di Sorso')
EU_MTRA = EAMB('PDO-IT-A0555', 'Moscato di Trani')
EU_MURG = EAMB('PGI-IT-A0600', 'Murgia')
EU_NARD = EAMB('PDO-IT-A0556', 'Nardò')
EU_NARN = EAMB('PGI-IT-A0855', 'Narni')
EU_NCAG = EAMB('PDO-IT-A1133', 'Nasco di Cagliari')
EU_NALB = EAMB('PDO-IT-A1213', "Nebbiolo d'Alba")
EU_NTOT = EAMB('PDO-IT-A0557', "Negroamaro di Terra d'Otranto")
EU_NETT = EAMB('PDO-IT-A0758', 'Nettuno')
EU_NOTO = EAMB('PDO-IT-A0790', 'Noto')

G73 = {
    'it-modena': {
        'year': None,
        'history': (
            'Modena (also di Modena) is the province-wide Emilia-Romagna Lambrusco DOC covering Modena Province (EU PDO-IT-A0347). It spans dry-to-sweet frizzante and spumante reds, rosés and a white.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0347)')],
            [EU_MODE]
        ),
        'search': ['Modena', 'Modena DOC', 'di Modena DOC'],
    },
    'it-monica-di-sardegna': {
        'year': None,
        'history': (
            'Monica di Sardegna is an island-wide Sardinian red-wine DOC dedicated to the Monica grape (EU PDO-IT-A1158). It produces dry or medium-sweet still reds, frizzante and a dry Superiore.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A1158)')],
            [EU_MSAR]
        ),
        'search': ['Monica di Sardegna', 'Monica di Sardegna DOC'],
    },
    'it-monreale': {
        'year': None,
        'history': (
            'Monreale is a northwestern Sicilian DOC in the hills inland from Palermo (EU PDO-IT-A0787). It covers dry whites, fragrant rosés, structured reds including Syrah and Perricone, and 24-month Riservas.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0787)')],
            [EU_MONR]
        ),
        'search': ['Monreale', 'Monreale DOC'],
    },
    'it-montecarlo': {
        'year': None,
        'history': (
            'Montecarlo is a northern Tuscan DOC on the hills of Lucca Province (EU PDO-IT-A1421). It produces dry multi-variety whites, ruby reds (two-year Riserva), Vin Santo and pink Occhio di Pernice.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A1421)')],
            [EU_MCAR]
        ),
        'search': ['Montecarlo', 'Montecarlo DOC'],
    },
    'it-montecastelli': {
        'year': None,
        'history': (
            'Montecastelli is a Tuscan IGT in Pisa Province (EU PGI-IT-A1438). Its specification covers dry straw-yellow whites and dry ruby reds.',
            [('EU PGI', 'Italian IGT registered on EU eAmbrosia (PGI-IT-A1438)')],
            [EU_MCAS]
        ),
        'search': ['Montecastelli', 'Montecastelli IGT'],
    },
    'it-montecompatri-colonna': {
        'year': None,
        'history': (
            'Montecompatri Colonna (also Montecompatri or Colonna) is a Castelli Romani white-wine DOC southeast of Rome, Lazio (EU PDO-IT-A0757). Built on Malvasia and Trebbiano, it spans still, Superiore and sweet frizzante whites.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0757)')],
            [EU_MCCO]
        ),
        'search': ['Montecompatri Colonna', 'Montecompatri DOC', 'Colonna DOC'],
    },
    'it-montecucco': {
        'year': None,
        'history': (
            'Montecucco is a southern Tuscan DOC on the western slopes of Mount Amiata in Grosseto Province (EU PDO-IT-A1433). It pairs Sangiovese reds (18-month Riserva) with dry whites, Vermentino, rosé, Vin Santo and Occhio di Pernice.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A1433)')],
            [EU_MCUC]
        ),
        'search': ['Montecucco', 'Montecucco DOC'],
    },
    'it-montecucco-sangiovese': {
        'year': None,
        'history': (
            'Montecucco Sangiovese is a southern Tuscan red-wine DOCG on the slopes of Mount Amiata in Grosseto Province (EU PDO-IT-A1246). Dedicated to Sangiovese, it ages at least 12 months in wood and 30 months (24 in wood) for Riserva.',
            [('EU PDO', 'Italian DOCG registered on EU eAmbrosia (PDO-IT-A1246)')],
            [EU_MCSG]
        ),
        'search': ['Montecucco Sangiovese', 'Montecucco Sangiovese DOCG'],
    },
    'it-montello-rosso': {
        'year': None,
        'history': (
            'Montello Rosso (also Montello) is a Veneto red-wine DOCG on the Montello hill in Treviso Province (EU PDO-IT-A0461). Led by Cabernet Sauvignon with Cabernet Franc, Merlot and Carménère, it ages 18 months (24 for Superiore).',
            [('EU PDO', 'Italian DOCG registered on EU eAmbrosia (PDO-IT-A0461)')],
            [EU_MROS]
        ),
        'search': ['Montello Rosso', 'Montello DOCG', 'Montello Rosso DOCG'],
    },
    'it-montenetto-di-brescia': {
        'year': None,
        'history': (
            'Montenetto di Brescia is a Lombardy IGT in Brescia Province (EU PGI-IT-A1256). Its specification covers fresh dry whites, tannic ruby reds, novello and varietal bottlings including Chardonnay and Merlot.',
            [('EU PGI', 'Italian IGT registered on EU eAmbrosia (PGI-IT-A1256)')],
            [EU_MBRE]
        ),
        'search': ['Montenetto di Brescia', 'Montenetto di Brescia IGT'],
    },
    'it-monteregio-di-massa-marittima': {
        'year': None,
        'history': (
            'Monteregio di Massa Marittima is a coastal Tuscan DOC in northern Grosseto Province (EU PDO-IT-A1435). It covers Sangiovese-led reds and Riserva, dry whites from Trebbiano, Vermentino and Viognier, and caratello-aged Vin Santo.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A1435)')],
            [EU_MMMA]
        ),
        'search': ['Monteregio di Massa Marittima', 'Monteregio di Massa Marittima DOC'],
    },
    'it-montescudaio': {
        'year': None,
        'history': (
            'Montescudaio is a coastal Tuscan DOC in southern Pisa Province (EU PDO-IT-A1437). It produces Sangiovese-based reds and Riserva, dry Trebbiano-led whites and small-cask Vin Santo aged at least 18 months.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A1437)')],
            [EU_MSCU]
        ),
        'search': ['Montescudaio', 'Montescudaio DOC'],
    },
    'it-monti-lessini': {
        'year': None,
        'history': (
            'Monti Lessini is a Veneto volcanic-hill DOC across Verona and Vicenza provinces (EU PDO-IT-A0462). Anchored by Durella, it spans lively whites, traditional-method sparkling wines (18 months on lees, 36 for Riserva), passito and Pinot Nero.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0462)')],
            [EU_MLES]
        ),
        'search': ['Monti Lessini', 'Monti Lessini DOC'],
    },
    'it-moscadello-di-montalcino': {
        'year': None,
        'history': (
            'Moscadello di Montalcino is a Tuscan sweet white-wine DOC within the commune of Montalcino in Siena Province (EU PDO-IT-A1440). Made from Moscato Bianco, it covers still, frizzante and one-year-aged Vendemmia Tardiva styles.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A1440)')],
            [EU_MMON]
        ),
        'search': ['Moscadello di Montalcino', 'Moscadello di Montalcino DOC'],
    },
    'it-moscato-di-sardegna': {
        'year': None,
        'history': (
            'Moscato di Sardegna is an island-wide Sardinian sweet white-wine DOC dedicated to Moscato Bianco (EU PDO-IT-A1147). It spans golden still wines, passito, overripe-grape bottlings and sweet spumante.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A1147)')],
            [EU_MOSA]
        ),
        'search': ['Moscato di Sardegna', 'Moscato di Sardegna DOC'],
    },
    'it-moscato-di-sorso': {
        'year': None,
        'history': (
            'Moscato di Sorso (also Moscato di Sennori or Moscato di Sorso - Sennori) is a northwestern Sardinian DOC in Sassari Province (EU PDO-IT-A0909). Dedicated to Moscato Bianco, it produces sweet still, passito, fortified liquoroso and spumante wines.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0909)')],
            [EU_MSOR]
        ),
        'search': ['Moscato di Sorso', 'Moscato di Sennori', 'Moscato di Sorso - Sennori', 'Moscato di Sorso DOC'],
    },
    'it-moscato-di-trani': {
        'year': None,
        'history': (
            'Moscato di Trani is a coastal Puglian sweet white-wine DOC in Bari and Barletta-Andria-Trani provinces (EU PDO-IT-A0555). Built on Moscato Bianco, it covers naturally sweet Dolce Naturale and fortified Liquoroso.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0555)')],
            [EU_MTRA]
        ),
        'search': ['Moscato di Trani', 'Moscato di Trani DOC'],
    },
    'it-murgia': {
        'year': None,
        'history': (
            'Murgia is a limestone-plateau Puglian IGT in Bari Province (EU PGI-IT-A0600). It covers dry-to-off-dry whites, rosés and reds, frizzante, spumante and dry-to-sweet passito or overripe-grape wines.',
            [('EU PGI', 'Italian IGT registered on EU eAmbrosia (PGI-IT-A0600)')],
            [EU_MURG]
        ),
        'search': ['Murgia', 'Murgia IGT'],
    },
    'it-nardo': {
        'year': None,
        'history': (
            'Nardò is a coastal Salento DOC in Lecce Province, Puglia (EU PDO-IT-A0556). Built on Negroamaro with Malvasia Nera and Montepulciano, it produces dry reds (two-year Riserva) and coral-pink rosato.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0556)')],
            [EU_NARD]
        ),
        'search': ['Nardò', 'Nardo', 'Nardò DOC'],
    },
    'it-narni': {
        'year': None,
        'history': (
            'Narni is a southern Umbrian IGT in Terni Province (EU PGI-IT-A0855). It spans dry-to-sweet whites, rosés and reds plus novello, frizzante and intense passito styles.',
            [('EU PGI', 'Italian IGT registered on EU eAmbrosia (PGI-IT-A0855)')],
            [EU_NARN]
        ),
        'search': ['Narni', 'Narni IGT'],
    },
    'it-nasco-di-cagliari': {
        'year': None,
        'history': (
            'Nasco di Cagliari is a southern Sardinian white-wine DOC around Cagliari dedicated to pure Nasco (EU PDO-IT-A1133). It covers dry-to-sweet still wines and fortified amber liquorosi, including a two-year Riserva.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A1133)')],
            [EU_NCAG]
        ),
        'search': ['Nasco di Cagliari', 'Nasco di Cagliari DOC'],
    },
    'it-nebbiolo-d-alba': {
        'year': None,
        'history': (
            'Nebbiolo d’Alba is a Piedmontese DOC across the Langhe and Roero hills of Cuneo Province dedicated to pure Nebbiolo (EU PDO-IT-A1213). It covers dry reds (18-month wood-aged Superiore) and brut-nature to extra-dry spumanti.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A1213)')],
            [EU_NALB]
        ),
        'search': ["Nebbiolo d'Alba", 'Nebbiolo d’Alba', "Nebbiolo d'Alba DOC"],
    },
    'it-negroamaro-di-terra-d-otranto': {
        'year': None,
        'history': (
            'Negroamaro di Terra d’Otranto is a Salento DOC across Lecce, Brindisi and Taranto provinces, Puglia (EU PDO-IT-A0557). Based on at least 90% Negroamaro, it spans dry reds (two-year Riserva), still rosés, frizzante and spumante.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0557)')],
            [EU_NTOT]
        ),
        'search': ["Negroamaro di Terra d'Otranto", 'Negroamaro di Terra d’Otranto', "Negroamaro di Terra d'Otranto DOC"],
    },
    'it-nettuno': {
        'year': None,
        'history': (
            'Nettuno is a coastal Lazio DOC around Nettuno and Anzio south of Rome (EU PDO-IT-A0758). It pairs dry and frizzante Bellone (Cacchione) and Trebbiano whites with rosé, Merlot-Sangiovese reds and novello.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0758)')],
            [EU_NETT]
        ),
        'search': ['Nettuno', 'Nettuno DOC'],
    },
    'it-noto': {
        'year': None,
        'history': (
            'Noto is a southeastern Sicilian DOC around Noto in Syracuse Province (EU PDO-IT-A0790). It combines golden Moscato Bianco sweet spumante, passito and liquoroso with dry, savoury Nero d’Avola reds.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0790)')],
            [EU_NOTO]
        ),
        'search': ['Noto', 'Noto DOC', 'Moscato di Noto'],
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
    doc_only.history(rid, d)
    (ROOT / p).write_text(json.dumps(d, ensure_ascii=False, indent=1), 'utf8')


def search_names():
    s = load('data/web/search.json')
    by = {(e['k'], e['id']): e for e in s}
    for rid, x in G73.items():
        e = by['region', rid]
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in x['search']) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for rid, x in G73.items():
        apply(rid, x)
    search_names()
    print(len(G73), 'regions')
