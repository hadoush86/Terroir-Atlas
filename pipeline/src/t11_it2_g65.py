"""Tier 11, eleventh list (Italy 413), group 65 (27 Dec 2026): Italy II — second 25 of 413 remaining Italian PDOs/PGIs (1,147 curated total — Eleventh List 2/17).

Run after t11_it1_g64.py, before build_curated.py. Safe to run again: every value is set, not appended.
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

EU_AVOL = EAMB('PGI-IT-A0804', 'Avola')
EU_BAGS = EAMB('PDO-IT-A0466', 'Bagnoli di Sopra')
EU_BAGF = EAMB('PDO-IT-A0467', 'Bagnoli Friularo')
EU_BARB = EAMB('PGI-IT-A0784', 'Barbagia')
EU_BMON = EAMB('PDO-IT-A1071', 'Barbera del Monferrato')
EU_BMOS = EAMB('PDO-IT-A1397', 'Barbera del Monferrato Superiore')
EU_BARC = EAMB('PDO-IT-A1325', 'Barco Reale di Carmignano')
EU_BARD = EAMB('PDO-IT-A0437', 'Bardolino Superiore')
EU_BARL = EAMB('PDO-IT-A0542', 'Barletta')
EU_BASI = EAMB('PGI-IT-A0531', 'Basilicata')
EU_BENA = EAMB('PGI-IT-A1205', 'Benaco Bresciano')
EU_BENE = EAMB('PGI-IT-A0283', 'Benevento')
EU_BERG = EAMB('PGI-IT-A1369', 'Bergamasca')
EU_BETT = EAMB('PGI-IT-A0853', 'Bettona')
EU_BMET = EAMB('PDO-IT-A0444', 'Bianchello del Metauro')
EU_BCAP = EAMB('PDO-IT-A0694', 'Bianco Capena')
EU_BSIL = EAMB('PGI-IT-A0526', 'Bianco del Sillaro')
EU_BEMP = EAMB('PDO-IT-A1337', "Bianco dell'Empolese")
EU_BPIT = EAMB('PDO-IT-A1339', 'Bianco di Pitigliano')
EU_BIFE = EAMB('PDO-IT-A0674', 'Biferno')
EU_BIVO = EAMB('PDO-IT-A0605', 'Bivongi')
EU_BSAS = EAMB('PDO-IT-A1671', 'Bolgheri Sassicaia')
EU_BONA = EAMB('PDO-IT-A0973', "Bonarda dell'Oltrepò Pavese")
EU_BELI = EAMB('PDO-IT-A0287', 'Bosco Eliceo')
EU_BOTT = EAMB('PDO-IT-A1104', 'Botticino')

G65 = {
    'it-avola': {
        'year': None,
        'history': (
            "Avola is a southeastern Sicilian IGT centred on the town of Avola in Syracuse Province (EU PGI-IT-A0804). It covers dry whites, rosés and ruby reds drawn from Sicilian varieties led by Nero d'Avola (Calabrese), Ansonica and Vermentino.",
            [('EU PGI', 'Italian IGT registered on EU eAmbrosia (PGI-IT-A0804)')],
            [EU_AVOL]
        ),
        'search': ['Avola', 'Avola IGT'],
    },
    'it-bagnoli-di-sopra': {
        'year': None,
        'history': (
            'Bagnoli di Sopra (also Bagnoli) is a Veneto DOC on the alluvial plains south of Padua (EU PDO-IT-A0466). It spans Bordeaux-variety and local reds (Turchetta, Corbina, Cavrara, Raboso Piave), whites, rosés, spumante and sweet fortified Vin da Viajo.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0466)')],
            [EU_BAGS]
        ),
        'search': ['Bagnoli di Sopra', 'Bagnoli DOC', 'Bagnoli di Sopra DOC'],
    },
    'it-bagnoli-friularo': {
        'year': None,
        'history': (
            'Bagnoli Friularo (Friularo di Bagnoli) is a Veneto DOCG dedicated to Raboso Piave around Bagnoli di Sopra in Padua Province (EU PDO-IT-A0467). It produces dry, velvety, tart reds aged at least 12 months (24 for Riserva) alongside cask-aged sweet Passito.',
            [('EU PDO', 'Italian DOCG registered on EU eAmbrosia (PDO-IT-A0467)')],
            [EU_BAGF]
        ),
        'search': ['Bagnoli Friularo', 'Friularo di Bagnoli', 'Bagnoli Friularo DOCG'],
    },
    'it-barbagia': {
        'year': None,
        'history': (
            'Barbagia is a mountainous central Sardinian IGT in Nuoro Province (EU PGI-IT-A0784). Its specification encompasses dry to sweet still, frizzante and novello whites, rosés and reds.',
            [('EU PGI', 'Italian IGT registered on EU eAmbrosia (PGI-IT-A0784)')],
            [EU_BARB]
        ),
        'search': ['Barbagia', 'Barbagia IGT'],
    },
    'it-barbera-del-monferrato': {
        'year': None,
        'history': (
            'Barbera del Monferrato is a Piedmontese DOC across the hills of Alessandria and Asti provinces (EU PDO-IT-A1071). Built on Barbera with minor Dolcetto, Freisa and Grignolino, it produces dry still and dry or off-dry frizzante ruby reds.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A1071)')],
            [EU_BMON]
        ),
        'search': ['Barbera del Monferrato', 'Barbera del Monferrato DOC'],
    },
    'it-barbera-del-monferrato-superiore': {
        'year': None,
        'history': (
            'Barbera del Monferrato Superiore is a Piedmontese DOCG in the Monferrato hills (EU PDO-IT-A1397). It covers dry, still Barbera-led reds aged for at least 14 months including 6 months in oak.',
            [('EU PDO', 'Italian DOCG registered on EU eAmbrosia (PDO-IT-A1397)')],
            [EU_BMOS]
        ),
        'search': ['Barbera del Monferrato Superiore', 'Barbera del Monferrato Superiore DOCG'],
    },
    'it-barco-reale-di-carmignano': {
        'year': None,
        'history': (
            'Barco Reale di Carmignano is a Tuscan DOC in the hills west of Florence sharing the Carmignano zone (EU PDO-IT-A1325). Based on Sangiovese with Cabernet, it produces bright, fruity dry reds and fresh, tart rosato.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A1325)')],
            [EU_BARC]
        ),
        'search': ['Barco Reale di Carmignano', 'Barco Reale DOC'],
    },
    'it-bardolino-superiore': {
        'year': None,
        'history': (
            'Bardolino Superiore is a Veneto DOCG on the eastern shore of Lake Garda in Verona Province (EU PDO-IT-A0437). Made from Corvina, Corvinone, Rondinella and Molinara, its dry, savoury reds are aged for at least one year.',
            [('EU PDO', 'Italian DOCG registered on EU eAmbrosia (PDO-IT-A0437)')],
            [EU_BARD]
        ),
        'search': ['Bardolino Superiore', 'Bardolino Superiore DOCG'],
    },
    'it-barletta': {
        'year': None,
        'history': (
            'Barletta is a northern Apulian DOC along the Adriatic coast around Barletta (EU PDO-IT-A0542). It pairs Uva di Troia (Nero di Troia) reds — including a two-year wood-aged Riserva — with Malvasia Bianca still and frizzante whites, rosés and novello.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0542)')],
            [EU_BARL]
        ),
        'search': ['Barletta', 'Barletta DOC'],
    },
    'it-basilicata': {
        'year': None,
        'history': (
            'Basilicata is the region-wide IGT of Basilicata in southern Italy (EU PGI-IT-A0531). It spans still and frizzante whites, rosés and reds (including Aglianico), novello, and sweet amber white and velvety red passito.',
            [('EU PGI', 'Italian IGT registered on EU eAmbrosia (PGI-IT-A0531)')],
            [EU_BASI]
        ),
        'search': ['Basilicata', 'Basilicata IGT'],
    },
    'it-benaco-bresciano': {
        'year': None,
        'history': (
            'Benaco Bresciano is a Lombard IGT along the western Brescian shore of Lake Garda (EU PGI-IT-A1205). It covers fresh whites, reds from Groppello, Marzemino, Barbera and Merlot, Novello and golden sweet Passito.',
            [('EU PGI', 'Italian IGT registered on EU eAmbrosia (PGI-IT-A1205)')],
            [EU_BENA]
        ),
        'search': ['Benaco Bresciano', 'Benaco Bresciano IGT'],
    },
    'it-benevento': {
        'year': None,
        'history': (
            'Benevento (Beneventano) is a Campanian IGT across Benevento Province in inland southern Italy (EU PGI-IT-A0283). It covers dry and off-dry whites (Falanghina, Fiano, Greco, Coda di Volpe), reds, rosés, novello and white and red passito.',
            [('EU PGI', 'Italian IGT registered on EU eAmbrosia (PGI-IT-A0283)')],
            [EU_BENE]
        ),
        'search': ['Benevento', 'Beneventano', 'Benevento IGT', 'Beneventano IGT'],
    },
    'it-bergamasca': {
        'year': None,
        'history': (
            'Bergamasca is a Lombard IGT across Bergamo Province in the Alpine foothills (EU PGI-IT-A1369). It produces dry, savoury whites, harmonious dry reds, cherry-pink rosés including Schiava, and novello.',
            [('EU PGI', 'Italian IGT registered on EU eAmbrosia (PGI-IT-A1369)')],
            [EU_BERG]
        ),
        'search': ['Bergamasca', 'Bergamasca IGT'],
    },
    'it-bettona': {
        'year': None,
        'history': (
            'Bettona is a small Umbrian IGT in the hills between Assisi and Perugia (EU PGI-IT-A0853). It covers fresh still and frizzante whites, ruby-to-garnet reds, novello and cherry-pink rosés.',
            [('EU PGI', 'Italian IGT registered on EU eAmbrosia (PGI-IT-A0853)')],
            [EU_BETT]
        ),
        'search': ['Bettona', 'Bettona IGT'],
    },
    'it-bianchello-del-metauro': {
        'year': None,
        'history': (
            'Bianchello del Metauro is a northern Marche DOC along the Metauro valley in Pesaro e Urbino Province (EU PDO-IT-A0444). Dedicated to Bianchello (Biancame), it yields dry still whites, Superiore, extra dry to brut spumante and sweet passito.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0444)')],
            [EU_BMET]
        ),
        'search': ['Bianchello del Metauro', 'Bianchello del Metauro DOC'],
    },
    'it-bianco-capena': {
        'year': None,
        'history': (
            'Bianco Capena is a Lazio white-wine DOC in the hills north of Rome (EU PDO-IT-A0694). Made from Malvasia di Candia, Trebbiano, Bellone and Bombino Bianco, it produces slightly aromatic still whites and a fuller Superiore.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0694)')],
            [EU_BCAP]
        ),
        'search': ['Bianco Capena', 'Bianco Capena DOC'],
    },
    'it-bianco-del-sillaro': {
        'year': None,
        'history': (
            'Bianco del Sillaro (Sillaro) is an Emilia-Romagna white-wine IGT along the Sillaro valley between Bologna and Ravenna (EU PGI-IT-A0526). Led by Albana, it spans dry to sweet still, frizzante and novello whites.',
            [('EU PGI', 'Italian IGT registered on EU eAmbrosia (PGI-IT-A0526)')],
            [EU_BSIL]
        ),
        'search': ['Bianco del Sillaro', 'Sillaro IGT', 'Bianco del Sillaro IGT'],
    },
    'it-bianco-dell-empolese': {
        'year': None,
        'history': (
            "Bianco dell'Empolese is a Tuscan white-wine DOC in the lower Arno valley around Empoli (EU PDO-IT-A1337). Built on Trebbiano Toscano, it produces crisp dry whites and small-cask-aged dry to medium-sweet Vin Santo.",
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A1337)')],
            [EU_BEMP]
        ),
        'search': ["Bianco dell'Empolese", "Bianco dell'Empolese DOC", 'Bianco dell Empolese'],
    },
    'it-bianco-di-pitigliano': {
        'year': None,
        'history': (
            'Bianco di Pitigliano is a southern Tuscan volcanic-tuff DOC in the inland Maremma hills of Grosseto Province (EU PDO-IT-A1339). Made from Trebbiano, Grechetto, Malvasia and Ansonica, it spans dry whites, Superiore, spumante and 18-month-oak Vin Santo.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A1339)')],
            [EU_BPIT]
        ),
        'search': ['Bianco di Pitigliano', 'Bianco di Pitigliano DOC'],
    },
    'it-biferno': {
        'year': None,
        'history': (
            'Biferno is a Molise DOC in the Biferno river valley of Campobasso Province (EU PDO-IT-A0674). It covers Montepulciano–Aglianico reds (including Superiore and a three-year Riserva), fruity rosato and Trebbiano bianco.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0674)')],
            [EU_BIFE]
        ),
        'search': ['Biferno', 'Biferno DOC'],
    },
    'it-bivongi': {
        'year': None,
        'history': (
            'Bivongi is a Calabrian DOC on the Ionian slopes spanning Reggio Calabria and Catanzaro provinces (EU PDO-IT-A0605). It produces Gaglioppo, Greco Nero, Nocera and Calabrese reds (including two-year Riserva and novello), dry rosato and Ansonica–Malvasia–Guardavalle bianco.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0605)')],
            [EU_BIVO]
        ),
        'search': ['Bivongi', 'Bivongi DOC'],
    },
    'it-bolgheri-sassicaia': {
        'year': None,
        'history': (
            'Bolgheri Sassicaia is a coastal Tuscan DOC within Castagneto Carducci in Livorno Province (EU PDO-IT-A1671). Dedicated to Cabernet Sauvignon-led dry reds aged at least two years including 18 months in oak barriques of up to 225 litres.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A1671)')],
            [EU_BSAS]
        ),
        'search': ['Bolgheri Sassicaia', 'Bolgheri Sassicaia DOC', 'Sassicaia DOC'],
    },
    'it-bonarda-dell-oltrepo-pavese': {
        'year': None,
        'history': (
            "Bonarda dell'Oltrepò Pavese is a Lombard DOC in the hills south of the Po in Pavia Province (EU PDO-IT-A0973). Based on Croatina with minor Barbera, Uva Rara and Vespolina, it produces dry to medium-sweet still and frizzante ruby reds.",
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0973)')],
            [EU_BONA]
        ),
        'search': ["Bonarda dell'Oltrepò Pavese", "Bonarda dell'Oltrepo Pavese", 'Bonarda Oltrepo Pavese DOC'],
    },
    'it-bosco-eliceo': {
        'year': None,
        'history': (
            'Bosco Eliceo is an Emilia-Romagna coastal DOC rooted in the Adriatic sand dunes around Ferrara and Ravenna (EU PDO-IT-A0287). It covers dry-to-sweet still and frizzante Fortana reds alongside Merlot, Sauvignon and Bianco.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0287)')],
            [EU_BELI]
        ),
        'search': ['Bosco Eliceo', 'Bosco Eliceo DOC'],
    },
    'it-botticino': {
        'year': None,
        'history': (
            'Botticino is a Lombard red-wine DOC on the limestone hills east of Brescia (EU PDO-IT-A1104). Blended from Barbera, Marzemino, Schiava Gentile and Sangiovese, it yields dry, tannic reds including a two-year Riserva.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A1104)')],
            [EU_BOTT]
        ),
        'search': ['Botticino', 'Botticino DOC'],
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
    for rid, x in G65.items():
        e = by['region', rid]
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in x['search']) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for rid, x in G65.items():
        apply(rid, x)
    search_names()
    print(len(G65), 'regions')
