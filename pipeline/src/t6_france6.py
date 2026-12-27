"""Tier 6, sixth list, group 29 (27 Dec 2026): nine French appellations (509 curated total).

Patrimonio (Corsica); Irouléguy, Gaillac (South-West); Faugères, Terrasses du Larzac (Languedoc);
Quarts de Chaume (Loire); Mercurey, Irancy (Burgundy); Bugey (Alpine / Ain).

Run after t5_south5.py, before build_curated.py. Safe to run again: every value is set, not appended.
All INAO / BO Agri, Légifrance and EU eAmbrosia specifications cited here were read on 27 December 2026.
"""
import json

import batch11_spain_italy as b11
from batch9_usa import ROOT, load

S = lambda url, title, pub, tier='official': {'url': url, 'title': title, 'publisher': pub, 'accessed': '2026-12-27', 'tier': tier}

BOAGRI = lambda doc_id, title: S(
    f'https://info.agriculture.gouv.fr/boagri/document_administratif-{doc_id}/telechargement',
    f'Cahier des charges de l’AOC {title} (in French)',
    'INAO / Ministère de l’Agriculture (BO Agri)'
)
EAMB = lambda code, title: S(
    'https://ec.europa.eu/agriculture/eambrosia/geographical-indications-register/',
    f'{title} ({code}, EU eAmbrosia register)',
    'European Commission, DG AGRI (eAmbrosia)'
)
EAMB_ATT = lambda att_id, code, title: S(
    f'https://ec.europa.eu/geographical-indications-register/eambrosia-public-api/api/v1/attachments/{att_id}',
    f'Cahier des charges {title} ({code}, eAmbrosia attachment {att_id})',
    'INAO / Ministère de l’Agriculture, via European Commission eAmbrosia'
)

CDC_PAT = EAMB_ATT('2088', 'PDO-FR-A0157', 'Patrimonio')
EU_PAT = EAMB('PDO-FR-A0157', 'Patrimonio')

CDC_IRO = BOAGRI('90b99013-a98c-483b-8dd1-07c72e57536b', 'Irouléguy')
EU_IRO = EAMB('PDO-FR-A0708', 'Irouléguy')

CDC_GAI = BOAGRI('b13c44bb-b1f8-4c56-8b41-5fd2d69659cb', 'Gaillac')
EU_GAI = EAMB('PDO-FR-A0502', 'Gaillac')

CDC_FAU = EAMB_ATT('6402', 'PDO-FR-A0996', 'Faugères')
EU_FAU = EAMB('PDO-FR-A0996', 'Faugères')

CDC_TDL = BOAGRI('0b718982-98da-4a75-aad8-fb637d9707b9', 'Terrasses du Larzac')
EU_TDL = EAMB('PDO-FR-02084', 'Terrasses du Larzac')

CDC_QDC = EAMB_ATT('5491', 'PDO-FR-A0829', 'Quarts de Chaume')
EU_QDC = EAMB('PDO-FR-A0829', 'Quarts de Chaume')

CDC_MER = EAMB_ATT('4013', 'PDO-FR-A0404', 'Mercurey')
EU_MER = EAMB('PDO-FR-A0404', 'Mercurey')

CDC_IRA = EAMB_ATT('4603', 'PDO-FR-A0591', 'Irancy')
EU_IRA = EAMB('PDO-FR-A0591', 'Irancy')

LEG_BUG = S(
    'https://www.legifrance.gouv.fr/loda/id/LEGITEXT000024829383/2021-08-20',
    'Décret n° 2009-1275 du 20 octobre 2009 relatif aux appellations d’origine contrôlées « Bugey »',
    'Légifrance / République française'
)
EU_BUG = EAMB('PDO-FR-A0174', 'Bugey')

FRANCE6 = {
    'fr-patrimonio': {
        'year': None,
        'history': (
            'Patrimonio sits in the Nebbio amphitheatre at the base of Cap Corse in northern Corsica, where limestone and clay-schist hillsides face the Gulf of Saint-Florent. Recognised in 1968 as Corsica’s first AOC, it centres on structured Niellucciu reds and rosés alongside dry, floral Vermentinu whites.',
            [(1968, 'Patrimonio AOC recognised by decree of 13 March 1968'),
             (1973, 'Registered as an EU Protected Designation of Origin (PDO-FR-A0157)')],
            [CDC_PAT, EU_PAT],
        ),
        'search': ['Patrimonio', 'Patrimonio AOC', 'Corse Patrimonio'],
    },
    'fr-irouleguy': {
        'year': (1970, 'AOC initially recognised by decree of 29 October 1970 (cahier des charges, chapter I)', CDC_IRO),
        'history': (
            'Irouléguy is the wine appellation of the French Basque Country in Pyrénées-Atlantiques, planted on steep terraced slopes around Saint-Étienne-de-Baïgorry and Saint-Jean-Pied-de-Port at the foot of the Pyrenees. Recognised in 1970, it produces structured Tannat and Cabernet Franc reds, dry rosés, and crisp Gros Manseng, Petit Manseng and Courbu whites.',
            [(1970, 'Irouléguy AOC recognised by decree of 29 October 1970'),
             (1973, 'Registered as an EU Protected Designation of Origin (PDO-FR-A0708)'),
             (2024, 'Updated cahier des charges approved by order of 27 February 2024')],
            [CDC_IRO, EU_IRO],
        ),
        'search': ['Irouleguy', 'Irouléguy', 'Irouleguy AOC'],
    },
    'fr-gaillac': {
        'year': (1938, 'AOC initially recognised by decrees of 21 March 1938 (white) and 23 October 1970 (red and rosé)', CDC_GAI),
        'history': (
            'Gaillac lies along the Tarn valley north-east of Toulouse, one of France’s oldest documented vineyard areas with Roman-era roots and medieval Benedictine abbey links. Recognised in 1938 for whites and 1970 for reds and rosés, it preserves local grapes—Mauzac, Len de l’El, Braucol (Fer Servadou) and Duras—across dry, sweet, late-harvest and ancestral-method sparkling wines.',
            [(1938, 'Gaillac AOC recognised for white wines by decree of 21 March 1938'),
             (1970, 'Gaillac AOC extended to red and rosé wines by decree of 23 October 1970'),
             (2025, 'Updated cahier des charges approved by order of 5 September 2025')],
            [CDC_GAI, EU_GAI],
        ),
        'search': ['Gaillac', 'Gaillac AOC', 'Gaillac Methode Ancestrale'],
    },
    'fr-faugeres': {
        'year': None,
        'history': (
            'Faugères occupies seven communes on the southern foothills of the Montagne Noire north of Béziers in Languedoc, distinguished by a homogeneous bedrock of fractured Paleozoic schist. Recognised as an AOC in 1982, its dry-farmed hillside vineyards produce supple, spice-and-liquorice-scented Grenache, Syrah, Mourvèdre and Carignan reds alongside rosés and whites.',
            [(1982, 'Faugères AOC recognised by decree of 5 May 1982'),
             (1986, 'EU Protected Designation of Origin protection recorded (PDO-FR-A0996)')],
            [CDC_FAU, EU_FAU],
        ),
        'search': ['Faugeres', 'Faugères', 'Faugeres AOC'],
    },
    'fr-terrasses-du-larzac': {
        'year': (2014, 'Recognised as an autonomous AOC by Décret n° 2014-1200 of 17 October 2014', CDC_TDL),
        'history': (
            'Terrasses du Larzac spans 32 Hérault communes at the foot of the limestone Larzac plateau north-west of Montpellier, where cool night air descending from the causse slows ripening and preserves freshness. Elevated from a Languedoc sub-denomination to a standalone AOC in 2014 for blended reds, its 2026 specification added blended white wines.',
            [(2014, 'Terrasses du Larzac recognised as a standalone AOC (Décret n° 2014-1200, 17 October 2014)'),
             (2026, 'Updated cahier des charges approved by order of 3 November 2026 adding white wines')],
            [CDC_TDL, EU_TDL],
        ),
        'search': ['Terrasses du Larzac', 'Larzac', 'Terrasses-du-Larzac'],
    },
    'fr-quarts-de-chaume': {
        'year': None,
        'history': (
            'Quarts de Chaume is a tiny, south-facing hillside enclave of about 40 hectares in Rochefort-sur-Loire above the Layon river in Anjou, historically named after the lord’s fourth share (le quart) of the best harvest. Recognised in 1954 and granted Grand Cru status in 2011, it produces botrytised sweet Chenin Blanc harvested strictly by successive hand passes.',
            [(1954, 'Quarts de Chaume AOC recognised by decree of 10 August 1954'),
             (1973, 'Registered as an EU Protected Designation of Origin (PDO-FR-A0829)'),
             (2011, 'Grand Cru status recognised in the Loire Valley')],
            [CDC_QDC, EU_QDC],
        ),
        'search': ['Quarts de Chaume', 'Quarts-de-Chaume', 'Quarts de Chaume Grand Cru'],
    },
    'fr-mercurey': {
        'year': None,
        'history': (
            'Mercurey is the largest and most established village appellation of Burgundy’s Côte Chalonnaise, centred on the communes of Mercurey and Saint-Martin-sous-Montaigu on Jurassic limestone and marl hills. Recognised in 1936, it includes 32 Premier Cru climats producing predominantly structured Pinot Noir reds alongside rich Chardonnay whites.',
            [(1936, 'Mercurey AOC recognised by decree of 11 September 1936'),
             (1973, 'Registered as an EU Protected Designation of Origin (PDO-FR-A0404)')],
            [CDC_MER, EU_MER],
        ),
        'search': ['Mercurey', 'Mercurey AOC', 'Mercurey Premier Cru'],
    },
    'fr-irancy': {
        'year': None,
        'history': (
            'Irancy sits in a sheltered, south-facing amphitheatre of Kimmeridgian limestone and marl slopes south-west of Chablis in the Yonne department of northern Burgundy. Recognised as a village-level red-only AOC in 1999, it makes brisk, cherry-scented Pinot Noir that may include up to 10% of the historic local red variety César.',
            [(1999, 'Irancy AOC recognised as a village appellation by decree of 26 February 1999'),
             (2000, 'EU Protected Designation of Origin protection recorded (PDO-FR-A0591)')],
            [CDC_IRA, EU_IRA],
        ),
        'search': ['Irancy', 'Irancy AOC', 'Irancy Bourgogne'],
    },
    'fr-bugey': {
        'year': (2009, 'AOC recognised by Décret n° 2009-1275 of 20 October 2009 (previously VDQS)', LEG_BUG),
        'history': (
            'Bugey occupies scattered limestone and glacial-moraine hillsides in the Ain department between Lyon, the Jura and Savoie. Promoted from VDQS to AOC in 2009, it produces crisp Jacquère and Chardonnay whites, Gamay, Pinot Noir and Mondeuse reds, and its signature Cerdon—a low-alcohol, naturally off-dry sparkling rosé made by the ancestral method.',
            [(1958, 'Vins du Bugey recognised as VDQS'),
             (2009, 'Bugey promoted to AOC by Décret n° 2009-1275 of 20 October 2009')],
            [LEG_BUG, EU_BUG],
        ),
        'search': ['Bugey', 'Bugey AOC', 'Bugey Cerdon', 'Cerdon'],
    },
}

SHORT = {
    'fr-irouleguy': 'Selection of Irouléguy estates from the checked official directory.',
    'fr-gaillac': 'Selection of Gaillac estates from the checked 2019 official directory.',
    'fr-faugeres': 'Selection of Faugères estates from the checked official directory.',
    'fr-terrasses-du-larzac': 'Selection of Terrasses du Larzac estates from the checked official directory.',
    'fr-mercurey': 'Selection of Mercurey estates from the checked official directory.',
    'fr-irancy': 'Selection of Irancy estates from the checked official directory.',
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
    for rid, note in SHORT.items():
        p = ROOT / f'data/wines/{rid}.json'
        if not p.exists():
            continue
        w = json.loads(p.read_text('utf8'))
        if isinstance(w.get('producers'), dict):
            w['producers']['selection_note'] = note
            p.write_text(json.dumps(w, ensure_ascii=False, separators=(',', ':')), 'utf8')


def search_names():
    s = load('data/web/search.json')
    by = {(e['k'], e['id']): e for e in s}
    for rid, x in FRANCE6.items():
        e = by['region', rid]
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in x['search']) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for rid, x in FRANCE6.items():
        apply(rid, x)
    wines_and_producers()
    search_names()
    print(len(FRANCE6), 'regions')
