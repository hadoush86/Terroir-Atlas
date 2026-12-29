"""Tier 5, fourth list, group 16 (26 Dec 2026): nine Italian DOC/DOCG appellations.

Maremma Toscana (Tuscany); Carema, Erbaluce di Caluso (Piedmont); Lessini Durello (Veneto);
Carso / Carso-Kras (Friuli-Venezia Giulia); Cònero (Marche); Cesanese del Piglio (Lazio);
Falanghina del Sannio (Campania); Cirò (Calabria).

Run after t5_france4.py, before build_curated.py. Safe to run again: every value is set, not appended.
All MASAF official production regulations (disciplinari di produzione) cited here were read on 26 December 2026.
"""
import json

import batch11_spain_italy as b11
import doc_only
from batch9_usa import ROOT, load

S = lambda url, title, pub, tier='official': {'url': url, 'title': title, 'publisher': pub, 'accessed': '2026-12-26', 'tier': tier}

MASAF = lambda name: S('https://www.masaf.gov.it/flex/cm/pages/ServeBLOB.php/L/IT/IDPagina/4625',
                       f'Disciplinare di produzione: {name} (in Italian)',
                       'Ministero dell’agricoltura, della sovranità alimentare e delle foreste (MASAF)')

MASAF_MAR = MASAF('Maremma toscana DOC (DM 30.09.2011)')
MASAF_CAR = MASAF('Carema DOC (DPR 09.07.1967)')
MASAF_ERB = MASAF('Erbaluce di Caluso o Caluso DOCG (DPR 09.07.1967; DM 08.10.2010)')
MASAF_LES = MASAF('Lessini Durello o Durello Lessini DOC (DM 25.06.1987)')
MASAF_KRA = MASAF('Carso o Carso - Kras DOC (DPR 17.07.1985)')
MASAF_CON = MASAF('Cònero DOCG (DM 01.09.2004)')
MASAF_CES = MASAF('Cesanese del Piglio o Piglio DOCG (DPR 29.05.1973; DM 01.08.2008)')
MASAF_FAL = MASAF('Falanghina del Sannio DOC (DM 30.09.2011)')
MASAF_CIR = MASAF('Cirò DOC (DPR 02.04.1969)')

ITALY4 = {
    'it-maremma-toscana': {
        'history': ('First recognised as an IGT by ministerial decree on 9 October 1995 across coastal southern Tuscany, Maremma Toscana was elevated to DOC status by ministerial decree on 30 September 2011, encompassing the entire administrative territory of the Province of Grosseto.',
                    [(1995, 'Recognised as Maremma Toscana IGT (9 October)'), (2011, 'Elevated to Maremma Toscana DOC (30 September)')],
                    [MASAF_MAR]),
        'year': (2011, 'Recognised as a DOC by Ministerial Decree of 30 September 2011 (G.U. 236, 10 October 2011); previously IGT from 1995.', MASAF_MAR),
        'search': ['maremma toscana doc', 'maremma'],
    },
    'it-carema': {
        'history': ('Cultivated on steep Alpine glacial-moraine terraces above the Dora Baltea valley supported by dry-stone walls and heat-retaining stone pillars (topion), Carema was among Piedmont’s earliest denominations when recognised as a DOC by presidential decree on 9 July 1967.',
                    [(1967, 'Carema recognised as a DOC (9 July)')],
                    [MASAF_CAR]),
        'year': (1967, 'Recognised by D.P.R. of 9 July 1967 (G.U. 199, 9 August 1967).', MASAF_CAR),
        'search': ['carema doc', 'carema riserva'],
    },
    'it-erbaluce-di-caluso': {
        'history': ('Named after the Canavese town of Caluso and the indigenous white Erbaluce grape grown on glacial moraine hills north of Turin, Erbaluce di Caluso was recognised as a DOC by presidential decree on 9 July 1967 and promoted to DOCG by ministerial decree on 8 October 2010.',
                    [(1967, 'Erbaluce di Caluso recognised as a DOC (9 July)'), (2010, 'Promoted to DOCG (8 October)')],
                    [MASAF_ERB]),
        'year': (1967, 'Recognised as a DOC by D.P.R. of 9 July 1967 (G.U. 203, 14 August 1967) and elevated to DOCG by D.M. of 8 October 2010.', MASAF_ERB),
        'search': ['caluso', 'caluso passito', 'erbaluce'],
    },
    'it-lessini-durello': {
        'history': ('The thick-skinned, naturally high-acid Durella grape is documented in the volcanic Monti Lessini hills between Verona and Vicenza since 1290. Recognised by ministerial decree on 25 June 1987 within DOC Lessini e Durello, Lessini Durello became a dedicated sparkling DOC covering both tank-fermented Spumante and bottle-fermented Riserva.',
                    [(1987, 'Lessini e Durello recognised as a DOC (25 June)')],
                    [MASAF_LES]),
        'year': (1987, 'Initially recognised by Ministerial Decree of 25 June 1987 (G.U. 6, 9 January 1988).', MASAF_LES),
        'search': ['durello', 'durello lessini', 'lessini durello doc'],
    },
    'it-carso': {
        'history': ('Protected historically by the medieval “Statuti triestini” regulating local vineyards and wine trade, the limestone-karst plateau of Trieste and Gorizia gained formal recognition as Carso (now Carso / Carso-Kras) DOC by presidential decree on 17 July 1985.',
                    [(1985, 'Carso DOC recognised by presidential decree (17 July)')],
                    [MASAF_KRA]),
        'year': (1985, 'Recognised by D.P.R. of 17 July 1985 (Carso o Carso-Kras DOC).', MASAF_KRA),
        'search': ['carso kras', 'carso doc', 'kras italy'],
    },
    'it-conero': {
        'history': ('Rooted in ancient Picene viticulture and first protected under Rosso Conero DOC in 1967, the top Montepulciano-based Riserva tier from the white calcareous-marl slopes of Monte Conero overlooking the Adriatic was elevated to standalone Cònero DOCG by ministerial decree on 1 September 2004.',
                    [(1967, 'Rosso Conero DOC recognised (21 July)'), (2004, 'Cònero elevated to DOCG (1 September)')],
                    [MASAF_CON]),
        'year': (2004, 'Recognised as Cònero DOCG by Ministerial Decree of 1 September 2004 (G.U. 212, 9 September 2004).', MASAF_CON),
        'search': ['conero docg', 'conero riserva'],
    },
    'it-cesanese-del-piglio': {
        'history': ('Celebrated for generations on the hills of Piglio and neighbouring Frosinone communes in southern Lazio, Cesanese del Piglio was recognised as a DOC by presidential decree on 29 May 1973 and promoted to DOCG by ministerial decree on 1 August 2008.',
                    [(1973, 'Cesanese del Piglio recognised as a DOC (29 May)'), (2008, 'Promoted to DOCG (1 August)')],
                    [MASAF_CES]),
        'year': (1973, 'Recognised as a DOC by D.P.R. of 29 May 1973 (G.U. 216) and elevated to DOCG by D.M. of 1 August 2008 (G.U. 192).', MASAF_CES),
        'search': ['piglio', 'cesanese del piglio docg', 'cesanese'],
    },
    'it-falanghina-del-sannio': {
        'history': ('Revived in the Sannio hills of Benevento province from the 1980s onward (notably through the work of Leonardo Mustilli) alongside the older Taburno subzone (delimited 1986), Falanghina del Sannio was established as a dedicated DOC by ministerial decree on 30 September 2011.',
                    [(1986, 'Taburno subzone delimited by presidential decree (29 October)'), (2011, 'Falanghina del Sannio DOC established (30 September)')],
                    [MASAF_FAL]),
        'year': (2011, 'Established by Ministerial Decree of 30 September 2011 (PDO-IT-A0248).', MASAF_FAL),
        'search': ['falanghina del sannio doc', 'sannio falanghina'],
    },
    'it-ciro': {
        'history': ('Linked to the ancient Greek colony of Krimisa (present-day Cirò Marina) on Calabria’s Ionian coast, Cirò became Calabria’s flagship denomination when recognised as a DOC by presidential decree on 2 April 1969, anchored by indigenous Gaglioppo and Greco Bianco.',
                    [(1969, 'Cirò recognised as a DOC (2 April)')],
                    [MASAF_CIR]),
        'year': (1969, 'Recognised by D.P.R. of 2 April 1969 (G.U. 139, 4 June 1969).', MASAF_CIR),
        'search': ['ciro doc', 'ciro rosso', 'ciro classico'],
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
    doc_only.history(rid, d)
    (ROOT / p).write_text(json.dumps(d, ensure_ascii=False, indent=1), 'utf8')


def search_names():
    s = load('data/web/search.json')
    by = {(e['k'], e['id']): e for e in s}
    for rid, x in ITALY4.items():
        e = by['region', rid]
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in x['search']) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for rid, x in ITALY4.items():
        apply(rid, x)
    search_names()
    print(len(ITALY4), 'regions')
