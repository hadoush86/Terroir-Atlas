"""Tier 9, ninth list (France 132), group 48 (27 Dec 2026): twenty Burgundy, Champagne, Jura/Savoie, Lyonnais & Die AOCs (799 curated total).

Run after t8_fr_rhone_south_crem.py, before build_curated.py. Safe to run again: every value is set, not appended.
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

EU_BAL = EAMB('PDO-FR-A0739', 'Bourgogne aligoté')
EU_BMO = EAMB('PDO-FR-A0737', 'Bourgogne mousseux')
EU_BPT = EAMB('PDO-FR-A0738', 'Bourgogne Passe-tout-grains')
EU_CDB = EAMB('PDO-FR-A0592', 'Côte de Beaune')
EU_CBV = EAMB('PDO-FR-A0401', 'Côte de Beaune-Villages')
EU_CNV = EAMB('PDO-FR-A0409', 'Côte de Nuits-Villages')
EU_PCH = EAMB('PDO-FR-A0656', 'Petit Chablis')
EU_STB = EAMB('PDO-FR-A0197', 'Saint-Bris')
EU_RDR = EAMB('PDO-FR-A1363', 'Rosé des Riceys')
EU_CDJ = EAMB('PDO-FR-A0740', 'Crémant du Jura')
EU_RDB = EAMB('PDO-FR-A0588', 'Roussette du Bugey')
EU_SEY = EAMB('PDO-FR-A0679', 'Seyssel')
EU_CDL = EAMB('PDO-FR-A0202', 'Coteaux du Lyonnais')
EU_CRO = EAMB('PDO-FR-A0201', 'Côte Roannaise')
EU_CDF = EAMB('PDO-FR-A0172', 'Côtes du Forez')
EU_STP = EAMB('PDO-FR-A0586', 'Saint-Pourçain')
EU_CED = EAMB('PDO-FR-A0177', 'Châtillon-en-Diois')
EU_CDD = EAMB('PDO-FR-A0397', 'Coteaux de Die')
EU_CRD = EAMB('PDO-FR-A0487', 'Crémant de Die')
EU_DDU = EAMB('PDO-FR-A1165', "Duché d'Uzès")

FR_G48 = {
    'fr-bourgogne-aligote': {
        'year': (1937, 'AOC initially recognised by decree of 31 July 1937.', EU_BAL),
        'history': (
            'Bourgogne aligoté is a regional Burgundy AOC dedicated to crisp dry white wines made from the Aligoté grape across Yonne, Côte-d’Or and Saône-et-Loire. Initially recognised by decree on 31 July 1937 (EU PDO-FR-A0739), it is historically associated with lively aperitif whites.',
            [(1937, 'Recognised as an AOC by decree of 31 July 1937 (EU PDO-FR-A0739)')],
            [EU_BAL],
        ),
        'search': ['Bourgogne aligoté', 'Bourgogne aligote'],
    },
    'fr-bourgogne-mousseux': {
        'year': (1943, 'AOC initially recognised by decree of 16 March 1943.', EU_BMO),
        'history': (
            'Bourgogne mousseux is a regional Burgundy AOC reserved since 1984 for traditional-method red sparkling wines across Yonne, Côte-d’Or, Saône-et-Loire and Rhône. Initially recognised by decree on 16 March 1943 (EU PDO-FR-A0737), it complements white and rosé Crémant de Bourgogne.',
            [(1943, 'Recognised as an AOC by decree of 16 March 1943 (EU PDO-FR-A0737)')],
            [EU_BMO],
        ),
        'search': ['Bourgogne mousseux', 'Bourgogne Mousseux'],
    },
    'fr-bourgogne-passe-tout-grains': {
        'year': (1937, 'AOC initially recognised by decree of 31 July 1937.', EU_BPT),
        'history': (
            'Bourgogne Passe-tout-grains is a regional Burgundy AOC for blended red and rosé wines uniting Pinot Noir and Gamay. Initially recognised by decree on 31 July 1937 (EU PDO-FR-A0738), it is produced across Yonne, Côte-d’Or and Saône-et-Loire.',
            [(1937, 'Recognised as an AOC by decree of 31 July 1937 (EU PDO-FR-A0738)')],
            [EU_BPT],
        ),
        'search': ['Bourgogne Passe-tout-grains', 'Passe-tout-grains', 'Passe Tout Grains'],
    },
    'fr-cote-de-beaune': {
        'year': None,
        'history': (
            'Côte de Beaune is a sub-regional Burgundy AOC covering red and white wines produced on the slopes above the town of Beaune (as well as certain villages that may add Côte de Beaune to their name). Initially recognised by decree on 31 July 1937 (EU PDO-FR-A0592), it centres on Pinot Noir and Chardonnay.',
            [(1937, 'Recognised as an AOC by decree of 31 July 1937 (EU PDO-FR-A0592)')],
            [EU_CDB],
        ),
        'search': ['Côte de Beaune', 'Cote de Beaune'],
    },
    'fr-cote-de-beaune-villages': {
        'year': None,
        'history': (
            'Côte de Beaune-Villages is a red-only Burgundy AOC allowing wines from multiple Côte de Beaune villages to be bottled under a shared designation. Initially recognised by decree on 31 July 1937 (EU PDO-FR-A0401), it is made from Pinot Noir.',
            [(1937, 'Recognised as an AOC by decree of 31 July 1937 (EU PDO-FR-A0401)')],
            [EU_CBV],
        ),
        'search': ['Côte de Beaune-Villages', 'Cote de Beaune Villages'],
    },
    'fr-cote-de-nuits-villages': {
        'year': None,
        'history': (
            'Côte de Nuits-Villages is a Burgundy AOC covering Pinot Noir reds and a small volume of Chardonnay whites from five communes at the northern and southern ends of the Côte de Nuits. Initially recognised by decree on 31 July 1937 (EU PDO-FR-A0409), it highlights lesser-known Côte de Nuits slopes.',
            [(1937, 'Recognised as an AOC by decree of 31 July 1937 (EU PDO-FR-A0409)')],
            [EU_CNV],
        ),
        'search': ['Côte de Nuits-Villages', 'Cote de Nuits Villages'],
    },
    'fr-petit-chablis': {
        'year': None,
        'history': (
            'Petit Chablis is a white-only Burgundy AOC covering the higher plateau parcels surrounding Chablis in the Yonne department on Portlandian limestone. Initially recognised by decree on 5 January 1944 (EU PDO-FR-A0656), it produces crisp, unoaked-style Chardonnay.',
            [(1944, 'Recognised as an AOC by decree of 5 January 1944 (EU PDO-FR-A0656)')],
            [EU_PCH],
        ),
        'search': ['Petit Chablis', 'Petit-Chablis'],
    },
    'fr-saint-bris': {
        'year': None,
        'history': (
            'Saint-Bris is Burgundy’s only AOC dedicated to Sauvignon Blanc (and Sauvignon Gris), set on limestone hills southwest of Chablis in the Yonne department. Initially recognised by decree on 10 January 2003 (EU PDO-FR-A0197), it yields crisp, aromatic dry white wines.',
            [(2003, 'Recognised as an AOC by decree of 10 January 2003 (EU PDO-FR-A0197)')],
            [EU_STB],
        ),
        'search': ['Saint-Bris', 'Saint Bris', 'St Bris'],
    },
    'fr-rose-des-riceys': {
        'year': (1971, 'AOC initially recognised in 1971.', EU_RDR),
        'history': (
            'Rosé des Riceys is a rare still rosé AOC from the commune of Les Riceys on Kimmeridgian limestone slopes in southern Champagne (Aube). Recognised as an AOC in 1971 (EU PDO-FR-A1363), it is made exclusively from Pinot Noir.',
            [(1971, 'Recognised as an AOC (EU PDO-FR-A1363)')],
            [EU_RDR],
        ),
        'search': ['Rosé des Riceys', 'Rose des Riceys', 'Les Riceys'],
    },
    'fr-cremant-du-jura': {
        'year': None,
        'history': (
            'Crémant du Jura is the traditional-method sparkling wine AOC of the Jura region in eastern France. Initially recognised by decree on 9 October 1995 (EU PDO-FR-A0740), it produces white and rosé sparkling wines mainly from Chardonnay, Pinot Noir, Savagnin, Poulsard and Trousseau.',
            [(1995, 'Recognised as an AOC by decree of 9 October 1995 (EU PDO-FR-A0740)')],
            [EU_CDJ],
        ),
        'search': ['Crémant du Jura', 'Cremant du Jura'],
    },
    'fr-roussette-du-bugey': {
        'year': None,
        'history': (
            'Roussette du Bugey is a white-only AOC in the Ain department between Lyon and Geneva (EU PDO-FR-A0588). Produced from the Altesse (Roussette) grape on limestone-marl hillsides, it yields floral, mineral dry whites.',
            [],
            [EU_RDB],
        ),
        'search': ['Roussette du Bugey', 'Roussette Bugey'],
    },
    'fr-seyssel': {
        'year': (1942, 'AOC initially recognised in 1942.', EU_SEY),
        'history': (
            'Seyssel is a white-only AOC straddling the Rhône River in Savoie and Haute-Savoie. Recognised as an AOC in 1942 (EU PDO-FR-A0679), it produces still whites from Altesse (Roussette) and Molette alongside traditional-method sparkling wines.',
            [(1942, 'Recognised as an AOC (EU PDO-FR-A0679)')],
            [EU_SEY],
        ),
        'search': ['Seyssel', 'Seyssel AOC'],
    },
    'fr-coteaux-du-lyonnais': {
        'year': (1984, 'AOC initially recognised by decree of 9 May 1984.', EU_CDL),
        'history': (
            'Coteaux du Lyonnais is an AOC surrounding Lyon on the eastern edge of the Massif Central between Beaujolais and the northern Rhône. Initially recognised by decree on 9 May 1984 (EU PDO-FR-A0202), it produces Gamay reds and rosés plus Chardonnay and Aligoté whites.',
            [(1984, 'Recognised as an AOC by decree of 9 May 1984 (EU PDO-FR-A0202)')],
            [EU_CDL],
        ),
        'search': ['Coteaux du Lyonnais', 'Coteaux-du-Lyonnais'],
    },
    'fr-cote-roannaise': {
        'year': None,
        'history': (
            'Côte Roannaise is an upper-Loire AOC on granite and volcanic slopes west of Roanne in the Loire department. Initially recognised by decree on 14 February 1994 (EU PDO-FR-A0201), it produces fresh, peppery red and rosé wines from Gamay.',
            [(1994, 'Recognised as an AOC by decree of 14 February 1994 (EU PDO-FR-A0201)')],
            [EU_CRO],
        ),
        'search': ['Côte Roannaise', 'Cote Roannaise'],
    },
    'fr-cotes-du-forez': {
        'year': None,
        'history': (
            'Côtes du Forez is an upper-Loire AOC on basalt and granite foothills of the Monts du Forez in the Loire department. Initially recognised by decree on 23 February 2000 (EU PDO-FR-A0172), it produces red and rosé wines from Gamay.',
            [(2000, 'Recognised as an AOC by decree of 23 February 2000 (EU PDO-FR-A0172)')],
            [EU_CDF],
        ),
        'search': ['Côtes du Forez', 'Cotes du Forez'],
    },
    'fr-saint-pourcain': {
        'year': None,
        'history': (
            'Saint-Pourçain is a central-France AOC along the Allier and Sioule rivers in the Allier department (EU PDO-FR-A0586). It produces Gamay–Pinot Noir reds and rosés alongside dry white blends led by Chardonnay and Tressallier.',
            [],
            [EU_STP],
        ),
        'search': ['Saint-Pourçain', 'Saint Pourcain', 'St Pourcain'],
    },
    'fr-chatillon-en-diois': {
        'year': None,
        'history': (
            'Châtillon-en-Diois is an alpine-foothill AOC in the Drôme valley at the southern edge of the Vercors massif (EU PDO-FR-A0177). It produces crisp dry white wines from Chardonnay and Aligoté alongside light red and rosé wines led by Gamay.',
            [],
            [EU_CED],
        ),
        'search': ['Châtillon-en-Diois', 'Chatillon-en-Diois', 'Chatillon en Diois'],
    },
    'fr-coteaux-de-die': {
        'year': None,
        'history': (
            'Coteaux de Die is a still white-only AOC in the Drôme valley surrounding Die, made exclusively from Clairette. Initially recognised by decree on 26 March 1993 (EU PDO-FR-A0397), it shares its limestone-marl hillsides with Clairette de Die.',
            [(1993, 'Recognised as an AOC by decree of 26 March 1993 (EU PDO-FR-A0397)')],
            [EU_CDD],
        ),
        'search': ['Coteaux de Die', 'Coteaux-de-Die'],
    },
    'fr-cremant-de-die': {
        'year': None,
        'history': (
            'Crémant de Die is a dry traditional-method sparkling wine AOC in the Drôme valley around Die. Initially recognised by decree on 26 March 1993 (EU PDO-FR-A0487), it is based primarily on Clairette with Aligoté and Muscat à Petits Grains.',
            [(1993, 'Recognised as an AOC by decree of 26 March 1993 (EU PDO-FR-A0487)')],
            [EU_CRD],
        ),
        'search': ['Crémant de Die', 'Cremant de Die'],
    },
    'fr-duche-d-uzes': {
        'year': (2013, 'AOC homologated by decree n° 2013-647 (JORF 19 July 2013).', EU_DDU),
        'history': (
            'Duché d’Uzès is a southern-France AOC surrounding the historic town of Uzès in the Gard department between the Cévennes and the Rhône. Homologated as an AOC by decree in July 2013 (EU PDO-FR-A1165), it produces Syrah–Grenache reds, dry rosés and Viognier-led whites.',
            [(2013, 'Homologated as an AOC by decree n° 2013-647 (EU PDO-FR-A1165)')],
            [EU_DDU],
        ),
        'search': ["Duché d'Uzès", 'Duche d Uzes', "Duché d’Uzès"],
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
    for rid, x in FR_G48.items():
        e = by['region', rid]
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in x['search']) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


WINE_NOTES = {
    'fr-petit-chablis': 'From the BIVB directory (no publication year given; accessed 2026-12-13).',
}


def wine_notes():
    for rid, add_note in WINE_NOTES.items():
        wp = f'data/wines/{rid}.json'
        w = load(wp)
        old_n = w['producers'].get('note') or ''
        if add_note not in old_n:
            w['producers']['note'] = (old_n + ' ' + add_note).strip()
            (ROOT / wp).write_text(json.dumps(w, ensure_ascii=False, indent=1), 'utf8')


if __name__ == '__main__':
    for rid, x in FR_G48.items():
        apply(rid, x)
    wine_notes()
    search_names()
    print(len(FR_G48), 'regions')
