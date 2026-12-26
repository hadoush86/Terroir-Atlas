"""Tier 5, third list, group 9 (26 Dec 2026): nine Italian DOC appellations.

Langhe, Barbera d'Alba (Piedmont); Trento (Trentino); Friuli Colli Orientali (Friuli-Venezia Giulia);
Montepulciano d'Abruzzo (Abruzzo); Sicilia (Sicily); Lambrusco di Sorbara (Emilia-Romagna);
Verdicchio di Matelica, Rosso Conero (Marche).

Run after t5_france3.py, before build_curated.py. Safe to run again: every value is set, not appended.
All Consorzio, Istituto Trento DOC, IMT and MASAF pages cited here were read on 26 December 2026.
Existing EU rule-book texts stay as they are; history, DOC creation years (removing stale gap flags),
Rosso Conero official IMT producers, clarified source/date producer notes and search names are set here.
"""
import json

import batch11_spain_italy as b11
from batch9_usa import ROOT, load

S = lambda url, title, pub, tier='official': {'url': url, 'title': title, 'publisher': pub, 'accessed': '2026-12-26', 'tier': tier}

MASAF = lambda name: S('https://www.masaf.gov.it/flex/cm/pages/ServeBLOB.php/L/IT/IDPagina/4625',
                       f'Disciplinare di produzione: {name} (in Italian)',
                       'Ministero dell’agricoltura, della sovranità alimentare e delle foreste (MASAF)')
LV = lambda path, title: S(f'https://www.langhevini.it/{path}', title,
                           'Consorzio di Tutela Barolo Barbaresco Alba Langhe e Dogliani')
TD = lambda path, title: S(f'https://www.trentodoc.com/{path}', title, 'Istituto Trento DOC')
CO = lambda path, title: S(f'https://www.colliorientali.com/{path}', title,
                           'Consorzio Tutela Vini Friuli Colli Orientali e Ramandolo')
AB = lambda path, title: S(f'https://www.vinidabruzzo.it/{path}', title,
                           'Consorzio Tutela Vini d’Abruzzo')
SI = lambda path, title: S(f'https://siciliadoc.wine/{path}', title,
                           'Consorzio di Tutela Vini DOC Sicilia')
LM = lambda path, title: S(f'https://lambrusco.net/{path}', title,
                           'Consorzio Tutela Lambrusco')
IMT = lambda path, title: S(f'https://imtdoc.it/{path}', title,
                            'Istituto Marchigiano di Tutela Vini (IMT)')

LV_LANGHE = LV('en/le-denominazioni-tutelate-dal-consorzio/langhe-doc/', 'Langhe DOC')
LV_LANGHE_PDF = LV('wp-content/uploads/2019/05/Disciplinare-LANGHE-EN.pdf', 'Production regulations for Langhe DOC (DM 22.11.1994)')
LV_BARBERA_PDF = LV('wp-content/uploads/2019/05/Barbera-dAlba.pdf', 'Disciplinare di produzione Barbera d’Alba DOC (DPR 27.05.1970, in Italian)')
LV_CHECKIN = LV('wp-content/uploads/2022/07/Check-in.pdf', 'Check-in: Langhe, Roero and Alba denominations (in Italian)')

TD_DOC = TD('it/il-trentodoc/', 'Il Trentodoc (in Italian)')
TD_MC = TD('it/il-metodo-classico/', 'Il Metodo Classico (in Italian)')
TD_GLOS = TD('it/glossario/', 'Glossario Trentodoc (in Italian)')
TN_DISC = S('https://www.tn.camcom.it/sites/default/files/uploads/documents/ControlliDOCIGT/16DisciplinareDOCTRENTO.pdf',
            'Disciplinare di produzione DOC Trento (DM 09.07.1993, in Italian)',
            'Camera di Commercio di Trento / MASAF')

CO_TERR = CO('en/the-territory/', 'The territory — Friuli Colli Orientali')
CO_CONS = CO('en/the-consortium/', 'The Consortium — Friuli Colli Orientali e Ramandolo')

AB_DISC = AB('wp-content/uploads/2024/02/Montepulciano-dAbruzzo-Disciplinare.pdf',
             'Disciplinare di produzione Montepulciano d’Abruzzo DOC (in Italian)')
AB_SCHEDA = AB('wp-content/uploads/2024/04/MONTEPULCIANO-DABRUZZO-DOC.pdf',
               'Scheda tecnica Montepulciano d’Abruzzo DOC (DPR 24.05.1968, in Italian)')

SI_CONS = SI('en/the-consortium/', 'The Consortium — Sicilia DOC')
SI_VIT = SI('i-vitigni/', 'I vitigni — Sicilia DOC (in Italian)')

LM_SORB = LM('denominazioni/lambrusco-di-sorbara-doc/', 'Lambrusco di Sorbara DOC (in Italian)')
LM_VIT = LM('vitigni/sorbara/', 'Sorbara — Vitigni (in Italian)')

IMT_MAT = IMT('vino/verdicchio-di-matelica/', 'Verdicchio di Matelica DOC (in Italian)')
IMT_CON = IMT('vino/rosso-conero/', 'Rosso Conero DOC (in Italian)')

ITALY3 = {
    'it-langhe': {
        'history': ('Created by ministerial decree on 22 November 1994 to unite the diverse hill terroirs of the Langhe and Roero around Alba, Langhe DOC grew out of the traditional local practice of selecting vineyard parcels by grape quality. From a flexible territorial fallback, it has become one of Piedmont’s key appellations for both native varieties (led by Nebbiolo, Barbera, Arneis and Nascetta) and international grapes.',
                    [(1994, 'Langhe DOC created by Ministerial Decree (22 November)')],
                    [LV_LANGHE, LV_LANGHE_PDF]),
        'year': (1994, 'Recognised by Ministerial Decree of 22 November 1994 (G.U. 283, 3 December 1994).', LV_LANGHE_PDF),
        'search': ['langhe nebbiolo', 'langhe doc'],
    },
    'it-barbera-d-alba': {
        'history': ('Barbera reached the Alba area in the second half of the 17th century, introduced from Asti by Count Francesco Cotti, and expanded widely during post-phylloxera replanting on American rootstocks. Barbera d’Alba was recognised as a DOC by presidential decree on 27 May 1970, covering Alba and surrounding Langhe and Roero communes.',
                    [(1970, 'Barbera d’Alba recognised as a DOC (27 May)')],
                    [LV_BARBERA_PDF, LV_CHECKIN]),
        'year': (1970, 'Recognised by D.P.R. of 27 May 1970 (G.U. 228, 9 September 1970).', LV_BARBERA_PDF),
        'search': ['barbera d alba', 'barbera dalba'],
    },
    'it-trento': {
        'history': ('Following decades of mountain traditional-method sparkling winemaking supported by the Fondazione Edmund Mach and early protection under Trentino DOC, Trento DOC was recognised on 9 July 1993 — the first Italian DOC reserved exclusively for bottle-fermented Metodo Classico sparkling wine.',
                    [(1993, 'Trento DOC recognised (9 July), Italy’s first Metodo Classico-only DOC')],
                    [TD_MC, TD_GLOS, TN_DISC]),
        'year': (1993, 'Recognised by Ministerial Decree of 9 July 1993 (G.U. 169), Italy’s first Metodo Classico-only DOC.', TN_DISC),
        'search': ['trentodoc', 'trento doc'],
    },
    'it-friuli-colli-orientali': {
        'history': ('Viticulture in the eastern hills of Friuli was preserved through the Middle Ages by Benedictine and Dominican monasteries such as Rosazzo Abbey (founded around the year 1000). The Friuli Colli Orientali DOC and its protection consortium — among the first in Italy — were both established in 1970.',
                    [(1970, 'Friuli Colli Orientali DOC and protection consortium established')],
                    [CO_TERR, CO_CONS]),
        'year': (1970, 'Colli Orientali del Friuli DOC production regulations and consortium established in 1970.', CO_TERR),
        'search': ['colli orientali del friuli', 'colli orientali'],
    },
    'it-montepulciano-d-abruzzo': {
        'history': ('Montepulciano d’Abruzzo became Abruzzo’s flagship red appellation when recognised as a DOC by presidential decree on 24 May 1968, establishing a regional framework across the hilly coastal and Apennine foothills of Abruzzo that has since been refined with dedicated subzones and the separate Colline Teramane DOCG.',
                    [(1968, 'Montepulciano d’Abruzzo recognised as a DOC (24 May)')],
                    [AB_SCHEDA, AB_DISC]),
        'year': (1968, 'Recognised by D.P.R. of 24 May 1968 (G.U. 178, 15 July 1968).', AB_SCHEDA),
        'search': ['montepulciano dabruzzo', 'montepulciano d abruzzo'],
    },
    'it-sicilia': {
        'history': ('Drawing on indigenous Sicilian varieties documented for centuries — including Nero d’Avola (cited by Cupani in 1696), Catarratto, and Grillo (a Catarratto × Zibibbo cross cultivated since the late 19th century) — the island-wide Sicilia DOC was established by ministerial decree on 22 November 2011, with its Consorzio di Tutela founded in June 2012.',
                    [(2011, 'Sicilia DOC established by Ministerial Decree (22 November)'), (2012, 'Consorzio di Tutela Vini DOC Sicilia founded (June)')],
                    [SI_CONS, SI_VIT]),
        'year': (2011, 'Established by Ministerial Decree of 22 November 2011 (Consorzio di Tutela Vini DOC Sicilia).', SI_CONS),
        'search': ['sicilia doc', 'sicily doc'],
    },
    'it-lambrusco-di-sorbara': {
        'history': ('Prized since the 19th century on the central Modenese plain north of Modena, the native Lambrusco di Sorbara vine is naturally self-sterile and traditionally interplanted with Lambrusco Salamino for pollination. Lambrusco di Sorbara was recognised as a DOC by presidential decree on 1 May 1970.',
                    [(1970, 'Lambrusco di Sorbara recognised as a DOC (1 May)')],
                    [LM_SORB, LM_VIT, MASAF('Lambrusco di Sorbara')]),
        'year': (1970, 'Recognised by D.P.R. of 1 May 1970 (G.U. 206, 17 August 1970).', MASAF('Lambrusco di Sorbara')),
        'search': ['sorbara', 'lambrusco sorbara'],
    },
    'it-verdicchio-di-matelica': {
        'history': ('Grape pips found in a 7th-century BC Picene tomb near Matelica attest to ancient viticulture in the upper Esino valley. Verdicchio di Matelica was recognised by presidential decree on 21 July 1967, becoming the very first DOC in the Marche region.',
                    [(1967, 'Verdicchio di Matelica becomes the Marche’s first DOC (21 July)')],
                    [IMT_MAT, MASAF('Verdicchio di Matelica')]),
        'year': (1967, 'Recognised by D.P.R. of 21 July 1967 (G.U. 211, 23 August 1967), the first DOC in the Marche.', MASAF('Verdicchio di Matelica')),
        'search': ['verdicchio matelica'],
    },
    'it-rosso-conero': {
        'history': ('In 1871 the Ampelographic Commission of Ancona highlighted the white calcareous-clay slopes of Monte Conero as ideal for vines; today the coastal promontory is a small Montepulciano enclave. Rosso Conero was recognised as a DOC by presidential decree on 21 July 1967.',
                    [(1871, 'Ampelographic Commission of Ancona documents the Conero promontory’s viticultural vocation'), (1967, 'Rosso Conero recognised as a DOC (21 July)')],
                    [IMT_CON, MASAF('Rosso Cònero')]),
        'year': (1967, 'Recognised by D.P.R. of 21 July 1967 (G.U. 210, 22 August 1967).', MASAF('Rosso Cònero')),
        'search': ['rosso conero', 'conero rosso'],
    },
}

# Verified official producer list for Rosso Conero (verbatim from IMT's Rosso Conero DOC page)
PRODUCERS = {
    'it-rosso-conero': (
        ['Angeli di Varano', 'Angelini Wines & Estates', 'Az. Agr. Lanari di Lanari Luca',
         'Az. Agr. Marchetti Maurizio', 'Az. Agr. Strologo Silvano', 'Az. Agraria La Calcinara',
         'Berluti G. di Dino e Mario', 'Brunori Mario & Giorgio', 'Cantine Belisario',
         'Cantori Roberto', 'Casa Vinicola Gioacchino Garofoli', 'Casa Vinicola Silvestroni',
         'Casalfarneto', 'Castellani Sauro', 'Eredi Berluti G. di Dino e Mario',
         'Eredi Cesaroni', 'Fattoria Gens Camuria', 'Fattoria Le Terrazze',
         'Fattoria Lucesole', 'Az. Agr. Moroder Alessandro', 'Oriano Mercante',
         'Pesaresi Casa Vinicola', 'Piantate Lunghe', 'Pieri Luigi Maria',
         'Poderi del Conero', 'Polenta', 'Serenelli Alberto',
         'Terre Cortesi Moncaro', 'Umani Ronchi'],
        IMT_CON,
        'The 29 associated wineries listed on the Istituto Marchigiano di Tutela Vini (IMT) Rosso Conero DOC page, read in December 2026; the list carries no publication date and is alphabetical, not a ranking.',
    ),
}

# Clarified source & date notes for the other eight existing official-sourced producer lists
SHORT = {
    'it-langhe': 'Five estates from the undated member directory of the Consorzio di Tutela Barolo Barbaresco Alba Langhe e Dogliani, read in December 2026. The directory covers all consortium denominations, so being listed does not confirm every wine is Langhe DOC; not a ranking.',
    'it-barbera-d-alba': 'Five estates from the undated member directory of the Consorzio di Tutela Barolo Barbaresco Alba Langhe e Dogliani, read in December 2026. The directory covers all consortium denominations; not a ranking.',
    'it-trento': 'Five sparkling-wine houses from the undated Istituto Trento DOC producer directory and press kit, read in December 2026. This is a small selection, not a ranking.',
    'it-friuli-colli-orientali': 'Two estates from the undated member pages of the Consorzio Tutela Vini Friuli Colli Orientali e Ramandolo, read in December 2026. This is a small selection, not a ranking.',
    'it-montepulciano-d-abruzzo': 'Five estates from the undated Percorsi wine-route directory of the Consorzio Tutela Vini d’Abruzzo, read in December 2026. That directory covers all Abruzzo DOCs; not a ranking.',
    'it-sicilia': 'Five estates named in the 4 April 2023 board-election announcement of the Consorzio di Tutela Vini DOC Sicilia. This is a small part of the denomination’s producers, not a ranking.',
    'it-lambrusco-di-sorbara': 'Five producers from the undated member directory of the Consorzio Tutela Lambrusco, read in December 2026. The consortium covers multiple Lambrusco DOCs; not a ranking.',
    'it-verdicchio-di-matelica': 'Five producers from the Istituto Marchigiano di Tutela Vini (IMT) member list dated 1 January 2026. This is a small selection, not a ranking.',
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
    (ROOT / p).write_text(json.dumps(d, ensure_ascii=False, indent=1), 'utf8')


def wines_and_producers():
    ix = load('data/web/wines.json')
    for rid, (names, src, note) in PRODUCERS.items():
        assert len(names) == len(set(names)), rid
        p = ROOT / f'data/wines/{rid}.json'
        w = json.loads(p.read_text('utf8'))
        old = {e['name']: e for e in (w.get('producers') or {}).get('list', [])}
        s = {k: src[k] for k in ('url', 'title', 'publisher', 'accessed')}
        w['producers'] = {
            'list': [{'name': n, 'website': old.get(n, {}).get('website'), 'photo': old.get(n, {}).get('photo'), 'source': s} for n in names],
            'selection_note': note, 'note': None,
        }
        p.write_text(json.dumps(w, ensure_ascii=False, separators=(',', ':')), 'utf8')
        ix[rid] = {**ix.get(rid, {'s': 0}), 'p': len(names)}

    for rid, note in SHORT.items():
        p = ROOT / f'data/wines/{rid}.json'
        w = json.loads(p.read_text('utf8'))
        w['producers']['selection_note'] = note
        p.write_text(json.dumps(w, ensure_ascii=False, separators=(',', ':')), 'utf8')

    (ROOT / 'data/web/wines.json').write_text(json.dumps(dict(sorted(ix.items())), ensure_ascii=False, separators=(',', ':')), 'utf8')


def search_names():
    s = load('data/web/search.json')
    by = {(e['k'], e['id']): e for e in s}
    for rid, x in ITALY3.items():
        e = by['region', rid]
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in x['search']) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for rid, x in ITALY3.items():
        apply(rid, x)
    wines_and_producers()
    search_names()
    print(len(ITALY3), 'regions')
