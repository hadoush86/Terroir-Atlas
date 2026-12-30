"""Tier 13, France DGC Pack 55 (Côtes de Provence), group 156 (29 Dec 2026): 2 DGCs (1,747 curated total).

Parent: fr-cotes-de-provence (curated; left untouched).
Curates the 2 mapped official geographic denominations of AOC Côtes de Provence (arrêté of 28 July 2025,
AGRT2515047A, JORF 30 July 2025, BO Agri 7 August 2025; abrogates 11 July 2024 cahier; PDO-FR-A0392):
- fr-cotes-de-provence-sainte-victoire -> official label « Côtes de Provence – Cru Sainte-Victoire »
  (« Cru » added 2025; INAO committee decision 6 Feb 2025). Still red and rosé only. Old name kept as alias.
- fr-cotes-de-provence-la-londe -> official label « Côtes de Provence La Londe » (case fix from « la Londe »).
  Still white, red and rosé (only white DGC of the 5). Old name kept as alias.
Official DGC count is 5; missing 3 DGCs in repo (do not invent): Fréjus, Pierrefeu, Notre-Dame des Anges.
Run after t13_fr51_g155.py, before build_curated.py. Safe to run again: every value is set, not appended.
All BO Agri / Légifrance / INAO records cited here were read on 28 December 2026.
"""
import json

import batch11_spain_italy as b11
from batch9_usa import ROOT, load

ACC = "2026-12-28"
S = lambda u, t, p, tier="official": {"url": u, "title": t, "publisher": p, "accessed": ACC, "tier": tier}

CDC_CDP = S(
    "https://info.agriculture.gouv.fr/boagri/document_administratif-6546c7da-9efd-4feb-9dcf-cf665531a28d/telechargement",
    "Cahier des charges de l’AOP « Côtes de Provence » (arrêté du 28 juillet 2025, AGRT2515047A, JORF 30 juillet 2025, BO Agri 7 août 2025)",
    "Ministère de l’Agriculture (BO Agri) / INAO",
)
JO_CDP_2025 = S(
    "https://www.legifrance.gouv.fr/jorf/jo/2025/07/30/0175",
    "Journal officiel n° 0175 du 30 juillet 2025 (texte 52) — arrêté du 28 juillet 2025 homologuant le cahier des charges AOP « Côtes de Provence »",
    "Légifrance / Journal officiel",
)
INAO_CRU_SV = S(
    "https://www.inao.gouv.fr/en/retour-cnaov-6-fevrier-2025",
    "Retour du CNAOV du 6 février 2025 — reconnaissance de la mention « cru » pour « Côtes de Provence - Cru Sainte-Victoire »",
    "INAO",
)

# (region_id, dgc_name, local_name, colour, year_created, year_note, permitted_ids, grape_short,
#  grapes_txt, style_txt, levels_txt, communes_txt, taste_txt, aliases, srcs_extra)
DGCS = [
    (
        'fr-cotes-de-provence-sainte-victoire',
        'Cru Sainte-Victoire',
        'Côtes de Provence – Cru Sainte-Victoire',
        'Red and rosé',
        2004,
        (
            'Geographic area approved 27–28 May 2004 (parcel area approved 3 June 2021); « Cru » recognised in '
            '2025 (INAO committee 6 February 2025; arrêté 28 July 2025, JORF 30 July 2025, BO Agri 7 August 2025). '
            'Parent AOC Côtes de Provence recognised by decree of 24 October 1977 (PDO-FR-A0392).'
        ),
        [
            'cinsaut', 'garnacha-tinta', 'syrah',
            'cabernet-sauvignon', 'carignan-noir', 'clairette-blanche',
            'monastrell', 'semillon', 'tibouren', 'trebbiano-toscano', 'vermentino',
        ],
        'Grenache, Syrah, Cinsaut',
        (
            'Still red and rosé only (cahier III.2 & V; no white): principals Cinsaut N, Grenache N and Syrah N; '
            'accessories Cabernet Sauvignon N, Carignan N, Clairette B, Mourvèdre N, Sémillon B, Ugni Blanc B and '
            'Vermentino B, plus Tibouren N for the rosé (no Barbaroux or Calitor). Vineyard: principals ≥80%, ≥2 principals, none >80%, '
            'Grenache + Syrah ≥50%; red Cabernet Sauvignon ≤10%; white varieties Clairette + Sémillon + Ugni Blanc '
            '≤10% (≤20% with Vermentino).'
        ),
        (
            'Still red and rosé only (cahier III.2 & IX): rosé finished fermentable sugar ≤4 g/l; red ≤3 g/l '
            '(≤4 g/l if natural alcohol >14%), malic acid ≤0.4 g/l. Charcoal banned for DGC rosés. Labels may add '
            '« Vin de Provence » (XII.2b).'
        ),
        (
            'Côtes de Provence DGC (parent AOC decree 24 October 1977, PDO-FR-A0392; Sainte-Victoire area approved '
            '27–28 May 2004, parcel area 3 June 2021; « Cru » added 2025, INAO 6 February 2025; cahier arrêté '
            '28 July 2025, AGRT2515047A, JORF 30 July 2025, BO Agri 7 August 2025): yield 50 hl/ha (ceiling 55, '
            'and ≥5 hl/ha below appellation yield); max load 8,500 kg/ha (6,500 kg/ha irrigated DGC); young-vine '
            'entry 3rd year; irrigation may be authorised (VI.3). Ripeness: rosé 187 g/l (11.5% natural); red '
            '207 g/l (12.0% natural). Red élevage at least until 15 August after harvest, release from 1 September '
            '(minimum before sale, not keeping years); rosé release per D.645-17 (no cahier date).'
        ),
        (
            '9 communes (cahier IV.1b): 7 in Bouches-du-Rhône (Châteauneuf-le-Rouge, Meyreuil, Peynier, Puyloubier, '
            'Rousset, Le Tholonet, Trets) and 2 in Var (Pourcieux, Pourrières).'
        ),
        (
            'Western arc on carbonate-rich stony filtering soils with a cooler continental influence (cahier X): '
            'rosés are raspberry pink with tart red fruit (cherry, raspberry), menthol and spice, and a round '
            'acidulated mouth; reds are dense dark red with black fruit, leather, undergrowth, and dense rich '
            'tannins with liveliness.'
        ),
        [
            'Côtes de Provence – Cru Sainte-Victoire',
            'Côtes de Provence - Cru Sainte-Victoire',
            'Côtes de Provence Cru Sainte-Victoire',
            'Côtes de Provence Sainte-Victoire',
        ],
        [INAO_CRU_SV],
    ),
    (
        'fr-cotes-de-provence-la-londe',
        'La Londe',
        'Côtes de Provence La Londe',
        'White, red and rosé',
        2007,
        (
            'Geographic area approved 8 November 2007 (parcel identification; draft parcel delimitation approved '
            'for consultation 25 June 2024); current cahier arrêté 28 July 2025 (JORF 30 July 2025, BO Agri '
            '7 August 2025). Parent AOC Côtes de Provence recognised by decree of 24 October 1977 (PDO-FR-A0392).'
        ),
        [
            'vermentino', 'garnacha-tinta', 'monastrell', 'syrah', 'cinsaut',
            'cabernet-sauvignon', 'carignan-noir', 'clairette-blanche',
            'semillon', 'tibouren', 'trebbiano-toscano',
        ],
        'Grenache, Syrah, Vermentino',
        (
            'Still white, red and rosé (cahier III.3 & V; only white DGC of the 5; no Barbaroux or Calitor): '
            'white principal Vermentino B (≥50% of vineyard and blend), accessories Clairette B, Sémillon B and '
            'Ugni Blanc B; red principals Grenache N, Mourvèdre N and Syrah N, accessories Cabernet Sauvignon N '
            'and Carignan N; rosé principals Cinsaut N and Grenache N, accessories Carignan N, Clairette B, '
            'Mourvèdre N, Sémillon B, Syrah N, Tibouren N, Ugni Blanc B and Vermentino B. Vineyard: red/rosé '
            'principals ≥80%, ≥2 principals, none >60%; red Grenache + Syrah ≥50%, Cabernet Sauvignon ≤10%; '
            'rosé white varieties ≤10% (≤20% with Vermentino).'
        ),
        (
            'Still white, red and rosé (cahier III.3 & IX): white finished fermentable sugar ≤3 g/l (≤4 g/l if '
            'natural alcohol >13%); rosé ≤4 g/l; red ≤3 g/l (≤4 g/l if natural alcohol >14%), no carbonic '
            'maceration. Charcoal banned for DGC rosés. Labels may add « Vin de Provence » (XII.2b).'
        ),
        (
            'Côtes de Provence DGC (parent AOC decree 24 October 1977, PDO-FR-A0392; La Londe area approved '
            '8 November 2007; draft parcel delimitation for consultation 25 June 2024; cahier arrêté 28 July 2025, '
            'AGRT2515047A, JORF 30 July 2025, BO Agri 7 August 2025): yield 50 hl/ha (ceiling 55, and ≥5 hl/ha '
            'below appellation yield); max load 8,500 kg/ha (6,500 kg/ha irrigated DGC); young-vine entry 3rd '
            'year; irrigation may be authorised (VI.3). Ripeness: white and rosé 187 g/l (11.5% natural); red '
            '207 g/l (12.0% natural). Red élevage at least until 15 August after harvest, release from 1 September '
            '(minimum before sale, not keeping years); white and rosé release per D.645-17 (no cahier date).'
        ),
        (
            '4 communes in Var (cahier IV.1d): Hyères and La Londe-les-Maures in full; Bormes-les-Mimosas and '
            'La Crau in part.'
        ),
        (
            'Coastal western Maures on altered phyllade/schist soils (cahier X): rosés are pale-to-deeper frank '
            'pink with white, red and exotic fruit, citrus, white flowers and a freshness-roundness balance; '
            'whites show citrus, pear, apricot, white flowers and a mineral point, ample yet fresh; reds are deep '
            'in colour and powerful with blackberry, blackcurrant, spice, vanilla and ripe silky tannins.'
        ),
        [
            'Côtes de Provence La Londe',
            'Côtes de Provence la Londe',
        ],
        [],
    ),
]


def apply_dgc(rid, dgc, local_name, _colour, yr, yr_note, permitted_ids, _gs, grapes_txt, _st, _lv, _ct, _tt, _aliases, srcs_extra):
    p = f'data/regions/{rid}.json'
    d = load(p)
    srcs = [CDC_CDP, JO_CDP_2025] + srcs_extra
    d['name']['local'] = local_name
    d['classification']['year_created'] = {
        'value': yr,
        'unit': 'year',
        'note': yr_note,
        'sources': srcs,
    }
    d['grapes']['permitted'] = permitted_ids
    d['grapes']['note'] = grapes_txt
    d['grapes']['sources'] = srcs
    dates = [
        {'year': 1977, 'event': 'AOC Côtes de Provence recognised (decree of 24 October 1977)'},
        {'year': yr, 'event': f'DGC {dgc} geographic area approved'},
    ]
    if rid == 'fr-cotes-de-provence-sainte-victoire':
        dates.append({'year': 2025, 'event': '« Cru » mention added to Côtes de Provence – Cru Sainte-Victoire (INAO 6 February 2025; arrêté 28 July 2025)'})
    else:
        dates.append({'year': 2025, 'event': 'Current cahier homologated (arrêté of 28 July 2025, JORF 30 July 2025)'})
    d['history'] = {
        'text': (
            f'{dgc} is one of 5 official geographic denominations (DGCs) of AOC Côtes de Provence (PDO-FR-A0392; '
            '2 mapped in repo: Cru Sainte-Victoire and La Londe; Fréjus, Pierrefeu and Notre-Dame des Anges are '
            'absent in the repo). Parent AOC Côtes de Provence was recognised on 24 October 1977; current cahier '
            'arrêté 28 July 2025 (AGRT2515047A, JORF 30 July 2025, BO Agri 7 August 2025).'
        ),
        'key_dates': dates,
        'sources': srcs,
    }
    d['completeness']['missing'] = [
        m for m in d['completeness']['missing'] if m in ('boundary', 'hierarchy')
    ] + ['sommelier layer', 'soil units from an official soil map']
    (ROOT / p).write_text(json.dumps(d, ensure_ascii=False, indent=1), 'utf8')


def search_names():
    s = load('data/web/search.json')
    by = {(e['k'], e['id']): e for e in s}
    for row in DGCS:
        rid, local_name, aliases = row[0], row[2], row[-2]
        e = by['region', rid]
        e['t'] = local_name
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in aliases) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for row in DGCS:
        apply_dgc(*row)
    search_names()
    print(len(DGCS), 'regions')
