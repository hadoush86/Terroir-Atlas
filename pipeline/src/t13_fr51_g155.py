"""Tier 13, France DGC Pack 54 (Saint-Chinian), group 155 (29 Dec 2026): 2 DGCs (1,745 curated total).

Parent: fr-saint-chinian (withdrawn in ta-v10-343; left untouched).
Curates both official geographic denominations (2/2 match both directions, exact spelling 2/2, no generic
entry): Berlou, Roquebrun. Still dry red only (arrêté of 9 December 2024, JORF 11 December 2024, BO Agri
19 December 2024; PDO-FR-A0203). DGCs recognised 2 February 2005 (cahier X).
No enrichment cap stated in 2024 cahier IX read, so none is stated. Élevage wording tension (IX to 15 Nov
vs X 'minimum 12 months') resolved using IX dates and flagged.
Run after t13_fr50_g154.py, before build_curated.py. Safe to run again: every value is set, not appended.
All BO Agri / Légifrance records cited here were read on 28 December 2026.
"""
import json

import batch11_spain_italy as b11
from batch9_usa import ROOT, load

ACC = "2026-12-28"
S = lambda u, t, p, tier="official": {"url": u, "title": t, "publisher": p, "accessed": ACC, "tier": tier}

CDC_SC = S(
    "https://info.agriculture.gouv.fr/boagri/document_administratif-7814466a-acd3-408c-b277-b5f50c54e624/telechargement",
    "Cahier des charges de l’AOC « Saint-Chinian » (arrêté du 9 décembre 2024, JORF 11 décembre 2024, BO Agri 19 décembre 2024)",
    "Ministère de l’Agriculture (BO Agri) / INAO",
)
JO_SC_2024 = S(
    "https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000050764002",
    "Arrêté du 9 décembre 2024 homologuant le cahier des charges de l’AOC « Saint-Chinian » (JORF 11 décembre 2024)",
    "Légifrance / Journal officiel",
)

# (region_id, dgc_name, local_name, permitted_ids, grape_short, grapes_txt, style_txt, levels_txt,
#  communes_txt, taste_txt, aliases)
DGCS = [
    (
        'fr-saint-chinian-berlou',
        'Berlou',
        'Saint-Chinian Berlou',
        ['garnacha-tinta', 'monastrell', 'syrah', 'carignan-noir'],
        'Grenache, Mourvèdre, Syrah',
        (
            'Still dry red only (cahier III, V & IX): principals Grenache N, Mourvèdre N and Syrah N (≥60% of '
            'planting; Grenache and Syrah each ≥20%), complementary Carignan N (≥30% of planting). Blend: ≥2 '
            'varieties, principals ≥40%, Carignan ≥10%. Non-vinifying growers ≤1.50 ha exempt from proportion rules.'
        ),
        (
            'Still dry red only (cahier III & IX): finished fermentable sugar ≤3 g/l (≤4 g/l if natural alcohol '
            '>14%), malic acid ≤0.4 g/l; hand-harvested and transported whole; destemming obligatory for long '
            'classic vinification; wood pieces and thermal treatment >40 °C banned. Labels may add « Languedoc » '
            'at half character size (XII.2).'
        ),
        (
            'Saint-Chinian DGC (VDQS 1951; AOC 5 May 1982; DGC parcel area 11–12 February 2004; DGC recognised '
            '2 February 2005; cahier arrêté 9 December 2024, JORF 11 December 2024, BO Agri 19 December 2024): '
            'yield 40 hl/ha (ceiling 50) vs parent red 45 (54); density ≥4,000 vines/ha; parcel load ≤7,500 kg/ha '
            '(irrigated ≤5,500); short pruning max 6 spurs × 1 bud; vines from 9th year after planting (8th after '
            'grafting, VIII.3); must sugar ≥207 g/l (Carignan ≥214 g/l; ≥12.5% natural); élevage at least until '
            '15 November following harvest, release from 1 December (IX dates; minimum before sale, not keeping '
            'years; cahier X also mentions 12 months). No max-alcohol-after-enrichment cap stated in 2024 cahier IX.'
        ),
        '5 communes in Hérault (cahier IV.1b, 2023 code): Berlou, Cessenon-sur-Orb, Prades-sur-Vernazobre, Roquebrun and Vieussan.',
        (
            'Schist-sector note (cahier X; no full modern Berlou-only tasting sheet): schist reds tend toward low '
            'acidity, dark robe, complex and often smoky notes; Berlou is marked by Carignan (cahier X quotes a '
            '1904 guide describing Berlou as lively, fine, bouqueted and full-bodied).'
        ),
        ['Saint-Chinian Berlou', 'Saint-Chinian-Berlou', 'Berlou'],
    ),
    (
        'fr-saint-chinian-roquebrun',
        'Roquebrun',
        'Saint-Chinian Roquebrun',
        ['garnacha-tinta', 'syrah', 'carignan-noir', 'monastrell'],
        'Grenache, Syrah, Carignan',
        (
            'Still dry red only (cahier III, V & IX): principals Grenache N and Syrah N; accessories Carignan N '
            'and Mourvèdre N. Planting: Grenache + Mourvèdre + Syrah ≥70%, Syrah ≥25%, Grenache ≥20%, Mourvèdre '
            '≤30%. Blend: ≥2 principal varieties, principals majority. Non-vinifying growers ≤1.50 ha exempt '
            'from proportion rules.'
        ),
        (
            'Still dry red only (cahier III & IX): finished fermentable sugar ≤3 g/l (≤4 g/l if natural alcohol '
            '>14%), malic acid ≤0.4 g/l; hand-harvested and transported whole; wood pieces and thermal treatment '
            '>40 °C banned. Labels may add « Languedoc » at half character size (XII.2).'
        ),
        (
            'Saint-Chinian DGC (VDQS 1951; AOC 5 May 1982; DGC parcel area 11–12 February 2004; DGC recognised '
            '2 February 2005; cahier arrêté 9 December 2024, JORF 11 December 2024, BO Agri 19 December 2024): '
            'yield 40 hl/ha (ceiling 50) vs parent red 45 (54); density ≥4,000 vines/ha; parcel load ≤7,500 kg/ha '
            '(irrigated ≤5,500); short pruning max 6 spurs × 1 bud; vine age from 4th year for Grenache/Mourvèdre/'
            'Syrah and 9th year for Carignan (VIII.3); must sugar ≥207 g/l (≥12.5% natural); élevage at least '
            'until 15 November following harvest, release from 1 December (IX dates; minimum before sale, not '
            'keeping years; cahier X also mentions 12 months). No max-alcohol-after-enrichment cap stated in 2024 cahier IX.'
        ),
        '4 communes in Hérault (cahier IV.1c, 2023 code): Cessenon-sur-Orb, Roquebrun, Saint-Nazaire-de-Ladarez and Vieussan.',
        (
            'Schist-sector note (cahier X; no Roquebrun-only tasting note stated): schist-sector reds tend toward '
            'low acidity, dark robe, complex and often smoky notes.'
        ),
        ['Saint-Chinian Roquebrun', 'Saint-Chinian-Roquebrun', 'Roquebrun'],
    ),
]


def apply_dgc(rid, dgc, local_name, permitted_ids, _gs, grapes_txt, _st, _lv, _ct, _tt, _aliases):
    p = f'data/regions/{rid}.json'
    d = load(p)
    srcs = [CDC_SC, JO_SC_2024]
    d['classification']['year_created'] = {
        'value': 2005,
        'unit': 'year',
        'note': (
            f'DGC {dgc} recognised on 2 February 2005 (cahier X; parcel area approved 11–12 February 2004). '
            'Parent AOC Saint-Chinian recognised by decree of 5 May 1982 (VDQS 1951); current cahier arrêté '
            'of 9 December 2024 (JORF 11 December 2024, BO Agri 19 December 2024).'
        ),
        'sources': srcs,
    }
    d['grapes']['permitted'] = permitted_ids
    d['grapes']['note'] = grapes_txt
    d['grapes']['sources'] = srcs
    d['history'] = {
        'text': (
            f'{dgc} is one of 2 official geographic denominations (DGCs) of AOC Saint-Chinian (cahier II; '
            '2/2 mapped in repo). Both DGCs sit on the schist sector and were recognised on 2 February 2005 '
            '(distinct grape, proportion and vine-age rules; do not merge). Parent AOC Saint-Chinian was '
            'recognised on 5 May 1982 (VDQS 1951; current cahier arrêté 9 December 2024, JORF 11 December 2024).'
        ),
        'key_dates': [
            {'year': 1982, 'event': 'AOC Saint-Chinian recognised (decree of 5 May 1982)'},
            {'year': 2005, 'event': f'DGC {dgc} recognised (2 February 2005, cahier X)'},
            {'year': 2024, 'event': 'Current cahier homologated (arrêté of 9 December 2024, JORF 11 December 2024)'},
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
    for row in DGCS:
        rid, aliases = row[0], row[-1]
        e = by['region', rid]
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in aliases) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for row in DGCS:
        apply_dgc(*row)
    search_names()
    print(len(DGCS), 'regions')
