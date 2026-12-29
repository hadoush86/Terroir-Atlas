"""Tier 13, France DGC Pack 32 (Alsace), group 133 (29 Dec 2026): 13 named communal/sub-regional DGCs (2,822 curated total).

Parent: fr-alsace. All 13 repo DGC children match cahier II.2 official DGCs 13/13 (NOT Alsace Grand Cru,
which are 51 separate AOPs curated separately as fr-alsace-grand-cru-*):
- 9 white-only: Bergheim, Blienschwiller, Coteaux du Haut Koenigsbourg, Côtes de Barr,
  Klevener de Heiligenstein, Scherwiller, Val Saint Grégoire, Vallée Noble, Wolxheim.
- 3 red-only: Ottrott, Rodern, Saint-Hippolyte.
- 1 white-and-red: Côte de Rouffach.
Run after t13_fr28_g132.py, before build_curated.py. Safe to run again: every value is set, not appended.
All BO Agri / Légifrance / CIVA records cited here were read on 28 December 2026.
"""
import json

import batch11_spain_italy as b11
from batch9_usa import ROOT, load

ACC = "2026-12-28"
S = lambda u, t, p, tier="official": {"url": u, "title": t, "publisher": p, "accessed": ACC, "tier": tier}

CDC_ALS = S(
    "https://info.agriculture.gouv.fr/boagri/document_administratif-6fe90f2b-ac49-4fec-a13f-309ce19ef3e7/telechargement",
    "Cahier des charges de l’AOC « Alsace » ou « Vin d’Alsace » (BO Agri du 15 janvier 2026; arrêté du 29 décembre 2025, JORF 7 janvier 2026)",
    "Ministère de l’Agriculture (BO Agri) / INAO",
)
ARR_ALS_2025 = S(
    "https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000053313883",
    "Arrêté du 29 décembre 2025 modifiant le cahier des charges de l’AOC « Alsace » ou « Vin d’Alsace » (JORF 7 janvier 2026)",
    "Légifrance / Ministère de l’Agriculture",
)
CIVA_ALS = S(
    "https://www.vinsalsace.com/en/tastes-and-colours/aoc/aoc-alsace/",
    "AOC Alsace (communal geographical names since October 2011)",
    "Conseil Interprofessionnel des Vins d’Alsace (CIVA)",
)

# (region_id, dgc_name, name_local, colour, permitted_slugs, grapes_display, communes, year_created, year_note, vt_sgn_note, rules_note)
DGCS = [
    (
        'fr-alsace-bergheim', 'Bergheim', 'Alsace Bergheim', 'w',
        ['gewuerztraminer'], 'Gewurztraminer',
        'Bergheim et Ribeauvillé (Haut-Rhin)',
        2014, 'Added from 9 September 2014 (cahier XI transitional dates; décret 2014-1069 period). Current cahier BO Agri 15 January 2026.',
        'VT/SGN possible in principle with Gewurztraminer denomination (cahier II.5).',
        'Still white only (III). Gewurztraminer Rs only (V). Ripeness 193 g/l / 12.0% natural (VII); yield 72 hl/ha (ceiling 79; VIII); max total alcohol after enrichment 15% (IX). Separate from Altenberg de Bergheim and Kanzlerberg grands crus.',
    ),
    (
        'fr-alsace-blienschwiller', 'Blienschwiller', 'Alsace Blienschwiller', 'w',
        ['silvaner-gruen'], 'Sylvaner',
        'Blienschwiller (Bas-Rhin)',
        2011, 'In 25 October 2011 DGC list (décret n° 2011-1373). Current cahier BO Agri 15 January 2026.',
        'No VT/SGN (Sylvaner is not a VT/SGN denomination under cahier II.5).',
        'Still white only (III). Sylvaner B only (V). Ripeness 168 g/l / 10.5% natural (VII); yield 72 hl/ha (ceiling 79; VIII); max total alcohol after enrichment 13.5% (IX).',
    ),
    (
        'fr-alsace-coteaux-du-haut-koenigsbourg', 'Coteaux du Haut Koenigsbourg', 'Alsace Coteaux du Haut Koenigsbourg', 'w',
        ['gewuerztraminer', 'riesling-weiss'], 'Gewurztraminer, Riesling',
        'Châtenois, Kintzheim, Orschwiller (Bas-Rhin) et Saint-Hippolyte (Haut-Rhin)',
        2014, 'Added from 9 September 2014 (cahier XI transitional dates; décret 2014-1069 period). Current cahier BO Agri 15 January 2026.',
        'VT/SGN possible in principle with Gewurztraminer or Riesling denomination (cahier II.5).',
        'Still white only (III). Gewurztraminer Rs and Riesling B only (V). Ripeness Riesling 168/10.5%, Gewurztraminer 193/12.0% (VII); yield 72 hl/ha (ceiling 79; VIII); max total alcohol 13.5% Riesling / 15% Gewurztraminer (IX). Cahier II canonical spelling: Coteaux du Haut-Koenigsbourg.',
    ),
    (
        'fr-alsace-cote-de-rouffach', 'Côte de Rouffach', 'Alsace Côte de Rouffach', 'wr',
        ['gewuerztraminer', 'pinot-gris', 'riesling-weiss', 'pinot-noir'], 'Gewurztraminer, Pinot Gris, Riesling, Pinot Noir',
        'Pfaffenheim, Rouffach et Westhalten (Haut-Rhin)',
        2011, 'In 25 October 2011 DGC list (décret n° 2011-1373). Current cahier BO Agri 15 January 2026.',
        'VT/SGN white possible in principle with Gewurztraminer, Pinot Gris, or Riesling denomination (cahier II.5).',
        'Still white and red — the only Alsace DGC permitting both colours (III). Closed list: Gewurztraminer Rs, Pinot Gris G, Riesling B, Pinot Noir N (V). Ripeness Riesling 168/10.5%, Gewurztraminer/Pinot Gris 193/12.0%, Pinot Noir red 185/11.5% (VII); yield white 72/79, red 60/66 (VIII); max total alcohol 13.5% Riesling, 15% Gewurztraminer/Pinot Gris, 14.5% red Pinot Noir (IX).',
    ),
    (
        'fr-alsace-cotes-de-barr', 'Côtes de Barr', 'Alsace Côtes de Barr', 'w',
        ['silvaner-gruen'], 'Sylvaner',
        'Barr (Bas-Rhin)',
        2011, 'In 25 October 2011 DGC list (décret n° 2011-1373). Current cahier BO Agri 15 January 2026.',
        'No VT/SGN (Sylvaner is not a VT/SGN denomination under cahier II.5).',
        'Still white only (III). Sylvaner B only (V). Ripeness 168 g/l / 10.5% natural (VII); yield 72 hl/ha (ceiling 79; VIII); max total alcohol after enrichment 13.5% (IX). Separate from Kirchberg de Barr grand cru.',
    ),
    (
        'fr-alsace-klevener-de-heiligenstein', 'Klevener de Heiligenstein', 'Alsace Klevener de Heiligenstein', 'w',
        ['savagnin-rose'], 'Savagnin Rose',
        'Bourgheim, Gertwiller, Goxwiller, Heiligenstein et Obernai (Bas-Rhin)',
        2011, 'Parcel area approved 6–7 November 1996 (IV.2b); in 25 October 2011 DGC list (décret n° 2011-1373). Current cahier BO Agri 15 January 2026.',
        'No VT/SGN (Savagnin Rose is not a VT/SGN denomination under cahier II.5).',
        'Still white only (III). Savagnin Rose Rs only (V; plain Alsace authorises Savagnin Rose only from these delimited parcels). Ripeness 177 g/l / 11.0% natural (VII, own row); yield 72 hl/ha (ceiling 79; VIII); max total alcohol 14% (IX, own row). Distinct from « Pinot ou Klevner » grape denomination.',
    ),
    (
        'fr-alsace-ottrott', 'Ottrott', 'Alsace Ottrott', 'r',
        ['pinot-noir'], 'Pinot Noir',
        'Ottrott et Obernai (Bas-Rhin)',
        2011, 'In 25 October 2011 DGC list (décret n° 2011-1373). Current cahier BO Agri 15 January 2026.',
        'No rosé, no VT/SGN (cahier III, II.5).',
        'Still red only (III). Pinot Noir N only (V). Ripeness 185 g/l / 11.5% natural (VII); yield 60 hl/ha (ceiling 66; VIII); max total alcohol after enrichment 14.5% (IX).',
    ),
    (
        'fr-alsace-rodern', 'Rodern', 'Alsace Rodern', 'r',
        ['pinot-noir'], 'Pinot Noir',
        'Rodern et Saint-Hippolyte (Haut-Rhin)',
        2011, 'In 25 October 2011 DGC list (décret n° 2011-1373). Current cahier BO Agri 15 January 2026.',
        'No rosé, no VT/SGN (cahier III, II.5).',
        'Still red only (III). Pinot Noir N only (V). Ripeness 185 g/l / 11.5% natural (VII); yield 60 hl/ha (ceiling 66; VIII); max total alcohol after enrichment 14.5% (IX).',
    ),
    (
        'fr-alsace-saint-hippolyte', 'Saint-Hippolyte', 'Alsace Saint-Hippolyte', 'r',
        ['pinot-noir'], 'Pinot Noir',
        'Saint-Hippolyte (Haut-Rhin) et Orschwiller (Bas-Rhin)',
        2011, 'In 25 October 2011 DGC list (décret n° 2011-1373). Current cahier BO Agri 15 January 2026.',
        'No rosé, no VT/SGN (cahier III, II.5).',
        'Still red only (III). Pinot Noir N only (V). Ripeness 185 g/l / 11.5% natural (VII); yield 60 hl/ha (ceiling 66; VIII); max total alcohol after enrichment 14.5% (IX). Cahier II prints Saint-Hippolyte (tables omit hyphen).',
    ),
    (
        'fr-alsace-scherwiller', 'Scherwiller', 'Alsace Scherwiller', 'w',
        ['riesling-weiss'], 'Riesling',
        'Scherwiller (Bas-Rhin)',
        2011, 'In 25 October 2011 DGC list (décret n° 2011-1373). Current cahier BO Agri 15 January 2026.',
        'VT/SGN possible in principle with Riesling denomination (cahier II.5).',
        'Still white only (III). Riesling B only (V). Ripeness 168 g/l / 10.5% natural (VII); yield 72 hl/ha (ceiling 79; VIII); max total alcohol after enrichment 13.5% (IX). Plain Riesling dry-sugar rule does not apply to DGC wines (IX.1d).',
    ),
    (
        'fr-alsace-val-saint-gregoire', 'Val Saint Grégoire', 'Alsace Val Saint Grégoire', 'w',
        ['auxerrois', 'pinot-blanc', 'pinot-gris'], 'Auxerrois, Pinot Blanc, Pinot Gris',
        'Turckheim, Zimmerbach, Walbach et Wihr-au-Val (Haut-Rhin)',
        2011, 'In 25 October 2011 DGC list (décret n° 2011-1373). Current cahier BO Agri 15 January 2026.',
        'VT/SGN possible in principle with Pinot Gris denomination only (cahier II.5).',
        'Still white only (III). Auxerrois B, Pinot Blanc B, and Pinot Gris G only (V). Ripeness Auxerrois/Pinot Blanc 168/10.5%, Pinot Gris 193/12.0% (VII); yield 72 hl/ha (ceiling 79; VIII); max total alcohol 13.5% Auxerrois/Pinot Blanc, 15% Pinot Gris (IX).',
    ),
    (
        'fr-alsace-vallee-noble', 'Vallée Noble', 'Alsace Vallée Noble', 'w',
        ['gewuerztraminer', 'pinot-gris', 'riesling-weiss'], 'Gewurztraminer, Pinot Gris, Riesling',
        'Westhalten et Soultzmatt (Haut-Rhin)',
        2011, 'In 25 October 2011 DGC list (décret n° 2011-1373). Current cahier BO Agri 15 January 2026.',
        'VT/SGN possible in principle with Gewurztraminer, Pinot Gris, or Riesling denomination (cahier II.5).',
        'Still white only (III). Gewurztraminer Rs, Pinot Gris G, and Riesling B only (V). Ripeness Riesling 168/10.5%, Gewurztraminer/Pinot Gris 193/12.0% (VII); yield 72 hl/ha (ceiling 79; VIII); max total alcohol 13.5% Riesling, 15% Gewurztraminer/Pinot Gris (IX).',
    ),
    (
        'fr-alsace-wolxheim', 'Wolxheim', 'Alsace Wolxheim', 'w',
        ['riesling-weiss'], 'Riesling',
        'Wolxheim et Dahlenheim (Bas-Rhin)',
        2011, 'In 25 October 2011 DGC list (décret n° 2011-1373). Current cahier BO Agri 15 January 2026.',
        'VT/SGN possible in principle with Riesling denomination (cahier II.5).',
        'Still white only (III). Riesling B only (V). Ripeness 168 g/l / 10.5% natural (VII); yield 72 hl/ha (ceiling 79; VIII); max total alcohol after enrichment 13.5% (IX). Plain Riesling dry-sugar rule does not apply to DGC wines (IX.1d). Separate from Altenberg de Wolxheim grand cru.',
    ),
]

# Skip bare alias colliding with grape savagnin-rose
SKIP_BARE = {'fr-alsace-klevener-de-heiligenstein'}

EXTRA_ALIASES = {
    'fr-alsace-coteaux-du-haut-koenigsbourg': [
        'Alsace Coteaux du Haut-Koenigsbourg',
        'Coteaux du Haut-Koenigsbourg',
    ],
    'fr-alsace-saint-hippolyte': [
        'Alsace Saint Hippolyte',
        'Saint Hippolyte',
    ],
    'fr-alsace-val-saint-gregoire': [
        'Alsace Val Saint-Grégoire',
        'Val Saint-Grégoire',
        'Val Saint-Gregoire',
    ],
}


def apply_dgc(rid, dgc, local_name, colour, slugs, gdisp, communes, yc, ynote, vt_note, rules_note):
    p = f'data/regions/{rid}.json'
    d = load(p)
    srcs = [CDC_ALS, ARR_ALS_2025, CIVA_ALS]
    d['classification']['year_created'] = {'value': yc, 'note': ynote}
    d['grapes']['permitted'] = list(slugs)
    d['grapes']['note'] = f'Closed DGC variety list (cahier V): {gdisp}. {rules_note}'
    d['grapes']['sources'] = [CDC_ALS, ARR_ALS_2025]
    key_dates = [{'year': 1962, 'event': 'AOC Alsace recognised (following ordonnance of 2 November 1945)'}]
    if yc == 2014:
        key_dates.append({'year': 2011, 'event': 'Décret n° 2011-1373 established Alsace communal/sub-regional DGCs'})
        key_dates.append({'year': 2014, 'event': f'{dgc} DGC added from 9 September 2014 (cahier XI transitional dates)'})
    else:
        key_dates.append({'year': 2011, 'event': f'{dgc} DGC codified in décret n° 2011-1373 (25 October 2011)'})
    key_dates.append({'year': 2026, 'event': 'Current cahier published (BO Agri 15 January 2026; arrêté 29 December 2025)'})
    d['history'] = {
        'text': (
            f'{local_name} is one of 13 communal/sub-regional dénominations géographiques complémentaires (DGCs) '
            f'under AOC « Alsace » ou « Vin d’Alsace » (cahier II.2; distinct from the 51 Alsace Grand Cru AOPs), '
            f'covering {communes} (cahier IV.1b). {rules_note} {vt_note}'
        ),
        'key_dates': key_dates,
        'sources': srcs,
    }
    d['completeness']['missing'] = [
        m for m in d['completeness']['missing'] if m in ('boundary', 'hierarchy')
    ] + ['sommelier layer', 'soil units from an official soil map']
    (ROOT / p).write_text(json.dumps(d, ensure_ascii=False, indent=1), 'utf8')


def search_names():
    s = load('data/web/search.json')
    by = {(e['k'], e['id']): e for e in s}
    for rid, dgc, local_name, *_rest in DGCS:
        e = by['region', rid]
        cands = [local_name]
        if rid not in SKIP_BARE:
            cands.append(dgc)
        cands += EXTRA_ALIASES.get(rid, [])
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in cands) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for row in DGCS:
        apply_dgc(*row)
    search_names()
    print(len(DGCS), 'regions')
