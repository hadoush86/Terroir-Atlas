"""Tier 13, France DGC Pack 41 (Coteaux du Layon), group 142 (29 Dec 2026): 6 commune names + 1 premier cru (2,895 curated total).

Parent: fr-coteaux-du-layon. Curates all 7 repo children (7/7 match both directions, exact spelling 7/7, no
generic child needed): 6 commune-of-origin name entries (Beaulieu-sur-Layon / Beaulieu, Faye-d'Anjou / Faye,
Rablay-sur-Layon / Rablay, Rochefort-sur-Loire / Rochefort, Saint-Aubin-de-Luigné / Saint-Aubin,
Saint-Lambert-du-Lattay / Saint-Lambert) and 1 premier cru DGC (Coteaux du Layon premier cru Chaume,
sole commune Rochefort-sur-Loire). Still sweet white only, 100% Chenin B exclusively, hand-harvested in
successive tries (arrêté of 5 December 2025, JORF 17 December 2025, BO Agri 25 December 2025).
Run after t13_fr37_g141.py, before build_curated.py. Safe to run again: every value is set, not appended.
All BO Agri and Légifrance records cited here were read on 28 December 2026.
"""
import json

import batch11_spain_italy as b11
from batch9_usa import ROOT, load

ACC = "2026-12-28"
S = lambda u, t, p, tier="official": {"url": u, "title": t, "publisher": p, "accessed": ACC, "tier": tier}

CDC_CDL = S(
    "https://info.agriculture.gouv.fr/boagri/document_administratif-d26eabb2-cb5c-4667-8a66-121925a37a7c/telechargement",
    "Cahier des charges de l’AOC « Coteaux du Layon » (arrêté du 5 décembre 2025, JORF 17 décembre 2025, BO Agri 25 décembre 2025)",
    "Ministère de l’Agriculture (BO Agri)",
)
ARR_CDL_2025 = S(
    "https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000053035960",
    "Arrêté du 5 décembre 2025 homologuant le cahier des charges de l’AOC « Coteaux du Layon » (JORF n° 295, 17 décembre 2025)",
    "Légifrance / Journal officiel",
)

# (region_id, kind, long_name, short_name, local_name, commune_desc, x2_note, extra_note, aliases)
# kind: 'commune' | 'chaume'
# Note: bare 'Saint-Aubin' is intentionally omitted from aliases because it collides with Burgundy fr-saint-aubin.
ENTRIES = [
    (
        'fr-coteaux-du-layon-beaulieu-sur-layon-ou-beaulieu',
        'commune',
        'Beaulieu-sur-Layon',
        'Beaulieu',
        'Coteaux du Layon Beaulieu-sur-Layon ou Beaulieu',
        'Commune of Beaulieu-sur-Layon (Maine-et-Loire).',
        'Cahier X.2 groups Beaulieu-sur-Layon among the south-facing slopes whose wines are frequently marked by noble-rot notes.',
        'Labels use either « Beaulieu-sur-Layon » or « Beaulieu » (never joined by « ou » on a label, cahier II.1).',
        ['Coteaux du Layon Beaulieu-sur-Layon', 'Coteaux du Layon Beaulieu', 'Beaulieu-sur-Layon', 'Beaulieu'],
    ),
    (
        'fr-coteaux-du-layon-faye-d-anjou-ou-faye',
        'commune',
        "Faye-d'Anjou",
        'Faye',
        "Coteaux du Layon Faye-d'Anjou ou Faye",
        "Delegated commune of Faye-d'Anjou within Bellevigne-en-Layon (Maine-et-Loire).",
        "Cahier X.2 groups Faye-d'Anjou among the south-facing slopes whose wines are frequently marked by noble-rot notes.",
        "Labels use either « Faye-d'Anjou » or « Faye » (never joined by « ou » on a label, cahier II.1); distinct from separate enclave AOC Bonnezeaux.",
        ["Coteaux du Layon Faye-d'Anjou", 'Coteaux du Layon Faye', "Faye-d'Anjou", 'Faye'],
    ),
    (
        'fr-coteaux-du-layon-rablay-sur-layon-ou-rablay',
        'commune',
        'Rablay-sur-Layon',
        'Rablay',
        'Coteaux du Layon Rablay-sur-Layon ou Rablay',
        'Delegated commune of Rablay-sur-Layon within Bellevigne-en-Layon (Maine-et-Loire).',
        'Cahier X.2 groups Rablay-sur-Layon among the gently sloping left-bank slopes yielding powerful and harmonious wines.',
        'Labels use either « Rablay-sur-Layon » or « Rablay » (never joined by « ou » on a label, cahier II.1).',
        ['Coteaux du Layon Rablay-sur-Layon', 'Coteaux du Layon Rablay', 'Rablay-sur-Layon', 'Rablay'],
    ),
    (
        'fr-coteaux-du-layon-rochefort-sur-loire-ou-rochefort',
        'commune',
        'Rochefort-sur-Loire',
        'Rochefort',
        'Coteaux du Layon Rochefort-sur-Loire ou Rochefort',
        'Commune of Rochefort-sur-Loire (Maine-et-Loire), which also contains the premier cru Chaume sector and separate AOC Quarts de Chaume.',
        'Cahier X.2 notes that Rochefort-sur-Loire’s slightly north-facing slopes accentuate the wines’ minerality.',
        'Labels use either « Rochefort-sur-Loire » or « Rochefort » (never joined by « ou » on a label, cahier II.1).',
        ['Coteaux du Layon Rochefort-sur-Loire', 'Coteaux du Layon Rochefort', 'Rochefort-sur-Loire', 'Rochefort'],
    ),
    (
        'fr-coteaux-du-layon-saint-aubin-de-luigne-ou-saint-aubin',
        'commune',
        'Saint-Aubin-de-Luigné',
        'Saint-Aubin',
        'Coteaux du Layon Saint-Aubin-de-Luigné ou Saint-Aubin',
        'Delegated commune of Saint-Aubin-de-Luigné within Val-du-Layon (Maine-et-Loire).',
        'Cahier X.2 groups Saint-Aubin-de-Luigné among the south-facing slopes whose wines are frequently marked by noble-rot notes.',
        'Labels use either « Saint-Aubin-de-Luigné » or « Saint-Aubin » (never joined by « ou » on a label, cahier II.1); distinct from Burgundy AOC Saint-Aubin.',
        ['Coteaux du Layon Saint-Aubin-de-Luigné', 'Coteaux du Layon Saint-Aubin', 'Saint-Aubin-de-Luigné', 'St-Aubin-de-Luigné'],
    ),
    (
        'fr-coteaux-du-layon-saint-lambert-du-lattay-ou-saint-lambert',
        'commune',
        'Saint-Lambert-du-Lattay',
        'Saint-Lambert',
        'Coteaux du Layon Saint-Lambert-du-Lattay ou Saint-Lambert',
        'Delegated commune of Saint-Lambert-du-Lattay within Val-du-Layon (Maine-et-Loire).',
        'Cahier X.2 groups Saint-Lambert-du-Lattay among the gently sloping left-bank slopes yielding powerful and harmonious wines.',
        'Labels use either « Saint-Lambert-du-Lattay » or « Saint-Lambert » (never joined by « ou » on a label, cahier II.1).',
        ['Coteaux du Layon Saint-Lambert-du-Lattay', 'Coteaux du Layon Saint-Lambert', 'Saint-Lambert-du-Lattay', 'Saint-Lambert'],
    ),
    (
        'fr-coteaux-du-layon-premier-cru-chaume',
        'chaume',
        'Chaume',
        'Chaume',
        'Coteaux du Layon premier cru Chaume',
        'Sole commune of Rochefort-sur-Loire (Maine-et-Loire), on the tènement de Chaume shared with separate AOC Quarts de Chaume (do not merge).',
        'Cahier X.2 describes Coteaux du Layon premier cru Chaume as wines of finesse and elegance with great aromatic complexity, candied fruit and quince paste.',
        'Sole premier cru DGC of AOC Coteaux du Layon (cahier II.2–3); « Chaume » must not sit on the same line as « premier cru » (XII.2d); SGN + Chaume is not stated in II.4.',
        ['Coteaux du Layon premier cru Chaume', 'Coteaux du Layon Chaume', 'Premier Cru Chaume', 'Chaume'],
    ),
]


def apply_entry(rid, kind, long_name, short_name, local_name, commune_desc, x2_note, extra_note, _aliases):
    p = f'data/regions/{rid}.json'
    d = load(p)
    srcs = [CDC_CDL, ARR_CDL_2025]
    d['classification']['year_created'] = {
        'value': 1950,
        'note': (
            'AOC Coteaux du Layon recognised by decree of 18 February 1950 (already allowing the 6 commune names). '
            'Current cahier des charges homologated by arrêté of 5 December 2025 (JORF 17 December 2025, BO Agri '
            '25 December 2025).'
        ),
    }
    d['grapes']['permitted'] = ['chenin-blanc']
    if kind == 'chaume':
        d['grapes']['note'] = (
            'Still sweet white only (cahier III, V, VII.1b): 100% Chenin B exclusively, hand-harvested in '
            'successive tries; ≥272 g/l must sugar (≥16.5% natural), ≥80 g/l fermentable sugar, all enrichment '
            'and <-5 °C thermal treatment prohibited (IX.1b–c).'
        )
        hist_text = (
            f'{local_name} is the sole premier cru DGC of AOC Coteaux du Layon (cahier II.2–3), located solely '
            f'in the commune of Rochefort-sur-Loire on the tènement de Chaume alongside separate AOC Quarts de '
            f'Chaume (do not merge). {extra_note} {x2_note} AOC Coteaux du Layon was recognised on 18 February '
            f'1950; the current cahier was homologated by arrêté of 5 December 2025 (JORF 17 December 2025). '
            f'Still sweet white only, 100% Chenin B.'
        )
    else:
        d['grapes']['note'] = (
            'Still sweet white only (cahier III, V, VII.1b): 100% Chenin B exclusively, hand-harvested in '
            'successive tries; ≥255 g/l must sugar (≥15.0% natural), ≥51 g/l fermentable sugar (IX.1b).'
        )
        hist_text = (
            f'{long_name} (short form {short_name}) is one of 6 commune-of-origin names of AOC Coteaux du Layon '
            f'(cahier II.1; 7/7 repo children mapped). {extra_note} {x2_note} AOC Coteaux du Layon was recognised '
            f'on 18 February 1950 (already allowing the 6 commune names); the current cahier was homologated by '
            f'arrêté of 5 December 2025 (JORF 17 December 2025). Still sweet white only, 100% Chenin B.'
        )
    d['grapes']['sources'] = srcs
    d['history'] = {
        'text': hist_text,
        'key_dates': [
            {'year': 1950, 'event': 'AOC Coteaux du Layon recognised (decree of 18 February 1950, allowing the 6 commune names)'},
            {'year': 2025, 'event': 'Current cahier homologated (arrêté of 5 December 2025, JORF 17 December 2025, BO Agri 25 December 2025)'},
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
    for rid, _kind, _long, _short, local_name, _cd, _x2, _en, aliases in ENTRIES:
        e = by['region', rid]
        cands = [local_name] + aliases
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in cands) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for row in ENTRIES:
        apply_entry(*row)
    search_names()
    print(len(ENTRIES), 'regions')
