"""Where a grape is planted (typical), for the grape page: data/web/planted.json (Phase 5, 17 Dec 2026).

{grape_id: [[region_id, percent_of_planted_area], ...]} from data/typical/*.json (official planting statistics:
USDA NASS, INV Argentina), plus the curated regions' named main grape. Shown apart from, and labelled differently to,
the legal "permitted by the rules" list, so New World areas without grape rules are not silently left out.
The county and state figures of the 235 American areas whose pages state origin only are left out (owner decision, 30 December
2026; ids in pipeline/config/us_origin_only.json). Hudson River Region stays under Seyval Blanc: a wine body names it, with no figure.
Run: python3 pipeline/src/build_planted.py
"""
import json, pathlib, collections

import us_origin

ROOT = pathlib.Path(__file__).resolve().parents[2]
out = collections.defaultdict(list)
for f in sorted((ROOT / 'data/typical').glob('*.json')):
    d = json.loads(f.read_text())
    if d['id'] in us_origin.IDS:
        continue
    for g in d['grapes']:
        if g.get('id') and g['pct'] >= 1:
            out[g['id']].append([d['id'], round(g['pct'], 1), d.get('area', {}).get('label')])
names = {v[0].lower(): k for k, v in json.loads((ROOT / 'data/web/grapes.json').read_text()).items()}
names['shiraz'] = 'syrah'  # Australia's name for Syrah (VIVC synonym)
names['meunier'] = 'pinot-meunier'  # Champagne's name for Pinot Meunier (VIVC synonym)
names['moscato bianco'] = 'muscat-a-petits-grains-blancs'  # Italy's name for it (VIVC synonym)
names['inzolia'] = 'ansonica'  # Sicily's name for Ansonica (VIVC synonym)
import re
for f in sorted((ROOT / 'data/curated').glob('*.json')):
    c = json.loads(f.read_text())
    if c.get('kind') == 'legal' or c['id'] in ('it-prosecco', 'it-conegliano-valdobbiadene-prosecco'):  # both are listed below with its sourced share, as published
        continue
    for n in re.split(r'[,;()]| and ', c.get('grape', '')):
        gid = names.get(n.strip().lower())
        if gid and c['id'] not in [x[0] for x in out[gid]]:
            out[gid].append([c['id'], None, None])  # main grape by the region's wine body (typical), no share given
# Sourced Spanish DO/ICEX main-grape shares (Batch 4, 2026-12-20)
ES_PLANTED = {
    'monastrell': [
        ['es-yecla', 80.0, 'DO Yecla (ICEX)'],
        ['es-jumilla', 70.0, 'DOP Jumilla (CRDO/ICEX)'],
        ['es-bullas', 70.0, 'DO Bullas (ICEX)'],
        ['es-alicante', 60.0, 'DO Alicante (ICEX)'],
        ['es-almansa', 10.0, 'DO Almansa (ICEX)'],
    ],
    'palomino-fino': [
        ['es-jerez-xeres-sherry', None, 'DO Jerez-Xérès-Sherry (main grape, CRDO)'],
        ['es-bierzo', 9.0, 'DO Bierzo (CRDO Bierzo)'],
    ],
    'mencia': [
        ['es-bierzo', 70.5, 'DO Bierzo (CRDO Bierzo)'],
        ['es-ribeira-sacra', None, 'DO Ribeira Sacra (main red, CRDO)'],
    ],
    'alvarinho': [
        ['es-rias-baixas', 96.0, 'DO Rías Baixas (CRDO Rías Baixas)'],
    ],
    'verdejo-blanco': [
        ['es-rueda', None, 'DO Rueda (flagship grape, CRDO Rueda)'],
    ],
    'godello': [
        ['es-valdeorras', None, 'DO Valdeorras (flagship grape, CRDO Valdeorras)'],
        ['es-bierzo', 16.7, 'DO Bierzo (CRDO Bierzo)'],
    ],
    # Batch 11 (22 Dec 2026)
    'xarello': [
        ['es-penedes', None, 'DO Penedès (leading white grape, DO council)'],
        ['es-cava', None, 'DOP Cava (one of three main grapes, Cava council)'],
    ],
    'viura': [
        ['es-cava', None, 'DOP Cava (most planted grape, Cava council)'],
        ['es-rioja', None, 'DOCa Rioja (white wines)'],
    ],
    'trepat': [
        ['es-conca-de-barbera', None, 'DO Conca de Barberà (dominant red grape, INCAVI)'],
    ],
    'courbu-blanc': [
        ['es-getariako-txakolina', None, 'DO Getariako Txakolina (main grape, DO council)'],
    ],
    'parellada': [
        ['es-cava', None, 'DOP Cava (one of three main grapes, Cava council)'],
        ['es-conca-de-barbera', None, 'DO Conca de Barberà (one of the main grapes, INCAVI)'],
    ],
}
# Italian areas whose rules or wine body make the grape the main one (Batch 5, 2026-12-22); no planting shares are given
IT_PLANTED = {
    'corvina-veronese': [
        ['it-amarone-della-valpolicella', None, 'Amarone della Valpolicella DOCG (main grape, Consorzio Valpolicella)'],
        ['it-valpolicella-ripasso', None, 'Valpolicella Ripasso DOC (main grape, Consorzio Valpolicella)'],
        ['it-recioto-della-valpolicella', None, 'Recioto della Valpolicella DOCG (main grape, Consorzio Valpolicella)'],
    ],
    'aglianico': [
        ['it-taurasi', None, 'Taurasi DOCG (at least 85% of the vineyard by the rules)'],
        ['it-aglianico-del-vulture', None, 'Aglianico del Vulture DOC (100% by the rules)'],
    ],
    'sagrantino': [
        ['it-montefalco-sagrantino', None, 'Montefalco Sagrantino DOCG (100% by the rules)'],
        ['it-montefalco', None, 'Montefalco DOC (10–25% of the red by the rules)'],
    ],
    'frappato-di-vittoria': [
        ['it-cerasuolo-di-vittoria', None, 'Cerasuolo di Vittoria DOCG (30–50% of the vineyard by the rules)'],
        ['it-vittoria', None, 'Vittoria DOC (a varietal wine by the rules)'],
    ],
    'cortese': [
        ['it-gavi', None, 'Gavi DOCG (100% by the rules)'],
    ],
    'calabrese': [
        ['it-cerasuolo-di-vittoria', None, 'Cerasuolo di Vittoria DOCG (50–70% of the vineyard by the rules)'],
        ['it-noto', None, 'Noto DOC (at least 65% of Noto rosso by the rules)'],
        ['it-eloro', None, 'Eloro DOC (at least 90% of the varietal wine by the rules)'],
    ],
    'garganega': [
        ['it-soave-superiore', None, 'Soave Superiore DOCG (at least 70% of the vineyard by the rules)'],
        ['it-recioto-di-soave', None, 'Recioto di Soave DOCG (at least 70% of the vineyard by the rules)'],
        ['it-recioto-di-gambellara', None, 'Recioto di Gambellara DOCG (100% by the rules)'],
    ],
    'glera': [
        ['it-prosecco', None, 'Prosecco DOC (at least 85% of the vineyard by the rules)'],
        ['it-conegliano-valdobbiadene-prosecco', None, 'Conegliano Valdobbiadene Prosecco DOCG (at least 85% of the vineyard by the rules)'],
        ['it-asolo-prosecco', None, 'Asolo Prosecco DOCG (at least 85% of the vineyard by the rules)'],
    ],
    'verdicchio-bianco': [
        ['it-verdicchio-dei-castelli-di-jesi', None, 'Verdicchio dei Castelli di Jesi DOC (at least 85% of the vineyard by the rules)'],
        ['it-verdicchio-di-matelica', None, 'Verdicchio di Matelica DOC (at least 85% of the vineyard by the rules)'],
        ['it-lugana', None, 'Lugana DOC (as Turbiana, the main grape by the rules)'],
    ],
}
# French areas whose rules or wine body make the grape the main one (Batch 6, 2026-12-22); no planting shares are given
FR_PLANTED = {
    'viognier': [
        ['fr-condrieu', None, 'Condrieu AOC (only Viognier, Inter Rhône)'],
        ['fr-chateau-grillet', None, 'Château-Grillet AOC (only Viognier, Inter Rhône)'],
    ],
    'semillon': [
        ['fr-sauternes', None, 'Sauternes AOC (the main grape, CIVB)'],
        ['fr-barsac', None, 'Barsac AOC (the main grape, CIVB)'],
    ],
    'gamay-noir': [
        ['fr-beaujolais', None, 'Beaujolais AOC (main grape for the reds, Inter Beaujolais)'],
        ['fr-morgon', None, 'Morgon AOC (a Beaujolais cru, Inter Beaujolais)'],
        ['fr-moulin-a-vent', None, 'Moulin-à-Vent AOC (a Beaujolais cru, Inter Beaujolais)'],
        ['fr-fleurie', None, 'Fleurie AOC (a Beaujolais cru, Inter Beaujolais)'],
    ],
    'melon': [
        ['fr-muscadet', None, 'Muscadet AOC (main grape, Fédération des Vins de Nantes)'],
        ['fr-muscadet-sevre-et-maine', None, 'Muscadet Sèvre et Maine AOC (Fédération des Vins de Nantes)'],
    ],
    'muscat-a-petits-grains-blancs': [
        ['fr-muscat-de-beaumes-de-venise', None, 'Muscat de Beaumes-de-Venise AOC (only Muscat à Petits Grains, Inter Rhône)'],
        ['fr-clairette-de-die', None, 'Clairette de Die AOC (at least 75% in the traditional style, Inter Rhône)'],
    ],
    'cinsaut': [
        ['fr-tavel', None, 'Tavel AOC (a blending grape, Inter Rhône)'],
        ['fr-cotes-de-provence', None, 'Côtes de Provence AOC (widely used for rosé, CIVP)'],
    ],
    'aligote': [
        ['fr-bouzeron', None, 'Bouzeron AOC (only Aligoté, BIVB)'],
        ['fr-bourgogne-aligote', None, 'Bourgogne Aligoté AOC (BIVB)'],
    ],
}
# German and Austrian areas where the wine bodies report the grape (Batch 7, 2026-12-22); hectares are in the grape guides
DE_AT_PLANTED = {
    'silvaner-gruen': [
        ['de-rheinhessen', None, 'Rheinhessen (1,932 ha in 2022, German Wine Institute)'],
        ['de-franken', None, 'Franken (1,536 ha in 2025, German Wine Institute)'],
        ['de-pfalz', None, 'Pfalz (468 ha in 2022, German Wine Institute)'],
    ],
    'rieslaner': [
        ['de-franken', None, 'Franken (most of the plantings)'],
        ['de-pfalz', None, 'Pfalz (small plantings)'],
    ],
    'scheurebe': [
        ['de-rheinhessen', None, 'Rheinhessen (743 ha in 2023, German Wine Institute)'],
        ['de-pfalz', None, 'Pfalz (about 328 ha in 2023, German Wine Institute)'],
        ['de-franken', None, 'Franken (208 ha in 2023, German Wine Institute)'],
        ['de-nahe', None, 'Nahe (101 ha in 2023, German Wine Institute)'],
    ],
    'pinot-noir': [
        ['de-baden', None, 'Baden (4,765 ha in 2025, German Wine Institute)'],
        ['de-pfalz', None, 'Pfalz (1,760 ha in 2025, German Wine Institute)'],
        ['de-rheinhessen', None, 'Rheinhessen (1,504 ha in 2023, German Wine Institute)'],
        ['de-wurttemberg', None, 'Württemberg (1,302 ha in 2023, German Wine Institute)'],
        ['de-ahr', None, 'Ahr (347 ha in 2025, German Wine Institute)'],
    ],
    'dornfelder': [
        ['de-rheinhessen', None, 'Rheinhessen (3,021 ha in 2023, German Wine Institute)'],
        ['de-pfalz', None, 'Pfalz (2,454 ha in 2023, German Wine Institute)'],
    ],
    'schiava-grossa': [
        ['de-wurttemberg', None, 'Württemberg (1,855 ha in 2023, German Wine Institute)'],
    ],
    'veltliner-gruen': [
        ['at-niederosterreich', None, 'Niederösterreich (about 13,300 ha, Austrian agriculture ministry)'],
        ['at-weinviertel', None, 'Weinviertel (about 8,000 ha, Austrian agriculture ministry)'],
        ['at-burgenland', None, 'Burgenland (about 1,070 ha, Wein Burgenland)'],
    ],
    'zweigeltrebe-blau': [
        ['at-neusiedlersee', None, 'Neusiedlersee (about 1,400 ha, Wein Burgenland)'],
    ],
    'blaufraenkisch': [
        ['at-mittelburgenland', None, 'Mittelburgenland (about half of more than 2,000 ha, Wein Burgenland)'],
        ['at-rosalia', None, 'Rosalia (about half of 241 ha, Wein Burgenland)'],
        ['de-wurttemberg', None, 'Württemberg (1,757 ha, as Lemberger, German Wine Institute)'],
    ],
}
# Batch 8: Portugal and Greece. Hectares are for the whole wine region (IVV, 2025), so they stay in the label.
PT_GR_PLANTED = {
    'touriga-nacional': [
        ['pt-douro', None, 'Douro (about 5,180 ha in 2025, IVV)'],
        ['pt-dao', None, 'Dão (about 1,870 ha in 2025, IVV)'],
        ['pt-alentejo', None, 'Alentejo (about 1,590 ha in 2025, IVV)'],
    ],
    'tempranillo-tinto': [
        ['pt-douro', None, 'Douro, as Tinta Roriz (about 6,760 ha in 2025, IVV)'],
        ['pt-alentejo', None, 'Alentejo, as Aragonez (about 4,270 ha in 2025, IVV)'],
        ['pt-dao', None, 'Dão, as Tinta Roriz (about 1,500 ha in 2025, IVV)'],
    ],
    'baga': [
        ['pt-bairrada', None, 'Bairrada (about 4,170 ha in 2025, IVV)'],
        ['pt-dao', None, 'Dão (about 420 ha in 2025, IVV)'],
        ['pt-lisboa', None, 'Lisboa (about 200 ha in 2025, IVV)'],
    ],
    'arinto': [
        ['pt-vinho-verde', None, 'Vinho Verde, as Pedernã (about 2,870 ha in 2025, IVV)'],
        ['pt-alentejo', None, 'Alentejo (about 1,050 ha in 2025, IVV)'],
        ['pt-lisboa', None, 'Lisboa, the wine region around Bucelas (about 630 ha in 2025, IVV)'],
    ],
    'assyrtiko': [
        ['gr-santorini', None, 'Santorini (1,700 acres, about 690 ha, Wines of Greece)'],
    ],
    'agiorgitiko': [
        ['gr-nemea', None, 'Nemea (7,400 acres, about 3,000 ha, Wines of Greece)'],
    ],
    'xynomavro': [
        ['gr-naousa', None, 'Naoussa (about 500 ha, Naoussa winegrowers’ association)'],
        ['gr-amyntaio', None, 'Amyntaio (no area in the checked sources)'],
        ['gr-goumenissa', None, 'Goumenissa (no area in the checked sources)'],
    ],
    'vidiano': [
        ['gr-kriti', None, 'Crete, first of all Rethymno (no area in the checked sources)'],
    ],
    'loureiro-blanco': [
        ['pt-vinho-verde', None, 'Vinho Verde (about 5,660 ha in 2025, IVV)'],
    ],
}
US9_PLANTED = {
    'seyval-blanc': [['us-finger-lakes', None, 'Finger Lakes (no current area in the checked sources; New York Wine & Grape Foundation)'],
                     ['us-hudson-river-region', None, 'Hudson Valley (no current area in the checked sources; New York Wine & Grape Foundation)']],
    'cayuga-white': [['us-finger-lakes', None, 'Finger Lakes, its principal AVA (no current area in the checked sources; New York Wine & Grape Foundation)']],
    'traminette': [['us-finger-lakes', None, 'Finger Lakes, its principal AVA (no current area in the checked sources; New York Wine & Grape Foundation)']],
}
ALPS34_PLANTED = {  # Tier 3-4 (23 Dec 2026)
    'chasselas-blanc': [['ch-vaud', None, 'Vaud (65% of Swiss Chasselas; Swiss Wine)'], ['ch-geneve', None, 'Geneva (7% of Swiss Chasselas; Swiss Wine)'], ['de-baden', None, 'Baden (nearly all German Gutedel; Wikipedia)']],
    'savagnin-blanc': [['fr-chateau-chalon', None, 'Château-Chalon (only grape; Decanter)'], ['fr-cotes-du-jura', None, 'Jura (about 15% of the vineyard; Decanter)']],
    'poulsard-noir': [['fr-arbois', None, 'Arbois (Wikipedia)'], ['fr-arbois-pupillin', None, 'Pupillin (Wikipedia)'], ['fr-cotes-du-jura', None, 'Côtes du Jura (Wikipedia)']],
    'trousseau-noir': [['fr-arbois', None, 'Jura, France (Wikipedia)'], ['pt-dao', None, 'Dão, as Bastardo (Wikipedia)'], ['es-ribeira-sacra', None, 'Ribeira Sacra, as Merenzao (Wikipedia)']],
    'mondeuse-noire': [['fr-vin-de-savoie', None, 'Savoy (about 12% of the vineyard; Vinatis)'], ['fr-vin-de-savoie-arbin', None, 'Arbin (Vinatis)']],
    'altesse': [['fr-roussette-de-savoie', None, 'Roussette de Savoie (only grape; INAO)'], ['fr-vin-de-savoie', None, 'Savoy (about 10% of the vineyard; Vinatis)']],
    'jacquere': [['fr-vin-de-savoie', None, 'Savoy (about half of the vineyard; Vinatis)'], ['fr-vin-de-savoie-apremont', None, 'Apremont (Decanter)']],
    'gringet': [['fr-vin-de-savoie-ayze', None, 'Ayze (20 to 25 hectares; Wine Anorak, Decanter)']],
}
T43_PLANTED = {  # Tier 4-3 (23 Dec 2026)
    'romorantin': [['fr-cour-cheverny', None, 'Cour-Cheverny (only grape; Hachette Vins)']],
    'pineau-d-aunis': [['fr-coteaux-du-vendomois', None, 'Coteaux du Vendômois (Hachette Vins)'], ['fr-coteaux-du-loir', None, 'Coteaux du Loir, main grape of reds and rosés (Vins de Loire)']],
    'pinot-meunier': [['de-wurttemberg', None, 'Württemberg, as Schwarzriesling (1,175 ha in 2023; Wines of Germany)']],
    'auxerrois': [['lu-moselle-luxembourgeoise', None, 'Luxembourg Moselle (Government of Luxembourg)'], ['fr-cremant-d-alsace', None, 'Alsace, for Crémant (Wikipedia)'],
                  ['fr-cotes-de-toul', None, 'Côtes de Toul, Lorraine (Wikipedia)'], ['de-baden', None, 'Baden (Wikipedia)'], ['de-pfalz', None, 'Pfalz (Wikipedia)']],
    'elbling-weiss': [['de-mosel', None, 'Mosel (425 ha in 2023; Wines of Germany)'], ['lu-moselle-luxembourgeoise', None, 'Luxembourg Moselle (122.9 ha in 2006; Wikipedia)']],
    'huxelrebe': [['de-rheinhessen', None, 'Rheinhessen (224 ha in 2023; Wines of Germany)'], ['de-pfalz', None, 'Pfalz (86 ha in 2023; Wines of Germany)']],
    'regner': [['de-rheinhessen', None, 'Rheinhessen (about 12 ha in 2019; Wikipedia)'], ['gb-english', None, 'United Kingdom (3.7 ha in 2015; Great British Vineyards Guide)']],
    'phoenix': [['de-rheinhessen', None, 'Rheinhessen (21 ha in 2008; Wikipedia)'], ['de-nahe', None, 'Nahe (14 ha in 2008; Wikipedia)'], ['de-pfalz', None, 'Pfalz (9 ha in 2008; Wikipedia)']],
    'schoenburger': [['gb-english', None, 'England (about 9 ha; Bolney Wine Estate)'], ['gb-kent', None, 'Kent (Biddenden Vineyards)']],
}
AMER16_PLANTED = {
    'ancellotta': [['ar-mendoza', None, 'Mendoza (2,043 ha; INV 2022)'], ['ar-san-juan', None, 'San Juan (246 ha; INV 2022)']],
    'criolla-grande-sanjuanina': [['ar-mendoza', None, 'Mendoza (11,322 ha; INV 2024)'], ['ar-san-juan', None, 'San Juan (345 ha; INV 2024)']],
    'pedro-gimenez': [['ar-mendoza', None, 'Mendoza (6,417 ha; INV 2024)'], ['ar-san-juan', None, 'San Juan (1,925 ha; INV 2024)']],
    'moscatel-rosado': [['ar-mendoza', None, 'Mendoza (4,253 ha; INV 2024)'], ['ar-san-juan', None, 'San Juan (37 ha; INV 2024)']],
}
FRIT15_PLANTED = {
    'negro-amaro': [
        ['it-salice-salentino', None, 'Salice Salentino, at least 75% of the red (rule book)'],
        ['it-negroamaro-di-terra-d-otranto', None, 'Negroamaro di Terra d’Otranto, at least 90% (rule book)'],
        ['it-brindisi', None, 'Brindisi, at least 70% of the red and the rosé (rule book)'],
        ['it-puglia', None, 'Puglia (EU single document)'],
    ],
    'susumaniello': [
        ['it-brindisi', None, 'Brindisi, at least 85% of the wine named after it (rule book)'],
        ['it-salento', None, 'Salento (San Marzano, producer)'],
        ['it-puglia', None, 'Puglia (EU single document)'],
    ],
    'uva-di-troia': [
        ['it-castel-del-monte-nero-di-troia-riserva', None, 'Castel del Monte Nero di Troia Riserva, at least 90% (rule book)'],
        ['it-castel-del-monte-rosso-riserva', None, 'Castel del Monte Rosso Riserva, at least 65% (rule book)'],
        ['it-barletta', None, 'Barletta, the main grape (Wikipedia)'],
        ['it-puglia', None, 'Puglia (EU single document)'],
    ],
    'clairette-blanche': [
        ['fr-clairette-de-bellegarde', None, 'Clairette de Bellegarde, the only grape (Hachette)'],
        ['fr-clairette-du-languedoc', None, 'Clairette du Languedoc (Hachette)'],
        ['fr-chateauneuf-du-pape', None, 'Châteauneuf-du-Pape, 2.5% of the vines in 2004 (Wikipedia)'],
        ['fr-languedoc', None, 'Languedoc, one of the main white grapes (rule book)'],
    ],
    'pecorino': [
        ['it-offida', None, 'Offida, at least 85% of the wine named Pecorino (Wikipedia)'],
        ['it-abruzzo', None, 'Abruzzo (rule book)'],
        ['it-falerio', None, 'Falerio (Wikipedia)'],
    ],
    'montepulciano': [
        ['it-montepulciano-d-abruzzo', None, 'Montepulciano d’Abruzzo, the main grape (rule book)'],
        ['it-cerasuolo-d-abruzzo', None, 'Cerasuolo d’Abruzzo, the main grape (rule book)'],
        ['it-rosso-conero', None, 'Rosso Conero (Wikipedia)'],
        ['it-biferno', None, 'Biferno, 60–70% of the red (Wikipedia)'],
    ],
    'grolleau-noir': [
        ['fr-rose-d-anjou', None, 'Rosé d’Anjou, the main grape (InterLoire)'],
        ['fr-anjou', None, 'Anjou, at most 10% of the red vineyard (rule book)'],
        ['fr-touraine', None, 'Touraine (InterLoire)'],
        ['fr-saumur', None, 'Saumur (InterLoire)'],
    ],
    'tannat': [
        ['fr-madiran', None, 'Madiran, the main grape (Wikipedia)'],
        ['fr-irouleguy', None, 'Irouléguy (Wikipedia)'],
        ['fr-tursan', None, 'Tursan (Wikipedia)'],
        ['fr-cahors', None, 'Cahors, at most 30% with Merlot (rule book)'],
    ],
}
ASIA14_PLANTED = {
    'koshu': [
        ['jp-shan-li', None, 'Yamanashi (about 96% of Koshu wine; Decanter)'],
        ['jp-nagano-wine', None, 'Nagano (rule book, UK register)'],
    ],
    'muscat-bailey-a': [
        ['jp-shan-li', None, 'Yamanashi (Yamanashi Prefecture)'],
        ['jp-nagano-wine', None, 'Nagano (rule book, UK register)'],
    ],
    'kerner': [
        ['jp-hokkaido', None, 'Hokkaido (rule book, UK register)'],
    ],
    'marselan': [
        ['cn-shacheng-pu-tao-jiu', None, 'Shacheng, Hebei (first planted in China in 2001; Wynn Signature)'],
        ['cn-helanshan-dong-lu-pu-tao-jiu', None, 'Ningxia (Decanter)'],
        ['cn-xinjiang', None, 'Xinjiang (Decanter)'],
    ],
    'manseng-petit-blanc': [
        ['fr-jurancon', None, 'Jurançon (Guide Hachette des Vins)'],
        ['cn-shacheng-pu-tao-jiu', None, 'Shacheng, Hebei (rule book, EU register)'],
        ['cn-helanshan-dong-lu-pu-tao-jiu', None, 'Ningxia (rule book, EU register)'],
    ],
    'longyan': [
        ['cn-shacheng-pu-tao-jiu', None, 'Shacheng, Hebei (Decanter China)'],
        ['cn-helanshan-dong-lu-pu-tao-jiu', None, 'Ningxia (rule book, EU register)'],
    ],
    'delaware': [
        ['jp-shan-li', None, 'Yamanashi (10.3% of the white vines; Decanter)'],
        ['jp-hokkaido', None, 'Hokkaido (rule book, UK register)'],
        ['jp-nagano-wine', None, 'Nagano (rule book, UK register)'],
    ],
    'welschriesling': [
        ['hr-slavonija', None, 'Slavonia, Croatia (Wikipedia)'],
        ['hu-csopak', None, 'Csopak, Hungary (Wikipedia)'],
        ['cn-helanshan-dong-lu-pu-tao-jiu', None, 'Ningxia, as Italian Riesling (rule book, EU register)'],
    ],
}

ENCA13_PLANTED = {
    'marquette': [
        ['ca-lake-erie-north-shore', None, 'Lake Erie North Shore (named at one winery)'],
    ],
    'solaris': [
        ['gb-sussex', None, 'Sussex (rule book, UK register)'],
    ],
    'marechal-foch': [
        ['ca-annapolis-valley', None, 'Nova Scotia (fourth most planted grape, Decanter)'],
        ['ca-vancouver-island', None, 'Vancouver Island (a main grape, Wine Growers British Columbia)'],
    ],
    'baco-noir': [
        ['ca-annapolis-valley', None, 'Nova Scotia (named by the wine growers’ association)'],
    ],
    'bacchus-weiss': [
        ['gb-kent', None, 'Kent (named by the Kent Downs National Landscape)'],
        ['gb-sussex', None, 'Sussex (rule book, UK register)'],
    ],
    'ortega': [
        ['gb-kent', None, 'Kent (Biddenden, more than half of the vineyard)'],
        ['gb-sussex', None, 'Sussex (rule book, UK register)'],
    ],
    'siegerrebe': [
        ['gb-sussex', None, 'Sussex (rule book, UK register)'],
    ],
}
EAST12_PLANTED = {
    'saperavi': [
        ['ge-kakheti-kakhuri', None, 'Kakheti (leading red grape, National Wine Agency of Georgia)'],
        ['ge-mukuzani', None, 'Mukuzani PDO (National Wine Agency of Georgia)'],
        ['ge-kindzmarauli', None, 'Kindzmarauli PDO (National Wine Agency of Georgia)'],
    ],
    'rkatsiteli': [
        ['ge-kakheti-kakhuri', None, 'Kakheti (leading white grape, National Wine Agency of Georgia)'],
        ['ge-tsinandali', None, 'Tsinandali PDO (National Wine Agency of Georgia)'],
    ],
    'chinuri': [
        ['ge-atenuri', None, 'Atenuri PDO (main grape, National Wine Agency of Georgia)'],
    ],
    'furmint': [
        ['hu-tokaj', None, 'Tokaj (about 65% of the vineyards, Wines of Hungary)'],
        ['hu-somloi', None, 'Somló (Wines of Hungary)'],
    ],
    'harslevelue': [
        ['hu-tokaj', None, 'Tokaj (about 20% of Hungary’s Hárslevelű, Wines of Hungary)'],
        ['hu-eger', None, 'Eger (Wines of Hungary)'],
        ['hu-villany', None, 'Villány (Wines of Hungary)'],
    ],
    'feteasca-neagra': [
        ['ro-dealu-mare', None, 'Dealu Mare (rule book, ONVPV)'],
        ['ro-cotnari', None, 'Cotnari (rule book, ONVPV)'],
    ],
    'feteasca-alba': [
        ['ro-cotnari', None, 'Cotnari (one of the four traditional grapes, ONVPV)'],
        ['ro-dealu-mare', None, 'Dealu Mare (rule book, ONVPV)'],
    ],
    'malvasia-istriana': [
        ['hr-hrvatska-istra', None, 'Hrvatska Istra (most planted white grape, rule book)'],
    ],
    'kadarka-kek': [
        ['hu-szekszard', None, 'Szekszárd (Wines of Hungary)'],
        ['hu-kunsag', None, 'Kunság (Wines of Hungary)'],
    ],
}
SOUTH10_PLANTED = {
    'carmenere': [['cl-valle-de-colchagua', None, 'Valle de Colchagua (3,657 ha; Wines of Chile)'], ['cl-valle-del-maule', None, 'Valle del Maule (2,201 ha; Wines of Chile)'],
                  ['cl-valle-del-cachapoal', None, 'Valle del Cachapoal (2,003 ha; Wines of Chile)'], ['cl-valle-del-maipo', None, 'Valle del Maipo (709 ha; Wines of Chile)']],
    'listan-prieto': [['cl-valle-del-maule', None, 'Valle del Maule (5,991 ha; Wines of Chile)'], ['cl-valle-del-itata', None, 'Valle del Itata (3,877 ha; Wines of Chile)']],
    'pinotage': [['za-swartland', None, 'Swartland (no current area in the checked sources; Wines of South Africa)']],
}
T54_PLANTED = {  # Tier 5, fourth nine (24 Dec 2026): Portuguese figures from the IVV's 2025 table, share times area of the wine region
    'touriga-franca': [['pt-douro', None, 'Douro (about 12,700 ha, 29% of the vineyard in 2025; IVV)'], ['pt-porto', None, 'Port (the same vineyards as the Douro)'],
                       ['pt-beira-interior', None, 'Beira Interior (about 670 ha in 2025; IVV)'], ['pt-tras-os-montes', None, 'Trás-os-Montes (about 300 ha in 2025; IVV)'], ['pt-tavora-varosa', None, 'Távora-Varosa (about 260 ha in 2025; IVV)']],
    'encruzado': [['pt-dao', None, 'Dão (about 670 ha in 2025; IVV)']],
    'nerello-mascalese': [['it-etna', None, 'Etna (its most planted grape; Consorzio Etna DOC)'], ['it-faro', None, 'Faro (Visit Sicily)']],
    'dolcetto': [['it-dogliani', None, 'Dogliani (Regione Piemonte)'], ['it-dolcetto-d-alba', None, 'Dolcetto d’Alba (Regione Piemonte)'], ['it-dolcetto-di-diano-d-alba', None, 'Diano d’Alba (Regione Piemonte)'],
                 ['it-dolcetto-di-ovada-superiore', None, 'Ovada (Regione Piemonte)'], ['it-dolcetto-d-acqui', None, 'Dolcetto d’Acqui (Regione Piemonte)'], ['it-dolcetto-d-asti', None, 'Dolcetto d’Asti (Regione Piemonte)']],
    'graciano': [['es-rioja', None, 'Rioja (about 2% of the vineyard; Consejo Regulador DOCa Rioja)'], ['es-navarra', None, 'Navarra (Foods and Wines from Spain)']],
    'bobal': [['es-utiel-requena', None, 'Utiel-Requena (18,933 ha; Consejo Regulador)'], ['es-manchuela', None, 'Manchuela (rule book)']],
    'falanghina-flegrea': [['it-falanghina-del-sannio', None, 'Falanghina del Sannio (rule book)'], ['it-campi-flegrei', None, 'Campi Flegrei (rule book)']],
    'moschofilero': [['gr-mantineia', None, 'Mantinia (Wines of Greece)']],
    'saint-laurent': [['at-thermenregion', None, 'Thermenregion (Austrian Wine)'], ['at-neusiedlersee', None, 'Northern Burgenland (Austrian Wine)'], ['de-pfalz', None, 'Pfalz (255 ha in 2023; German Wine Institute)'],
                      ['de-rheinhessen', None, 'Rheinhessen (246 ha in 2023; German Wine Institute)'], ['cz-morava', None, 'Moravia (about 690 ha in all of Czechia; National Wine Centre)']],
}
for gid, rows in T54_PLANTED.items():  # a row with a named source takes the place of an older bare one
    out[gid] = [x for x in out.get(gid, []) if x[1] is not None or x[0] not in {r[0] for r in rows}]
for gid, rows in [*T54_PLANTED.items(), *T43_PLANTED.items(), *ALPS34_PLANTED.items(), *AMER16_PLANTED.items(), *FRIT15_PLANTED.items(), *ASIA14_PLANTED.items(), *ENCA13_PLANTED.items(), *EAST12_PLANTED.items(), *SOUTH10_PLANTED.items(), *ES_PLANTED.items(), *IT_PLANTED.items(), *FR_PLANTED.items(), *DE_AT_PLANTED.items(), *PT_GR_PLANTED.items(), *US9_PLANTED.items()]:
    existing = {x[0] for x in out.setdefault(gid, [])}
    for row in rows:
        if row[0] not in existing:
            out[gid].append(row)
for g in out.values():
    g.sort(key=lambda x: -(x[1] if x[1] is not None else 101))
(ROOT / 'data/web/planted.json').write_text(json.dumps(out, separators=(',', ':')))
print(len(out), 'grapes;', (ROOT / 'data/web/planted.json').stat().st_size, 'bytes')
