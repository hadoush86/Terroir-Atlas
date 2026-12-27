"""Tier 11, eleventh list (Italy 413), group 77 (27 Dec 2026): Italy XIV — fourteenth 25 of 413 remaining Italian PDOs/PGIs (1,447 curated total — Eleventh List 14/17).

Run after t11_it13_g76.py, before build_curated.py. Safe to run again: every value is set, not appended.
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

EU_SSEM = EAMB('PDO-IT-A1046', 'Sardegna Semidano')
EU_SAVU = EAMB('PDO-IT-A0620', 'Savuto')
EU_SCAN = EAMB('PDO-IT-A0949', 'Scanzo')
EU_SCAV = EAMB('PDO-IT-A0621', 'Scavigna')
EU_SCIA = EAMB('PDO-IT-A0800', 'Sciacca')
EU_SCIL = EAMB('PGI-IT-A0651', 'Scilla')
EU_SEBI = EAMB('PGI-IT-A1041', 'Sebino')
EU_SERR = EAMB('PDO-IT-A0451', 'Serrapetrona')
EU_SFOR = EAMB('PDO-IT-A1035', 'Sforzato di Valtellina')
EU_SIBI = EAMB('PGI-IT-A0813', 'Sibiola')
EU_SIRA = EAMB('PDO-IT-A0802', 'Siracusa')
EU_SIZZ = EAMB('PDO-IT-A1236', 'Sizzano')
EU_SSUP = EAMB('PDO-IT-A0473', 'Soave Superiore')
EU_SOVA = EAMB('PDO-IT-A1490', 'Sovana')
EU_SPEL = EAMB('PGI-IT-A0856', 'Spello')
EU_SPOL = EAMB('PDO-IT-A0848', 'Spoleto')
EU_SQUI = EAMB('PDO-IT-A0569', 'Squinzano')
EU_STRE = EAMB('PDO-IT-A1238', 'Strevi')
EU_SUVE = EAMB('PDO-IT-A1266', 'Suvereto')
EU_TARA = EAMB('PGI-IT-A0603', 'Tarantino')
EU_TARQ = EAMB('PDO-IT-A0760', 'Tarquinia')
EU_TAVO = EAMB('PDO-IT-A0570', 'Tavoliere delle Puglie')
EU_TERR = EAMB('PDO-IT-A0761', 'Terracina')
EU_TBIB = EAMB('PDO-IT-A1491', 'Terratico di Bibbona')
EU_TIMP = EAMB('PGI-IT-A0364', "Terrazze dell'Imperiese")

G77 = {
    'it-sardegna-semidano': {
        'year': None,
        'history': (
            'Sardegna Semidano is an island-wide Sardinian white-wine DOC built on at least 85% Semidano, with the Mogoro subzone (EU PDO-IT-A1046). It produces dry still whites, Superiore, spumante and a honeyed sweet passito.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A1046)')],
            [EU_SSEM]
        ),
        'search': ['Sardegna Semidano', 'Sardegna Semidano DOC', 'Semidano di Mogoro'],
    },
    'it-savuto': {
        'year': None,
        'history': (
            'Savuto is a Calabrian river-valley DOC straddling Cosenza and Catanzaro provinces (EU PDO-IT-A0620). It spans Montonico–Chardonnay whites, pale cherry-pink rosato and Gaglioppo–Aglianico reds (three-year Superiore).',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0620)')],
            [EU_SAVU]
        ),
        'search': ['Savuto', 'Savuto DOC'],
    },
    'it-scanzo': {
        'year': None,
        'history': (
            'Scanzo (also Moscato di Scanzo) is a small Lombardy sweet red DOCG in Scanzorosciate, Bergamo Province (EU PDO-IT-A0949). Made from 100% dried Moscato di Scanzo grapes, it ages at least 24 months without wood.',
            [('EU PDO', 'Italian DOCG registered on EU eAmbrosia (PDO-IT-A0949)')],
            [EU_SCAN]
        ),
        'search': ['Scanzo', 'Scanzo DOCG', 'Moscato di Scanzo'],
    },
    'it-scavigna': {
        'year': None,
        'history': (
            'Scavigna is a Tyrrhenian-coast Calabrian DOC in Catanzaro Province (EU PDO-IT-A0621). It pairs Traminer Aromatico–Chardonnay dry whites with Aglianico–Magliocco reds and savoury rosato.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0621)')],
            [EU_SCAV]
        ),
        'search': ['Scavigna', 'Scavigna DOC'],
    },
    'it-sciacca': {
        'year': None,
        'history': (
            'Sciacca is a southwestern Sicilian coastal DOC in Agrigento Province (EU PDO-IT-A0800). It covers Inzolia–Grecanico–Catarratto whites (including two-year wood-aged Riserva Rayana), Nero d’Avola–Merlot–Cabernet reds, varietals and rosato.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0800)')],
            [EU_SCIA]
        ),
        'search': ['Sciacca', 'Sciacca DOC'],
    },
    'it-scilla': {
        'year': None,
        'history': (
            'Scilla is a coastal Calabrian IGT overlooking the Strait of Messina in Reggio Calabria Province (EU PGI-IT-A0651). It covers deep intense reds, fruity novello and fresh delicate rosato.',
            [('EU PGI', 'Italian IGT registered on EU eAmbrosia (PGI-IT-A0651)')],
            [EU_SCIL]
        ),
        'search': ['Scilla', 'Scilla IGT'],
    },
    'it-sebino': {
        'year': None,
        'history': (
            'Sebino is a Lake Iseo Lombardy IGT overlapping Franciacorta in Brescia Province (EU PGI-IT-A1041). It spans dry whites, ruby reds, novello, sweet golden passito and single-variety bottlings.',
            [('EU PGI', 'Italian IGT registered on EU eAmbrosia (PGI-IT-A1041)')],
            [EU_SEBI]
        ),
        'search': ['Sebino', 'Sebino IGT'],
    },
    'it-serrapetrona': {
        'year': None,
        'history': (
            'Serrapetrona is a central Marche still red-wine DOC in Macerata Province (EU PDO-IT-A0451). Built on at least 85% Vernaccia Nera, it produces dry harmonious reds aged at least 10 months.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0451)')],
            [EU_SERR]
        ),
        'search': ['Serrapetrona', 'Serrapetrona DOC'],
    },
    'it-sforzato-di-valtellina': {
        'year': None,
        'history': (
            'Sforzato di Valtellina (also Sfursat di Valtellina) is an Alpine Lombardy dried-grape dry red DOCG in Sondrio Province (EU PDO-IT-A1035). Made from at least 90% Nebbiolo (Chiavennasca), it ages at least 20 months including 12 in wood.',
            [('EU PDO', 'Italian DOCG registered on EU eAmbrosia (PDO-IT-A1035)')],
            [EU_SFOR]
        ),
        'search': ['Sforzato di Valtellina', 'Sfursat di Valtellina', 'Sforzato di Valtellina DOCG'],
    },
    'it-sibiola': {
        'year': None,
        'history': (
            'Sibiola is a southern Sardinian IGT in the Serdiana area north of Cagliari (EU PGI-IT-A0813). It spans dry-to-sweet still and frizzante whites, reds and rosés, red novello and single-variety wines.',
            [('EU PGI', 'Italian IGT registered on EU eAmbrosia (PGI-IT-A0813)')],
            [EU_SIBI]
        ),
        'search': ['Sibiola', 'Sibiola IGT'],
    },
    'it-siracusa': {
        'year': None,
        'history': (
            'Siracusa is a southeastern Sicilian coastal DOC around Syracuse (EU PDO-IT-A0802). It combines fragrant Moscato Bianco (still, spumante and sweet passito) and dry Bianco with Nero d’Avola, Syrah and Rosso reds.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0802)')],
            [EU_SIRA]
        ),
        'search': ['Siracusa', 'Siracusa DOC', 'Moscato di Siracusa'],
    },
    'it-sizzano': {
        'year': None,
        'history': (
            'Sizzano is an Alto Piemonte red-wine DOC in Novara Province, northern Piedmont (EU PDO-IT-A1236). Built on at least 60% Nebbiolo (Spanna) with Vespolina and Uva Rara, it ages at least 22 months (34 for Riserva).',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A1236)')],
            [EU_SIZZ]
        ),
        'search': ['Sizzano', 'Sizzano DOC'],
    },
    'it-soave-superiore': {
        'year': None,
        'history': (
            'Soave Superiore is a Verona-province Veneto white-wine DOCG built on at least 70% Garganega (EU PDO-IT-A0473). It produces full floral dry whites with a bitterish finish and a deeper Riserva.',
            [('EU PDO', 'Italian DOCG registered on EU eAmbrosia (PDO-IT-A0473)')],
            [EU_SSUP]
        ),
        'search': ['Soave Superiore', 'Soave Superiore DOCG'],
    },
    'it-sovana': {
        'year': None,
        'history': (
            'Sovana is a southern Tuscan DOC in the tuff hills of Grosseto Province (EU PDO-IT-A1490). It covers Sangiovese reds and rosato, Ciliegiolo, Cabernet Sauvignon and Merlot varietals, and dry or sweet Aleatico Passito.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A1490)')],
            [EU_SOVA]
        ),
        'search': ['Sovana', 'Sovana DOC'],
    },
    'it-spello': {
        'year': None,
        'history': (
            'Spello is a central Umbrian IGT on the slopes of Mount Subasio in Perugia Province (EU PGI-IT-A0856). It spans savoury whites, fruity-to-spicy reds, bright cherry-pink rosés and single- or two-variety wines.',
            [('EU PGI', 'Italian IGT registered on EU eAmbrosia (PGI-IT-A0856)')],
            [EU_SPEL]
        ),
        'search': ['Spello', 'Spello IGT'],
    },
    'it-spoleto': {
        'year': None,
        'history': (
            'Spoleto is a central Umbrian white-wine DOC in Perugia Province dedicated to at least 85% Trebbiano Spoletino (EU PDO-IT-A0848). It covers dry still whites, 18-month Riserva, spumante and velvety passito.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0848)')],
            [EU_SPOL]
        ),
        'search': ['Spoleto', 'Spoleto DOC', 'Trebbiano Spoletino DOC'],
    },
    'it-squinzano': {
        'year': None,
        'history': (
            'Squinzano is a Salento Puglian DOC across Lecce and Brindisi provinces (EU PDO-IT-A0569). Built on Negroamaro reds (two-year Riservas) and rosés, it also covers Susumaniello, Chardonnay-led whites and spumanti.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0569)')],
            [EU_SQUI]
        ),
        'search': ['Squinzano', 'Squinzano DOC'],
    },
    'it-strevi': {
        'year': None,
        'history': (
            'Strevi is a southern Piedmont sweet white-wine DOC around Strevi in Alessandria Province (EU PDO-IT-A1238). Made from 100% dried Moscato Bianco grapes, it ages at least two years.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A1238)')],
            [EU_STRE]
        ),
        'search': ['Strevi', 'Strevi DOC', 'Strevi Passito'],
    },
    'it-suvereto': {
        'year': None,
        'history': (
            'Suvereto is a coastal Tuscan red-wine DOCG in southern Livorno Province (EU PDO-IT-A1266). It produces blends and 100% varietals of Sangiovese, Cabernet Sauvignon, Merlot, Cabernet Franc and Syrah, plus a 24-month Riserva (12 in wood).',
            [('EU PDO', 'Italian DOCG registered on EU eAmbrosia (PDO-IT-A1266)')],
            [EU_SUVE]
        ),
        'search': ['Suvereto', 'Suvereto DOCG'],
    },
    'it-tarantino': {
        'year': None,
        'history': (
            'Tarantino is a southern Puglian IGT covering Taranto Province (EU PGI-IT-A0603). It spans whites, reds and rosés across still, frizzante, novello, late-harvest, passito and single- or two-variety bottlings.',
            [('EU PGI', 'Italian IGT registered on EU eAmbrosia (PGI-IT-A0603)')],
            [EU_TARA]
        ),
        'search': ['Tarantino', 'Tarantino IGT'],
    },
    'it-tarquinia': {
        'year': None,
        'history': (
            'Tarquinia is a northern Lazio coastal DOC across Viterbo and Rome provinces (EU PDO-IT-A0760). It pairs Trebbiano–Malvasia dry, amabile and frizzante whites with Sangiovese–Montepulciano reds, novello and rosato.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0760)')],
            [EU_TARQ]
        ),
        'search': ['Tarquinia', 'Tarquinia DOC'],
    },
    'it-tavoliere-delle-puglie': {
        'year': None,
        'history': (
            'Tavoliere delle Puglie (also Tavoliere) is a northern Puglian DOC in Foggia Province built on Nero di Troia (EU PDO-IT-A0570). It spans Rosso, Rosato, 90% Nero di Troia and two-year Riservas aged 8 months in wood.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0570)')],
            [EU_TAVO]
        ),
        'search': ['Tavoliere delle Puglie', 'Tavoliere DOC', 'Tavoliere delle Puglie DOC'],
    },
    'it-terracina': {
        'year': None,
        'history': (
            'Terracina (also Moscato di Terracina) is a southern Lazio coastal white-wine DOC in Latina Province (EU PDO-IT-A0761). Dedicated to aromatic Moscato di Terracina, it covers dry, amabile, sparkling and sweet passito styles.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0761)')],
            [EU_TERR]
        ),
        'search': ['Terracina', 'Terracina DOC', 'Moscato di Terracina'],
    },
    'it-terratico-di-bibbona': {
        'year': None,
        'history': (
            'Terratico di Bibbona is a coastal Tuscan DOC in Livorno Province between Cecina and Bolgheri (EU PDO-IT-A1491). It spans Vermentino-led whites, Sangiovese–Merlot reds (18-month Superiore), rosato and varietals.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A1491)')],
            [EU_TBIB]
        ),
        'search': ['Terratico di Bibbona', 'Terratico di Bibbona DOC'],
    },
    'it-terrazze-dell-imperiese': {
        'year': None,
        'history': (
            "Terrazze dell'Imperiese is a western Ligurian IGT covering Imperia Province (EU PGI-IT-A0364). Built on Pigato/Vermentino whites and Rossese/Ormeasco reds, it spans still, frizzante, rosato, novello and passito wines.",
            [('EU PGI', 'Italian IGT registered on EU eAmbrosia (PGI-IT-A0364)')],
            [EU_TIMP]
        ),
        'search': ["Terrazze dell'Imperiese", 'Terrazze dell Imperiese', "Terrazze dell'Imperiese IGT"],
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
    for rid, x in G77.items():
        e = by['region', rid]
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in x['search']) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for rid, x in G77.items():
        apply(rid, x)
    search_names()
    print(len(G77), 'regions')
