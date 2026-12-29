"""Tier 11, eleventh list (Italy 413), group 68 (27 Dec 2026): Italy V — fifth 25 of 413 remaining Italian PDOs/PGIs (1,222 curated total — Eleventh List 5/17).

Run after t11_it4_g67.py, before build_curated.py. Safe to run again: every value is set, not appended.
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

EU_CLUN = EAMB('PDO-IT-A0353', 'Colli di Luni')
EU_CPAR = EAMB('PDO-IT-A0292', 'Colli di Parma')
EU_CSAL = EAMB('PGI-IT-A0255', 'Colli di Salerno')
EU_CSCA = EAMB('PDO-IT-A0305', 'Colli di Scandiano e di Canossa')
EU_CEVI = EAMB('PDO-IT-A0703', 'Colli Etruschi Viterbesi')
EU_CEUG = EAMB('PDO-IT-A0454', 'Colli Euganei')
EU_CEFA = EAMB('PDO-IT-A0455', "Colli Euganei Fior d'Arancio")
EU_CLAN = EAMB('PDO-IT-A0704', 'Colli Lanuvini')
EU_CMAC = EAMB('PDO-IT-A0443', 'Colli Maceratesi')
EU_CMAR = EAMB('PDO-IT-A0842', 'Colli Martani')
EU_CPIC = EAMB('PDO-IT-A0938', 'Colli Orientali del Friuli Picolit')
EU_CPER = EAMB('PDO-IT-A0843', 'Colli Perugini')
EU_CPES = EAMB('PDO-IT-A0458', 'Colli Pesaresi')
EU_CPIA = EAMB('PDO-IT-A0312', 'Colli Piacentini')
EU_CRCE = EAMB('PDO-IT-A0318', 'Colli Romagna centrale')
EU_CTRE = EAMB('PGI-IT-A0518', 'Colli Trevigiani')
EU_CMIL = EAMB('PGI-IT-A1053', 'Collina del Milanese')
EU_CTOR = EAMB('PDO-IT-A1098', 'Collina Torinese')
EU_CGEN = EAMB('PGI-IT-A0361', 'Colline del Genovesato')
EU_CLEV = EAMB('PDO-IT-A0354', 'Colline di Levanto')
EU_CJTA = EAMB('PDO-IT-A0546', 'Colline Joniche Tarantine')
EU_CLUC = EAMB('PDO-IT-A1387', 'Colline Lucchesi')
EU_CNOV = EAMB('PDO-IT-A1100', 'Colline Novaresi')
EU_CSLU = EAMB('PDO-IT-A1106', 'Colline Saluzzesi')
EU_CSAV = EAMB('PGI-IT-A0362', 'Colline Savonesi')

G68 = {
    'it-colli-di-luni': {
        'year': None,
        'history': (
            'Colli di Luni is an interregional DOC straddling eastern Liguria (La Spezia) and northwestern Tuscany (Massa-Carrara) (EU PDO-IT-A0353). It is centred on Vermentino (including Superiore) and Albarola whites alongside Sangiovese-led reds and two-year Riserva.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0353)')],
            [EU_CLUN]
        ),
        'search': ['Colli di Luni', 'Colli di Luni DOC'],
    },
    'it-colli-di-parma': {
        'year': None,
        'history': (
            'Colli di Parma is an Emilia-Romagna hillside DOC south of Parma (EU PDO-IT-A0292). It spans dry to sweet aromatic Malvasia, Sauvignon, Chardonnay and Pinot whites (still and spumante), slightly fizzy Rosso and varietal reds.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0292)')],
            [EU_CPAR]
        ),
        'search': ['Colli di Parma', 'Colli di Parma DOC'],
    },
    'it-colli-di-salerno': {
        'year': None,
        'history': (
            'Colli di Salerno is a Campanian IGT across the hills of Salerno Province (EU PGI-IT-A0255). It covers dry balanced whites, reds and floral pink rosato alongside medium-sweet and sweet white and red passiti.',
            [('EU PGI', 'Italian IGT registered on EU eAmbrosia (PGI-IT-A0255)')],
            [EU_CSAL]
        ),
        'search': ['Colli di Salerno', 'Colli di Salerno IGT'],
    },
    'it-colli-di-scandiano-e-di-canossa': {
        'year': None,
        'history': (
            'Colli di Scandiano e di Canossa is an Emilia-Romagna DOC in the foothills of Reggio Emilia Province (EU PDO-IT-A0305). It produces dry-to-sweet Sauvignon, Malvasia and Spergola whites, sparkling wines, Lambrusco Grasparossa reds and golden passito.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0305)')],
            [EU_CSCA]
        ),
        'search': ['Colli di Scandiano e di Canossa', 'Colli di Scandiano e di Canossa DOC'],
    },
    'it-colli-etruschi-viterbesi': {
        'year': None,
        'history': (
            'Colli Etruschi Viterbesi (Tuscia) is a northern Lazio DOC across Viterbo Province (EU PDO-IT-A0703). It covers dry and off-dry Procanico, Grechetto and Rossetto whites, Sangiovese and Montepulciano reds and rosés, and sweet Moscatello passito.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0703)')],
            [EU_CEVI]
        ),
        'search': ['Colli Etruschi Viterbesi', 'Colli Etruschi Viterbesi DOC', 'Tuscia DOC'],
    },
    'it-colli-euganei': {
        'year': None,
        'history': (
            'Colli Euganei is a Veneto DOC on the volcanic Euganean Hills southwest of Padua (EU PDO-IT-A0454). It covers dry to off-dry whites, Serprino and Pinello sparkling wines, Moscato, and Merlot, Cabernet and Raboso reds.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0454)')],
            [EU_CEUG]
        ),
        'search': ['Colli Euganei', 'Colli Euganei DOC'],
    },
    'it-colli-euganei-fior-d-arancio': {
        'year': None,
        'history': (
            "Colli Euganei Fior d'Arancio is a Veneto DOCG on the volcanic Euganean Hills of Padua Province (EU PDO-IT-A0455). Dedicated to aromatic Moscato Giallo, it yields dry to sweet still wines, sweet spumante and year-aged golden passito.",
            [('EU PDO', 'Italian DOCG registered on EU eAmbrosia (PDO-IT-A0455)')],
            [EU_CEFA]
        ),
        'search': ["Colli Euganei Fior d'Arancio", "Fior d'Arancio Colli Euganei", "Colli Euganei Fior d'Arancio DOCG"],
    },
    'it-colli-lanuvini': {
        'year': None,
        'history': (
            'Colli Lanuvini is a Lazio DOC on the southern volcanic slopes of the Alban Hills around Lanuvio (EU PDO-IT-A0704). It pairs dry and amabile Malvasia–Trebbiano whites and spumante with Merlot-based reds including Superiore and Riserva.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0704)')],
            [EU_CLAN]
        ),
        'search': ['Colli Lanuvini', 'Colli Lanuvini DOC'],
    },
    'it-colli-maceratesi': {
        'year': None,
        'history': (
            'Colli Maceratesi is a central Marche DOC across Macerata Province (EU PDO-IT-A0443). Centred on indigenous Ribona (Maceratino) whites (still, spumante, passito and Riserva), it also produces Sangiovese-led dry reds and Riserva.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0443)')],
            [EU_CMAC]
        ),
        'search': ['Colli Maceratesi', 'Colli Maceratesi DOC', 'Colli Maceratesi Ribona'],
    },
    'it-colli-martani': {
        'year': None,
        'history': (
            'Colli Martani is a central Umbrian DOC along the Martani hills around Todi in Perugia Province (EU PDO-IT-A0842). It spans Grechetto and Trebbiano whites, Sangiovese, Cabernet and Merlot reds (with Riserva), spumante and sweet red Vernaccia.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0842)')],
            [EU_CMAR]
        ),
        'search': ['Colli Martani', 'Colli Martani DOC'],
    },
    'it-colli-orientali-del-friuli-picolit': {
        'year': None,
        'history': (
            'Colli Orientali del Friuli Picolit is a Friuli-Venezia Giulia sweet-wine DOCG in the eastern hills of Udine Province (EU PDO-IT-A0938). Made from Picolit, often from dried grapes, it yields golden, warm, medium-sweet to sweet whites.',
            [('EU PDO', 'Italian DOCG registered on EU eAmbrosia (PDO-IT-A0938)')],
            [EU_CPIC]
        ),
        'search': ['Colli Orientali del Friuli Picolit', 'Colli Orientali del Friuli Picolit DOCG'],
    },
    'it-colli-perugini': {
        'year': None,
        'history': (
            'Colli Perugini is an Umbrian DOC across the hills around Perugia (EU PDO-IT-A0843). It covers dry whites (Grechetto, Chardonnay, Trebbiano), Sangiovese reds and rosato, novello, spumante and dried-grape Vin Santo.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0843)')],
            [EU_CPER]
        ),
        'search': ['Colli Perugini', 'Colli Perugini DOC'],
    },
    'it-colli-pesaresi': {
        'year': None,
        'history': (
            'Colli Pesaresi is a northern Marche coastal-hill DOC around Pesaro (EU PDO-IT-A0458). It produces dry Biancame and Trebbiano whites, Sangiovese reds, Focara and Roncaglia Pinot Nero (red and vinified white), rosato and spumante.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0458)')],
            [EU_CPES]
        ),
        'search': ['Colli Pesaresi', 'Colli Pesaresi DOC'],
    },
    'it-colli-piacentini': {
        'year': None,
        'history': (
            'Colli Piacentini is a western Emilia-Romagna hillside DOC south of Piacenza (EU PDO-IT-A0312). It encompasses still, frizzante and sparkling Malvasia and local blended whites, Barbera and Bonarda reds, and long wood-aged Vin Santo di Vigoleno.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0312)')],
            [EU_CPIA]
        ),
        'search': ['Colli Piacentini', 'Colli Piacentini DOC'],
    },
    'it-colli-romagna-centrale': {
        'year': None,
        'history': (
            'Colli Romagna centrale is an Emilia-Romagna hillside DOC in Forlì-Cesena Province (EU PDO-IT-A0318). It covers dry Sangiovese and Cabernet Sauvignon reds (24-month Riserva) alongside Trebbiano and Chardonnay whites (15-month Riserva).',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0318)')],
            [EU_CRCE]
        ),
        'search': ['Colli Romagna centrale', 'Colli Romagna centrale DOC'],
    },
    'it-colli-trevigiani': {
        'year': None,
        'history': (
            'Colli Trevigiani is a Veneto IGT across the hills of Treviso Province in northeastern Italy (EU PGI-IT-A0518). Its specification covers still and frizzante whites, rosés and reds alongside novello.',
            [('EU PGI', 'Italian IGT registered on EU eAmbrosia (PGI-IT-A0518)')],
            [EU_CTRE]
        ),
        'search': ['Colli Trevigiani', 'Colli Trevigiani IGT'],
    },
    'it-collina-del-milanese': {
        'year': None,
        'history': (
            'Collina del Milanese is a Lombard IGT on the San Colombano hill south of Milan spanning Milan, Lodi and Pavia provinces (EU PGI-IT-A1053). It produces fresh still and lively whites, reds and rosés plus golden sweet passito.',
            [('EU PGI', 'Italian IGT registered on EU eAmbrosia (PGI-IT-A1053)')],
            [EU_CMIL]
        ),
        'search': ['Collina del Milanese', 'Collina del Milanese IGT'],
    },
    'it-collina-torinese': {
        'year': None,
        'history': (
            'Collina Torinese is a Piedmontese red-wine DOC on the hills east of Turin (EU PDO-IT-A1098). It pairs dry Barbera, Freisa, Bonarda and Nebbiolo reds with sweet aromatic cherry-red Malvasia and Pelaverga (Cari).',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A1098)')],
            [EU_CTOR]
        ),
        'search': ['Collina Torinese', 'Collina Torinese DOC'],
    },
    'it-colline-del-genovesato': {
        'year': None,
        'history': (
            'Colline del Genovesato is a Ligurian IGT across the coastal hills of Genoa Province (EU PGI-IT-A0361). It covers still and frizzante whites, rosés and reds alongside Novello and ruby Rosso Passito.',
            [('EU PGI', 'Italian IGT registered on EU eAmbrosia (PGI-IT-A0361)')],
            [EU_CGEN]
        ),
        'search': ['Colline del Genovesato', 'Colline del Genovesato IGT'],
    },
    'it-colline-di-levanto': {
        'year': None,
        'history': (
            'Colline di Levanto is a coastal Ligurian DOC in La Spezia Province just north of Cinque Terre (EU PDO-IT-A0354). It produces dry, savoury Bianco, fruity almond-finished Vermentino, delicate Rosso and fruity Novello.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0354)')],
            [EU_CLEV]
        ),
        'search': ['Colline di Levanto', 'Colline di Levanto DOC'],
    },
    'it-colline-joniche-tarantine': {
        'year': None,
        'history': (
            'Colline Joniche Tarantine is a southern Apulian DOC overlooking the Gulf of Taranto (EU PDO-IT-A0546). It spans Verdeca and Bianco whites, spumante, rosato, Cabernet and Primitivo reds (30-month Riserva Superiore) and fortified Primitivo.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0546)')],
            [EU_CJTA]
        ),
        'search': ['Colline Joniche Tarantine', 'Colline Joniche Tarantine DOC'],
    },
    'it-colline-lucchesi': {
        'year': None,
        'history': (
            'Colline Lucchesi is a northwestern Tuscan DOC on the hills encircling Lucca (EU PDO-IT-A1387). It covers Sangiovese and Merlot reds, Vermentino, Sauvignon and blended whites, caratello-aged Vin Santo and pink Occhio di Pernice.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A1387)')],
            [EU_CLUC]
        ),
        'search': ['Colline Lucchesi', 'Colline Lucchesi DOC'],
    },
    'it-colline-novaresi': {
        'year': None,
        'history': (
            'Colline Novaresi is a northern Piedmontese DOC across the Alpine foothills of Novara Province (EU PDO-IT-A1100). It covers Nebbiolo (Spanna), Uva Rara, Vespolina, Barbera and Croatina reds and rosés alongside dry Erbaluce whites.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A1100)')],
            [EU_CNOV]
        ),
        'search': ['Colline Novaresi', 'Colline Novaresi DOC'],
    },
    'it-colline-saluzzesi': {
        'year': None,
        'history': (
            'Colline Saluzzesi is a southwestern Piedmontese DOC in the Alpine foothills around Saluzzo in Cuneo Province (EU PDO-IT-A1106). It features Barbera, 12-month-aged Chatus, fragrant spicy Pelaverga (red and rosé) and sweet violet-scented Quagliano.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A1106)')],
            [EU_CSLU]
        ),
        'search': ['Colline Saluzzesi', 'Colline Saluzzesi DOC'],
    },
    'it-colline-savonesi': {
        'year': None,
        'history': (
            'Colline Savonesi is a western Ligurian IGT across Savona Province (EU PGI-IT-A0362). It covers fresh whites (including crisp Lumassina), rosés, balanced reds, Novello, frizzante and golden Bianco Passito.',
            [('EU PGI', 'Italian IGT registered on EU eAmbrosia (PGI-IT-A0362)')],
            [EU_CSAV]
        ),
        'search': ['Colline Savonesi', 'Colline Savonesi IGT'],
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
    for rid, x in G68.items():
        e = by['region', rid]
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in x['search']) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for rid, x in G68.items():
        apply(rid, x)
    search_names()
    print(len(G68), 'regions')
