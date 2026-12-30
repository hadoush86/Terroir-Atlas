"""Tier 13, France DGC Pack 38 (Languedoc), group 139 (29 Dec 2026): 7 mapped named DGCs (2,874 curated total).

Parent: fr-languedoc. Curates all 7 mapped named DGCs from the 11 August 2026 cahier (BO Agri 20 Aug 2026,
AGRT2607507A): 2 red & rosé (Cabrières, Saint-Saturnin) and 5 red-only (La Méjanelle, Quatourze,
Saint-Christol, Saint-Drézéry, Saint-Georges-d'Orques).
Excluded non-DGC colour-subset entries (2): fr-languedoc-blanc, fr-languedoc-rouge-et-rose.
Missing official entries flagged repo-wide: 2 official 2026 Languedoc DGCs (Pézenas, Sommières — both red only)
and Montpeyroux (separate AOC since 11 Aug 2026, AGRT2607509A).
Note: skips bare alias 'cabrieres' on fr-languedoc-cabrieres to disambiguate from fr-clairette-du-languedoc-cabrieres.
Run after t13_fr34_g138.py, before build_curated.py. Safe to run again: every value is set, not appended.
All BO Agri records cited here were read on 28 December 2026.
"""
import json

import batch11_spain_italy as b11
from batch9_usa import ROOT, load

ACC = "2026-12-28"
S = lambda u, t, p, tier="official": {"url": u, "title": t, "publisher": p, "accessed": ACC, "tier": tier}

CDC_LNG = S(
    "https://info.agriculture.gouv.fr/boagri/document_administratif-ec0fa131-4766-401d-9f09-aa0f942d6504/telechargement",
    "Cahier des charges de l’AOC « Languedoc » (arrêté du 11 août 2026, JORF 15 août 2026, BO Agri 20 août 2026, AGRT2607507A)",
    "Ministère de l’Agriculture (BO Agri) / INAO",
)
BO_LNG_2026 = S(
    "https://info.agriculture.gouv.fr/boagri/historique/26-08-1014",
    "BO Agri sommaire 13–20 août 2026 — Cahiers des charges AOC « Languedoc » (AGRT2607507A) et « Montpeyroux » (AGRT2607509A)",
    "Ministère de l’Agriculture (BO Agri)",
)

# Dicts per DGC for exact per-DGC rules from 2026 cahier
DGCS = [
    {
        'id': 'fr-languedoc-cabrieres',
        'dgc': 'Cabrières',
        'local': 'Languedoc Cabrières',
        'red_and_rose': True,
        'permitted': ['garnacha-tinta', 'syrah', 'cinsaut', 'carignan-noir', 'monastrell', 'graciano',
                      'bourboulenc', 'clairette-blanche', 'garnacha-blanca', 'marsanne', 'roussanne', 'terret-blanc', 'vermentino', 'viognier'],
        'grape_short': 'Grenache, Syrah, Cinsaut',
        'grapes_txt': (
            'Red: Grenache and Syrah principal; Carignan, Cinsaut, Morrastel and Mourvèdre accessories. '
            'Rosé: Cinsaut and Grenache principal; accessories Carignan, Morrastel, Mourvèdre and Syrah, and the whites Bourboulenc, '
            'Clairette, Grenache Blanc, Marsanne, Roussanne, Terret Blanc, Vermentino and Viognier (cahier V).'
        ),
        'communes': 'Cabrières (Hérault).',
        'ripeness': 'Red 207 g/l (12.5% potential); rosé 202 g/l (12.0%) (VII).',
        'yields': 'Red 42 hl/ha (ceiling 50); rosé 46 hl/ha (ceiling 50) (VIII).',
        'elevage': 'Red élevage until 15 May N+1, consumer release 1 June N+1; rosé release per art. D. 645-17 (IX) — ageing before sale, not Keeps for.',
        'character': 'Schist cirque; pastel fruity and floral rosés (Cinsaut always present), deep reds with silky tannins and grilled/mineral notes (cahier X).',
        'extra': 'Distinct from Clairette du Languedoc Cabrières (different AOC, white/liqueur). Remains a Languedoc DGC in the 11 August 2026 cahier.',
        'try': [
            {'id': 'fr-languedoc', 'why': 'Parent regional AOC across Aude, Gard, Hérault and Pyrénées-Orientales'},
            {'id': 'fr-languedoc-saint-saturnin', 'why': 'Fellow red-and-rosé Languedoc DGC'},
            {'id': 'fr-clairette-du-languedoc-cabrieres', 'why': 'Separate white/liqueur AOC commune DGC in the same village'},
        ],
    },
    {
        'id': 'fr-languedoc-la-mejanelle',
        'dgc': 'La Méjanelle',
        'local': 'Languedoc La Méjanelle',
        'red_and_rose': False,
        'permitted': ['garnacha-tinta', 'monastrell', 'syrah', 'carignan-noir', 'cinsaut', 'graciano'],
        'grape_short': 'Grenache, Mourvèdre, Syrah',
        'grapes_txt': (
            'Still red only (cahier III & V): Grenache, Mourvèdre and Syrah principal; Carignan, Cinsaut and '
            'Morrastel accessories; Grenache ≥30% in the blend (IX.1a).'
        ),
        'communes': 'Castelnau-le-Lez, Mauguio, Montpellier and Saint-Aunès (Hérault).',
        'ripeness': '202 g/l (12.0% potential) (VII).',
        'yields': '42 hl/ha (ceiling 50) (VIII).',
        'elevage': 'Élevage until 15 May N+1, consumer release 1 June N+1 (IX) — ageing before sale, not Keeps for.',
        'character': 'Villafranchian red clay and pebble terrace east of Montpellier; warm, round, ripe reds (cahier X).',
        'extra': '',
        'try': [
            {'id': 'fr-languedoc', 'why': 'Parent regional AOC'},
            {'id': 'fr-gres-de-montpellier', 'why': 'Adjacent separate red AOC (formerly a Languedoc DGC until 2024)'},
            {'id': 'fr-languedoc-saint-georges-d-orques', 'why': 'Neighbouring red-only Languedoc DGC west of Montpellier'},
        ],
    },
    {
        'id': 'fr-languedoc-quatourze',
        'dgc': 'Quatourze',
        'local': 'Languedoc Quatourze',
        'red_and_rose': False,
        'permitted': ['garnacha-tinta', 'monastrell', 'syrah', 'carignan-noir', 'cinsaut', 'garnacha-peluda'],
        'grape_short': 'Grenache, Mourvèdre, Syrah',
        'grapes_txt': (
            'Still red only (cahier III & V): Grenache, Mourvèdre and Syrah principal; Carignan, Cinsaut and '
            'Lledoner pelut accessories.'
        ),
        'communes': 'Narbonne (Aude).',
        'ripeness': '202 g/l (12.0% potential) (VII).',
        'yields': '42 hl/ha (ceiling 50) (VIII).',
        'elevage': 'Élevage until 15 May N+1, consumer release 1 June N+1 (IX) — ageing before sale, not Keeps for.',
        'character': 'Old Aude terraces toward Étang de Bages with stony rolled pebbles and <500 mm rainfall; warm, often spicy reds where Mourvèdre and Syrah thrive (cahier X).',
        'extra': '',
        'try': [
            {'id': 'fr-languedoc', 'why': 'Parent regional AOC'},
            {'id': 'fr-la-clape', 'why': 'Adjacent coastal separate AOC near Narbonne'},
            {'id': 'fr-corbieres', 'why': 'Neighbouring Aude red-led AOC'},
        ],
    },
    {
        'id': 'fr-languedoc-saint-christol',
        'dgc': 'Saint-Christol',
        'local': 'Languedoc Saint-Christol',
        'red_and_rose': False,
        'permitted': ['garnacha-tinta', 'monastrell', 'syrah', 'carignan-noir', 'cinsaut', 'counoise', 'graciano', 'piquepoul-noir'],
        'grape_short': 'Grenache, Mourvèdre, Syrah',
        'grapes_txt': (
            'Still red only (cahier III & V): Grenache, Mourvèdre and Syrah principal; Carignan, Cinsaut, '
            'Counoise, Morrastel and Piquepoul noir accessories.'
        ),
        'communes': 'Entre-Vignes (delegated commune of Saint-Christol, Hérault) per 2026 cahier IV.1c.',
        'ripeness': '202 g/l (12.0% potential) (VII).',
        'yields': '42 hl/ha (ceiling 50) (VIII).',
        'elevage': 'Élevage until 15 May N+1, consumer release 1 June N+1 (IX) — ageing before sale, not Keeps for.',
        'character': '50–100 m in the eastern Grés de Montpellier area; bright, intense, structured reds with black pepper and candied fruit, noted as apt for long ageing (cahier X; no year range stated).',
        'extra': 'Lies inside the overlapping Grés de Montpellier AOC area (separate AOC since 2024; do not merge).',
        'try': [
            {'id': 'fr-languedoc', 'why': 'Parent regional AOC'},
            {'id': 'fr-gres-de-montpellier', 'why': 'Overlapping separate red AOC'},
            {'id': 'fr-languedoc-saint-drezery', 'why': 'Neighbouring red-only Languedoc DGC'},
        ],
    },
    {
        'id': 'fr-languedoc-saint-drezery',
        'dgc': 'Saint-Drézéry',
        'local': 'Languedoc Saint-Drézéry',
        'red_and_rose': False,
        'permitted': ['garnacha-tinta', 'monastrell', 'syrah', 'carignan-noir', 'cinsaut'],
        'grape_short': 'Grenache, Mourvèdre, Syrah',
        'grapes_txt': (
            'Still red only (cahier III & V): Grenache, Mourvèdre and Syrah principal; Carignan and Cinsaut '
            'accessories; Syrah obligatory in the blend (IX.1a).'
        ),
        'communes': 'Castries, Saint-Drézéry and Sussargues (Hérault).',
        'ripeness': '207 g/l (12.5% potential) (VII).',
        'yields': '40 hl/ha (ceiling 45) — lowest yield cap among Languedoc DGCs (VIII).',
        'elevage': 'Élevage until 15 August N+1, consumer release 1 September N+1 (IX) — ageing before sale, not Keeps for.',
        'character': '70–160 m limestone soils northeast of Grés de Montpellier; ample, concentrated reds with black fruit, liquorice and spice (cahier X).',
        'extra': 'Lies inside the overlapping Grés de Montpellier AOC area (separate AOC since 2024; do not merge). Transitional parcels to 2030 harvest (XI.1).',
        'try': [
            {'id': 'fr-languedoc', 'why': 'Parent regional AOC'},
            {'id': 'fr-gres-de-montpellier', 'why': 'Overlapping separate red AOC'},
            {'id': 'fr-languedoc-saint-christol', 'why': 'Neighbouring red-only Languedoc DGC'},
        ],
    },
    {
        'id': 'fr-languedoc-saint-georges-d-orques',
        'dgc': "Saint-Georges-d'Orques",
        'local': "Languedoc Saint-Georges-d'Orques",
        'red_and_rose': False,
        'permitted': ['garnacha-tinta', 'monastrell', 'syrah', 'carignan-noir', 'cinsaut'],
        'grape_short': 'Grenache, Mourvèdre, Syrah',
        'grapes_txt': (
            'Still red only (cahier III & V): Grenache, Mourvèdre and Syrah principal; Carignan and Cinsaut accessories.'
        ),
        'communes': "Juvignac, Lavérune, Murviel-lès-Montpellier, Pignan and Saint-Georges-d'Orques (Hérault).",
        'ripeness': '207 g/l (12.5% potential) (VII).',
        'yields': '42 hl/ha (ceiling 48) (VIII).',
        'elevage': 'Élevage until 15 June N+1, consumer release 1 July N+1 (IX) — ageing before sale, not Keeps for.',
        'character': '50–150 m west of Montpellier on limestone and Villafranchian terraces; Syrah/Grenache-led reds with freshness, structure and good keeping potential (cahier X; no year range stated; barrel seal dates to 1738).',
        'extra': 'Lies inside the overlapping Grés de Montpellier AOC area (separate AOC since 2024; do not merge).',
        'try': [
            {'id': 'fr-languedoc', 'why': 'Parent regional AOC'},
            {'id': 'fr-gres-de-montpellier', 'why': 'Overlapping separate red AOC'},
            {'id': 'fr-languedoc-la-mejanelle', 'why': 'Neighbouring red-only Languedoc DGC east of Montpellier'},
        ],
    },
    {
        'id': 'fr-languedoc-saint-saturnin',
        'dgc': 'Saint-Saturnin',
        'local': 'Languedoc Saint-Saturnin',
        'red_and_rose': True,
        'permitted': ['garnacha-tinta', 'monastrell', 'syrah', 'garnacha-peluda', 'carignan-noir', 'cinsaut', 'garnacha-roja',
                      'carignan-blanc', 'clairette-blanche', 'garnacha-blanca', 'marsanne', 'roussanne', 'vermentino'],
        'grape_short': 'Grenache, Mourvèdre, Syrah',
        'grapes_txt': (
            'Red: Grenache, Mourvèdre and Syrah principal; Carignan and Cinsaut accessories. '
            'Rosé: Grenache, Lledoner pelut and Syrah principal; accessories Carignan, Cinsaut, Grenache Gris and Mourvèdre, and the whites '
            'Carignan Blanc, Clairette, Grenache Blanc, Marsanne, Roussanne and Vermentino, together at most 10% of the vines (cahier V).'
        ),
        'communes': 'Arboras, Jonquières, Saint-Guiraud and Saint-Saturnin (Hérault; listed as Saint-Saturnin-de-Lucian in parent IV.1a).',
        'ripeness': '202 g/l (12.0% potential) for both red and rosé (VII).',
        'yields': 'Red 42 hl/ha (ceiling 50); rosé 50 hl/ha (ceiling 55) (VIII).',
        'elevage': 'Red élevage until 15 August N+1, consumer release 1 September N+1; rosé release per art. D. 645-17 (IX) — ageing before sale, not Keeps for.',
        'character': 'Terrasses du Larzac area under the Rocher des Deux Vierges (536 m); aromatic reds with ripe red fruit and present structure, and pastel floral/fruity rosés (cahier X).',
        'extra': 'Lies inside the overlapping Terrasses du Larzac AOC area (separate AOC; do not merge). Neighbouring Montpeyroux became a separate AOC on 11 August 2026.',
        'try': [
            {'id': 'fr-languedoc', 'why': 'Parent regional AOC'},
            {'id': 'fr-terrasses-du-larzac', 'why': 'Overlapping separate red AOC'},
            {'id': 'fr-languedoc-cabrieres', 'why': 'Fellow red-and-rosé Languedoc DGC'},
        ],
    },
]

# Skip bare alias 'cabrieres' to disambiguate from fr-clairette-du-languedoc-cabrieres
SKIP_BARE = {'fr-languedoc-cabrieres'}


def apply_dgc(item):
    rid = item['id']
    p = f'data/regions/{rid}.json'
    d = load(p)
    srcs = [CDC_LNG, BO_LNG_2026]
    d['classification']['year_created'] = {
        'value': 1985,
        'note': (
            'AOC initially recognised 24 December 1985 as Coteaux du Languedoc (VDQS origins 1951–1955); '
            'renamed AOC Languedoc by decree of 30 April 2007. Current cahier homologated by arrêté of '
            '11 August 2026 (JORF 15 August 2026, BO Agri 20 August 2026, AGRT2607507A).'
        ),
    }
    d['grapes']['permitted'] = item['permitted']
    d['grapes']['note'] = item['grapes_txt']
    d['grapes']['sources'] = [CDC_LNG]
    extra_part = f" {item['extra']}" if item['extra'] else ''
    d['history'] = {
        'text': (
            f"{item['dgc']} is one of 9 official DGCs of AOC Languedoc under the 11 August 2026 cahier "
            f"(7 of 9 currently mapped in this atlas; Pézenas and Sommières absent repo-wide).{extra_part} "
            'VDQS origins date to 1951–1955; AOC Coteaux du Languedoc was recognised 24 December 1985 and '
            'renamed AOC Languedoc on 30 April 2007.'
        ),
        'key_dates': [
            {'year': 1951, 'event': 'VDQS origins for historic Languedoc sub-areas (1951–1955, cahier X)'},
            {'year': 1985, 'event': 'AOC Coteaux du Languedoc recognised (24 December 1985)'},
            {'year': 2007, 'event': 'Renamed AOC Languedoc with enlarged area (decree of 30 April 2007)'},
            {'year': 2026, 'event': 'Current 9-DGC cahier homologated (arrêté of 11 August 2026, BO Agri 20 August 2026)'},
        ],
        'sources': srcs,
    }
    d['completeness']['missing'] = [
        m for m in d['completeness']['missing'] if m in ('boundary', 'hierarchy')
    ] + ['sommelier layer', 'soil units from an official soil map']
    (ROOT / p).write_text(json.dumps(d, ensure_ascii=False, indent=1), 'utf8')


def search_names():
    s = load('data/web/search.json')
    by = {(e['k'], e['id']): e for e in s}
    for item in DGCS:
        rid = item['id']
        e = by['region', rid]
        cands = [item['local']]
        if rid not in SKIP_BARE:
            cands.append(item['dgc'])
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in cands) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for item in DGCS:
        apply_dgc(item)
    search_names()
    print(len(DGCS), 'regions')
