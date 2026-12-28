"""Tier 11, eleventh list (Italy 413), group 80 (27 Dec 2026): Italy XVII — final 13 of 413 remaining Italian PDOs/PGIs (1,510 curated total — Eleventh List 17/17, 100% of all 1,248 data/somm files).

Run after t11_it16_g79.py, before build_curated.py. Safe to run again: every value is set, not appended.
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

EU_VSER = EAMB('PDO-IT-A0445', 'Vernaccia di Serrapetrona')
EU_VERO = EAMB('PGI-IT-A0524', 'Verona')
EU_VESU = EAMB('PDO-IT-A0252', 'Vesuvio')
EU_VICE = EAMB('PDO-IT-A0476', 'Vicenza')
EU_VIGN = EAMB('PDO-IT-A0763', 'Vignanello')
EU_VSER_SP = EAMB('PDO-IT-A0478', 'Vigneti della Serenissima')
EU_VDOL = EAMB('PGI-IT-A0755', 'Vigneti delle Dolomiti')
EU_VILL = EAMB('PDO-IT-A0883', 'Villamagna')
EU_VSCC = EAMB('PDO-IT-A1514', 'Vin Santo del Chianti Classico')
EU_VSCM = EAMB('PDO-IT-A1669', 'Vin Santo di Carmignano')
EU_VSMP = EAMB('PDO-IT-A1515', 'Vin Santo di Montepulciano')
EU_VITT = EAMB('PDO-IT-A0803', 'Vittoria')
EU_ZAGA = EAMB('PDO-IT-A0764', 'Zagarolo')

G80 = {
    'it-vernaccia-di-serrapetrona': {
        'year': None,
        'history': (
            'Vernaccia di Serrapetrona is a Marche sparkling red DOCG centred on Serrapetrona in Macerata Province (EU PDO-IT-A0445). Built on at least 85% Vernaccia Nera with part of the crop air-dried, it is made in dry and sweet spumante styles.',
            [('EU PDO', 'Italian DOCG registered on EU eAmbrosia (PDO-IT-A0445)')],
            [EU_VSER]
        ),
        'search': ['Vernaccia di Serrapetrona', 'Vernaccia di Serrapetrona DOCG'],
    },
    'it-verona': {
        'year': None,
        'history': (
            'Verona (also Veronese or Provincia di Verona) is a Veneto provincial IGT covering Verona Province from Lake Garda to the Lessini hills (EU PGI-IT-A0524). It spans still, frizzante, novello and 1–2 variety whites, reds and rosés.',
            [('EU PGI', 'Italian IGT registered on EU eAmbrosia (PGI-IT-A0524)')],
            [EU_VERO]
        ),
        'search': ['Verona IGT', 'Veronese IGT', 'Provincia di Verona IGT'],
    },
    'it-vesuvio': {
        'year': None,
        'history': (
            'Vesuvio is a volcanic Campanian DOC on the slopes of Mount Vesuvius in Naples Province (EU PDO-IT-A0252). Covering both Vesuvio and Lacryma Christi designations, it spans Caprettone–Coda di Volpe whites (including spumante, passito and liquoroso) and Piedirosso-led reds and rosato.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0252)')],
            [EU_VESU]
        ),
        'search': ['Vesuvio', 'Vesuvio DOC', 'Lacryma Christi', 'Lacryma Christi del Vesuvio'],
    },
    'it-vicenza': {
        'year': None,
        'history': (
            'Vicenza is a Veneto provincial DOC across the hills and plains of Vicenza Province (EU PDO-IT-A0476). It combines Garganega-led Bianco (still, frizzante, spumante and passito) and Merlot-led Rosso with varietal whites, reds and 24-month Riservas.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0476)')],
            [EU_VICE]
        ),
        'search': ['Vicenza', 'Vicenza DOC'],
    },
    'it-vignanello': {
        'year': None,
        'history': (
            'Vignanello is a northern Lazio volcanic-hill DOC around Vignanello on the Cimini slopes of Viterbo Province (EU PDO-IT-A0763). It pairs Trebbiano–Malvasia and varietal Greco whites (dry, spumante and late-harvest) with Sangiovese–Ciliegiolo reds and 24-month Riserva.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0763)')],
            [EU_VIGN]
        ),
        'search': ['Vignanello', 'Vignanello DOC'],
    },
    'it-vigneti-della-serenissima': {
        'year': None,
        'history': (
            'Vigneti della Serenissima (also Serenissima) is a Veneto foothill sparkling-wine DOC spanning Belluno, Padua, Treviso, Verona and Vicenza provinces (EU PDO-IT-A0478). Made from Chardonnay, Pinot Bianco and Pinot Nero, it requires 12 to 36 months on lees.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0478)')],
            [EU_VSER_SP]
        ),
        'search': ['Vigneti della Serenissima', 'Vigneti della Serenissima DOC', 'Serenissima DOC'],
    },
    'it-vigneti-delle-dolomiti': {
        'year': None,
        'history': (
            'Vigneti delle Dolomiti (also Weinberg Dolomiten) is an Alpine IGT spanning Trentino, Alto Adige and Belluno Province in Veneto (EU PGI-IT-A0755). It covers still, frizzante, novello and 1–2 variety mountain whites, reds and rosés.',
            [('EU PGI', 'Italian IGT registered on EU eAmbrosia (PGI-IT-A0755)')],
            [EU_VDOL]
        ),
        'search': ['Vigneti delle Dolomiti', 'Vigneti delle Dolomiti IGT', 'Weinberg Dolomiten'],
    },
    'it-villamagna': {
        'year': None,
        'history': (
            'Villamagna is a compact Abruzzo red-wine DOC in the Chieti hills between the Maiella massif and the Adriatic (EU PDO-IT-A0883). Made from at least 95% Montepulciano, it covers dry Villamagna and longer-aged Riserva.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0883)')],
            [EU_VILL]
        ),
        'search': ['Villamagna', 'Villamagna DOC'],
    },
    'it-vin-santo-del-chianti-classico': {
        'year': None,
        'history': (
            'Vin Santo del Chianti Classico is a Tuscan sweet-wine DOC covering the Chianti Classico zone between Florence and Siena (EU PDO-IT-A1514). Made from air-dried Trebbiano and Malvasia (or at least 80% Sangiovese for Occhio di Pernice), it ages at least 24 months in wood.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A1514)')],
            [EU_VSCC]
        ),
        'search': ['Vin Santo del Chianti Classico', 'Vinsanto del Chianti Classico', 'Vin Santo del Chianti Classico DOC'],
    },
    'it-vin-santo-di-carmignano': {
        'year': None,
        'history': (
            'Vin Santo di Carmignano is a Tuscan dried-grape sweet-wine DOC in the hills of Carmignano and Poggio a Caiano in Prato Province (EU PDO-IT-A1669). Made from Trebbiano–Malvasia (or Sangiovese for Occhio di Pernice), it is released in the third or fourth year after harvest.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A1669)')],
            [EU_VSCM]
        ),
        'search': ['Vin Santo di Carmignano', 'Vin Santo di Carmignano DOC'],
    },
    'it-vin-santo-di-montepulciano': {
        'year': None,
        'history': (
            'Vin Santo di Montepulciano is a Tuscan dried-grape sweet-wine DOC in Montepulciano, Siena Province (EU PDO-IT-A1515). Made from Malvasia Bianca, Grechetto (Pulcinculo) and Trebbiano—or Sangiovese for Occhio di Pernice—it ages 36 to 72 months in wood.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A1515)')],
            [EU_VSMP]
        ),
        'search': ['Vin Santo di Montepulciano', 'Vin Santo di Montepulciano DOC'],
    },
    'it-vittoria': {
        'year': None,
        'history': (
            "Vittoria is a southeastern Sicilian DOC across Ragusa, Caltanissetta and Catania provinces (EU PDO-IT-A0803). It covers Nero d'Avola–Frappato Rosso blends, varietal Nero d'Avola, Frappato and Inzolia whites, and Novello.",
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0803)')],
            [EU_VITT]
        ),
        'search': ['Vittoria', 'Vittoria DOC'],
    },
    'it-zagarolo': {
        'year': None,
        'history': (
            'Zagarolo is a volcanic Castelli Romani white-wine DOC east of Rome in Rome Province, Lazio (EU PDO-IT-A0764). Built on Malvasia and Trebbiano with local Bellone and Bombino, it produces dry still Bianco and Bianco Superiore.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0764)')],
            [EU_ZAGA]
        ),
        'search': ['Zagarolo', 'Zagarolo DOC'],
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
    for rid, x in G80.items():
        e = by['region', rid]
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in x['search']) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for rid, x in G80.items():
        apply(rid, x)
    search_names()
    print(len(G80), 'regions')
