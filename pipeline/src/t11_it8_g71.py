"""Tier 11, eleventh list (Italy 413), group 71 (27 Dec 2026): Italy VIII — eighth 25 of 413 remaining Italian PDOs/PGIs (1,297 curated total — Eleventh List 8/17).

Run after t11_it7_g70.py, before build_curated.py. Safe to run again: every value is set, not appended.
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

EU_GALA = EAMB('PDO-IT-A0548', 'Galatina')
EU_GALL = EAMB('PDO-IT-A0250', 'Galluccio')
EU_GAMB = EAMB('PDO-IT-A0469', 'Gambellara')
EU_GCMN = EAMB('PDO-IT-A1070', 'Garda Colli Mantovani')
EU_GENA = EAMB('PDO-IT-A0751', 'Genazzano')
EU_GCOL = EAMB('PDO-IT-A0549', 'Gioia del Colle')
EU_GCGL = EAMB('PDO-IT-A1122', 'Girò di Cagliari')
EU_GSEN = EAMB('PDO-IT-A1400', 'Grance Senesi')
EU_GRAV = EAMB('PDO-IT-A0550', 'Gravina')
EU_GAST = EAMB('PDO-IT-A1186', "Grignolino d'Asti")
EU_GMCA = EAMB('PDO-IT-A1187', 'Grignolino del Monferrato Casalese')
EU_GROC = EAMB('PDO-IT-A0528', 'Grottino di Roccanova')
EU_GUTT = EAMB('PDO-IT-A0327', 'Gutturnio')
EU_TSAN = EAMB('PDO-IT-A0432', 'I Terreni di Sanseverino')
EU_IRPI = EAMB('PDO-IT-A0279', 'Irpinia')
EU_ISCH = EAMB('PDO-IT-A0251', 'Ischia')
EU_INUR = EAMB('PGI-IT-A1140', 'Isola dei Nuraghi')
EU_LMOR = EAMB('PDO-IT-A0431', 'Lacrima di Morro')
EU_LCAL = EAMB('PDO-IT-A0294', 'Lago di Caldaro')
EU_LCOR = EAMB('PDO-IT-A0844', 'Lago di Corbara')
EU_LGCA = EAMB('PDO-IT-A0337', 'Lambrusco Grasparossa di Castelvetro')
EU_LMAN = EAMB('PDO-IT-A1073', 'Lambrusco Mantovano')
EU_LSSC = EAMB('PDO-IT-A0342', 'Lambrusco Salamino di Santa Croce')
EU_LAME = EAMB('PDO-IT-A0618', 'Lamezia')
EU_LAZI = EAMB('PGI-IT-A0771', 'Lazio')

G71 = {
    'it-galatina': {
        'year': None,
        'history': (
            'Galatina is a Salento DOC in Lecce Province, Puglia (EU PDO-IT-A0548). Its specification covers dry Chardonnay whites, velvety rosés and Negroamaro reds including a two-year Riserva.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0548)')],
            [EU_GALA]
        ),
        'search': ['Galatina', 'Galatina DOC'],
    },
    'it-galluccio': {
        'year': None,
        'history': (
            'Galluccio is a northern Campania DOC on the volcanic Roccamonfina slopes in Caserta Province (EU PDO-IT-A0250). It pairs dry Falanghina whites with Aglianico rosés and reds, including a two-year Riserva.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0250)')],
            [EU_GALL]
        ),
        'search': ['Galluccio', 'Galluccio DOC'],
    },
    'it-gambellara': {
        'year': None,
        'history': (
            'Gambellara is a volcanic-hill white-wine DOC in Vicenza Province, Veneto (EU PDO-IT-A0469). Built on Garganega, it covers dry and off-dry still whites, spumante and wood-aged Classico Vin Santo.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0469)')],
            [EU_GAMB]
        ),
        'search': ['Gambellara', 'Gambellara DOC'],
    },
    'it-garda-colli-mantovani': {
        'year': None,
        'history': (
            'Garda Colli Mantovani is a Lombardy DOC on the morainic hills south of Lake Garda in Mantua Province (EU PDO-IT-A1070). It spans dry whites, Chiaretto rosé, dry reds, Superiore, late-harvest and passito styles.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A1070)')],
            [EU_GCMN]
        ),
        'search': ['Garda Colli Mantovani', 'Garda Colli Mantovani DOC'],
    },
    'it-genazzano': {
        'year': None,
        'history': (
            'Genazzano is a Lazio DOC in the hills southeast of Rome (EU PDO-IT-A0751). It pairs fresh Malvasia di Candia whites with fruity, lively Ciliegiolo reds.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0751)')],
            [EU_GENA]
        ),
        'search': ['Genazzano', 'Genazzano DOC'],
    },
    'it-gioia-del-colle': {
        'year': None,
        'history': (
            'Gioia del Colle is a Murgia-plateau DOC in Bari Province, Puglia (EU PDO-IT-A0549). Known for Primitivo reds alongside dry blends, it also covers sweet and fortified Aleatico wines.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0549)')],
            [EU_GCOL]
        ),
        'search': ['Gioia del Colle', 'Gioia del Colle DOC', 'Gioia del Colle Primitivo'],
    },
    'it-giro-di-cagliari': {
        'year': None,
        'history': (
            'Girò di Cagliari is a southern Sardinian DOC dedicated to the Girò grape across Cagliari and Oristano provinces (EU PDO-IT-A1122). It produces dry to sweet still reds and fortified liquoroso wines, including a two-year Riserva.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A1122)')],
            [EU_GCGL]
        ),
        'search': ['Girò di Cagliari', 'Giro di Cagliari', 'Girò di Cagliari DOC'],
    },
    'it-grance-senesi': {
        'year': None,
        'history': (
            'Grance Senesi is a Tuscan DOC in the hills south of Siena (EU PDO-IT-A1400). It produces Sangiovese-led dry reds and Riserva, dry whites, plus sweet passito and late-harvest wines.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A1400)')],
            [EU_GSEN]
        ),
        'search': ['Grance Senesi', 'Grance Senesi DOC'],
    },
    'it-gravina': {
        'year': None,
        'history': (
            'Gravina is a western Bari-province DOC on the Murgia border with Basilicata, Puglia (EU PDO-IT-A0550). Its range spans dry or medium-sweet whites, rosé, dry reds, spumante and golden passito.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0550)')],
            [EU_GRAV]
        ),
        'search': ['Gravina', 'Gravina DOC'],
    },
    'it-grignolino-d-asti': {
        'year': None,
        'history': (
            'Grignolino d’Asti is a Piedmontese red-wine DOC across Asti Province based on Grignolino with up to 10% Freisa (EU PDO-IT-A1186). It yields pale ruby-to-orange dry reds with light tannin and a bitterish finish.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A1186)')],
            [EU_GAST]
        ),
        'search': ["Grignolino d'Asti", 'Grignolino d’Asti', "Grignolino d'Asti DOC"],
    },
    'it-grignolino-del-monferrato-casalese': {
        'year': None,
        'history': (
            'Grignolino del Monferrato Casalese is an Alessandria-province Piedmontese DOC built on Grignolino with Freisa (EU PDO-IT-A1187). Alongside dry ruby-orange reds, it includes a 30-month Riserva and a traditional-method rosato spumante.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A1187)')],
            [EU_GMCA]
        ),
        'search': ['Grignolino del Monferrato Casalese', 'Grignolino del Monferrato Casalese DOC'],
    },
    'it-grottino-di-roccanova': {
        'year': None,
        'history': (
            'Grottino di Roccanova is a Basilicata DOC in the Val d’Agri hills of Potenza Province (EU PDO-IT-A0528). It covers dry whites, rosés and reds, including a Riserva matured 36 months in sandstone caves.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0528)')],
            [EU_GROC]
        ),
        'search': ['Grottino di Roccanova', 'Grottino di Roccanova DOC'],
    },
    'it-gutturnio': {
        'year': None,
        'history': (
            'Gutturnio is an Emilia-Romagna red-wine DOC in the Colli Piacentini of Piacenza Province (EU PDO-IT-A0327). Blended from Barbera and Croatina, it spans lively frizzante, dry still Superiore and a 24-month Riserva.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0327)')],
            [EU_GUTT]
        ),
        'search': ['Gutturnio', 'Gutturnio DOC'],
    },
    'it-i-terreni-di-sanseverino': {
        'year': None,
        'history': (
            'I Terreni di Sanseverino is a Marche red-wine DOC around San Severino Marche in Macerata Province (EU PDO-IT-A0432). Built on Vernaccia Nera and Montepulciano (Moro), all wines including passito age at least 18 months.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0432)')],
            [EU_TSAN]
        ),
        'search': ['I Terreni di Sanseverino', 'Terreni di Sanseverino', 'I Terreni di Sanseverino DOC'],
    },
    'it-irpinia': {
        'year': None,
        'history': (
            'Irpinia is a broad Avellino-province DOC in inland Campania (EU PDO-IT-A0279). It covers varietal whites, rosés, Aglianico reds (including the Campi Taurasini subzone), spumanti, passiti and Aglianico liquoroso.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0279)')],
            [EU_IRPI]
        ),
        'search': ['Irpinia', 'Irpinia DOC', 'Irpinia Campi Taurasini'],
    },
    'it-ischia': {
        'year': None,
        'history': (
            'Ischia is a Campania volcanic-island DOC covering the Island of Ischia in Naples Province (EU PDO-IT-A0251). Built on Biancolella, Forastera and Piedirosso, it spans dry whites and reds, spumante and Piedirosso passito.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0251)')],
            [EU_ISCH]
        ),
        'search': ['Ischia', 'Ischia DOC'],
    },
    'it-isola-dei-nuraghi': {
        'year': None,
        'history': (
            'Isola dei Nuraghi is the island-wide Sardinian IGT covering all of Sardinia (EU PGI-IT-A1140). Its specification spans dry-to-sweet whites, rosés and reds, plus frizzante, spumante, late-harvest and passito wines.',
            [('EU PGI', 'Italian IGT registered on EU eAmbrosia (PGI-IT-A1140)')],
            [EU_INUR]
        ),
        'search': ['Isola dei Nuraghi', 'Isola dei Nuraghi IGT'],
    },
    'it-lacrima-di-morro': {
        'year': None,
        'history': (
            'Lacrima di Morro (also Lacrima di Morro d’Alba) is a Marche red-wine DOC around Morro d’Alba in Ancona Province (EU PDO-IT-A0431). Dedicated to the aromatic Lacrima grape, it covers dry reds, Superiore and sweet passito.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0431)')],
            [EU_LMOR]
        ),
        'search': ['Lacrima di Morro', "Lacrima di Morro d'Alba", 'Lacrima di Morro d’Alba', 'Lacrima di Morro DOC'],
    },
    'it-lago-di-caldaro': {
        'year': None,
        'history': (
            'Lago di Caldaro (also Kalterersee, Caldaro or Kalterer) is an Alto Adige–Trentino red-wine DOC around Lake Caldaro (EU PDO-IT-A0294). Made from Schiava varieties, it includes Classico, Superiore and Scelto (Auslese) tiers.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0294)')],
            [EU_LCAL]
        ),
        'search': ['Lago di Caldaro', 'Kalterersee', 'Caldaro DOC', 'Kalterersee DOC'],
    },
    'it-lago-di-corbara': {
        'year': None,
        'history': (
            'Lago di Corbara is an Umbrian DOC on the hills above Lake Corbara in Terni Province (EU PDO-IT-A0844). It produces dry reds and Riservas alongside dry-to-off-dry whites, late-harvest and passito wines.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0844)')],
            [EU_LCOR]
        ),
        'search': ['Lago di Corbara', 'Lago di Corbara DOC'],
    },
    'it-lambrusco-grasparossa-di-castelvetro': {
        'year': None,
        'history': (
            'Lambrusco Grasparossa di Castelvetro is an Emilia-Romagna sparkling-wine DOC in southern Modena Province (EU PDO-IT-A0337). Built on Lambrusco Grasparossa, it covers dry-to-sweet frizzante and spumante reds and rosés.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0337)')],
            [EU_LGCA]
        ),
        'search': ['Lambrusco Grasparossa di Castelvetro', 'Lambrusco Grasparossa DOC', 'Castelvetro DOC'],
    },
    'it-lambrusco-mantovano': {
        'year': None,
        'history': (
            'Lambrusco Mantovano is a Lombardy frizzante-wine DOC in Mantua Province (EU PDO-IT-A1073). Built on Lambrusco Viadanese, Maestri, Marani and Salamino, it covers dry and medium-sweet reds and rosés across two subzones.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A1073)')],
            [EU_LMAN]
        ),
        'search': ['Lambrusco Mantovano', 'Lambrusco Mantovano DOC'],
    },
    'it-lambrusco-salamino-di-santa-croce': {
        'year': None,
        'history': (
            'Lambrusco Salamino di Santa Croce is an Emilia-Romagna sparkling-wine DOC in northern Modena Province (EU PDO-IT-A0342). Based on Lambrusco Salamino, it produces fragrant dry-to-sweet frizzante and spumante reds and rosés.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0342)')],
            [EU_LSSC]
        ),
        'search': ['Lambrusco Salamino di Santa Croce', 'Lambrusco Salamino DOC'],
    },
    'it-lamezia': {
        'year': None,
        'history': (
            'Lamezia is a Calabrian DOC on the hills and plain around Lamezia Terme in Catanzaro Province (EU PDO-IT-A0618). It spans dry whites, Gaglioppo and Greco Nero reds (18-month Riserva), sweet passito and traditional-method spumante.',
            [('EU PDO', 'Italian DOC registered on EU eAmbrosia (PDO-IT-A0618)')],
            [EU_LAME]
        ),
        'search': ['Lamezia', 'Lamezia DOC'],
    },
    'it-lazio': {
        'year': None,
        'history': (
            'Lazio is the region-wide IGT covering all five provinces of Lazio in central Italy (EU PGI-IT-A0771). It spans dry whites, reds and cerasuolo rosés plus late-harvest and sweet passito wines.',
            [('EU PGI', 'Italian IGT registered on EU eAmbrosia (PGI-IT-A0771)')],
            [EU_LAZI]
        ),
        'search': ['Lazio', 'Lazio IGT'],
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
    for rid, x in G71.items():
        e = by['region', rid]
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in x['search']) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for rid, x in G71.items():
        apply(rid, x)
    search_names()
    print(len(G71), 'regions')
