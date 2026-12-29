"""Tier 13, France DGC Pack 23 (Côtes du Rhône Villages), group 124 (28 Dec 2026): 20 mapped village DGCs (2,696 curated total).

Parent: fr-cotes-du-rhone-villages. All 20 repo children are named village DGCs (dénominations géographiques
complémentaires, NOT premier cru climats). Official 2026 cahier lists 21 DGCs: Visan (white/red/rosé, commune Visan,
Vaucluse) has no repo region file and is held for a separate creation group. Laudun is no longer a DGC (own AOC
fr-laudun already curated; removed by EU amendment PDO-FR-A0664-AM08).
Run after t13_fr19_g123.py, before build_curated.py. Safe to run again: every value is set, not appended.
All INAO / BO Agri / EUR-Lex records cited here were read on 28 December 2026.
"""
import json

import batch11_spain_italy as b11
from batch9_usa import ROOT, load

ACC = "2026-12-28"
S = lambda u, t, p, tier="official": {"url": u, "title": t, "publisher": p, "accessed": ACC, "tier": tier}

CDC_CDRV = S(
    "https://info.agriculture.gouv.fr/boagri/document_administratif-74366017-ee33-4789-9d4b-725123bcefc2/telechargement",
    "Cahier des charges de l’AOC Côtes du Rhône Villages (homologué par arrêté du 27 novembre 2026, JORF 2 décembre 2026, BO Agri 10 décembre 2026)",
    "Ministère de l’Agriculture / INAO, Bulletin officiel (BO Agri)",
)
EU_CDRV_AM08 = S(
    "https://eur-lex.europa.eu/legal-content/FR/TXT/PDF/?uri=OJ:C_202503215",
    "EU Official Journal (19 March 2025): Standard amendment PDO-FR-A0664-AM08 Côtes du Rhône Villages (removal of Laudun DGC)",
    "European Commission, EUR-Lex",
)

# (region_id, dgc_name, name_local, has_rose_bool, communes_cahier_IV1b)
DGCS = [
    ('fr-cotes-du-rhone-villages-chusclan', 'Chusclan', 'Côtes du Rhône Villages Chusclan', True, 'Bagnols-sur-Cèze, Chusclan, Codolet, Orsan, and Saint-Étienne-des-Sorts (Gard)'),
    ('fr-cotes-du-rhone-villages-gadagne', 'Gadagne', 'Côtes du Rhône Villages Gadagne', False, 'Caumont-sur-Durance, Châteauneuf-de-Gadagne, Morières-lès-Avignon, Saint-Saturnin-lès-Avignon, and Vedène (Vaucluse)'),
    ('fr-cotes-du-rhone-villages-massif-d-uchaux', "Massif d'Uchaux", "Côtes du Rhône Villages Massif d'Uchaux", False, 'Lagarde-Paréol, Mondragon, Piolenc, Sérignan-du-Comtat (part), and Uchaux (Vaucluse)'),
    ('fr-cotes-du-rhone-villages-nyons', 'Nyons', 'Côtes du Rhône Villages Nyons', False, 'Mirabel-aux-Baronnies, Nyons, Piégon, and Venterol (Drôme)'),
    ('fr-cotes-du-rhone-villages-plan-de-dieu', 'Plan de Dieu', 'Côtes du Rhône Villages Plan de Dieu', False, 'Camaret-sur-Aigues, Jonquières, Travaillan (part), and Violès (Vaucluse)'),
    ('fr-cotes-du-rhone-villages-puymeras', 'Puyméras', 'Côtes du Rhône Villages Puyméras', False, 'Mérindol-les-Oliviers and Mollans-sur-Ouvèze (Drôme); Faucon, Puyméras, and Saint-Romain-en-Viennois (Vaucluse)'),
    ('fr-cotes-du-rhone-villages-roaix', 'Roaix', 'Côtes du Rhône Villages Roaix', True, 'Roaix (Vaucluse)'),
    ('fr-cotes-du-rhone-villages-rochegude', 'Rochegude', 'Côtes du Rhône Villages Rochegude', True, 'Rochegude (Drôme)'),
    ('fr-cotes-du-rhone-villages-rousset-les-vignes', 'Rousset-les-Vignes', 'Côtes du Rhône Villages Rousset-les-Vignes', True, 'Rousset-les-Vignes (Drôme)'),
    ('fr-cotes-du-rhone-villages-sablet', 'Sablet', 'Côtes du Rhône Villages Sablet', True, 'Sablet (Vaucluse)'),
    ('fr-cotes-du-rhone-villages-saint-andeol', 'Saint-Andéol', 'Côtes du Rhône Villages Saint-Andéol', False, "Bourg-Saint-Andéol, Saint-Just-d'Ardèche, Saint-Marcel-d'Ardèche, and Saint-Martin-d'Ardèche (Ardèche)"),
    ('fr-cotes-du-rhone-villages-saint-gervais', 'Saint-Gervais', 'Côtes du Rhône Villages Saint-Gervais', True, 'Saint-Gervais (Gard)'),
    ('fr-cotes-du-rhone-villages-saint-maurice', 'Saint-Maurice', 'Côtes du Rhône Villages Saint-Maurice', True, 'Saint-Maurice-sur-Eygues (Drôme)'),
    ('fr-cotes-du-rhone-villages-saint-pantaleon-les-vignes', 'Saint-Pantaléon-les-Vignes', 'Côtes du Rhône Villages Saint-Pantaléon-les-Vignes', True, 'Saint-Pantaléon-les-Vignes (Drôme)'),
    ('fr-cotes-du-rhone-villages-sainte-cecile', 'Sainte-Cécile', 'Côtes du Rhône Villages Sainte-Cécile', False, 'Suze-la-Rousse (part) and Tulette (part) (Drôme); Sainte-Cécile-les-Vignes, Sérignan-du-Comtat (part), and Travaillan (part) (Vaucluse)'),
    ('fr-cotes-du-rhone-villages-seguret', 'Séguret', 'Côtes du Rhône Villages Séguret', True, 'Séguret (Vaucluse)'),
    ('fr-cotes-du-rhone-villages-signargues', 'Signargues', 'Côtes du Rhône Villages Signargues', False, 'Domazan, Estézargues, Rochefort-du-Gard, and Saze (Gard)'),
    ('fr-cotes-du-rhone-villages-suze-la-rousse', 'Suze-la-Rousse', 'Côtes du Rhône Villages Suze-la-Rousse', False, 'Bollène (Vaucluse); Bouchet, Suze-la-Rousse (part), and Tulette (part) (Drôme)'),
    ('fr-cotes-du-rhone-villages-vaison-la-romaine', 'Vaison-la-Romaine', 'Côtes du Rhône Villages Vaison-la-Romaine', False, 'Buisson, Saint-Marcellin-lès-Vaison, Saint-Roman-de-Malegarde, Vaison-la-Romaine, and Villedieu (Vaucluse)'),
    ('fr-cotes-du-rhone-villages-valreas', 'Valréas', 'Côtes du Rhône Villages Valréas', True, 'Valréas (Vaucluse)'),
]


def apply_dgc(rid, dgc, local_name, has_rose, communes):
    p = f'data/regions/{rid}.json'
    d = load(p)
    d['classification']['year_created'] = {
        'value': None,
        'note': (
            'AOC Côtes du Rhône Villages initially recognised by decree of 2 November 1966; current cahier des '
            'charges homologated by arrêté of 27 November 2026 (JORF 2 December 2026, BO Agri 10 December 2026; '
            '21 named village DGCs, extending still white wine to all 21 DGCs). Individual DGC recognition date '
            'is not stated separately in the checked documents.'
        ),
    }
    if has_rose:
        colour_lead = 'Still white, red, and rosé (2026 cahier III.2).'
    else:
        colour_lead = 'Still white and red only, no rosé (2026 cahier III.3; white newly extended to this DGC in November 2026).'
    d['grapes']['note'] = (
        f'{colour_lead} Reds{" and rosés" if has_rose else ""}: Grenache N, Mourvèdre N, and Syrah N principal '
        '(≥80% of planting; red blend ≥2 varieties incl. Grenache with principal ≥66%'
        + ('; rosé blend ≥2 varieties' if has_rose else '')
        + '), with southern Rhône accessory varieties (white grapes ≤10% of planting) and VIFA (Carignan blanc, '
        'Floréal, Vidoc) under convention. Whites: Bourboulenc B, Clairette B, Grenache blanc B, Marsanne B, '
        'Roussanne B, and Viognier B principal (≥60% of planting; majority in blend), with Clairette rose, '
        'Grenache gris, Piquepoul blanc, Ugni blanc, and Vermentino B accessory plus VIFA (Carignan blanc, '
        'Floréal) under convention (arrêté of 27 November 2026, cahier V & IX).'
    )
    d['grapes']['sources'] = [CDC_CDRV]
    d['history'] = {
        'text': (
            f'{local_name} is one of 21 named village geographical designations (dénomination géographique '
            f'complémentaire, not a premier cru) within AOC Côtes du Rhône Villages, covering {communes}. '
            'AOC Côtes du Rhône Villages was initially recognised by decree of 2 November 1966 (following '
            'AOC Côtes du Rhône in 1937); the current cahier des charges was homologated by arrêté of '
            f'27 November 2026 (JORF 2 December 2026, BO Agri 10 December 2026). {colour_lead}'
        ),
        'key_dates': [
            {'year': 1937, 'event': 'Parent regional AOC Côtes du Rhône recognised'},
            {'year': 1966, 'event': 'AOC Côtes du Rhône Villages initially recognised (decree of 2 November 1966)'},
            {'year': 2025, 'event': 'Laudun removed as DGC upon standalone AOC recognition (EU amendment PDO-FR-A0664-AM08, 19 March 2025)'},
            {'year': 2026, 'event': 'Updated cahier des charges homologated, extending white wine to all 21 DGCs (arrêté of 27 November 2026, JORF 2 December 2026)'},
        ],
        'sources': [CDC_CDRV, EU_CDRV_AM08],
    }
    d['completeness']['missing'] = [
        m for m in d['completeness']['missing'] if m in ('boundary', 'hierarchy')
    ] + ['sommelier layer', 'soil units from an official soil map']
    (ROOT / p).write_text(json.dumps(d, ensure_ascii=False, indent=1), 'utf8')


def search_names():
    s = load('data/web/search.json')
    by = {(e['k'], e['id']): e for e in s}
    for rid, dgc, local_name, _hr, _comm in DGCS:
        e = by['region', rid]
        cands = [
            local_name,
            f'Côtes du Rhône {dgc}',
            dgc,
        ]
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in cands) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for rid, dgc, local_name, has_rose, communes in DGCS:
        apply_dgc(rid, dgc, local_name, has_rose, communes)
    search_names()
    print(len(DGCS), 'regions')
