"""Tier 11, eleventh list (Italy 413), group 64 (27 Dec 2026): Italy I — first 25 of 413 remaining Italian PDOs/PGIs (1,122 curated total — Eleventh List 1/17).

Run after t10_bg2_g63.py, before build_curated.py. Safe to run again: every value is set, not appended.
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

EU_AGVS = EAMB('PDO-IT-A0527', 'Aglianico del Vulture Superiore')
EU_ALBA = EAMB('PDO-IT-A1063', 'Alba')
EU_ALBU = EAMB('PDO-IT-A1066', 'Albugnano')
EU_ALCA = EAMB('PDO-IT-A0774', 'Alcamo')
EU_ALGR = EAMB('PDO-IT-A0689', 'Aleatico di Gradoli')
EU_ALPU = EAMB('PDO-IT-A0540', 'Aleatico di Puglia')
EU_ALEZ = EAMB('PDO-IT-A0541', 'Alezio')
EU_ALGH = EAMB('PDO-IT-A0904', 'Alghero')
EU_ALLE = EAMB('PGI-IT-A0852', 'Allerona')
EU_ALPR = EAMB('PGI-IT-A1352', 'Alpi Retiche')
EU_AVDG = EAMB('PGI-IT-A1443', 'Alta Valle della Greve')
EU_ALIV = EAMB('PGI-IT-A0864', 'Alto Livenza')
EU_AMIN = EAMB('PGI-IT-A1076', 'Alto Mincio')
EU_AMEL = EAMB('PDO-IT-A0835', 'Amelia')
EU_ANAG = EAMB('PGI-IT-A0765', 'Anagni')
EU_ANSO = EAMB('PDO-IT-A1312', "Ansonica Costa dell'Argentario")
EU_APRI = EAMB('PDO-IT-A0691', 'Aprilia')
EU_ARBO = EAMB('PDO-IT-A0906', 'Arborea')
EU_ARCO = EAMB('PDO-IT-A0438', 'Arcole')
EU_ARGH = EAMB('PGI-IT-A0662', 'Arghillà')
EU_ASMO = EAMB('PDO-IT-A0460', 'Asolo Montello')
EU_ASPR = EAMB('PDO-IT-A0514', 'Asolo Prosecco')
EU_ASSI = EAMB('PDO-IT-A0837', 'Assisi')
EU_ATIN = EAMB('PDO-IT-A0692', 'Atina')
EU_AVER = EAMB('PDO-IT-A0238', 'Aversa')

G64 = {
    'it-aglianico-del-vulture-superiore': {
        'year': None,
        'history': (
            'Aglianico del Vulture Superiore is a Basilicata DOCG grown on the volcanic slopes of Monte Vulture in southern Italy (EU PDO-IT-A0527). Dedicated solely to Aglianico, it yields dry, tannic, savoury cask-aged reds including a longer-aged Riserva.',
            [('EU PDO', 'Italian DOCG registered on EU eAmbrosia (PDO-IT-A0527)')],
            [EU_AGVS]
        ),
        'search': ['Aglianico del Vulture Superiore', 'Aglianico del Vulture Superiore DOCG'],
    },
    'it-alba': {
        'year': None,
        'history': (
            'Alba is a Piedmont red-wine DOC centered on the Langhe hills around Alba in Cuneo Province, northwestern Italy (EU PDO-IT-A1063). It pairs Nebbiolo and Barbera in a warm, tannic, oak-aged red (min. 9 months in wood, 12 for Riserva).',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A1063)')],
            [EU_ALBA]
        ),
        'search': ['Alba DOC'],
    },
    'it-albugnano': {
        'year': None,
        'history': (
            'Albugnano is a Piedmont DOC in the northern Asti hills east of Turin, northwestern Italy (EU PDO-IT-A1066). It produces Nebbiolo-based dry to off-dry reds, an oak-aged Superiore tier and fruity rosato.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A1066)')],
            [EU_ALBU]
        ),
        'search': ['Albugnano', 'Albugnano DOC'],
    },
    'it-alcamo': {
        'year': None,
        'history': (
            'Alcamo is a western Sicilian DOC across Trapani and Palermo provinces in southern Italy (EU PDO-IT-A0774). Limestone hills yield fresh Catarratto-led whites (including Classico), spicy Nero d’Avola reds, fruity rosati, spumanti and golden late-harvest whites.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0774)')],
            [EU_ALCA]
        ),
        'search': ['Alcamo', 'Alcamo DOC', 'Bianco di Alcamo'],
    },
    'it-aleatico-di-gradoli': {
        'year': None,
        'history': (
            'Aleatico di Gradoli is a Lazio sweet red-wine DOC on the volcanic shores of Lake Bolsena in Viterbo Province, central Italy (EU PDO-IT-A0689). Dedicated to Aleatico, it covers velvety sweet reds, fortified liquorosi (including oak-aged Riserva) and ripe-fruited passito.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0689)')],
            [EU_ALGR]
        ),
        'search': ['Aleatico di Gradoli', 'Gradoli'],
    },
    'it-aleatico-di-puglia': {
        'year': None,
        'history': (
            'Aleatico di Puglia is a regional Apulian sweet red DOC spanning Puglia in southern Italy (EU PDO-IT-A0540). Based on Aleatico, it produces velvety naturally sweet reds (dolce naturale) and warm, fortified liquorosi.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0540)')],
            [EU_ALPU]
        ),
        'search': ['Aleatico di Puglia', 'Aleatico di Puglia DOC'],
    },
    'it-alezio': {
        'year': None,
        'history': (
            'Alezio is a Salento DOC near Gallipoli in Lecce Province, Puglia, southern Italy (EU PDO-IT-A0541). Centered on Negroamaro, it produces dry, savoury ruby reds (with a Riserva tier) and intense coral-pink rosato.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0541)')],
            [EU_ALEZ]
        ),
        'search': ['Alezio', 'Alezio DOC'],
    },
    'it-alghero': {
        'year': None,
        'history': (
            'Alghero is a northwestern Sardinian DOC around Alghero in Sassari Province, Italy (EU PDO-IT-A0904). Coastal vineyards yield savoury whites led by local Torbato, dry reds (including Cagnulari and Riserva), sparkling styles, honeyed passito and sweet liquoroso.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0904)')],
            [EU_ALGH]
        ),
        'search': ['Alghero', 'Alghero DOC'],
    },
    'it-allerona': {
        'year': None,
        'history': (
            'Allerona is an Umbrian IGT centered on the hills near Orvieto in Terni Province, central Italy (EU PGI-IT-A0852). It covers dry to sweet whites, savoury reds, fresh rosati, frizzante, novello and velvety passito.',
            [('EU PGI', 'Italian IGT registered on EU eAmbrosia (PGI-IT-A0852)')],
            [EU_ALLE]
        ),
        'search': ['Allerona', 'Allerona IGT'],
    },
    'it-alpi-retiche': {
        'year': None,
        'history': (
            'Alpi Retiche is a northern Lombard alpine IGT spanning Sondrio Province in Valtellina, northern Italy (EU PGI-IT-A1352). Steep alpine terraces yield fresh floral whites, lightly tannic reds, mineral late-harvest wines, passiti and classic-method spumanti.',
            [('EU PGI', 'Italian IGT registered on EU eAmbrosia (PGI-IT-A1352)')],
            [EU_ALPR]
        ),
        'search': ['Alpi Retiche', 'Alpi Retiche IGT'],
    },
    'it-alta-valle-della-greve': {
        'year': None,
        'history': (
            'Alta Valle della Greve is a Tuscan IGT in the upper Greve valley of Florence Province, central Italy (EU PGI-IT-A1443). It covers floral, balanced whites, pale fresh rosati and medium-bodied ruby reds including novello.',
            [('EU PGI', 'Italian IGT registered on EU eAmbrosia (PGI-IT-A1443)')],
            [EU_AVDG]
        ),
        'search': ['Alta Valle della Greve', 'Alta Valle della Greve IGT'],
    },
    'it-alto-livenza': {
        'year': None,
        'history': (
            'Alto Livenza is a northeastern Italian IGT straddling the Livenza river plain between Veneto and Friuli-Venezia Giulia (EU PGI-IT-A0864). It covers regional bianco, rosso and rosato wines from local and international varieties.',
            [('EU PGI', 'Italian IGT registered on EU eAmbrosia (PGI-IT-A0864)')],
            [EU_ALIV]
        ),
        'search': ['Alto Livenza', 'Alto Livenza IGT'],
    },
    'it-alto-mincio': {
        'year': None,
        'history': (
            'Alto Mincio is a Lombard IGT along the upper Mincio valley south of Lake Garda in Mantua Province, northern Italy (EU PGI-IT-A1076). It covers dry whites, rosati and reds alongside novello and amber-to-ruby passito wines.',
            [('EU PGI', 'Italian IGT registered on EU eAmbrosia (PGI-IT-A1076)')],
            [EU_AMIN]
        ),
        'search': ['Alto Mincio', 'Alto Mincio IGT'],
    },
    'it-amelia': {
        'year': None,
        'history': (
            'Amelia is a southern Umbrian DOC in Terni Province, central Italy (EU PDO-IT-A0835). It produces dry Grechetto and Malvasia whites, warm Sangiovese, Merlot and Ciliegiolo reds (including 2-year Riserva) and cask-aged Vin Santo.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0835)')],
            [EU_AMEL]
        ),
        'search': ['Amelia DOC'],
    },
    'it-anagni': {
        'year': None,
        'history': (
            'Anagni is a Lazio IGT in Frosinone Province southeast of Rome, central Italy (EU PGI-IT-A0765). It covers a delicate dry white and a barrel-aged Cabernet-based savoury red.',
            [('EU PGI', 'Italian IGT registered on EU eAmbrosia (PGI-IT-A0765)')],
            [EU_ANAG]
        ),
        'search': ['Anagni', 'Anagni IGT'],
    },
    'it-ansonica-costa-dell-argentario': {
        'year': None,
        'history': (
            "Ansonica Costa dell'Argentario is a coastal southern Tuscan white-wine DOC across Monte Argentario and Giglio Island in Grosseto Province, Italy (EU PDO-IT-A1312). Dedicated to Ansonica, it produces dry, soft, lively coastal whites.",
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A1312)')],
            [EU_ANSO]
        ),
        'search': ["Ansonica Costa dell'Argentario", 'Costa dell Argentario'],
    },
    'it-aprilia': {
        'year': None,
        'history': (
            'Aprilia is a coastal Lazio DOC in Latina Province south of Rome, central Italy (EU PDO-IT-A0691). It covers dry floral Trebbiano-Chardonnay whites, Sangiovese reds, savoury rosato and varietal Merlot.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0691)')],
            [EU_APRI]
        ),
        'search': ['Aprilia', 'Aprilia DOC'],
    },
    'it-arborea': {
        'year': None,
        'history': (
            'Arborea is a western Sardinian coastal DOC in Oristano Province, Italy (EU PDO-IT-A0906). Sandy coastal plains yield fresh, soft Sangiovese reds and rosati alongside delicate still and frizzante Trebbiano whites.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0906)')],
            [EU_ARBO]
        ),
        'search': ['Arborea', 'Arborea DOC'],
    },
    'it-arcole': {
        'year': None,
        'history': (
            'Arcole is a Veneto DOC straddling the Verona–Vicenza plain in northeastern Italy (EU PDO-IT-A0438). It covers Garganega, Pinot Grigio and Chardonnay still, frizzante and sparkling whites, sweet passito, Merlot reds (with Riserva) and velvety appassimento Nero.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0438)')],
            [EU_ARCO]
        ),
        'search': ['Arcole', 'Arcole DOC'],
    },
    'it-arghilla': {
        'year': None,
        'history': (
            'Arghillà is a Calabrian red-and-rosé IGT overlooking the Strait of Messina in Reggio Calabria Province, southern Italy (EU PGI-IT-A0662). It covers vinous, harmonious reds, fresh rosati and fruity novello bottlings.',
            [('EU PGI', 'Italian IGT registered on EU eAmbrosia (PGI-IT-A0662)')],
            [EU_ARGH]
        ),
        'search': ['Arghillà', 'Arghilla', 'Arghilla IGT'],
    },
    'it-asolo-montello': {
        'year': None,
        'history': (
            'Asolo Montello is a Veneto DOC in the Montello and Asolo hills of Treviso Province, northeastern Italy (EU PDO-IT-A0460). It covers oak-aged Bordeaux-variety reds led by Venegazzù, fresh whites including Manzoni Bianco and Bianchetta, and extra brut to dry spumante.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0460)')],
            [EU_ASMO]
        ),
        'search': ['Asolo Montello', 'Montello e Colli Asolani', 'Venegazzu'],
    },
    'it-asolo-prosecco': {
        'year': None,
        'history': (
            'Asolo Prosecco is a Veneto DOCG across the Asolo hills in Treviso Province, northeastern Italy (EU PDO-IT-A0514). Based on Glera, it covers still, frizzante and Spumante Superiore sparkling wines, including bottle-fermented Brut Nature sui lieviti.',
            [('EU PDO', 'Italian DOCG registered on EU eAmbrosia (PDO-IT-A0514)')],
            [EU_ASPR]
        ),
        'search': ['Asolo Prosecco', 'Colli Asolani Prosecco'],
    },
    'it-assisi': {
        'year': None,
        'history': (
            'Assisi is a central Umbrian DOC on the slopes of Monte Subasio in Perugia Province, Italy (EU PDO-IT-A0837). It produces dry Trebbiano and Grechetto whites, delicate rosato and full-bodied Sangiovese, Merlot, Pinot Noir and Cabernet Sauvignon reds (24-month Riserva).',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0837)')],
            [EU_ASSI]
        ),
        'search': ['Assisi', 'Assisi DOC'],
    },
    'it-atina': {
        'year': None,
        'history': (
            'Atina is a Lazio DOC in the Comino Valley of Frosinone Province, central Italy (EU PDO-IT-A0692). It centers on dry, structured Cabernet-led reds (including Riserva) alongside floral, savoury Semillon white.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0692)')],
            [EU_ATIN]
        ),
        'search': ['Atina', 'Atina DOC'],
    },
    'it-aversa': {
        'year': None,
        'history': (
            'Aversa is a Campanian white-wine DOC on the volcanic plains north of Naples in Caserta and Naples provinces, southern Italy (EU PDO-IT-A0238). Dedicated to Asprinio, it produces crisp, dry still whites and fragrant spumante.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0238)')],
            [EU_AVER]
        ),
        'search': ['Aversa', 'Asprinio di Aversa', 'Aversa DOC'],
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
    for rid, x in G64.items():
        e = by['region', rid]
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in x['search']) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for rid, x in G64.items():
        apply(rid, x)
    search_names()
    print(len(G64), 'regions')
