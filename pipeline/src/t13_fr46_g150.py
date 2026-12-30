"""Tier 13, France DGC Pack 49 (Côtes du Roussillon Villages), group 150 (29 Dec 2026): 4 DGCs (1,733 curated total).

Parent: fr-cotes-du-roussillon-villages (withdrawn in ta-v10-343; left untouched).
Curates all 4 mapped official geographic denominations (4 of 5 official DGCs in cahier II; Latour-de-France has
no repo region entry and is flagged missing, not invented): Caramany, Les Aspres, Lesquerde, Tautavel.
Still dry red only (arrêté of 26 November 2025, JORF 3 December 2025, BO Agri 11 December 2025, AGRT2526031A;
PDO-FR-A0999). Per-DGC encépagement: Caramany and Lesquerde exclude Mourvèdre N and require carbonic maceration
for Carignan N; Les Aspres excludes Lledoner Pelut N, makes Carignan N complementary (≤25%), requires ≥3 varieties
and bans Guyot pruning on Syrah; Tautavel makes Lledoner Pelut N complementary.
Run after t13_fr45_g149.py, before build_curated.py. Safe to run again: every value is set, not appended.
All BO Agri / Légifrance records cited here were read on 28 December 2026.
"""
import json

import batch11_spain_italy as b11
from batch9_usa import ROOT, load

ACC = "2026-12-28"
S = lambda u, t, p, tier="official": {"url": u, "title": t, "publisher": p, "accessed": ACC, "tier": tier}

CDC_CRV = S(
    "https://info.agriculture.gouv.fr/boagri/document_administratif-0987fc2a-14be-4f0a-9bc7-b08cc3abf745/telechargement",
    "Cahier des charges de l’AOC « Côtes du Roussillon Villages » (arrêté du 26 novembre 2025, JORF 3 décembre 2025, BO Agri 11 décembre 2025, AGRT2526031A)",
    "Ministère de l’Agriculture (BO Agri) / INAO",
)
JO_CRV_2025 = S(
    "https://www.legifrance.gouv.fr/jorf/article_jo/JORFARTI000052983292",
    "Arrêté du 26 novembre 2025 homologuant le cahier des charges de l’AOC « Côtes du Roussillon Villages » (JORF n°0283, 3 décembre 2025)",
    "Légifrance / Journal officiel",
)

# (region_id, dgc_name, local_name, permitted_ids, grape_short, grapes_note, communes_txt, site_txt, taste_txt,
#  style_extra, elevage_txt, year_val, year_note, hist_extra, key_dates_extra, aliases)
DGCS = [
    (
        'fr-cotes-du-roussillon-villages-caramany',
        'Caramany',
        'Côtes du Roussillon Villages Caramany',
        ['carignan-noir', 'garnacha-tinta', 'syrah', 'garnacha-peluda'],
        'Syrah, Carignan, Grenache',
        (
            'Still dry red only (cahier III, V.1–V.2, IX.1a): principals Carignan N, Grenache N and Syrah N '
            '(≥80% of holding; Syrah N ≥40%; largest principal ≤70%, Carignan N ≤60%), accessory Lledoner Pelut N '
            '(≤20% in blend); Mourvèdre N is excluded from Caramany. At least 2 varieties in holding and blend '
            '(largest ≤80% in blend); small non-vinifying growers (<1.50 ha, ≥50% principals) exempt from holding '
            'proportions.'
        ),
        '3 communes in Pyrénées-Orientales (cahier IV.1b): Bélesta, Caramany and Cassagnes.',
        'Cahier X.3 places Caramany in the northern Agly/Verdouble sector on gneiss soils whose coolness favours Syrah aromatic finesse.',
        'Cahier X.2 describes black-fruit and spice aromas, supple, fresh and gourmand, notably through the compulsory carbonic maceration of Carignan N.',
        'Carignan N must be vinified by carbonic maceration (IX.2).',
        'Élevage at least until 31 January of the year after harvest, consumer release from 15 February (circulation between approved warehouses from 15 December of harvest year, IX.2 & IX.5).',
        None,
        (
            'AOC Côtes du Roussillon Villages initially recognised by decree of 28 March 1977 (cahier I); cahier '
            'X.1b notes Caramany held DGC status at the 1977 recognition and records parcel-area approval in 1995 '
            '(IV.1b/IV.2b; current cahier homologated by arrêté of 26 November 2025, JORF 3 December 2025).'
        ),
        'Caramany held DGC status at the 1977 recognition (parcel approval 1995).',
        [{'year': 1995, 'event': 'Caramany parcel-area approval (cahier IV.1b/IV.2b)'}],
        ['Côtes du Roussillon Villages Caramany', 'Caramany'],
    ),
    (
        'fr-cotes-du-roussillon-villages-les-aspres',
        'Les Aspres',
        'Côtes du Roussillon Villages Les Aspres',
        ['garnacha-tinta', 'monastrell', 'syrah', 'carignan-noir'],
        'Grenache, Mourvèdre, Syrah',
        (
            'Still dry red only (cahier III, V.1–V.2, VI.1b, IX.1a): principals Grenache N, Mourvèdre N and '
            'Syrah N (each ≤50%, two largest principals together ≤90%, Mourvèdre + Syrah together or separately '
            '≥25%), complementary Carignan N (≤25%); Lledoner Pelut N is excluded from Les Aspres. At least 3 '
            'varieties in holding and blend (two largest together ≤90% in blend); Guyot pruning of Syrah is not '
            'allowed.'
        ),
        (
            '19 communes or parts of communes in Pyrénées-Orientales (cahier IV.1d, 2024 Official Geographic Code): '
            'Bages (part), Banyuls-dels-Aspres (part), Brouilla (part), Elne (part), Fourques, Llupia (part), '
            'Montauriol (part), Ortaffa (part), Passa, Ponteilla (part), Saint-Jean-Lasseille, '
            'Sainte-Colombe-de-la-Commanderie (part), Terrats, Thuir (part), Tordères (part), Tresserre (part), '
            'Trouillas, Villemolaque (part) and Vivès (part).'
        ),
        'Cahier X.3 places Les Aspres in the southern Réart sector on deep, textured soils ensuring sufficient water supply against drought, with at least three varieties giving structure, freshness and amplitude.',
        'Cahier X.2 describes solid, generous reds dominated by ripe fruit and spice, with keeping aptitude and minimum twelve months’ élevage noted (no keeping years stated).',
        'At least 3 varieties required in holding and blend; Guyot pruning of Syrah prohibited (VI.1b).',
        'Élevage at least until 15 September of the year after harvest, consumer release from 1 October (circulation between approved warehouses from 15 December of harvest year, IX.2 & IX.5).',
        2017,
        (
            'Les Aspres joined AOC Côtes du Roussillon Villages as a DGC in 2017 (formerly a Côtes du Roussillon '
            'denomination; parcel approvals 2014/2016; transitional parcel/marketing provisions to 2030 harvest, '
            'cahier X.1b, XI.2–3; current cahier arrêté 26 November 2025, JORF 3 December 2025).'
        ),
        'Formerly a Côtes du Roussillon denomination, Les Aspres joined Côtes du Roussillon Villages in 2017 (transitional provisions to 2030 harvest).',
        [{'year': 2017, 'event': 'Les Aspres recognised as a Côtes du Roussillon Villages DGC (cahier X.1b)'}],
        ['Côtes du Roussillon Villages Les Aspres', 'Les Aspres'],
    ),
    (
        'fr-cotes-du-roussillon-villages-lesquerde',
        'Lesquerde',
        'Côtes du Roussillon Villages Lesquerde',
        ['carignan-noir', 'garnacha-tinta', 'syrah', 'garnacha-peluda'],
        'Syrah, Carignan, Grenache',
        (
            'Still dry red only (cahier III, V.1–V.2, IX.1a): principals Carignan N, Grenache N and Syrah N '
            '(≥80% of holding; Syrah N ≥30%; largest principal ≤70%, Carignan N ≤60%), accessory Lledoner Pelut N '
            '(≤20% in blend); Mourvèdre N is excluded from Lesquerde. At least 2 varieties in holding and blend '
            '(largest ≤80% in blend); small non-vinifying growers (<1.50 ha, ≥50% principals) exempt from holding '
            'proportions.'
        ),
        '3 communes in Pyrénées-Orientales (cahier IV.1e): Lansac, Lesquerde and Rasiguères.',
        'Cahier X.3 places Lesquerde in the northern Agly/Verdouble sector on poor granitic-arena soils at altitude with slow ripening, where Carignan confers a lively character in youth.',
        'Cahier X.2 describes minerality and freshness with red-fruit and pepper notes from Syrah allied to carbonic-maceration Carignan.',
        'Carignan N must be vinified by carbonic maceration (IX.2).',
        'Élevage at least until 31 January of the year after harvest, consumer release from 15 February (circulation between approved warehouses from 15 December of harvest year, IX.2 & IX.5).',
        1995,
        (
            'DGC Lesquerde defined in 1995 (cahier X.1b; parcel approvals 1995, 1996, 2016 and 2025; parent AOC '
            'recognised 28 March 1977; current cahier homologated by arrêté of 26 November 2025, JORF 3 December 2025).'
        ),
        'DGC defined in 1995 (parcel approvals 1995, 1996, 2016, 2025).',
        [{'year': 1995, 'event': 'Lesquerde DGC defined (cahier X.1b)'}],
        ['Côtes du Roussillon Villages Lesquerde', 'Lesquerde'],
    ),
    (
        'fr-cotes-du-roussillon-villages-tautavel',
        'Tautavel',
        'Côtes du Roussillon Villages Tautavel',
        ['carignan-noir', 'garnacha-tinta', 'monastrell', 'syrah', 'garnacha-peluda'],
        'Grenache, Syrah, Mourvèdre',
        (
            'Still dry red only (cahier III, V.1–V.2, IX.1a): principals Carignan N, Grenache N, Mourvèdre N and '
            'Syrah N (≥80% of holding; largest principal ≤70%, Carignan N ≤50%; Mourvèdre + Syrah together or '
            'separately ≥30%; Grenache + Lledoner Pelut together or separately ≥20%), complementary Lledoner Pelut N '
            '(≤20% in blend). At least 2 varieties in holding and blend (largest ≤80% in blend); small non-vinifying '
            'growers (<1.50 ha, ≥50% principals) exempt from holding proportions.'
        ),
        '2 communes in Pyrénées-Orientales (cahier IV.1f): Tautavel and Vingrau.',
        'Cahier X.3 places Tautavel in the northern Verdouble valley on clay-limestone soils, with Grenache on lean stony arid slopes and élevage often under wood.',
        'Cahier X.2 describes complex, persistent reds with ripe fruit, garrigue, spice and powerful tannins suited to twelve months’ élevage after harvest (no keeping years stated).',
        'Lledoner Pelut N is classed as complementary (rather than accessory) and counts with Grenache N toward the ≥20% holding floor (V.1–V.2).',
        'Élevage at least until 15 September of the year after harvest, consumer release from 1 October (circulation between approved warehouses from 15 December of harvest year, IX.2 & IX.5).',
        1997,
        (
            'DGC Tautavel defined in 1997 (cahier X.1b; parcel approvals 1997 and 2016; parent AOC recognised '
            '28 March 1977; current cahier homologated by arrêté of 26 November 2025, JORF 3 December 2025).'
        ),
        'DGC defined in 1997 (parcel approvals 1997, 2016).',
        [{'year': 1997, 'event': 'Tautavel DGC defined (cahier X.1b)'}],
        ['Côtes du Roussillon Villages Tautavel', 'Tautavel'],
    ),
]


def apply_dgc(rid, dgc, local_name, permitted_ids, _gs, grapes_note, _ct, site_txt, _tt, _se, _el,
              year_val, year_note, hist_extra, key_dates_extra, _aliases):
    p = f'data/regions/{rid}.json'
    d = load(p)
    srcs = [CDC_CRV, JO_CRV_2025]
    if year_val is not None:
        d['classification']['year_created'] = {
            'value': year_val,
            'unit': 'year',
            'note': year_note,
            'sources': srcs,
        }
    else:
        d['classification']['year_created'] = {
            'value': None,
            'note': year_note,
        }
    d['grapes']['permitted'] = permitted_ids
    d['grapes']['note'] = grapes_note
    d['grapes']['sources'] = srcs
    d['history'] = {
        'text': (
            f'{dgc} is one of 5 official geographic denominations (DGCs) of AOC Côtes du Roussillon Villages '
            f'(cahier II; this atlas has pages for 4 of the 5, not for Latour-de-France). {site_txt} {hist_extra} Parent AOC Côtes du '
            'Roussillon Villages was initially recognised by decree of 28 March 1977 (cahier homologated by arrêté '
            'of 26 November 2025, JORF 3 December 2025, BO Agri 11 December 2025).'
        ),
        'key_dates': [
            {'year': 1977, 'event': 'AOC Côtes du Roussillon Villages initially recognised (decree of 28 March 1977)'},
            *key_dates_extra,
            {'year': 2025, 'event': 'Current cahier homologated (arrêté of 26 November 2025, JORF 3 December 2025)'},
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
