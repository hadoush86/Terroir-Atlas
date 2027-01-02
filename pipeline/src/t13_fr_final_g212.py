"""Tier 13, France Final Collective Climat & Style/Colour Parcel Layers,
group 212 (1 Jan 2027): +8 curated guides (2,556 curated total; FRANCE 100% COMPLETE).

Covers the final 8 remaining French INAO delimitation layers:
  - 2 Mâconnais collective climat layers:
      Pouilly-Fuissé complété par une dénomination de climat
      Viré-Clessé complété par une dénomination de climat
  - 1 collective village tier:
      Beaujolais Villages
  - 5 style/colour parcel layers:
      Languedoc (Blanc)
      Languedoc (Rouge et Rosé)
      Marsannay (rosé)
      Marsannay (rouge et blanc)
      Saumur (mousseux)

Each layer is labelled as what it is in classification.national_tier, data/web/regions.json (nt),
data/web/search.json (s), and body copy — never as a single vineyard or single climat.

Sources: official INAO cahiers des charges & fiches produit, Légifrance, BO Agri, eAmbrosia, Inter Beaujolais,
Vins de Loire. Accessed 2027-01-01.
Run before build_curated.py. Safe to run again: idempotent.
"""
import json

from batch9_usa import ROOT
import batch11_spain_italy as b11

ACC = '2027-01-01'


def _s(url, title, publisher):
    return {'url': url, 'title': title, 'publisher': publisher, 'accessed': ACC, 'tier': 'official'}


FR_FINAL = [
    {
        'id': 'fr-pouilly-fuisse-complete-par-une-denomination-de-climat',
        'local': 'Pouilly-Fuissé complété par une dénomination de climat',
        'national_tier': 'Collective climat tier',
        'status_note': 'Collective village-level climat-naming layer within AOC Pouilly-Fuissé (distinct from premier cru climats)',
        'tier_note': (
            'Collective climat tier of AOC Pouilly-Fuissé mapping parcels authorised to append a registered '
            'climat (lieu-dit) name on the label; not a single vineyard and distinct from the 22 premier cru climats.'
        ),
        'parent': 'fr-pouilly-fuisse',
        'parent_name': 'Pouilly-Fuissé',
        'wine': 'Pouilly-Fuissé (Collective Climat Tier)',
        'colour': 'White',
        'tmode': 'white',
        'grape': 'Chardonnay',
        'taste': (
            'Per the checked AOC Pouilly-Fuissé cahier des charges (X.2, eAmbrosia att. 5689): pale gold dry '
            'white Chardonnay with floral, citrus, and white-fruit notes evolving toward mineral and toasted '
            'nuances with age.'
        ),
        'age': 'Per the AOC Pouilly-Fuissé cahier des charges (X.2, att. 5689): wines can keep up to 20 years and more.',
        'style': (
            'Collective climat-naming layer of AOC Pouilly-Fuissé — not a single vineyard, and distinct from '
            'Pouilly-Fuissé’s 22 classified premier cru climats. Under the AOC Pouilly-Fuissé cahier des charges '
            '(PDO-FR-A0653), parcels within this layer produce dry still white wines eligible to append a '
            'registered climat (lieu-dit) name after Pouilly-Fuissé: minimum natural alcohol 11.0% vol. (maximum '
            '13.5% total after enrichment), finished fermentable sugar ≤3 g/L (or ≤4 g/L if total acidity '
            '≥4.13 g/L tartaric acid), and irrigation prohibited.'
        ),
        'grapes': (
            'Still white wine only under the AOC Pouilly-Fuissé cahier des charges (cahier III & V): 100% '
            'Chardonnay B, with no accessory varieties.'
        ),
        'levels': (
            'Collective village-level climat layer within AOC Pouilly-Fuissé (PDO-FR-A0653, recognised '
            '11 September 1936; cahier homologated by arrêté of 5 November 2020, JORF 21 November 2020). Sits '
            'alongside plain village Pouilly-Fuissé and below the collective premier cru tier (22 classified '
            'premier cru climats).'
        ),
        'area': (
            'Collective delimited climat parcel area across the four communes of AOC Pouilly-Fuissé — Chaintré, '
            'Fuissé, Solutré-Pouilly, and Vergisson — in Saône-et-Loire (Mâconnais, southern Burgundy).'
        ),
        'year': 1936,
        'year_note': (
            'AOC Pouilly-Fuissé recognised 11 September 1936; current cahier des charges homologated by arrêté '
            'of 5 November 2020 (JORF 21 November 2020).'
        ),
        'hist': (
            'Pouilly-Fuissé complété par une dénomination de climat is INAO’s collective parcel layer for '
            'village-level Pouilly-Fuissé wines bearing a registered climat name across Chaintré, Fuissé, '
            'Solutré-Pouilly, and Vergisson (Saône-et-Loire, Mâconnais) — distinct from the 22 premier cru '
            'climats added in the 2020 cahier des charges.'
        ),
        'dates': [
            {'year': 1936, 'event': 'AOC Pouilly-Fuissé recognised (11 September 1936)'},
            {'year': 2020, 'event': 'Updated cahier des charges homologated (arrêté of 5 November 2020)'},
        ],
        'srcs': [
            _s(
                'https://www.inao.gouv.fr/produit/pouilly-fuisse-complete-par-une-denomination-de-climat-17636',
                'Fiche produit INAO : Pouilly-Fuissé complété par une dénomination de climat',
                'Institut national de l’origine et de la qualité (INAO)',
            ),
            _s(
                'https://ec.europa.eu/geographical-indications-register/eambrosia-public-api/api/v1/attachments/5689',
                'Cahier des charges de l’AOC Pouilly-Fuissé (PDO-FR-A0653, eAmbrosia attachment 5689)',
                'INAO / Ministère de l’Agriculture, via European Commission eAmbrosia',
            ),
        ],
        'try': [
            {'id': 'fr-pouilly-fuisse', 'why': 'Parent village AOC Pouilly-Fuissé'},
            {'id': 'fr-pouilly-fuisse-premier-cru', 'why': 'Collective premier cru tier of Pouilly-Fuissé (22 climats)'},
            {'id': 'fr-vire-clesse-complete-par-une-denomination-de-climat', 'why': 'Fellow Mâconnais collective climat tier'},
        ],
        'aliases': [
            'Pouilly-Fuissé complété par une dénomination de climat',
            'Pouilly-Fuisse climat',
            'Pouilly-Fuissé climat',
        ],
    },
    {
        'id': 'fr-vire-clesse-complete-par-une-denomination-de-climat',
        'local': 'Viré-Clessé complété par une dénomination de climat',
        'national_tier': 'Collective climat tier',
        'status_note': 'Collective climat-naming layer within AOC Viré-Clessé (Saône-et-Loire, Mâconnais)',
        'tier_note': (
            'Collective climat tier of AOC Viré-Clessé mapping parcels authorised to append a registered '
            'climat name on the label; not a single vineyard.'
        ),
        'parent': 'fr-vire-clesse',
        'parent_name': 'Viré-Clessé',
        'wine': 'Viré-Clessé (Collective Climat Tier)',
        'colour': 'White',
        'tmode': 'white',
        'grape': 'Chardonnay',
        'taste': (
            'Per the INAO product sheet: dry or demi-sec white wines with a green-gold to gold colour, white and '
            'yellow blossom aromas and mineral notes (candied fruit notes in demi-sec / levrouté styles).'
        ),
        'style': (
            'Collective climat-naming layer of AOC Viré-Clessé — not a single vineyard. Under the AOC Viré-Clessé '
            'cahier des charges (PDO-FR-A0661, updated by arrêté of 27 July 2026, BO Agri 13 August 2026), wines '
            'from delimited climat parcels may append the climat name to Viré-Clessé. Dry or demi-sec still white '
            'wines only (including local botrytised levrouté styles); for climat-labelled wines, minimum grape '
            'sugar is 195 g/L must and minimum natural alcohol is 12.0% vol. (vs 187 g/L and 11.5% for plain '
            'Viré-Clessé; maximum 13.5% total after enrichment; levrouté 246 g/L and 15.0% vol.), dry finished '
            'sugar ≤3 g/L (or ≤4 g/L if total acidity ≥4.13 g/L tartaric acid), with a tighter yield limit for '
            'climat-labelled wines than plain Viré-Clessé.'
        ),
        'grapes': (
            'Still white wine only under the 27 July 2026 AOC Viré-Clessé cahier des charges (V.1°): '
            'Chardonnay B principal; Aligoté B, Pinot Blanc B, and Pinot Gris G accessory (≤10%), plus '
            'Melon B and Sacy B permitted as VIFA under INAO convention (≤5% vineyard, ≤10% blend).'
        ),
        'age': 'Per the 27 July 2026 AOC Viré-Clessé cahier des charges (X.2): wines keep up to 10 years and more.',
        'levels': (
            'Collective climat tier within village AOC Viré-Clessé (PDO-FR-A0661, recognised 1999 from the former '
            'Mâcon-Viré and Mâcon-Clessé village denominations; current cahier homologated by arrêté of 27 July '
            '2026, NOR AGRT2617945A, BO n°33 of 13 August 2026).'
        ),
        'area': (
            'Collective delimited climat parcel area across the four communes of AOC Viré-Clessé — Clessé, Laizé, '
            'Montbellet, and Viré — on north-south limestone slopes in Saône-et-Loire (Mâconnais, southern Burgundy).'
        ),
        'year': 1999,
        'year_note': (
            'AOC Viré-Clessé recognised in 1999; current cahier des charges homologated by arrêté of 27 July 2026 '
            '(NOR AGRT2617945A, BO Agri 13 August 2026).'
        ),
        'hist': (
            'Viré-Clessé complété par une dénomination de climat is INAO’s collective parcel layer for AOC '
            'Viré-Clessé wines bearing a registered climat name across Clessé, Laizé, Montbellet, and Viré. '
            'Created in 1999 from the historic Mâcon-Viré and Mâcon-Clessé denominations, AOC Viré-Clessé is '
            'governed by its cahier des charges homologated on 27 July 2026.'
        ),
        'dates': [
            {'year': 1999, 'event': 'AOC Viré-Clessé recognised (1999)'},
            {'year': 2026, 'event': 'Updated cahier des charges homologated (arrêté of 27 July 2026, BO Agri 13 August 2026)'},
        ],
        'srcs': [
            _s(
                'https://www.inao.gouv.fr/produit/vire-clesse-complete-par-une-denomination-de-climat-14458',
                'Fiche produit INAO : Viré-Clessé complété par une dénomination de climat (arrêté du 27 juillet 2026)',
                'Institut national de l’origine et de la qualité (INAO)',
            ),
            _s(
                'https://info.agriculture.gouv.fr/boagri/document_administratif-2b209636-0166-45c9-b5cc-a1e577a8f252/telechargement',
                'Cahier des charges de l’AOC Viré-Clessé (arrêté du 27 juillet 2026, JORF 30 juillet 2026, BO Agri 13 août 2026)',
                'Ministère de l’agriculture, Bulletin officiel (INAO cahier des charges)',
            ),
        ],
        'try': [
            {'id': 'fr-vire-clesse', 'why': 'Parent village AOC Viré-Clessé'},
            {'id': 'fr-pouilly-fuisse-complete-par-une-denomination-de-climat', 'why': 'Fellow Mâconnais collective climat tier'},
            {'id': 'fr-macon-villages', 'why': 'Collective Mâcon Villages white tier surrounding Viré-Clessé'},
        ],
        'aliases': [
            'Viré-Clessé complété par une dénomination de climat',
            'Vire-Clesse climat',
            'Viré-Clessé climat',
        ],
    },
    {
        'id': 'fr-beaujolais-villages',
        'local': 'Beaujolais Villages',
        'national_tier': 'Collective village tier',
        'status_note': 'Collective « Villages » tier within AOC Beaujolais across 38 northern communes (Rhône & Saône-et-Loire)',
        'tier_note': (
            'Collective « Villages » tier of AOC Beaujolais spanning 38 northern communes; not a single village '
            'or single vineyard.'
        ),
        'parent': 'fr-beaujolais',
        'parent_name': 'Beaujolais',
        'wine': 'Beaujolais Villages (Collective Village Tier)',
        'colour': 'Red, rosé and white',
        'tmode': 'mix',
        'grape': 'Gamay, Chardonnay',
        'taste': (
            'Per the 2 September 2022 AOC Beaujolais cahier des charges (X.2): deeper colour than regional '
            'Beaujolais, clean aromatic nose, and a powerful, structured, harmonious palate.'
        ),
        'age': 'Per the 2 September 2022 AOC Beaujolais cahier des charges (X.2): Beaujolais Villages wines can keep for several years.',
        'style': (
            'Collective « Villages » tier within AOC Beaujolais covering 38 northern communes — not a single '
            'village or single vineyard. Still dry red, rosé, and white wines under the AOC Beaujolais cahier '
            'des charges (arrêté of 2 September 2022, BO MASA 15 September 2022; primeur/nouveau applies to red '
            'and rosé only, not white, per cahier III.3°): stricter ripeness and yield limits than generic '
            'Beaujolais — red minimum grape sugar 180 g/L must (10.5% vol.), rosé 170 g/L (10.5% vol.), white '
            '178 g/L (11.0% vol.); red/rosé base yield 58 hl/ha; white base yield 66 hl/ha (ceiling 73 hl/ha); '
            'finished fermentable sugar ≤3 g/L (or ≤4 g/L for whites with total acidity ≥2.7 g/L H₂SO₄); '
            'irrigation prohibited.'
        ),
        'grapes': (
            'Parent AOC Beaujolais rules (cahier V): red and rosé led by Gamay N principal (with accessory '
            'varieties permitted within statutory caps); white led by Chardonnay B.'
        ),
        'levels': (
            'Collective « Villages » mention within AOC Beaujolais (PDO-FR-A0934, recognised 12 September 1937; '
            'cahier homologated by arrêté of 2 September 2022, BO MASA 15 September 2022), sitting between '
            'regional AOC Beaujolais (88 communes) and the 10 standalone Beaujolais Crus. Thirty of the 38 '
            'communes may also append their commune name under Villages rules.'
        ),
        'area': (
            'Collective delimited area covering 38 communes in the northern granitic and schistose hills of '
            'Beaujolais across the departments of Rhône and Saône-et-Loire.'
        ),
        'year': 1937,
        'year_note': (
            'AOC Beaujolais recognised 12 September 1937; unified cahier des charges including Beaujolais '
            'Villages homologated by arrêté of 2 September 2022 (BO MASA 15 September 2022).'
        ),
        'hist': (
            'Beaujolais Villages is the collective northern-hills tier of AOC Beaujolais spanning 38 communes '
            'in Rhône and Saône-et-Loire. Governed alongside regional Beaujolais (recognised 12 September 1937) '
            'in the unified cahier des charges (arrêté of 2 September 2022), it sets higher ripeness minimums '
            'and lower base yields than generic Beaujolais.'
        ),
        'dates': [
            {'year': 1937, 'event': 'AOC Beaujolais recognised (12 September 1937)'},
            {'year': 2022, 'event': 'Updated AOC Beaujolais cahier des charges homologated (2 September 2022)'},
        ],
        'srcs': [
            _s(
                'https://info.agriculture.gouv.fr/boagri/document_administratif-fc518a15-dce5-4d62-b5f6-18cdbc38c8f2/telechargement',
                'Cahier des charges de l’AOP « Beaujolais » (arrêté du 2 septembre 2022, BO MASA 15 septembre 2022)',
                'Ministère de l’agriculture, Bulletin officiel (INAO cahier des charges)',
            ),
            _s(
                'https://www.beaujolais.com/en/appellation/beaujolais/',
                'Beaujolais appellation overview',
                'Inter Beaujolais',
            ),
        ],
        'try': [
            {'id': 'fr-beaujolais', 'why': 'Parent regional AOC Beaujolais (88 communes)'},
            {'id': 'fr-morgon', 'why': 'One of the 10 standalone Beaujolais Crus within the northern hills'},
            {'id': 'fr-macon-villages', 'why': 'Neighbouring collective Villages tier immediately north in Burgundy'},
        ],
        'aliases': ['Beaujolais Villages', 'Beaujolais-Villages'],
    },
    {
        'id': 'fr-languedoc-blanc',
        'local': 'Languedoc (Blanc)',
        'national_tier': 'White-wine parcel layer',
        'status_note': 'INAO white-wine parcel delimitation layer within regional AOC Languedoc',
        'tier_note': (
            'INAO colour-specific parcel layer for still dry white wines of regional AOC Languedoc across '
            'Aude, Gard, Hérault, and Pyrénées-Orientales; not a single vineyard or sub-appellation.'
        ),
        'parent': 'fr-languedoc',
        'parent_name': 'Languedoc',
        'wine': 'Languedoc (Blanc) (White-Wine Parcel Layer)',
        'colour': 'White',
        'tmode': 'white',
        'grape': 'Grenache Blanc, Bourboulenc, Clairette',
        'taste': (
            'Per the INAO Languedoc blanc product sheet: bright, fresh dry white blends with aromas of white '
            'flowers, citrus, and exotic fruit.'
        ),
        'style': (
            'INAO white-wine parcel delimitation layer of regional AOC Languedoc — not a single vineyard or '
            'separate sub-appellation (AOC Languedoc has no white-wine DGC). Under the 11 August 2026 cahier '
            'des charges (JORF 15 August 2026, BO Agri 20 August 2026), Languedoc blanc wines are dry still '
            'blends of at least two grape varieties, with base yield 60 hl/ha (ceiling 70 hl/ha) and minimum '
            'planting density 4,000 vines/ha.'
        ),
        'grapes': (
            'White-wine blend rules under the AOC Languedoc cahier des charges (cahier V): principal varieties '
            'Bourboulenc B, Clairette B, Grenache Blanc B, Marsanne B, Piquepoul Blanc B, Roussanne B, Tourbat B, '
            'and Vermentino B (at least two principal varieties in the vineyard, principal varieties majority in '
            'the blend, no single variety >80%), with accessory white/grey varieties including Macabeu B, Terret '
            'Blanc B, Viognier B, and Muscat à Petits Grains B (≤5% in blend).'
        ),
        'levels': (
            'White-wine parcel layer within regional AOC Languedoc (PDO-FR-A0922; recognised 24 December 1985 as '
            'Coteaux du Languedoc, renamed Languedoc 30 April 2007; current cahier homologated by arrêté of '
            '11 August 2026, NOR AGRT2607507A, BO Agri 20 August 2026).'
        ),
        'area': (
            'INAO white-wine delimited parcel area spanning the four Mediterranean departments of AOC Languedoc: '
            'Aude, Gard, Hérault, and Pyrénées-Orientales (Occitanie).'
        ),
        'year': 1985,
        'year_note': (
            'AOC Coteaux du Languedoc recognised 24 December 1985; renamed Languedoc 30 April 2007; current '
            'cahier des charges homologated by arrêté of 11 August 2026 (BO Agri 20 August 2026).'
        ),
        'hist': (
            'Languedoc (Blanc) is INAO’s white-wine parcel delimitation layer for regional AOC Languedoc across '
            'Aude, Gard, Hérault, and Pyrénées-Orientales. Recognised in 1985 as Coteaux du Languedoc and renamed '
            'Languedoc in 2007, its current cahier des charges was homologated on 11 August 2026.'
        ),
        'dates': [
            {'year': 1985, 'event': 'AOC Coteaux du Languedoc recognised (24 December 1985)'},
            {'year': 2007, 'event': 'Appellation renamed AOC Languedoc (30 April 2007)'},
            {'year': 2026, 'event': 'Updated cahier des charges homologated (arrêté of 11 August 2026, BO Agri 20 August 2026)'},
        ],
        'srcs': [
            _s(
                'https://info.agriculture.gouv.fr/boagri/document_administratif-ec0fa131-4766-401d-9f09-aa0f942d6504/telechargement',
                'Cahier des charges de l’AOC « Languedoc » (arrêté du 11 août 2026, JORF 15 août 2026, BO Agri 20 août 2026)',
                'Ministère de l’agriculture, Bulletin officiel (INAO cahier des charges)',
            ),
            _s(
                'https://www.inao.gouv.fr/produit/languedoc-blanc-23326',
                'Fiche produit INAO : Languedoc blanc (arrêté du 11 août 2026)',
                'Institut national de l’origine et de la qualité (INAO)',
            ),
        ],
        'try': [
            {'id': 'fr-languedoc', 'why': 'Parent regional AOC Languedoc (all three colours)'},
            {'id': 'fr-languedoc-rouge-et-rose', 'why': 'Companion red and rosé parcel layer of AOC Languedoc'},
            {'id': 'fr-picpoul-de-pinet', 'why': 'Standalone coastal white-only AOC within the Languedoc basin'},
        ],
        'aliases': ['Languedoc (Blanc)', 'Languedoc Blanc', 'Languedoc blanc'],
    },
    {
        'id': 'fr-languedoc-rouge-et-rose',
        'local': 'Languedoc (Rouge et Rosé)',
        'national_tier': 'Red & rosé parcel layer',
        'status_note': 'INAO red-and-rosé parcel delimitation layer within regional AOC Languedoc',
        'tier_note': (
            'INAO colour-specific parcel layer for still dry red and rosé wines of regional AOC Languedoc across '
            'Aude, Gard, Hérault, and Pyrénées-Orientales; not a single vineyard or sub-appellation.'
        ),
        'parent': 'fr-languedoc',
        'parent_name': 'Languedoc',
        'wine': 'Languedoc (Rouge et Rosé) (Red & Rosé Parcel Layer)',
        'colour': 'Red and rosé',
        'tmode': 'mix',
        'grape': 'Grenache, Syrah, Mourvèdre',
        'taste': (
            'Per the INAO Languedoc product sheet: medium-to-deep reds with red fruit, spice, and toasted notes; '
            'bright, round, aromatic rosés.'
        ),
        'style': (
            'INAO red-and-rosé parcel delimitation layer of regional AOC Languedoc — not a single vineyard or '
            'separate sub-appellation. Under the 11 August 2026 cahier des charges (JORF 15 August 2026, BO Agri '
            '20 August 2026), Languedoc red and rosé wines are dry still blends of at least two grape varieties '
            '(plus primeur/nouveau red and rosé), with base yields of 50 hl/ha for reds and 54 hl/ha for rosés '
            '(ceiling 60 hl/ha) and minimum planting density 4,000 vines/ha.'
        ),
        'grapes': (
            'Red and rosé blend rules under the AOC Languedoc cahier des charges (cahier V): principal varieties '
            'Grenache N, Lledoner Pelut N, Mourvèdre N, and Syrah N (≥50% of vineyard combined; Mourvèdre + Syrah '
            '≥20%), with accessory Carignan N (≤40%), Cinsaut N (≤40%), Counoise N, Morrastel N, and (for rosé) '
            'permitted white and grey accessory varieties.'
        ),
        'levels': (
            'Red-and-rosé parcel layer within regional AOC Languedoc (PDO-FR-A0922; recognised 24 December 1985 '
            'as Coteaux du Languedoc, renamed Languedoc 30 April 2007; current cahier homologated by arrêté of '
            '11 August 2026, BO Agri 20 August 2026). Nine named Languedoc DGCs sit above this regional tier for '
            'red or red/rosé wines.'
        ),
        'area': (
            'INAO red-and-rosé delimited parcel area spanning the four Mediterranean departments of AOC Languedoc: '
            'Aude, Gard, Hérault, and Pyrénées-Orientales (Occitanie).'
        ),
        'year': 1985,
        'year_note': (
            'AOC Coteaux du Languedoc recognised 24 December 1985; renamed Languedoc 30 April 2007; current '
            'cahier des charges homologated by arrêté of 11 August 2026 (BO Agri 20 August 2026).'
        ),
        'hist': (
            'Languedoc (Rouge et Rosé) is INAO’s red-and-rosé parcel delimitation layer for regional AOC Languedoc '
            'across Aude, Gard, Hérault, and Pyrénées-Orientales. Recognised in 1985 as Coteaux du Languedoc and '
            'renamed Languedoc in 2007, its current cahier des charges was homologated on 11 August 2026.'
        ),
        'dates': [
            {'year': 1985, 'event': 'AOC Coteaux du Languedoc recognised (24 December 1985)'},
            {'year': 2007, 'event': 'Appellation renamed AOC Languedoc (30 April 2007)'},
            {'year': 2026, 'event': 'Updated cahier des charges homologated (arrêté of 11 August 2026, BO Agri 20 August 2026)'},
        ],
        'srcs': [
            _s(
                'https://info.agriculture.gouv.fr/boagri/document_administratif-ec0fa131-4766-401d-9f09-aa0f942d6504/telechargement',
                'Cahier des charges de l’AOC « Languedoc » (arrêté du 11 août 2026, JORF 15 août 2026, BO Agri 20 août 2026)',
                'Ministère de l’agriculture, Bulletin officiel (INAO cahier des charges)',
            ),
            _s(
                'https://info.agriculture.gouv.fr/boagri/historique/26-08-1014',
                'BO Agri sommaire 13–20 août 2026 — Cahier des charges AOC « Languedoc » (AGRT2607507A)',
                'Ministère de l’agriculture, Bulletin officiel',
            ),
        ],
        'try': [
            {'id': 'fr-languedoc', 'why': 'Parent regional AOC Languedoc (all three colours)'},
            {'id': 'fr-languedoc-blanc', 'why': 'Companion white-wine parcel layer of AOC Languedoc'},
            {'id': 'fr-languedoc-pezenas', 'why': 'One of the named red-wine DGCs within AOC Languedoc'},
        ],
        'aliases': ['Languedoc (Rouge et Rosé)', 'Languedoc Rouge et Rosé', 'Languedoc Rouge et Rose'],
    },
    {
        'id': 'fr-marsannay-rose',
        'local': 'Marsannay (rosé)',
        'national_tier': 'Rosé parcel layer',
        'status_note': 'INAO rosé-wine parcel delimitation layer within village AOC Marsannay (Côte de Nuits, Burgundy)',
        'tier_note': (
            'INAO colour-specific parcel layer for still dry rosé wines of village AOC Marsannay across Chenôve, '
            'Couchey, and Marsannay-la-Côte; not a single vineyard or premier cru climat.'
        ),
        'parent': 'fr-marsannay',
        'parent_name': 'Marsannay',
        'wine': 'Marsannay (rosé) (Rosé Parcel Layer)',
        'colour': 'Rosé',
        'tmode': 'rose',
        'grape': 'Pinot Noir, Pinot Gris',
        'taste': (
            'Per the AOC Marsannay cahier des charges (arrêté of 26 November 2019, X.2): tender and fruity '
            'dry rosé showing peach and red-fruit aromas balanced by crisp liveliness.'
        ),
        'style': (
            'INAO rosé-wine parcel delimitation layer of village AOC Marsannay — not a single vineyard (Marsannay '
            'is the only Burgundy village AOC permitted to produce red, white, and rosé wines under one communal '
            'name, with a broader delimited rosé parcel area of ~363 ha across the three communes). Under the '
            'cahier des charges (Décret n° 2011-1348 as amended by arrêté of 26 November 2019, JORF 4 December '
            '2019, BO Agri 28 May 2020, PDO-FR-A0175): still dry rosé only, minimum grape sugar 180 g/L must, '
            'minimum natural alcohol 10.5% vol. (maximum 13.0% total after enrichment), base yield 60 hl/ha '
            '(ceiling 65 hl/ha), minimum planting density 9,000 vines/ha, and irrigation prohibited.'
        ),
        'grapes': (
            'Rosé-wine rules under the AOC Marsannay cahier des charges (arrêté of 26 November 2019, cahier V): '
            'principal varieties Pinot Noir N and Pinot Gris G; accessory varieties Chardonnay B and Pinot Blanc B '
            '(≤15% in the blend).'
        ),
        'levels': (
            'Rosé-wine parcel layer within village AOC Marsannay (PDO-FR-A0175, recognised 1987; cahier '
            'amended by arrêté of 26 November 2019, JORF 4 December 2019, BO Agri 28 May 2020). Distinct parcel '
            'delimitation (~362.99 ha) from Marsannay (rouge et blanc); AOC Marsannay has no classified premier '
            'cru climats in its current cahier.'
        ),
        'area': (
            'INAO rosé-wine delimited parcel area (~362.99 ha) across the three communes of Chenôve, Couchey, and '
            'Marsannay-la-Côte in Côte-d’Or (northernmost village AOC of the Côte de Nuits, Burgundy).'
        ),
        'year': 1987,
        'year_note': (
            'AOC Marsannay recognised in 1987; cahier des charges amended by arrêté of 26 November 2019 '
            '(JORF 4 December 2019, BO Agri 28 May 2020, PDO-FR-A0175).'
        ),
        'hist': (
            'Marsannay (rosé) is INAO’s rosé-wine parcel delimitation layer (~362.99 ha) within village AOC '
            'Marsannay across Chenôve, Couchey, and Marsannay-la-Côte (Côte-d’Or, Côte de Nuits, Burgundy). '
            'Recognised in 1987 and governed by the cahier des charges amended by arrêté of 26 November 2019, '
            'Marsannay is uniquely authorised among Burgundy village AOCs to produce rosé alongside red and white wines.'
        ),
        'dates': [
            {'year': 1987, 'event': 'AOC Marsannay recognised (1987)'},
            {'year': 2019, 'event': 'Amended cahier des charges homologated by arrêté of 26 November 2019 (JORF 4 December 2019)'},
        ],
        'srcs': [
            _s(
                'https://www.legifrance.gouv.fr/jorf/article_jo/JORFARTI000039447039',
                'Arrêté du 26 novembre 2019 homologuant le cahier des charges de l’AOC Marsannay (JORF 4 décembre 2019)',
                'Légifrance, République française',
            ),
            _s(
                'https://www.cavb.fr/wp-content/uploads/2021/11/CDC-Marsannay-26-11-2019.pdf',
                'Cahier des charges de l’AOC Marsannay (homologué par arrêté du 26 novembre 2019, BO Agri 28 mai 2020)',
                'INAO / CAVB (Confédération des Appellations et des Vignerons de Bourgogne)',
            ),
        ],
        'try': [
            {'id': 'fr-marsannay', 'why': 'Parent village AOC Marsannay (red, white, and rosé)'},
            {'id': 'fr-marsannay-rouge-et-blanc', 'why': 'Companion red and white parcel layer of AOC Marsannay'},
            {'id': 'fr-fixin', 'why': 'Immediate southern Côte de Nuits village neighbour'},
        ],
        'aliases': ['Marsannay (rosé)', 'Marsannay rosé', 'Marsannay rose'],
    },
    {
        'id': 'fr-marsannay-rouge-et-blanc',
        'local': 'Marsannay (rouge et blanc)',
        'national_tier': 'Red & white parcel layer',
        'status_note': 'INAO red-and-white parcel delimitation layer within village AOC Marsannay (Côte de Nuits, Burgundy)',
        'tier_note': (
            'INAO colour-specific parcel layer for still dry red and white wines of village AOC Marsannay across '
            'Chenôve, Couchey, and Marsannay-la-Côte; not a single vineyard or premier cru climat.'
        ),
        'parent': 'fr-marsannay',
        'parent_name': 'Marsannay',
        'wine': 'Marsannay (rouge et blanc) (Red & White Parcel Layer)',
        'colour': 'Red and white',
        'tmode': 'mix',
        'grape': 'Pinot Noir, Chardonnay',
        'taste': (
            'Per the AOC Marsannay cahier des charges (arrêté of 26 November 2019, X.2): reds are deeply '
            'coloured with firm yet supple tannins and dark-berry, prune, and musk notes (more elegant and '
            'fleshy on gravelly soils); whites are full and rounded with fruity, exotic, and minty notes.'
        ),
        'style': (
            'INAO red-and-white parcel delimitation layer of village AOC Marsannay — not a single vineyard. '
            'Under the cahier des charges (Décret n° 2011-1348 as amended by arrêté of 26 November 2019, JORF '
            '4 December 2019, BO Agri 28 May 2020, PDO-FR-A0175): still dry red and white wines — reds minimum '
            'grape sugar 180 g/L must, minimum natural alcohol 10.5% vol., base yield 50 hl/ha (ceiling 58 hl/ha), '
            'malic acid ≤0.4 g/L at bottling; whites minimum grape sugar 178 g/L must, minimum natural alcohol '
            '11.0% vol., base yield 57 hl/ha (ceiling 64 hl/ha); maximum 13.5% total alcohol after enrichment for '
            'both colours; minimum planting density 9,000 vines/ha and irrigation prohibited.'
        ),
        'grapes': (
            'Red and white rules under the AOC Marsannay cahier des charges (arrêté of 26 November 2019, cahier V): '
            'reds — Pinot Noir N principal, with Chardonnay B, Pinot Blanc B, and Pinot Gris G accessory (≤15% '
            'in blend); whites — Chardonnay B and Pinot Blanc B principal, with Pinot Gris G accessory (≤30% in '
            'blend).'
        ),
        'levels': (
            'Red-and-white parcel layer within village AOC Marsannay (PDO-FR-A0175, recognised 1987; cahier '
            'amended by arrêté of 26 November 2019, JORF 4 December 2019, BO Agri 28 May 2020). Distinct parcel '
            'delimitation from Marsannay (rosé); AOC Marsannay has no classified premier cru climats in its '
            'current cahier.'
        ),
        'area': (
            'INAO red-and-white delimited parcel area across the three communes of Chenôve, Couchey, and '
            'Marsannay-la-Côte in Côte-d’Or (northernmost village AOC of the Côte de Nuits, Burgundy).'
        ),
        'year': 1987,
        'year_note': (
            'AOC Marsannay recognised in 1987; cahier des charges amended by arrêté of 26 November 2019 '
            '(JORF 4 December 2019, BO Agri 28 May 2020, PDO-FR-A0175).'
        ),
        'hist': (
            'Marsannay (rouge et blanc) is INAO’s red-and-white parcel delimitation layer within village AOC '
            'Marsannay across Chenôve, Couchey, and Marsannay-la-Côte (Côte-d’Or, Côte de Nuits, Burgundy). '
            'Recognised in 1987, it is governed by the cahier des charges amended by arrêté of 26 November 2019.'
        ),
        'dates': [
            {'year': 1987, 'event': 'AOC Marsannay recognised (1987)'},
            {'year': 2019, 'event': 'Amended cahier des charges homologated by arrêté of 26 November 2019 (JORF 4 December 2019)'},
        ],
        'srcs': [
            _s(
                'https://www.legifrance.gouv.fr/jorf/article_jo/JORFARTI000039447039',
                'Arrêté du 26 novembre 2019 homologuant le cahier des charges de l’AOC Marsannay (JORF 4 décembre 2019)',
                'Légifrance, République française',
            ),
            _s(
                'https://www.cavb.fr/wp-content/uploads/2021/11/CDC-Marsannay-26-11-2019.pdf',
                'Cahier des charges de l’AOC Marsannay (homologué par arrêté du 26 novembre 2019, BO Agri 28 mai 2020)',
                'INAO / CAVB (Confédération des Appellations et des Vignerons de Bourgogne)',
            ),
        ],
        'try': [
            {'id': 'fr-marsannay', 'why': 'Parent village AOC Marsannay (red, white, and rosé)'},
            {'id': 'fr-marsannay-rose', 'why': 'Companion rosé parcel layer of AOC Marsannay'},
            {'id': 'fr-fixin', 'why': 'Immediate southern Côte de Nuits village neighbour'},
        ],
        'aliases': ['Marsannay (rouge et blanc)', 'Marsannay rouge et blanc'],
    },
    {
        'id': 'fr-saumur-mousseux',
        'local': 'Saumur (mousseux)',
        'national_tier': 'Sparkling-wine parcel layer',
        'status_note': 'INAO sparkling-wine parcel delimitation layer within AOC Saumur (Saumur Fines Bulles, Loire Valley)',
        'tier_note': (
            'INAO style-specific parcel layer for traditional-method white and rosé sparkling wines (Saumur '
            'Fines Bulles) within AOC Saumur; not a single vineyard.'
        ),
        'parent': 'fr-saumur',
        'parent_name': 'Saumur',
        'wine': 'Saumur (mousseux) (Sparkling-Wine Parcel Layer)',
        'colour': 'Sparkling white and rosé',
        'tmode': 'spark',
        'grape': 'Chenin Blanc, Cabernet Franc, Chardonnay',
        'taste': (
            'Per Vins de Loire: crisp traditional-method sparkling wines (Saumur Fines Bulles) in white '
            '(Chenin-led) and rosé (Cabernet Franc-led) styles.'
        ),
        'style': (
            'INAO sparkling-wine parcel delimitation layer of AOC Saumur (commonly marketed as Saumur Fines '
            'Bulles) — not a single vineyard. Covers traditional-method white and rosé sparkling wines made by '
            'second fermentation in bottle under the AOC Saumur cahier des charges (PDO-FR-A0260): base-wine '
            'grapes require minimum 153 g/L sugar and 9.5% vol. natural alcohol, base yield 67 hl/ha (ceiling '
            '76 hl/ha), minimum planting density 4,000 vines/ha, and maximum total alcohol 13.0% vol. after '
            'second fermentation (before dosage) where must was enriched.'
        ),
        'grapes': (
            'Sparkling-wine blend rules under the AOC Saumur cahier des charges: white sparkling led by Chenin B '
            '(≥60% of blend, with Chardonnay B and Sauvignon B ≤10% permitted alongside red-skinned varieties '
            'pressed white); rosé sparkling led by Cabernet Franc N (≥60% of blend, with Cabernet Sauvignon N, '
            'Pinot Noir N, Gamay N, Grolleau N, and Pineau d’Aunis N permitted).'
        ),
        'levels': (
            'Sparkling-wine style layer within AOC Saumur (PDO-FR-A0260; still Saumur recognised 14 November '
            '1936, white sparkling recognised 14 May 1938, rosé sparkling recognised 31 December 1957). Distinct '
            'from still AOC Saumur, AOC Saumur-Champigny, and regional AOC Crémant de Loire.'
        ),
        'area': (
            'INAO sparkling-wine delimited parcel area on tuffeau limestone, clay, and sandy soils around Saumur '
            'in Maine-et-Loire, Deux-Sèvres, and Vienne (Loire Valley).'
        ),
        'year': 1938,
        'year_note': (
            'AOC Saumur recognised 14 November 1936; Saumur sparkling white recognised 14 May 1938 and sparkling '
            'rosé 31 December 1957 (PDO-FR-A0260).'
        ),
        'hist': (
            'Saumur (mousseux) is INAO’s sparkling-wine parcel delimitation layer within AOC Saumur (Loire '
            'Valley), covering traditional-method white and rosé sparkling wines (Saumur Fines Bulles). White '
            'sparkling Saumur was recognised on 14 May 1938 and rosé sparkling on 31 December 1957.'
        ),
        'dates': [
            {'year': 1936, 'event': 'AOC Saumur initially recognised (14 November 1936)'},
            {'year': 1938, 'event': 'Saumur white sparkling wine recognised (14 May 1938)'},
            {'year': 1957, 'event': 'Saumur rosé sparkling wine recognised (31 December 1957)'},
        ],
        'srcs': [
            _s(
                'https://info.agriculture.gouv.fr/boagri/document_administratif-2e4ae35e-c9bb-4ba8-96e0-5b53215289c1/telechargement',
                'Cahier des charges de l’AOC « Saumur » (BO Agri, INAO)',
                'Ministère de l’agriculture, Bulletin officiel (INAO cahier des charges)',
            ),
            _s(
                'https://www.vinsdeloire.fr/en/loire-wines/saumur-fines-bulles/all-about-saumur-fines-bulles',
                'All about Saumur Fines Bulles',
                'Vins de Loire (InterLoire)',
            ),
        ],
        'try': [
            {'id': 'fr-saumur', 'why': 'Parent AOC Saumur (still white, red, rosé and sparkling)'},
            {'id': 'fr-cremant-de-loire', 'why': 'Regional Loire traditional-method sparkling AOC'},
            {'id': 'fr-saumur-champigny', 'why': 'Red-only neighbouring Saumur appellation'},
        ],
        'aliases': ['Saumur (mousseux)', 'Saumur Mousseux', 'Saumur Fines Bulles'],
    },
]


def apply_fr_final():
    sp = ROOT / 'data/web/search.json'
    sj = json.loads(sp.read_text('utf8'))
    by_s = {(x['k'], x['id']): x for x in sj}

    rp = ROOT / 'data/web/regions.json'
    rj = json.loads(rp.read_text('utf8'))
    by_r = {x['id']: x for x in rj}

    for row in FR_FINAL:
        rid = row['id']
        p = ROOT / f'data/regions/{rid}.json'
        d = json.loads(p.read_text('utf8'))

        if 'classification' in d and isinstance(d['classification'], dict):
            d['classification']['year_created'] = {
                'value': row['year'],
                'note': row['year_note'],
            }
            d['classification']['national_tier'] = row['national_tier']
            d['classification']['status_note'] = row['status_note']
            d['classification']['tier_note'] = row['tier_note']

        d['history'] = {
            'text': row['hist'],
            'key_dates': row['dates'],
            'sources': row['srcs'],
        }
        p.write_text(json.dumps(d, ensure_ascii=False, indent=1), 'utf8')

        if rid in by_r:
            by_r[rid]['nt'] = row['national_tier']

        if ('region', rid) in by_s:
            se = by_s['region', rid]
            se['s'] = f"{row['national_tier']} · France"
            norms = list(se.get('n', []))
            for a in row['aliases']:
                na = b11.norm(a)
                if na not in norms:
                    norms.append(na)
            se['n'] = norms

    rp.write_text(json.dumps(rj, ensure_ascii=False, separators=(',', ':')), 'utf8')
    sp.write_text(json.dumps(sj, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    apply_fr_final()
    print(f'{len(FR_FINAL)} final France climat & style/colour layers updated (FRANCE 100% COMPLETE)')
