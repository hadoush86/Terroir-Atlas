# Terroir Atlas: progress on the 12 December 2026 requests

Kept current as work lands on `feature/phase5-app`. The full request list is `requests-2026-12-12.md` in the project
folder (summarised here by its own numbering). Live version: `ta-v8-7` (deployed 12 Dec, about 14:05 UTC), at
https://hadoush86.github.io/Terroir-Atlas/ (the repository was renamed from Holo-Atlas on 12 Dec; the old address no
longer works). Extra terrain tiles are served from the second site https://hadoush86.github.io/Terroir-Atlas-Tiles/
(repository hadoush86/Terroir-Atlas-Tiles). The newest section is first; older sections below are the record of the earlier
sessions and are kept as they were written, so where they disagree, the newer section wins.


## Polish pass before Tier 5 (23 Dec, from ta-v10-146)

- **ta-v10-356 (Group 156 — France Pack 55 Côtes de Provence 2, 1,747 curated):** Added `t13_fr52_g156.py` + the 2 mapped official Côtes de Provence DGC guides per arrêté 28 July 2025 / AGRT2515047A / JORF 30 July 2025 / BO Agri 7 Aug 2025 (PDO-FR-A0392): « Côtes de Provence – Cru Sainte-Victoire » (renamed, « Cru » added 2025 per INAO 6 Feb 2025; still red and rosé only) and « Côtes de Provence La Londe » (case fix from `la Londe`; still white, red and rosé). Old names kept as search aliases; 3 other official DGCs absent in repo and flagged (Fréjus, Pierrefeu, Notre-Dame des Anges); parent `fr-cotes-de-provence` untouched. Total curated: **1,747**.
- **ta-v10-355 (106 held-back guides cut to their document + no planting figures on the 235 American origin-only guides; owner approved 29 Dec; 1,745 curated, none added or removed):** `pipeline/config/doc_only.json` holds what each of the 106 cited official documents says (91 EU register documents, 5 Official Journal texts, 10 Wine Australia register entries); `pipeline/src/doc_only.py` rebuilds those guides from it at the end of `build_curated.py` and corrects their history lines in the step files. Taste, food, ageing, decanting, producers and pronunciation the document does not cover read "Not available". `us_origin.no_planting_figures()` takes the 235 ids out of `data/web/typical.json` (the files in `data/typical` stay, so grape pages and style lists still name the county figures); the 85% sentence in their level row became a pointer to 27 CFR § 4.25. Seven of the 106 are French (Alpilles, Coteaux de Coiffy, Haute-Marne, Maures, Pays des Bouches-du-Rhône, Saint-Guilhem-le-Désert, La Romanée). Aglianico del Taburno lost its 1986 year: its EU document does not give it. To undo: remove an id from `doc_only.json` or `us_origin_only.json` and rebuild.
- **ta-v10-354 (Group 155 — France Pack 54 Saint-Chinian 2, 1,745 curated):** Added `t13_fr51_g155.py` + both official Saint-Chinian DGC guides per arrêté 9 Dec 2024 / JORF 11 Dec 2024 / BO Agri 19 Dec 2024 (Berlou, Roquebrun; still dry red only; DGCs recognised 2 Feb 2005; distinct grape, proportion and vine-age rules; no enrichment cap stated; IX élevage/release dates used over X wording; 2/2 match, no generic child). Parent `fr-saint-chinian` remains withdrawn per `ta-v10-343`. Total curated: **1,745**.
- **ta-v10-353 (Group 154 — France Pack 53 Pouilly-Loché 1, 1,743 curated):** Added `t13_fr50_g154.py` + sole official Pouilly-Loché premier cru climat guide (Les Mûres; still dry white only, 100% Chardonnay B; premier cru introduced by arrêté 18 Nov 2024 / JORF 21 Nov 2024 / BO Agri 28 Nov 2024; parcel area 25 June 2024; case fixed `les Mûres` → `Les Mûres` in `name.local` + search title with both-case aliases; generic `fr-pouilly-loche-premier-cru` excluded). Parent `fr-pouilly-loche` remains withdrawn per `ta-v10-343`. Total curated: **1,743**.
- **ta-v10-352 (Group 153 — France Pack 52 Roussette du Bugey 2, 1,742 curated):** Added `t13_fr49_g153.py` + both official Roussette du Bugey DGC guides per arrêté 1 Sept 2025 / JORF 3 Sept 2025 / BO Agri 11 Sept 2025 (Montagnieu, Virieu-le-Grand; still white only, 100% Altesse B; 2/2 match, no generic child; bare `montagnieu` alias skipped to avoid ambiguity with `fr-bugey-montagnieu`). Parent `fr-roussette-du-bugey` remains withdrawn per `ta-v10-343`. Total curated: **1,742**.
- **ta-v10-350 (Group 152 — France Pack 51 Bugey 3, 1,740 curated):** Added `t13_fr48_g152.py` + all 3 official Bugey DGC guides per arrêté 1 Sept 2025 / JORF 5 Sept 2025 / BO Agri 11 Sept 2025 (Cerdon sparkling rosé « méthode ancestrale », Gamay/Poulsard; Manicle still white Chardonnay / red Pinot Noir; Montagnieu still red Mondeuse / sparkling-pétillant white; 3/3 match, no generic child; bare `cerdon` skipped due to parent collision and bare `montagnieu` skipped for Pack 52 Roussette du Bugey Montagnieu; parent `fr-bugey` untouched). Total curated: **1,740**.
- **ta-v10-349 (Group 151 — France Pack 50 Côtes de Bordeaux 4, 1,737 curated):** Added `t13_fr47_g151.py` + all 4 mapped official Côtes de Bordeaux DGC guides per arrêté 4 June 2026 / AGRT2605255A / JORF 7 June 2026 / BO Agri 11 June 2026 (Blaye red + dry white; Cadillac red only; Castillon red only, density ≥5,000/ha; Francs red + dry white + liquoreux; red yield-ceiling numeral illegible in text extraction so omitted; bare `blaye` and `cadillac` aliases skipped to avoid collisions with separate AOCs `fr-blaye` and `fr-cadillac`; 5th official DGC Sainte-Foy absent as DGC entry and flagged against separate former `fr-sainte-foy-bordeaux`; parent `fr-cotes-de-bordeaux` untouched). Total curated: **1,737**.
- **ta-v10-348 (16 American establishment dates, owner approved 29 Dec, 1,733 curated, none added or removed):** the UC Davis dataset's `created` date was wrong on 16 AVAs. `AVA_DATES` in `add_es_us_au.py` holds the corrected ones; `year_created`, the history lines and the guide's level row follow, each citing the final rule (`rule` in `us_origin_only.json`). Dates are the rules' effective dates. Year changed on 7: Coombsville 2002 to 2012, Alexandria Lakes 2003 to 2005, High Valley 2023 to 2005 (2023 is its boundary change, kept), Tip of the Mitt 2018 to 2016, Southeastern New England 1983 to 1984, Virginia's Eastern Shore 1990 to 1991, Shenandoah Valley 1982 to 1983 (published 28 Dec 1982, in effect 27 Jan 1983). Day only on 9: Alisos Canyon, Chehalem Mountains, Leelanau Peninsula, Mississippi Delta, Niagara Escarpment, Old Mission Peninsula, Ozark Highlands, Umpqua Valley, Warren Hills. The rules of Virginia's Eastern Shore and Warren Hills could not be opened: they show the publication date only (TTB list, eCFR citation). San Pasqual Valley was on the list too, but its date is right (T.D. ATF-90, in effect 16 Sep 1981), so its page is unchanged. The other 218 dates were checked against the TTB list only (year right, not before publication), not against each rule.
- **ta-v10-347 (Group 150 — France Pack 49 Côtes du Roussillon Villages 4, 1,733 curated):** Added `t13_fr46_g150.py` + all 4 mapped official Côtes du Roussillon Villages DGC guides (Caramany, Les Aspres, Lesquerde, Tautavel; still dry red only per arrêté 26 Nov 2025 / JORF 3 Dec 2025 / BO Agri 11 Dec 2025 AGRT2526031A; per-DGC encépagement & élevage: Caramany/Lesquerde exclude Mourvèdre with compulsory carbonic maceration for Carignan and release 15 Feb; Les Aspres excludes Lledoner Pelut, requires ≥3 varieties, bans Guyot on Syrah, release 1 Oct; Tautavel complementary Lledoner Pelut, release 1 Oct; 5th official DGC Latour-de-France absent repo-wide and flagged missing). Parent `fr-cotes-du-roussillon-villages` remains withdrawn per `ta-v10-343`. Total curated: **1,733**.
- **ta-v10-346 (Group 149 — France Pack 48 Roussette de Savoie 4, 1,729 curated):** Added `t13_fr45_g149.py` + all 4 official Roussette de Savoie DGC guides (Frangy, Marestel, Monterminod, Monthoux; still white only, 100% Altesse B, arrêté 24 Aug 2021 / JORF 31 Aug 2021 / BO Agri 7 Oct 2021; 4/4 match, no generic child; bare `marestel` alias skipped to avoid `altesse` grape collision). Parent `fr-roussette-de-savoie` remains withdrawn per `ta-v10-343`. Total curated: **1,729**.
- **ta-v10-346 (235 American guides, origin only; owner decision 29 Dec; 1,725 curated, none removed):** `pipeline/config/us_origin_only.json` holds the ids and their area, levels, history and neighbour lines; `pipeline/src/us_origin.py` applies them at the end of `build_curated.py` and in the t5/t6/t7/t13 US steps. Out: main wine, colour, grape, style, food tags, taste and grape claims, climate and soil adjectives with no measured source, and neighbours chosen by grape. In: a plain "Not available" for taste, "an AVA sets no legal grape list (27 CFR § 4.25)", general serving guides, neighbours by distance. What lies inside what was checked again (TTB list for California, UC Davis outlines elsewhere): about 20 guides had it wrong. The older text stays in the build sources: take an id off the list and rebuild to bring it back. County names outside California were not checked against the TTB list. The parent links of the area tree were not changed; a few still show the older parent. Not touched: the 17 American guides that cite real documents, the 106 thin ones held back, every other guide.
- **ta-v10-345 (Group 148 — France Pack 47 Pouilly-Vinzelles 3, 1,725 curated):** Added `t13_fr44_g148.py` + all 3 official Pouilly-Vinzelles premier cru climat guides (Les Longeays, Les Pétaux, Les Quarts; still dry white only, 100% Chardonnay B; premier cru introduced by arrêté 18 Nov 2024 / JORF 20 Nov 2024 / BO Agri 28 Nov 2024 / EU PDO-FR-A0936-AM01 C/2025/5776; sole commune Vinzelles, Mâcon/Loché removed; generic `fr-pouilly-vinzelles-premier-cru` excluded). Parent `fr-pouilly-vinzelles` remains withdrawn per `ta-v10-343`. Total curated: **1,725**.
- **ta-v10-344 (Group 147 — France Pack 46 Côtes d'Auvergne 5, 1,722 curated):** Added `t13_fr43_g147.py` + all 5 official Côtes d'Auvergne DGC guides per arrêté 11 Jan 2024 / JORF 19 Jan 2024 / BO MASA 25 Jan 2024 (Boudes, Chanturgue, Châteaugay, Madargue still red only; Corent still rosé only; Gamay N principal + Pinot Noir N accessory, no Chardonnay; fixed `Châteaugay` circumflex and `Madargue` singular in `name.local` + search title, keeping existing IDs with search aliases). Parent `fr-cotes-d-auvergne` remains withdrawn per `ta-v10-343`. Total curated: **1,722**.
- **ta-v10-343 (guide removal, owner approved 29 Dec, 1,717 curated):** 1,198 guides added since 10.186 taken out: no row of theirs cited a document about the area, only a register's front or list page. The list is `pipeline/config/withdrawn_guides.json`; `build_curated.py` drops those ids at the end of the build, and their text stays in the pipeline. To bring one back: take its id off the list, run `build_curated.py`, then `build_planted.py`, then accept the page. Not touched: 1,096 guides that cite real documents, 106 thin ones held back, 235 American ones that cite only the federal rule (both wait for the owner). No area page, map or wine data changed. Total curated: **1,717**.
- **ta-v10-342 (Group 146 — France Pack 45 Touraine 5, 2,915 curated):** Added `t13_fr42_g146.py` + all 5 official Touraine DGC guides per arrêté 27 Oct 2026 / JORF 29 Oct 2026 / BO Agri 5 Nov 2026 (Amboise white/red/rosé, Azay-le-Rideau white/rosé, Chenonceaux white/red, Mesland white/red/rosé, Oisly white-only Sauvignon B; 5/5 match, no generic child; separate AOC Touraine Noble Joué not merged) + parent `fr-touraine` 2026 cahier grapes/levels refresh. Total curated: **2,915**.
- **ta-v10-341 (Group 145 — France Pack 44 Corse 5, 2,910 curated):** Added `t13_fr41_g145.py` + all 5 official Corse geographic denomination guides (Calvi, Coteaux du Cap Corse, Figari, Porto-Vecchio, Sartène; still dry white, red and rosé, all enrichment prohibited, arrêté 6 Dec 2019 / JORF 8 Dec 2019 / BO Agri 12 Dec 2019; stricter Coteaux du Cap Corse ≥80% Vermentino / ≥60% red principal / no Morrastel regime; 5/5 match, no generic child needed; separate AOCs Patrimonio, Ajaccio and Muscat du Cap Corse not merged) + parent `fr-corse` 2019 cahier grapes/levels/area refresh. Total curated: **2,910**.
- **ta-v10-340 (slope layer, code only, no page or data file changed):** the 3D terrain's slope colours were near black on dark land. `SLOPE_STOPS` and `slopeLift` in `app/terrain.js`, `uLift` in `app/fx.js` `patchTerrain`, set in `app/main.js`; `dispose()` also frees the shadow texture. New `tests/slope_gate.mjs` (contrast in sun and shade, distinct steps, area stands out). Not tested on a real phone.
- **ta-v10-339 (Group 144 — France Pack 43 Vougeot 4, 2,905 curated):** Added `t13_fr40_g144.py` + all 4 official Vougeot premier cru climat guides (Clos de la Perrière, Le Clos Blanc, Les Crâs, Les Petits Vougeots; still dry white or red per décret n° 2011-1456 of 4 Nov 2011 / JORF 8 Nov 2011; sole commune Vougeot north of separate red-only Grand Cru AOC Clos de Vougeot; bare `clos de la perriere`, `clos blanc`, `les cras` aliases skipped to avoid Fixin/Pommard/Chambolle-Musigny collisions; generic `fr-vougeot-premier-cru` excluded) + parent `fr-vougeot` cahier refresh (flagging 8 Dec vs 11 Sep 1936 date conflict). Total curated: **2,905**.
- **ta-v10-338 (Group 143 — France Pack 42 Fixin 6, 2,901 curated):** Added `t13_fr39_g143.py` + all 6 official Fixin premier cru climat guides (Arvelets, Clos de la Perrière, Clos du Chapitre, Clos Napoléon, Hervelets, Les Meix Bas; still dry white or red per arrêté 19 Nov 2024 / JORF 21 Nov 2024 / BO Agri 28 Nov 2024; bare `clos du chapitre` alias skipped to avoid Gevrey-Chambertin collision; generic `fr-fixin-premier-cru` excluded) + parent `fr-fixin` 1936 decree year, 2024 cahier rules, and INAO “Fissin” pronunciation refresh. Total curated: **2,901**.
- **ta-v10-337 (Group 142 — France Pack 41 Coteaux du Layon 7, 2,895 curated):** Added `t13_fr38_g142.py` + all 7 repo child guides (6 commune-of-origin names: Beaulieu-sur-Layon / Beaulieu, Faye-d'Anjou / Faye, Rablay-sur-Layon / Rablay, Rochefort-sur-Loire / Rochefort, Saint-Aubin-de-Luigné / Saint-Aubin, Saint-Lambert-du-Lattay / Saint-Lambert; plus sole premier cru DGC Coteaux du Layon premier cru Chaume in Rochefort-sur-Loire; still sweet white only, 100% Chenin B, hand-harvested in successive tries per arrêté 5 Dec 2025 / JORF 17 Dec 2025 / BO Agri 25 Dec 2025; bare `saint aubin` alias skipped to avoid Burgundy collision) + parent `fr-coteaux-du-layon` 2025 cahier refresh (13 communes on 2023 COG, replacing stale 20-commune count). Total curated: **2,895**.
- **ta-v10-336 (Group 141 — France Pack 40 Chablis Grand Cru 7, 2,888 curated):** Added `t13_fr37_g141.py` + all 7 official Chablis Grand Cru climat guides (Blanchot, Bougros, Grenouilles, Les Clos, Preuses, Valmur, Vaudésir; still dry white only, 100% Chardonnay B per arrêté 24 Oct 2024 / JORF 9 Nov 2024; sole commune Chablis; 7/7 match, no generic child needed) + parent `fr-chablis-grand-cru` 2024 cahier grapes/levels refresh. Total curated: **2,888**.
- **ta-v10-335 (Group 140 — France Pack 39 Blagny 7, 2,881 curated):** Added `t13_fr36_g140.py` + all 7 official Blagny premier cru climat guides (Hameau de Blagny, La Garenne ou sur la Garenne, La Jeunellotte, La Pièce sous le Bois, Sous Blagny, Sous le Dos d'Ane, Sous le Puits; still red only per arrêté 8 June 2026 / EU AM01 13 July 2026, adding convention César N; appellation-qualified aliases only to disambiguate from white-only Meursault/Puligny-Montrachet counterparts) + parent `fr-blagny` 2026 cahier grapes/levels refresh. Excluded generic `fr-blagny-premier-cru`; flagged labelling DGC « Côte de Beaune » (no repo entry). Total curated: **2,881**.
- **ta-v10-334 (Group 139 — France Pack 38 Languedoc 7, 2,874 curated):** Added `t13_fr35_g139.py` + all 7 mapped Languedoc named DGC guides per 11 Aug 2026 cahier (BO Agri 20 Aug 2026, AGRT2607507A: Cabrières & Saint-Saturnin red/rosé; La Méjanelle, Quatourze, Saint-Christol, Saint-Drézéry, Saint-Georges-d'Orques red only; skipped bare `cabrieres` alias to disambiguate from Clairette du Languedoc Cabrières) + parent `fr-languedoc` 2026 cahier style/grapes/levels refresh. Excluded non-DGC colour subsets `fr-languedoc-blanc` and `fr-languedoc-rouge-et-rose`; flagged missing official DGCs Pézenas & Sommières and separate AOC Montpeyroux (11 Aug 2026) absent repo-wide. Total curated: **2,874**.
- **ta-v10-333 (Group 138 — France Pack 37 Maranges 7, 2,867 curated):** Added `t13_fr34_g138.py` + all 7 official Maranges premier cru climat guides (Clos de la Boutière through Les Clos Roussots; still white or red per décret n° 2011-1703 of 30 Nov 2011 / JORF 2 Dec 2011; whites Chardonnay B only; 7/7 match) + parent `fr-maranges` cahier grapes/levels fix. Excluded generic `fr-maranges-premier-cru` and red-only DGC `fr-maranges-ou-maranges-cote-de-beaune`. Total curated: **2,867**.
- **ta-v10-332 (Group 137 — France Pack 36 Pernand-Vergelesses 8, 2,860 curated):** Added `t13_fr33_g137.py` + all 8 official Pernand-Vergelesses premier cru climat guides (3 white-only: Clos Berthet, Sous Frétille, Village de Pernand — Pinot Noir removed; 5 white/red: Creux de la Net, En Caradeux, Ile des Vergelesses, Les Fichots, Vergelesses; décret n° 2011-1790 of 5 Dec 2011 / JORF 7 Dec 2011; 8/8 match) + parent `fr-pernand-vergelesses` cahier grapes/levels fix. Excluded generic `fr-pernand-vergelesses-premier-cru`; flagged missing official red-only DGC « Côte de Beaune » (absent repo-wide). Total curated: **2,860**.
- **ta-v10-331 (Group 136 — France Pack 35 Auxey-Duresses 9, 2,852 curated):** Added `t13_fr32_g136.py` + all 9 official Auxey-Duresses premier cru climat guides (Bas des Duresses through Reugne; still white or red per décret n° 2011-1776 of 5 Dec 2011 / JORF 7 Dec 2011; 9/9 match; skipped bare `la chapelle` alias colliding with Chassagne-Montrachet; added `Les Écusseaux` variant alias for `Les Ecussaux`) + parent `fr-auxey-duresses` cahier grapes/levels fix. Excluded generic `fr-auxey-duresses-premier-cru` and red-only DGC `fr-auxey-duresses-ou-auxey-duresses-cote-de-beaune`. Total curated: **2,852**.
- **ta-v10-330 (Group 135 — France Pack 34 Clairette du Languedoc 11, 2,843 curated):** Added `t13_fr31_g135.py` + all 11 official Hérault commune DGC guides (Adissan through Saint-André-de-Sangonis; still white dry/moelleux/Rancio & white liqueur wines, 100% Clairette B per décret n° 2011-1389 of 26 Oct 2011 / JORF 29 Oct 2011; enrichment prohibited; skipped bare `cabrieres` alias colliding with AOC Languedoc DGC `fr-languedoc-cabrieres`) + parent `fr-clairette-du-languedoc` cahier grapes/levels fix (11/11 match, no generic entry). Total curated: **2,843**.
- **ta-v10-329 (Group 134 — France Pack 33 Chablis 10, 2,832 curated):** Added `t13_fr30_g134.py` + all 10 mapped Chablis premier cru climat guides (Chaume de Talvat through Vosgros; still dry white only, 100% Chardonnay per arrêté of 10 Sep 2025 / EU AM02 6 Nov 2025; 4 sole, 4 principal, 2 subordinate; skipped bare `les fourneaux` alias colliding with Mercurey) + parent `fr-chablis` 2025 cahier levels/grapes fix (notes 10 of 40 official climats present, 30 absent repo-wide). Generic `fr-chablis-premier-cru` excluded. Total curated: **2,832**.
- **ta-v10-328 (Group 133 — France Pack 32 Alsace 13, 2,822 curated):** Added `t13_fr29_g133.py` + all 13 named Alsace communal/sub-regional DGC guides (Bergheim through Wolxheim; BO Agri 15 Jan 2026 cahier / arrêté 29 Dec 2025: 9 white-only, 3 red-only Pinot Noir, Côte de Rouffach white/red; closed lists of 1–4 grapes; skipped bare `klevener de heiligenstein` alias colliding with grape `savagnin-rose`; kept distinct from 51 Alsace Grand Cru AOPs) + parent `fr-alsace` 2026 cahier grapes/levels fix. Total curated: **2,822**.
- **ta-v10-327 (Group 132 — France Pack 31 Ladoix 11, 2,809 curated):** Added `t13_fr28_g132.py` + all 11 named Ladoix premier cru climat guides (Basses Mourottes through Les Joyeuses; per arrêté of 2 September 2026, JORF 5 September 2026, read in INAO PNO CN 12 February 2026: 5 white/red, 3 red-only, 3 white-only; skipped bare search aliases colliding with Corton grand cru) + parent `fr-ladoix` 2026 cahier grapes/levels/area fix (adds Magny-les-Villers). Non-climat entries `fr-ladoix-premier-cru` and `fr-ladoix-ou-ladoix-cote-de-beaune` excluded as flagged non-guides. Total curated: **2,809**.
- **ta-v10-326 (Group 131 — France Pack 30 Bourgogne 14, 2,798 curated):** Added `t13_fr27_g131.py` + all 14 named regional Bourgogne DGC guides (Chitry through Tonnerre; per arrêté of 27 October 2026, JORF 29 October 2026, read in INAO PNO CN 18 June 2026: 10 white/red/rosé, 2 white/red incl. Côte d’Or 2017 and Côtes du Couchois white newly authorised, Epineuil red/rosé, Tonnerre white only; César Yonne-only) + parent `fr-bourgogne` 2026 cahier levels update. Vézelay remains standalone AOC (`fr-vezelay`). Total curated: **2,798**.
- **ta-v10-325 (Group 130 — France Pack 29 Santenay 12, 2,784 curated):** Added `t13_fr26_g130.py` + 12 named Santenay premier cru climat guides (Beauregard through Passetemps; still red or white per Décret n° 2011-1765 cahier III) + parent `fr-santenay` Décret n° 2011-1765 grapes/levels fix. Non-climat entries `fr-santenay-premier-cru` and `fr-santenay-ou-santenay-cote-de-beaune` excluded as flagged non-guides. Total curated: **2,784**.
- **ta-v10-324 (Group 129 — France Pack 28 Aloxe-Corton 14, 2,772 curated):** Added `t13_fr25_g129.py` + 14 named Aloxe-Corton premier cru climat guides (Clos des Maréchaudes through Les Vercots; still red or white per Décret n° 2011-1369 cahier III; official name Les Chaillots on `fr-aloxe-corton-premier-cru-les-chaillots-blanc` with `Les Chaillots blanc` alias) + parent `fr-aloxe-corton` Décret n° 2011-1369 grapes/levels fix. Generic `fr-aloxe-corton-premier-cru` excluded as flagged non-guide. Total curated: **2,772**.
- **ta-v10-323 (Group 128 — France Pack 27 Vosne-Romanée 14, 2,758 curated):** Added `t13_fr24_g128.py` + 14 named Vosne-Romanée premier cru climat guides (Au-dessus des Malconsorts through Les Suchots; still red only per arrêté of 24 December 2024, JORF 1 January 2025; official spelling Les Petits Monts with repo Les Petis Monts alias) + parent `fr-vosne-romanee` 2024 cahier levels update. Generic `fr-vosne-romanee-premier-cru` excluded as flagged non-guide. Total curated: **2,758**.
- **ta-v10-322 (Group 127 — France Pack 26 Vin de Savoie 16, 2,744 curated):** Added `t13_fr23_g127.py` + all 16 named Vin de Savoie communal DGC guides (Abymes/Les Abymes through Saint-Jeoire-Prieuré; per arrêté of 14 June 2023 cahier III/V/VIII with per-DGC communes, colours, grapes, yields, and Ayze ≥9-month sparkling lees rule) + parent `fr-vin-de-savoie` 2023 cahier levels update. Total curated: **2,744**.
- **ta-v10-321 (Group 126 — France Pack 25 Monthélie 15, 2,728 curated):** Added `t13_fr22_g126.py` + 15 named Monthélie premier cru climat guides (Clos des Toisières through Sur la Velle; white or red per Décret n° 2011-1827 cahier III) + parent `fr-monthelie` 1937 decree date and Décret n° 2011-1827 grapes/levels fix. Generic `fr-monthelie-premier-cru` excluded as flagged non-guide; Les Hauts Brins deliberately absent (removed 2011). Total curated: **2,728**.
- **ta-v10-320 (Group 125 — France Pack 24 Puligny-Montrachet 17, 2,713 curated):** Added `t13_fr21_g125.py` + 17 named Puligny-Montrachet premier cru climat guides (Champ Canet through Sous le Puits; 3 white-only in Blagny parcel area and 14 white-or-red per Décret n° 2011-1298 cahier III) + parent `fr-puligny-montrachet` Décret n° 2011-1298 grapes/levels fix. Non-climat entries `fr-puligny-montrachet-premier-cru` and `fr-puligny-montrachet-ou-puligny-montrachet-cote-de-beaune` excluded as flagged non-guides. Total curated: **2,713**.
- **ta-v10-319 (Group 124 — France Pack 23 Côtes du Rhône Villages 20, 2,696 curated):** Added `t13_fr20_g124.py` + 20 mapped Côtes du Rhône Villages village DGC guides (Chusclan through Valréas; 10 white/red/rosé and 10 white/red per arrêté of 27 November 2026 cahier III, with per-DGC communes from IV.1b) + parent `fr-cotes-du-rhone-villages` 27 November 2026 cahier grapes/levels fix. Missing official DGC `Visan` held for separate creation group; `Laudun` already standalone AOC (`fr-laudun`). Total curated: **2,696**.
- **ta-v10-318 (Group 123 — France Pack 22 Meursault 19, 2,676 curated):** Added `t13_fr19_g123.py` + 19 named Meursault premier cru climat guides (Blagny through Sous le Dos d’Ane; 9 white-only and 10 white-or-red per arrêté of 4 June 2026 cahier III) + parent `fr-meursault` 4 June 2026 cahier grapes/levels fix. Non-climat entries `fr-meursault-premier-cru` and `fr-meursault-ou-meursault-cote-de-beaune` excluded as flagged non-guides. Total curated: **2,676**.
- **ta-v10-317 (Group 122 — France Pack 21 Morey-Saint-Denis 20, 2,657 curated):** Added `t13_fr18_g122.py` + 20 named Morey-Saint-Denis premier cru climat guides (Aux Charmes through Monts Luisants, including official cahier V.1b Aligoté B exception on Monts Luisants) + parent `fr-morey-saint-denis` Décret n° 2011-1803 grapes/levels fix. Generic `fr-morey-saint-denis-premier-cru` excluded as flagged non-guide. Total curated: **2,657**.
- **ta-v10-316 (Group 121 — France Pack 20 Corton 24, 2,637 curated):** Added `t13_fr17_g121.py` + 24 named Corton grand cru climat guides (Basses Mourottes through Les Vergennes; red-only climat mention) + parent `fr-corton` Décret n° 2011-1390 grapes/levels fix. Total curated: **2,637**.
- **ta-v10-315 (Group 120 — France Pack 19 Pouilly-Fuissé 22, 2,613 curated):** Added `t13_fr16_g120.py` + 22 named Pouilly-Fuissé premier cru climat guides (Au Vignerais through Vers Cras, with per-climat communes from cahier II) + parent `fr-pouilly-fuisse` 5 November 2020 cahier grapes/levels fix. Non-climat entries `fr-pouilly-fuisse-premier-cru` and `fr-pouilly-fuisse-complete-par-une-denomination-de-climat` excluded as flagged non-guides. Total curated: **2,613**.
- **ta-v10-314 (Group 119 — France Pack 18 Savigny-lès-Beaune 22, 2,591 curated):** Added `t13_fr15_g119.py` + 22 named Savigny-lès-Beaune premier cru climat guides (Aux Clous through Redrescul) + parent `fr-savigny-les-beaune` Décret n° 2011-1792 grapes/levels fix. Non-climat entries `fr-savigny-les-beaune-premier-cru` and `fr-savigny-les-beaune-ou-savigny-les-beaune-cote-de-beaune` excluded as flagged non-guides. Total curated: **2,591**.
- **ta-v10-313 (Group 118 — France Pack 17 Rully 23, 2,569 curated):** Added `t13_fr14_g118.py` + 23 named Rully premier cru climat guides (Agneux through Vauvry) + parent `fr-rully` Décret n° 2011-1704 grapes/levels fix. Generic `fr-rully-premier-cru` excluded as flagged non-guide. Total curated: **2,569**.
- **ta-v10-312 (Group 117 — France Pack 16 Chambolle-Musigny 24, 2,546 curated):** Added `t13_fr13_g117.py` + 24 named Chambolle-Musigny premier cru climat guides (Aux Beaux Bruns through Les Véroilles) + parent `fr-chambolle-musigny` Décret n° 2011-1545 levels/dated-area fix. Generic `fr-chambolle-musigny-premier-cru` excluded as flagged non-guide. Total curated: **2,546**.
- **ta-v10-311 (Group 116 — France Pack 15 Gevrey-Chambertin 26, 2,522 curated):** Added `t13_fr12_g116.py` + 26 named Gevrey-Chambertin premier cru climat guides (Au Closeau through Poissenot) + parent `fr-gevrey-chambertin` Décret n° 2011-1381 levels/dated-area fix. Generic `fr-gevrey-chambertin-premier-cru` excluded as flagged non-guide. Total curated: **2,522**.
- **ta-v10-310 (Group 115 — France Pack 14 Pommard 28, 2,496 curated):** Added `t13_fr11_g115.py` + 28 named Pommard premier cru climat guides (Clos Blanc through Les Saussilles) + parent `fr-pommard` Décret n° 2011-1510 levels/dated-area fix. Generic `fr-pommard-premier-cru` excluded as flagged non-guide. Total curated: **2,496**.
- **ta-v10-309 (Group 114 — France Pack 13 Beaujolais 28, 2,468 curated):** Added `t13_fr10_g114.py` + 28 mapped Beaujolais commune-name guides (Beaujeu through Vauxrenard) + parent `fr-beaujolais` 5 August 2026 cahier grapes/levels fix. Mention entry `fr-beaujolais-villages` excluded as non-commune; missing official communes `Chânes` and `Saint-Symphorien-d'Ancelles` held for separate creation group. Total curated: **2,468**.
- **ta-v10-308 (Group 113 — France Pack 12 Volnay 29, 2,440 curated):** Added `t13_fr9_g113.py` + 29 named Volnay premier cru climat guides (Carelle sous la Chapelle through Taille Pieds) + parent `fr-volnay` 20 February 2026 cahier levels fix. Generic `fr-volnay-premier-cru` excluded as flagged non-guide. Total curated: **2,440**.
- **ta-v10-307 (Group 112 — France Pack 11 Saint-Aubin 30, 2,411 curated):** Added `t13_fr8_g112.py` + 30 named Saint-Aubin premier cru climat guides (Bas de Vermarain à l'Est through Village) + parent `fr-saint-aubin` Décret n° 2011-1764 / 2013-1111 grapes/levels fix. Non-climat entries `fr-saint-aubin-premier-cru` and `fr-saint-aubin-ou-saint-aubin-cote-de-beaune` excluded as flagged non-guides. Total curated: **2,411**.
- **ta-v10-306 (Group 111 — France Pack 10 Mercurey 32, 2,381 curated):** Added `t13_fr7_g111.py` + 32 named Mercurey premier cru climat guides (Clos de Paradis through Sazenay) + parent `fr-mercurey` 1 September 2025 cahier grapes/levels fix. Generic `fr-mercurey-premier-cru` excluded as flagged non-guide. Total curated: **2,381**.
- **ta-v10-305 (Group 110 — France Pack 09 Givry 37, 2,349 curated):** Added `t13_fr6_g110.py` + 37 mapped named Givry premier cru climat guides (A Vigne Rouge through Servoisine) + parent `fr-givry` Décret n° 2011-1497 grapes/levels fix. Generic `fr-givry-premier-cru` excluded as flagged non-guide; missing official climat `Le Vernoy` held for separate creation group. Total curated: **2,349**.
- **ta-v10-304 (Group 109 — France Pack 08 Mâcon 27, 2,312 curated):** Added `t13_fr5_g109.py` + 27 official Mâcon village DGC guides (Azé through Vinzelles; 19 white/red/rosé, 7 white-only, 1 red/rosé-only) + parent `fr-macon` 7 August 2026 cahier update. 11 colour-exclusif subsets and 2 Villages mention entries excluded as flagged non-guides. Total curated: **2,312**.
- **ta-v10-303 (Group 108 — France Pack 07 Nuits-Saint-Georges 41, 2,285 curated):** Added `t13_fr4_g108.py` + 41 named Nuits-Saint-Georges premier cru climat guides (Aux Argillas through Rue de Chaux) + parent `fr-nuits-saint-georges` arrêté of 24 December 2024 fix. Generic `fr-nuits-saint-georges-premier-cru` excluded as flagged non-guide. Total curated: **2,285**.
- **ta-v10-302 (Group 107 — France Pack 05+06 Beaune 42, 2,244 curated):** Added `t13_fr3_g107.py` + 42 named Beaune premier cru climat guides (A l'Ecu through Sur les Grèves - Clos Saint-Anne) + parent `fr-beaune` Décret n° 2011-1751 mention-form fix. Generic `fr-beaune-premier-cru` excluded as flagged non-guide. Total curated: **2,244**.
- **ta-v10-301 (Group 106 — France Pack 03+04 Montagny 49, 2,202 curated):** Added `t13_fr2_g106.py` + 49 named Montagny premier cru climat guides (Champ Toizeau through Vignes sur le Cloux) + parent `fr-montagny` Décret n° 2011-1530 fix. Generic `fr-montagny-premier-cru` excluded as flagged non-guide. Total curated: **2,202**.
- **ta-v10-300 (Group 105 — France Pack 01+02 Chassagne-Montrachet 55, 2,153 curated):** Added `t13_fr1_g105.py` + 55 named Chassagne-Montrachet premier cru climat guides (Abbaye de Morgeot through Vigne Derrière) + parent `fr-chassagne-montrachet` Décret n° 2011-1753 mention-form fix. Generic `fr-chassagne-montrachet-premier-cru` excluded as flagged non-guide. Total curated: **2,153**.
- **ta-v10-299 (Group 104 — US VIII 25, 2,098 curated — Thirteenth List US 200 AVAs, 8/8 COMPLETE):** Added `t13_us8_g104.py` + final 25 curated US TTB AVA pages (Tracy Hills through Yucaipa Valley). Total curated: **2,098** (**200/200** mapped US AVAs complete; 0 remaining).
- **ta-v10-298 (Group 103 — US VII 25, 2,073 curated — Thirteenth List US 200 AVAs, 7/8):** Added `t13_us7_g103.py` + 25 curated US TTB AVA pages (Santa Clara Valley through Tip of the Mitt). Total curated: **2,073** (25 US AVAs remaining in final Group 104).
- **ta-v10-297 (Group 102 — US VI 25, 2,048 curated — Thirteenth List US 200 AVAs, 6/8):** Added `t13_us6_g102.py` + 25 curated US TTB AVA pages (Pine Mountain-Cloverdale Peak through San Ysidro District). Total curated: **2,048** (50 US AVAs remaining across 2 groups).
- **ta-v10-296 (Group 101 — US V 25, 2,023 curated — Thirteenth List US 200 AVAs, 5/8):** Added `t13_us5_g101.py` + 25 curated US TTB AVA pages (Mississippi Delta through Paulsell Valley). Total curated: **2,023** (passing 2,000 curated; 75 US AVAs remaining across 3 groups).
- **ta-v10-295 (Group 100 — US IV 25, 1,998 curated — Thirteenth List US 200 AVAs, 4/8):** Added `t13_us4_g100.py` + 25 curated US TTB AVA pages (Lake Wisconsin through Mimbres Valley). Total curated: **1,998** (100 US AVAs remaining across 4 groups).
- **ta-v10-294 (Group 99 — US III 25, 1,973 curated — Thirteenth List US 200 AVAs, 3/8):** Added `t13_us3_g99.py` + 25 curated US TTB AVA pages (Fair Play through Lake Michigan Shore). Total curated: **1,973** (125 US AVAs remaining across 5 groups).
- **ta-v10-293 (Group 98 — US II 25, 1,948 curated — Thirteenth List US 200 AVAs, 2/8):** Added `t13_us2_g98.py` + 25 curated US TTB AVA pages (Cienega Valley through Escondido Valley). Total curated: **1,948** (150 US AVAs remaining across 6 groups).
- **ta-v10-292 (Group 97 — US I 25, 1,923 curated — Thirteenth List US 200 AVAs, 1/8):** Added `t13_us1_g97.py` + 25 curated US TTB AVA pages (Adelaida District through Champlain Valley of New York). Total curated: **1,923** (175 US AVAs remaining across 7 groups).
- **ta-v10-291 (Group 96 — EU XVI 13, 1,898 curated — Twelfth List data/wines 388, 16/16 COMPLETE):** Added `t12_eu16_g96.py` + curated pages for the final 13 regions completing RO (4), SI (3), SK (4) and UA (2). Total curated: **1,898**; **100%** of all 1,757 `data/wines` and 1,248 `data/somm` curated (**0 remaining**).
- **ta-v10-290 (Group 95 — EU XV 25, 1,885 curated — Twelfth List data/wines 388, 15/16):** Added `t12_eu15_g95.py` + curated pages for 25 regions completing PL (1) and PT (12) plus RO 12. Total curated: **1,885**; remaining `data/wines`: **13** in final Group 96.
- **ta-v10-289 (Group 94 — EU XIV 25, 1,860 curated — Twelfth List data/wines 388, 14/16):** Added `t12_eu14_g94.py` + curated pages for 25 regions completing HU (2), IT (2), MT (1), NL (18) and PL (2). Total curated: **1,860**; remaining `data/wines`: **38** across 2 groups.
- **ta-v10-288 (Group 93 — EU XIII 25, 1,835 curated — Twelfth List data/wines 388, 13/16):** Added `t12_eu13_g93.py` + curated pages for 25 regions (GR 8 completing Greece, HR 4, HU 13). Total curated: **1,835**; remaining `data/wines`: **63** across 3 groups.
- **ta-v10-287 (Group 92 — EU XII 25, 1,810 curated — Twelfth List data/wines 388, 12/16):** Added `t12_eu12_g92.py` + curated pages for 25 Greek PGI regions (`gr-retsina-attikis` through `gr-thessalia`). Total curated: **1,810**; remaining `data/wines`: **88** across 4 groups.
- **ta-v10-286 (Group 91 — EU XI 25, 1,785 curated — Twelfth List data/wines 388, 11/16):** Added `t12_eu11_g91.py` + curated pages for 25 Greek PGI regions (`gr-martino` through `gr-rethymno`). Total curated: **1,785**; remaining `data/wines`: **113** across 5 groups.
- **ta-v10-285 (Group 90 — EU X 25, 1,760 curated — Twelfth List data/wines 388, 10/16):** Added `t12_eu10_g90.py` + curated pages for 25 Greek PGI regions (Ismaros, Karditsa, Karystos, Kastoria, Kavala, Kerkyra, Kissamos, Klimenti, Koilada Atalantis, Korinthos, Kos, Kozani, Krania, Krannona, Kyklades, Lakonia, Lasithi, Lefkada, Lesvos, Letrinoi, Lilantio Pedio, Magnisia, Makedonia, Mantzavinata, Markopoulo) from official EU eAmbrosia records.
- **ta-v10-284 (Group 89 — EU IX 25, 1,735 curated — Twelfth List data/wines 388, 9/16):** Added `t12_eu9_g89.py` + curated pages for 25 Greek PGI regions (Argolida, Arkadia, Attiki, Avdira, Chalikouna, Chalkidiki, Chania, Chios, Dodekanisos, Drama, Elassona, Epanomi, Evros, Evvoia, Florina, Fthiotida, Geraneia, Grevena, Ikaria, Ileia, Ilion, Imathia, Ioannina, Ipeiros, Irakleio) from official EU eAmbrosia records.
- **ta-v10-283 (Group 88 — EU VIII 25, 1,710 curated — Twelfth List data/wines 388, 8/16):** Added `t12_eu8_g88.py` + curated pages for 25 European PDO/PGI regions across FR 18 (completing France `data/wines`), GB 2 (completing UK `data/wines`) and GR 5 (Puy-de-Dôme, Roussette de Savoie, Sable de Camargue, Saint-Guilhem-le-Désert, Sainte-Marie-la-Blanche, Saône-et-Loire, Terres du Midi, Thézac-Perricard, Urfé, Val de Loire, Vallée du Paradis, Vallée du Torgan, Var, Vaucluse, Vézelay, Vicomté d'Aumelas, Vin des Allobroges, Yonne; English Regional, Welsh Regional; Achaia, Agio Oros, Agora, Aigaio Pelagos, Anavyssos) from official EU eAmbrosia records.
- **ta-v10-282 (Group 87 — EU VII 25, 1,685 curated — Twelfth List data/wines 388, 7/16):** Added `t12_eu7_g87.py` + curated pages for 25 French PDO/PGI regions (Gers, Grés de Montpellier, Haute-Marne, Haute Vallée de l'Aude, Haute Vallée de l'Orb, Haute-Vienne, Hautes-Alpes, Île de Beauté, Île-de-France, Isère, La Clape, Landes, Laudun, Lavilledieu, Le Pays Cathare, Lorraine, Maures, Méditerranée, Mont Caume, Pays d'Hérault, Pays d'Oc, Pays de Brive, Pays des Bouches-du-Rhône, Périgord, Pic Saint-Loup) from official EU eAmbrosia records.
- **ta-v10-281 (Group 86 — EU VI 25, 1,660 curated — Twelfth List data/wines 388, 6/16):** Added `t12_eu6_g86.py` + curated pages for 25 French PDO/PGI regions (Corrèze, Côte Vermeille, Coteaux d'Ensérune, Coteaux de Béziers, Coteaux de Coiffy, Coteaux de Glanes, Coteaux de l'Ain, Coteaux de l'Auxois, Coteaux de Peyriac, Coteaux de Tannay, Coteaux des Baronnies, Coteaux du Cher et de l'Arnon, Coteaux du Pont du Gard, Côtes Catalanes, Côtes de Gascogne, Côtes de la Charité, Côtes de Meuse, Côtes de Thau, Côtes de Thongue, Côtes de Toul, Côtes du Lot, Côtes du Tarn, Drôme, Franche-Comté, Gard) from official EU eAmbrosia records.
- **ta-v10-280 (Group 85 — EU V 25, 1,635 curated — Twelfth List data/wines 388, 5/16):** Added `t12_eu5_g85.py` + curated pages for the final 10 Spanish PDO/PGI regions (Torreperogil, Urbezo, Urueña, Valdejalón, Valle del Cinca, Valle del Miño-Ourense, Vallegarcía, Valles de Sadacia, Vera de Estenas, Villaviciosa de Córdoba) and 15 French IGPs (Agenais, Alpes-de-Haute-Provence, Alpes-Maritimes, Alpilles, Ardèche, Ariège, Atlantique, Aude, Aveyron, Calvados, Cévennes, Charentais, Collines Rhodaniennes, Comté Tolosan, Comtés Rhodaniens) from official EU eAmbrosia records.
- **ta-v10-279 (Group 84 — EU IV 25, 1,610 curated — Twelfth List data/wines 388, 4/16):** Added `t12_eu4_g84.py` + curated pages for 25 Spanish PDO/PGI regions (Ibiza, Illes Balears, Isla de Menorca, La Jaraba, Laderas del Genil, Laujar-Alpujarra, Liébana, Los Cerrillos, Los Palacios, Mallorca, Murcia, Norte de Almería, Ribeiras do Morrazo, Ribera del Andarax, Ribera del Gállego - Cinco Villas, Ribera del Jiloca, Ribera del Queiles, Río Negro, Rosalejo, Serra de Tramuntana-Costa Nord, Sierra Norte de Sevilla, Sierra Sur de Jaén, Sierras de Las Estancias y Los Filabres, Terras do Navia, Tharsys) from official EU eAmbrosia records.
- **ta-v10-278 (Group 83 — EU III 25, 1,585 curated — Twelfth List data/wines 388, 3/16):** Added `t12_eu3_g83.py` + curated pages for Sjælland and 24 Spanish PDO/PGI regions (3 Riberas, Abadía Retuerta, Altiplano de Sierra Nevada, Bailén, Bajo Aragón, Barbanza e Iria, Betanzos, Bolandin, Cádiz, Campo de Calatrava, Campo de Cartagena, Castelló, Castilla, Castilla y León, Cercado de la Huerta Nueva, Chozas Carrascal, Córdoba, Costa de Cantabria, Cumbres del Guadalfeo, Dehesa Peñalba, Desierto de Almería, El Vicario, Extremadura, Formentera) from official EU eAmbrosia records.
- **ta-v10-277 (Group 82 — EU II 25, 1,560 curated — Twelfth List data/wines 388, 2/16):** Added `t12_eu2_g82.py` + curated pages for 22 German Landwein/PDO regions (Landwein Oberrhein, Landwein Rhein, Landwein Rhein-Neckar, Mecklenburger Landwein, Mitteldeutscher Landwein, mittlere Havel, Monzinger Niederberg, Nahegauer Landwein, Pfälzer Landwein, Regensburger Landwein, Rheinburgen-Landwein, Rheingauer Landwein, Rheinischer Landwein, Saarländischer Landwein, Sächsischer Landwein, Schleswig-Holsteinischer Landwein, Schwäbischer Landwein, Starkenburger Landwein, Taubertäler Landwein, Uhlen Blaufüsser Lay, Uhlen Laubach, Uhlen Roth Lay) and 3 Danish PGIs (Bornholm, Fyn, Jylland) from official EU eAmbrosia records.
- **ta-v10-276 (Group 81 — EU I 25, 1,535 curated — Twelfth List data/wines 388, 1/16):** Added `t12_eu1_g81.py` + curated pages for Bergland, Steirerland, Weinland, Wiener Gemischter Satz, Maasvallei Limburg, Vin de pays des jardins de Wallonie, Vlaamse landwijn, Dunavska Ravnina, Larnaka, Lefkosia, Lemesos, Pafos, České, Moravské, Ahrtaler Landwein, Badischer Landwein, Bayerischer Bodensee-Landwein, Brandenburger Landwein, Bürgstadter Berg, Großräschener See, Landwein der Mosel, Landwein der Ruwer, Landwein der Saar, Landwein Main, and Landwein Neckar (official EU eAmbrosia records).
- **ta-v10-275 (Group 80 — Italy XVII 13, 1,510 curated — Eleventh List Italy 413 COMPLETE 17/17; 100% of all 1,248 data/somm):** Added `t11_it17_g80.py` + curated pages for Vernaccia di Serrapetrona, Verona, Vesuvio, Vicenza, Vignanello, Vigneti della Serenissima, Vigneti delle Dolomiti, Villamagna, Vin Santo del Chianti Classico, Vin Santo di Carmignano, Vin Santo di Montepulciano, Vittoria, and Zagarolo (official EU eAmbrosia records).
- **ta-v10-274 (Group 79 — Italy XVI 25, 1,497 curated — Eleventh List Italy 413, 16/17):** Added `t11_it16_g79.py` + curated pages for Val di Cornia Rosso, Val di Magra, Val di Neto, Val Polcèvera, Val Tidone, Valcalepio, Valcamonica, Valdadige Terradeiforti, Valdamato, Valdichiana toscana, Valdinievole, Vallagarina, Valle Belice, Valle d'Itria, Valle del Tirso, Valli di Porto Pino, Valli Ossolane, Valsusa, Valtellina rosso, Velletri, Veneto, Veneto Orientale, Venezia Giulia, Verdicchio di Matelica Riserva, and Vermentino di Sardegna (official EU eAmbrosia records).
- **ta-v10-273 (Group 78 — Italy XV 25, 1,472 curated — Eleventh List Italy 413, 15/17):** Added `t11_it15_g78.py` + curated pages for Terre Abruzzesi, Terre Alfieri, Terre Aquilane, Terre del Colleoni, Terre del Volturno, Terre dell'Alta Val d'Agri, Terre di Casole, Terre di Offida, Terre di Pisa, Terre di Veleja, Terre Lariane, Terre Siciliane, Terre Tollesi, Tharros, Tintilia del Molise, Todi, Torgiano, Torgiano Rosso Riserva, Toscano, Trebbiano d'Abruzzo, Trevenezie, Trexenta, Val d'Arbia, Val d'Arno di Sopra, and Val di Cornia (official EU eAmbrosia records).
- **ta-v10-272 (Group 77 — Italy XIV 25, 1,447 curated — Eleventh List Italy 413, 14/17):** Added `t11_it14_g77.py` + curated pages for Sardegna Semidano, Savuto, Scanzo, Scavigna, Sciacca, Scilla, Sebino, Serrapetrona, Sforzato di Valtellina, Sibiola, Siracusa, Sizzano, Soave Superiore, Sovana, Spello, Spoleto, Squinzano, Strevi, Suvereto, Tarantino, Tarquinia, Tavoliere delle Puglie, Terracina, Terratico di Bibbona, and Terrazze dell'Imperiese (official EU eAmbrosia records).
- **ta-v10-271 (Group 76 — Italy XIII 25, 1,422 curated — crosses 1,400 curated; Eleventh List Italy 413, 13/17):** Added `t11_it13_g76.py` + curated pages for Rossese di Dolceacqua, Rosso di Cerignola, Rosso di Montalcino, Rosso di Montepulciano, Rosso Orvietano, Rotae, Rubicone, Rubino di Cantavenna, Ruchè di Castagnole Monferrato, S. Anna di Isola Capo Rizzuto, Sabbioneta, Salaparuta, Salento, Salina, Sambuca di Sicilia, San Colombano al Lambro, San Gimignano, San Ginesio, San Martino della Battaglia, San Severo, San Torpè, Sangue di Giuda, Sannio, Sant'Antimo, and Santa Margherita di Belice (official EU eAmbrosia records).
- **ta-v10-270 (Group 75 — Italy XII 25, 1,397 curated — Eleventh List Italy 413, 12/17):** Added `t11_it12_g75.py` + curated pages for Pomino, Pompeiano, Pornassio, Portofino, Primitivo di Manduria Dolce Naturale, Provincia di Mantova, Provincia di Nuoro, Provincia di Pavia, Quistello, Ramandolo, Ravenna, Recioto della Valpolicella, Recioto di Gambellara, Recioto di Soave, Reggiano, Reno, Riesi, Rimini, Riviera del Brenta, Riviera del Garda Classico, Roccamonfina, Romangia, Ronchi di Brescia, Ronchi Varesini, and Rosazzo (official EU eAmbrosia records).
- **ta-v10-269 (Group 74 — Italy XI 25, 1,372 curated — Eleventh List Italy 413, 11/17):** Added `t11_it11_g74.py` + curated pages for Nuragus di Cagliari, Nurra, Ogliastra, Oltrepò Pavese metodo classico, Oltrepò Pavese Pinot grigio, Orcia, Orta Nova, Ortona, Ortrugo dei Colli Piacentini, Osco, Ostuni, Paestum, Palizzi, Pantelleria, Parrina, Parteolla, Pellaro, Penisola Sorrentina, Pentro di Isernia, Pergola, Piave Malanotte, Piave, Pinerolese, Pinot nero dell'Oltrepò Pavese, and Planargia (official EU eAmbrosia records).
- **ta-v10-268 (Group 73 — Italy X 25, 1,347 curated — Eleventh List Italy 413, 10/17):** Added `t11_it10_g73.py` + curated pages for Modena, Monica di Sardegna, Monreale, Montecarlo, Montecastelli, Montecompatri Colonna, Montecucco, Montecucco Sangiovese, Montello Rosso, Montenetto di Brescia, Monteregio di Massa Marittima, Montescudaio, Monti Lessini, Moscadello di Montalcino, Moscato di Sardegna, Moscato di Sorso, Moscato di Trani, Murgia, Nardò, Narni, Nasco di Cagliari, Nebbiolo d'Alba, Negroamaro di Terra d'Otranto, Nettuno, and Noto (official EU eAmbrosia records).
- **ta-v10-267 (Group 72 — Italy IX 25, 1,322 curated — crosses 1,300 curated; Eleventh List Italy 413, 9/17):** Added `t11_it9_g72.py` + curated pages for Lessona, Leverano, Liguria di Levante, Lipuda, Lison, Lison-Pramaggiore, Lizzano, Loazzolo, Locorotondo, Locride, Malvasia delle Lipari, Malvasia di Bosa, Malvasia di Casorzo d'Asti, Malvasia di Castelnuovo Don Bosco, Mamertino, Mandrolisai, Marca Trevigiana, Marche, Marmilla, Martina, Matino, Melissa, Menfi, Merlara, and Mitterberg (official EU eAmbrosia records).
- **ta-v10-266 (Group 71 — Italy VIII 25, 1,297 curated — Eleventh List Italy 413, 8/17):** Added `t11_it8_g71.py` + curated pages for Galatina, Galluccio, Gambellara, Garda Colli Mantovani, Genazzano, Gioia del Colle, Girò di Cagliari, Grance Senesi, Gravina, Grignolino d'Asti, Grignolino del Monferrato Casalese, Grottino di Roccanova, Gutturnio, I Terreni di Sanseverino, Irpinia, Ischia, Isola dei Nuraghi, Lacrima di Morro, Lago di Caldaro, Lago di Corbara, Lambrusco Grasparossa di Castelvetro, Lambrusco Mantovano, Lambrusco Salamino di Santa Croce, Lamezia, and Lazio (official EU eAmbrosia records).
- **ta-v10-265 (Group 70 — Italy VII 25, 1,272 curated — Eleventh List Italy 413, 7/17):** Added `t11_it7_g70.py` + curated pages for Dugenta, Elba, Elba Aleatico Passito, Eloro, Emilia-Romagna, Epomeo, Erice, Esino, Est! Est!! Est!!! di Montefiascone, Falerio, Falerno del Massico, Fara, Fontanarossa di Cerda, Forlì, Fortana del Taro, Frascati Superiore, Freisa d'Asti, Freisa di Chieri, Friuli Annia, Friuli Aquileia, Friuli Grave, Friuli Isonzo, Friuli Latisana, Frusinate, and Gabiano (official EU eAmbrosia records).
- **ta-v10-264 (Group 69 — Italy VI 25, 1,247 curated — Eleventh List Italy 413, 6/17):** Added `t11_it6_g69.py` + curated pages for Colline Teramane Montepulciano d’Abruzzo, Conselvano, Contea di Sclafani, Contessa Entellina, Controguerra, Copertino, Cori, Cortese dell'Alto Monferrato, Corti Benedettine del Padovano, Cortona, Costa d'Amalfi, Costa Etrusco Romana, Costa Toscana, Costa Viola, Coste della Sesia, Curtefranca, Daunia, Delia Nivolelli, dell'Emilia, Dolcetto d'Acqui, Dolcetto d'Alba, Dolcetto d'Asti, Dolcetto di Diano d'Alba, Dolcetto di Ovada, and Dolcetto di Ovada Superiore (official EU eAmbrosia records).
- **ta-v10-263 (Group 68 — Italy V 25, 1,222 curated — crosses 1,200 curated; Eleventh List Italy 413, 5/17):** Added `t11_it5_g68.py` + curated pages for Colli di Luni, Colli di Parma, Colli di Salerno, Colli di Scandiano e di Canossa, Colli Etruschi Viterbesi, Colli Euganei, Colli Euganei Fior d'Arancio, Colli Lanuvini, Colli Maceratesi, Colli Martani, Colli Orientali del Friuli Picolit, Colli Perugini, Colli Pesaresi, Colli Piacentini, Colli Romagna centrale, Colli Trevigiani, Collina del Milanese, Collina Torinese, Colline del Genovesato, Colline di Levanto, Colline Joniche Tarantine, Colline Lucchesi, Colline Novaresi, Colline Saluzzesi, and Colline Savonesi (official EU eAmbrosia records).
- **ta-v10-262 (Group 67 — Italy IV 25, 1,197 curated — Eleventh List Italy 413, 4/17):** Added `t11_it4_g67.py` + curated pages for Casteller, Castelli di Jesi Verdicchio Riserva, Castelli Romani, Catalanesca del Monte Somma, Cellatica, Cesanese di Affile, Cesanese di Olevano Romano, Cilento, Circeo, Cirò Classico, Cisterna d'Asti, Civitella d'Agliano, Colli Albani, Colli Altotiberini, Colli Berici, Colli Bolognesi, Colli Bolognesi Pignoletto, Colli Cimini, Colli d'Imola, Colli del Limbara, Colli del Trasimeno, Colli della Sabina, Colli della Toscana centrale, Colli di Conegliano, and Colli di Faenza (official EU eAmbrosia records).
- **ta-v10-261 (Group 66 — Italy III 25, 1,172 curated — Eleventh List Italy 413, 3/17):** Added `t11_it3_g66.py` + curated pages for Brachetto d'Acqui, Breganze, Brindisi, Buttafuoco dell'Oltrepò Pavese, Cacc'e mmitte di Lucera, Calabria, Calosso, Camarro, Campania, Campidano di Terralba, Canavese, Candia dei Colli Apuani, Canelli, Cannara, Cannellino di Frascati, Capalbio, Capri, Capriano del Colle, Casauria, Casteggio, Castel del Monte Bombino Nero, Castel del Monte Nero di Troia Riserva, Castel del Monte Rosso Riserva, Castel San Lorenzo, and Castelfranco Emilia (official EU eAmbrosia records).
- **ta-v10-260 (Group 65 — Italy II 25, 1,147 curated — Eleventh List Italy 413, 2/17):** Added `t11_it2_g65.py` + curated pages for Avola, Bagnoli di Sopra, Bagnoli Friularo, Barbagia, Barbera del Monferrato, Barbera del Monferrato Superiore, Barco Reale di Carmignano, Bardolino Superiore, Barletta, Basilicata, Benaco Bresciano, Benevento, Bergamasca, Bettona, Bianchello del Metauro, Bianco Capena, Bianco del Sillaro, Bianco dell'Empolese, Bianco di Pitigliano, Biferno, Bivongi, Bolgheri Sassicaia, Bonarda dell'Oltrepò Pavese, Bosco Eliceo, and Botticino (official EU eAmbrosia records).
- **ta-v10-259 (Group 64 — Italy I 25, 1,122 curated — Eleventh List Italy 413, 1/17):** Added `t11_it1_g64.py` + curated pages for Aglianico del Vulture Superiore, Alba, Albugnano, Alcamo, Aleatico di Gradoli, Aleatico di Puglia, Alezio, Alghero, Allerona, Alpi Retiche, Alta Valle della Greve, Alto Livenza, Alto Mincio, Amelia, Anagni, Ansonica Costa dell'Argentario, Aprilia, Arborea, Arcole, Arghillà, Asolo Montello, Asolo Prosecco, Assisi, Atina, and Aversa (official EU eAmbrosia records).
- **ta-v10-258 (Group 63 — Bulgaria II 24, 1,097 curated — Tenth List Non-Italy EU 186, 9/9 COMPLETE; 100% non-Italy EU data/somm complete):** Added `t10_bg2_g63.py` + curated pages for Pleven, Plovdiv, Pomorie, Ruse, Sakar, Sandanski, Septemvri, Shivachevo, Shumen, Slavyantsi, Sliven, Stambolovo, Stara Zagora, Suhindol, Sungurlare, Svishtov, Targovishte, Varbitsa, Varna, Veliki Preslav, Vidin, Vratsa, Yambol, and Yuzhno Chernomorie (official EU eAmbrosia records).
- **ta-v10-257 (Group 62 — Bulgaria I 25, 1,073 curated — Tenth List Non-Italy EU 186, 8/9):** Added `t10_bg1_g62.py` + curated pages for Asenovgrad, Bolyarovo, Brestnik, Dragoevo, Evksinograd, Han Krum, Harsovo, Haskovo, Hisarya, Ivaylovgrad, Karlovo, Karnobat, Lom, Lovech, Lozitsa, Lyaskovets, Lyubimets, Montana, Nova Zagora, Novi Pazar, Novo Selo, Oryahovitsa, Pavlikeni, Pazardzhik, and Perushtitsa (official EU eAmbrosia records).
- **ta-v10-256 (Group 61 — Romania 25, 1,048 curated — Tenth List Non-Italy EU 186, 7/9; all Romania data/somm complete):** Added `t10_ro_g61.py` + curated pages for Aiud, Alba Iulia, Babadag, Banat, Banu Mărăcine, Bohotin, Coteşti, Crişana, Dealu Bujorului, Huşi, Iana, Iaşi, Lechinţa, Mehedinţi, Miniş, Nicoreşti, Odobeşti, Oltina, Panciu, Pietroasa, Sâmbureşti, Sarica Niculiţel, Sebeş-Apold, Segarcea, and Ştefăneşti (official EU eAmbrosia records).
- **ta-v10-255 (Group 60 — Czechia, Croatia & Slovenia 24, 1,023 curated — Tenth List Non-Italy EU 186, 6/9; all CZ, HR & SI data/somm complete):** Added `t10_cz_hr_si_g60.py` + curated pages for Čechy, Litoměřická, Mělnická, Novosedelské Slámové víno, Slovácká, Šobes, Znojemská, Dalmatinska zagora, Hrvatsko primorje, Istočna kontinentalna Hrvatska, Moslavina, Pokuplje, Prigorje-Bilogora, Primorska Hrvatska, Sjeverna Dalmacija, Zagorje – Međimurje, Zapadna kontinentalna Hrvatska, Belokranjec, Bizeljčan, Bizeljsko Sremič, Cviček, Metliška črnina, Prekmurje, and Teran (official EU eAmbrosia records).
- **ta-v10-254 (Group 59 — Hungary & Slovakia 20, 999 curated — Tenth List Non-Italy EU 186, 5/9; all HU & SK data/somm complete):** Added `t10_hu_sk_g59.py` + curated pages for Balaton-felvidék, Bükk, Csongrád, Debrői Hárslevelű, Duna, Hajós-Baja, Izsáki Arany Sárfehér, Káli, Kunság, Mór, Neszmély, Pannon, Pannonhalma, Pécs, Tihany, Tolna, Zala, Karpatská perla, Stredoslovenská, and Východoslovenská (official EU eAmbrosia records).
- **ta-v10-253 (Group 58 — Greece 21, 979 curated — Tenth List Non-Italy EU 186, 4/9; all Greece data/somm complete):** Added `t10_gr_g58.py` + curated pages for Anchialos, Archanes, Chandakas - Candia, Limnos, Malvasia Chandakas-Candia, Malvasia Paros, Malvasia Siteias, Mavrodafni Kefallinias, Mavrodafni Patron, Mesenikola, Monemvasia - Malvasia, Moschato Patron, Moschatos Kefallinias, Moschatos Limnou, Moschatos Riou Patras, Moschatos Rodou, Peza, Plagies Melitona, Rodos, Rompola Kefallinias, and Zitsa (official EU eAmbrosia records).
- **ta-v10-252 (Group 57 — Austria, Belgium & Cyprus 14, 958 curated — Tenth List Non-Italy EU 186, 3/9; all AT, BE & CY data/somm complete):** Added `t10_at_be_cy_g57.py` + curated pages for Kärnten, Niederösterreich, Oberösterreich, Salzburg, Tirol, Vorarlberg, Crémant de Wallonie, Haspengouwse wijn, Heuvellandse wijn, Vin mousseux de qualité de Wallonie, Vlaamse mousserende kwaliteitswijn, Krasochoria Lemesou - Afamis, Krasochoria Lemesou - Laona, and Vouni Panagias – Ampelitis (official EU eAmbrosia records).
- FIFTH LIST, GROUP 23, ITALY 9 (ta-v10-218, 27 Dec): full guides for Teroldego Rotaliano, Boca, Bramaterra, Verduno Pelaverga, Carignano del Sulcis, Aglianico del Taburno, Cerasuolo d’Abruzzo, Castel del Monte and Greco di Bianco (455 curated areas, was 446). History, missing DOC/DOCG recognition years (1971, 1969, 1979, 1995, 1977, 1986/2011, 2010, 1971, 1980) and search names in `pipeline/src/t5_italy5.py` (registered in `tests/rebuild_gate.py`); guides in `pipeline/src/build_curated.py`. Official MASAF disciplinari and EU eAmbrosia sources only; no prices, no golden dots, ageing ≠ Keeps.
- **ta-v10-219 (Group 24 — Iberia 9, 464 curated):** Added `t5_iberia5.py` + curated pages for Monterrei, Arabako Txakolina, Alella, El Hierro, Sierras de Málaga, Biscoitos, Carcavelos, Távora-Varosa, and Palmela (official BOE, Diário da República, and eAmbrosia records).
- **ta-v10-220 (Group 25 — Central & Eastern Europe 9, 473 curated):** Added `t5_cee5.py` + curated pages for Eisenberg DAC, Vulkanland Steiermark DAC, Nagy-Somló, Balatonfüred-Csopak, Slovenska Istra, Štajerska Slovenija, Znojmo, Vinohradnícka oblasť Tokaj, and Plešivica (official RIS, NJT/kormany.hu, GOV.SI, VOC Znojmo/eAGRI, Slov-Lex, Narodne novine, and eAmbrosia records).
- **ta-v10-221 (Group 26 — Mediterranean, Caucasus & Northern Europe 9, 482 curated):** Added `t5_med5.py` + curated pages for Goumenissa, Paros, Krasochoria Lemesou, Drăgășani, Recaș, Melnik, Napareuli, Mergelland, and Dons (official MinAgric, ONVPV, MZH, National Wine Agency of Georgia, RVO, and eAmbrosia records).
- **ta-v10-222 (Group 27 — North America 9, 491 curated):** Added `t5_na5.py` + curated pages for Diamond Mountain District, Chalk Hill, Chalone, Ballard Canyon, Chehalem Mountains, Ancient Lakes of Columbia Valley, North Fork of Long Island, California Shenandoah Valley, and Pelee Island (official TTB/eCFR and Ontario VQA regulations).
- **ta-v10-226 (Group 28 — Southern Hemisphere 9, 500 curated — Groups 22–28 complete):** Added `t5_south5.py` + curated pages for Pyrenees, Mudgee, Wrattonbully, Waipara Valley, Kumeu, Cape Agulhas, Simonsberg-Stellenbosch, Puente Alto, and Famatina (official Wine Australia, IPONZ, SAWIS, BCN LeyChile Decreto 464, and INV Argentina records).
- FIFTH LIST, GROUP 22, FRANCE 9 (ta-v10-217, 27 Dec): full guides for Barsac, Bonnezeaux, Saint-Véran, Saint-Nicolas-de-Bourgueil, Saint-Péray, Clairette de Die, L’Étoile, Canon Fronsac and Bellet (446 curated areas, was 437). History, missing AOC recognition years (Barsac 1936, Bonnezeaux 1951, Clairette de Die 1942), clarified producer notes and search names in `pipeline/src/t5_france5.py` (registered in `tests/rebuild_gate.py`); guides in `pipeline/src/build_curated.py`. Official INAO / BO Agri and EU eAmbrosia sources only; no prices, no golden dots, ageing ≠ Keeps. Minor piggyback: Overview chip in `.sec-jump` scrolls directly to `top: 0`.
- MERGED TRIPLE QA R3 FOLLOW-UP (ta-v10-216, 27 Dec): wired Expert 2×2 `.kpi-grid` to real `meta.members[id]` + `r.topography`/`r.climate.official_reference`/`r.soil.main` fields (fixing empty Mosel KPI cards); fixed `.sec-jump` to `top: 0` inside `#sheet-body` with dynamic height offset and `scroll-margin-top: 64px` so jumped headings clear sticky bars; filtered `[data-jump]` to visible `.expert-only h2` elements so `Overview` never targets hidden Beginner `<h2>`; reset `sheetBody.scrollTop = 0` inside `setMode()` so switching modes never retains deep scroll.
- MERGED TRIPLE QA R3 ENGINEERING/3D/PERF + MOBBIN UI/UX (ta-v10-215, 27 Dec): removed CSP `script-src 'unsafe-inline'` via external `app/init-theme.js` + SHA-256 importmap hash, added `upgrade-insecure-requests`, replaced all 5 inline DOM handlers with delegated listeners and upgraded `<noscript>` copy; upgraded satellite tiles to verified `EOxCloudless 2024`; reduced SW precache by >3.2 MB (lazy-caching `world.json`, precaching offline search/curated/facets/styles/wines JSON); converted 3D render loop to demand-driven rAF (0 Hz idle); fixed 3D HUD clipping, coarse-pointer touch hints and 44 px buttons; added 3-detent mobile sheet with live `M.syncPad()`, 2-tier Liquid Glass tokens, adaptive hero scrim & clear-glass contrast floor, soft idle dim (0.78), single-row scrollable toolbar, 84 px 2-line carousel, sticky `#mode` + Expert section-jump strip + 2×2 KPI grid, 1-tap Beginner→Expert switch, 3-card onboarding with mode picker, contextual coachmarks, actionable empty states and `#/offline` library; added `prefers-reduced-transparency` and `prefers-contrast` support.
- MERGED TRIPLE QA R2 WINE/DATA (ta-v10-214, 27 Dec): added official-source-backed flagship history to 8 regions (`de-mosel`, `es-rioja`, `fr-bordeaux`, `fr-hermitage`, `it-chianti`, `it-chianti-classico`, `it-marino`, `it-prosecco`) via `r2_wine_data.py`; completed curated template parity across all 437 guides via `r2_curated_parity.py` (2 missing `area`, 10 `grapes`, 22 `levels`, 32 `foods`, Valle del Cachapoal facets, new `dessert` food tag on 42 regions); normalised 167 curated colour labels to 56 canonical labels; neutralised all 29 fame-adjective lines + added fame gate; set `general: true` on `fr-savennieres.temp`; disambiguated identical-subtitle Argentina duplicate names in `search.json`; ranked curated `fr-cotes-du-jura` #1 for “Jura” alongside `ch-jura` + added 70-query exact search regression in `content_gate.mjs`; upgraded 94 data files from `http://` to verified `https://` (484 → 36 remaining non-HTTPS legacy hosts, `facts_reviewed.json` `http` shrunk 161 → 23) + added HTTP gate in `facts_gate.py`; removed thin-region stub wording and documented quarterly regulation review cadence.
- MERGED TRIPLE QA R1 UI/DESIGN/UX (ta-v10-213, 26 Dec): raised Light-mode glass contrast (`--lg-tint` 0.84, dark-ink overrides, darkened `--muted`); eradicated all gold/yellow accents across CSS/JS/MapLibre/SVG/3D/legend in favour of burgundy/wine-red and crisp ivory (preserving autumn foliage in `app/vines.js`); fixed `app/map.js` `loadCells()` null `getSource` guard after awaits, `syncPad`/`placeCredit`/`resize` guards, stale pin clearing, country-label padding and dock-aware attribution/compass clearance; repositioned `#netpill` clear of `#rail`/`#hero`/3D tabs; eliminated Mosel legal boilerplate and empty `Not available —` walls in Beginner (honest `Not available:` preserved in Expert + strengthened `tests/content_gate.mjs`); fixed carousel mid-word breaks, unified light/dark hero glass & DAC/DOCG/AOC subtitle parity, 44 px phone tap targets (`#sheet-handle`, hero links, 3D pills), small captions, deep-link tour hijack, share/copy-link button, foldable-only Fold settings, duplicate Borders/3D controls and Official vs General pill differentiation.
- FOURTH LIST, GROUP 21, FINAL 9 EUROPE (ta-v10-212, 26 Dec): full guides for Thermenregion, Weststeiermark, Graubünden / Grigioni, Badacsony, Kras, Slavonija, Rapsani, Khvanchkara and Welsh PDO (437 curated areas, was 428 — completing all 63 fourth-list pages across Groups 15–21). History, DAC/PDO recognition years (Thermenregion 2023, Weststeiermark 2018, Rapsani 1971, Welsh 2011; cleared stale year-gap items), clean English land summaries (`ch-graubunden-grigioni`, `hr-slavonija`, `ge-khvanchkara`) and search names in `pipeline/src/t5_europe4.py` (registered in `tests/rebuild_gate.py`); guides in `pipeline/src/build_curated.py`. Official Austrian Wine, RIS, Swiss Wine, Wines of Hungary (`bor.hu`), GOV.SI, Croatian Ministry of Agriculture, Wines of Greece, National Wine Agency of Georgia, DEFRA/GOV.UK and eAmbrosia sources only; no prices, no golden dots, ageing ≠ Keeps.
- FOURTH LIST, GROUP 20, SOUTH AMERICA (ta-v10-211, 26 Dec): full guides for Valle del Pedernal, Calingasta, San Rafael (D.O.C.), Neuquén, Chapadmalal, Valle del Cachapoal, Valle del Malleco, Secano Interior (incl. Decreto 4 of 14 July 2026) and Altos de Pinto Bandeira D.O. (428 curated areas, was 419). History, land summaries, IG/DOC/DO rules and search names in `pipeline/src/t5_south4.py` (registered in `tests/rebuild_gate.py`); guides in `pipeline/src/build_curated.py`. Official INV, Wines of Argentina, SAG, BCN Ley Chile, Wines of Chile, Enoturismo Chile and INPI sources only; no prices, no golden dots, ageing ≠ Keeps.
- FOURTH LIST, GROUP 19, OCEANIA & SOUTH AFRICA (ta-v10-210, 26 Dec): full guides for Macedon Ranges, Grampians, Langhorne Creek, Tumbarumba, Pemberton, North Canterbury, Waitaki Valley North Otago, Piekenierskloof and Calitzdorp (419 curated areas, was 410). History, land summaries, GI/WO label rules and search names in `pipeline/src/t5_oceania4.py` (registered in `tests/rebuild_gate.py`); guides in `pipeline/src/build_curated.py`. Official Wine Australia, New Zealand Winegrowers, IPONZ and Wines of South Africa sources only; no prices, no golden dots, ageing ≠ Keeps.
- FOURTH LIST, GROUP 18, NORTH AMERICA (ta-v10-209, 26 Dec): full guides for Sierra Foothills, Santa Maria Valley, Edna Valley, Mendocino Ridge, Petaluma Gap, Yamhill-Carlton, Wahluke Slope, Columbia Gorge and Similkameen Valley (410 curated areas, was 401). History, land summaries, scheduled Mendocino Ridge → Mendocino Coast Ridge TTB rename note (T.D. TTB-207, 91 FR 79898, effective 6 January 2027, not yet in force on 26 Dec 2026), clarified Santa Maria Valley producer note and search names in `pipeline/src/t5_usa4.py` (registered in `tests/rebuild_gate.py`); guides in `pipeline/src/build_curated.py`. Official Wine Institute (Capstone California / Discover California Wines), GovInfo Federal Register, Oregon Wine Board, Washington State Wine Commission and Wine Growers BC sources only; no prices, no golden dots, ageing ≠ Keeps.
- FOURTH LIST, GROUP 17, IBERIA (ta-v10-208, 26 Dec): full guides for Vinos de Madrid, Costers del Segre, Bizkaiko Txakolina, Cigales, Arribes, Binissalem, DO Tejo, Trás-os-Montes and Bucelas (401 curated areas, was 392). History, missing DOC/DOP creation years (Vinos de Madrid 1990, Costers del Segre 1986, Bizkaiko Txakolina 1994, Cigales 1991, Arribes 2007, Binissalem 1990, DO Tejo 2010, Trás-os-Montes 2006, Bucelas 1911) and search names in `pipeline/src/t5_iberia4.py` (registered in `tests/rebuild_gate.py`); guides in `pipeline/src/build_curated.py`. Official BOE, MAPA, Diário da República, CVR Tejo and CVR Lisboa sources only; no prices, no golden dots, ageing ≠ Keeps.
- FOURTH LIST, GROUP 16, ITALY (ta-v10-207, 26 Dec): full guides for Maremma Toscana, Carema, Erbaluce di Caluso, Lessini Durello, Carso, Cònero, Cesanese del Piglio, Falanghina del Sannio and Cirò (392 curated areas, was 383). History, missing DOC/DOCG creation years (Maremma Toscana 2011, Carema 1967, Erbaluce di Caluso 1967, Lessini Durello 1987, Carso 1985, Cònero 2004, Cesanese del Piglio 1973, Falanghina del Sannio 2011, Cirò 1969) and search names in `pipeline/src/t5_italy4.py` (registered in `tests/rebuild_gate.py`); guides in `pipeline/src/build_curated.py`. Official MASAF disciplinari sources only; no prices, no golden dots, ageing ≠ Keeps.
- FOURTH LIST, GROUP 15, FRANCE (ta-v10-206, 26 Dec): full guides for Touraine, Vin de Savoie, Côtes du Jura, Cairanne, Ventoux, Rivesaltes, Bergerac, Entre-deux-Mers and Ajaccio (383 curated areas, was 374). History, missing AOC creation years (Touraine 1939, Cairanne 2016, Ventoux 1973, Rivesaltes 1936, Entre-deux-Mers 1937), clarified producer directory notes (source + date, no fame/ranking wording) and search names in `pipeline/src/t5_france4.py` (registered in `tests/rebuild_gate.py`); guides in `pipeline/src/build_curated.py`. Official INAO, InterLoire, Inter Rhône, CIVJ and IVBD sources only; no prices, no golden dots, ageing ≠ Keeps.
- 3D VINEYARD & TERRAIN STUDY AUDIT FIXES (ta-v10-205, 26 Dec): headless WebGL screenshot audit across Mosel, Bordeaux, Swartland and Bekaa (desktop 1280×720 + phone 390×844, dark/light) plus repeated open/close/switch lifecycle check. Fixed four visible faults: (1) `app/main.js` cleanly exits study mode and restores `#map` if terrain tile loading fails instead of leaving a frozen vineyard canvas; (2) `app/main.js` `placeProfile()` auto-folds `#legend` when colliding on phone and restores it on close so the elevation profile card never overlaps the legend; (3) `app/look.css` wraps `#toolbar:not(.map):not(.mini)` on desktop so `Contours` and `Profile` are never clipped/hidden at 1280px; (4) `app/vines.js` delays lateral shoot emergence (`smooth(0.32, 0.78, st.shootGrow)`) so no detached leaves float above the cordon at Budbreak (BBCH 07). All v191 WebGL lifecycle, `vinecam.js`, `terrain.js`, `season.js` and Beginner invariants preserved.
- THIRD LIST, GROUP 14, REST OF EUROPE & NEW COUNTRIES (ta-v10-204, 26 Dec): full guides for Leithaberg, Mittelburgenland, Carnuntum, Vaud, Neuchâtel, English PDO, Codru, Malta and Côtes de Sambre et Meuse (374 curated areas, was 365 — completing all 63 approved pages across Groups 8–14). History, DAC/AOP recognition years, terroir summaries, clarified producer directory notes (`at-leithaberg`, `at-carnuntum`, `gb-english`) and search names in `pipeline/src/t5_europe3.py` (registered in `tests/rebuild_gate.py`); guides in `pipeline/src/build_curated.py`. Official Austrian Wine, Swiss Wine, DEFRA/GOV.UK, AGEPI/ONVV, Service public de Wallonie and eAmbrosia sources only; general guides labelled; no prices, no golden dots, ageing ≠ Keeps. 3D stability remains parked for Claude Duet.
- THIRD LIST, GROUP 13, SOUTH AMERICA & SOUTH AFRICA (ta-v10-203, 26 Dec): full guides for Río Negro, Tupungato, Paraje Altamira, Valle de San Antonio, Valle de Curicó, Elim, Bot River, Hemel-en-Aarde Ridge and Cederberg (365 curated areas, was 356). History, terroir summaries, IG/D.O./WO label rules and search names in `pipeline/src/t5_south3.py` (registered in `tests/rebuild_gate.py`); guides in `pipeline/src/build_curated.py`. Official Wines of Argentina, INV, Wines of Chile, Enoturismo Chile and WOSA sources only; general guides labelled; no prices, no golden dots, ageing ≠ Keeps. 3D stability remains parked for Claude Duet.
- THIRD LIST, GROUP 12, AUSTRALIA & NEW ZEALAND (ta-v10-202, 26 Dec): full guides for Canberra District, Beechworth, King Valley, Geelong, Orange, Frankland River, Canterbury, Nelson and Gisborne (356 curated areas, was 347). History, terroir summaries, GI label rules, clarified Nelson producer directory note (`nz-nelson`) and search names in `pipeline/src/t5_oceania3.py` (registered in `tests/rebuild_gate.py`); guides in `pipeline/src/build_curated.py`. Official Wine Australia, Australian Wine, Great Southern Wine Producers Association and New Zealand Winegrowers sources only; general guides labelled; no prices, no golden dots, ageing ≠ Keeps. 3D stability remains parked for Claude Duet.
- THIRD LIST, GROUP 11, UNITED STATES (ta-v10-201, 26 Dec): full guides for Anderson Valley, Calistoga, Spring Mountain District, Santa Ynez Valley, Lodi, Eola-Amity Hills, Ribbon Ridge, Yakima Valley and Horse Heaven Hills (347 curated areas, was 338). History, terroir summaries, 27 CFR Part 4 label rules, clarified producer directory notes (`us-anderson-valley`, `us-lodi`) and search names in `pipeline/src/t5_usa3.py` (registered in `tests/rebuild_gate.py`); guides in `pipeline/src/build_curated.py`. Official AVA winegrower association, Napa Valley Vintners, Santa Barbara County Vintners, Capstone California (Wine Institute), Willamette Valley Wineries Association, Washington State Wine Commission and govinfo.gov CFR sources only; general guides labelled; no prices, no golden dots, ageing ≠ Keeps. 3D stability remains parked for Claude Duet.
- MERGED AUDIT P1 UI/MAP + MINOR (ta-v10-197, 26 Dec): Fixed stale country/region pins, labels and map filters across routes (`leaveTerrain`, `showGlobe`, `showCountry`, `showRegion`, static pages); fixed desktop side-panel & photo-carousel `mapPadding()` and `keepPin()` framing; added grape map region highlighting on `#/g/<id>` while preserving origin centering; added plain count definitions on Coverage & Filter; enriched empty states for Favourites, Compare, Filter and Search; eliminated 3D metadata 404s by checking curated/typical index sets; raised `withRelated` `REL_MAX_LIST` to 8 (including Champagne) and prioritized principal grapes; removed remaining gold disc/dot styles in `app/app.css`; upgraded rendered `http://` links to `https://` via `httpsUrl()`; neutralized CSV formula injection in `saveCsv()`; added CSP & `strict-origin-when-cross-origin` referrer meta tags and fixed empty ARIA landmarks in `index.html`; smoothed satellite blend/resampling and label padding in `app/map.js`; aligned What’s New headings in `app/app.css`. 3D/WebGL stability remains parked for Claude Duet.
- MERGED AUDIT P1 DATA/GATES (ta-v10-196, 26 Dec): Backfilled `foods` tags for 16 curated regions (`curated_facets.json` 293/311); labelled sponsored, editorial, and single-producer curated rows with `general: true` (and `(sponsored feature)` on sponsored titles); removed German Dornfelder copy-paste from Austrian `AT_GLASS` (5 AT regions); cleaned base Rioja/Chianti Classico `age` vs `oak`; updated `producerCard()` and `listCaption()` to show source publication year (not accessed date only); deduplicated Bourgogne/Champagne spec rows (`rulesDetailBlock`, `stepFacts`, `expTaste`, `srcList`); spread 344 overlapping pins across 218 coordinate groups via `pipeline/src/audit_p1_pins.py` (registered in `rebuild_gate.py`); hardened `tests/tile_gate.mjs` to fail closed.
- MERGED AUDIT P0 (ta-v10-195, 26 Dec): Marlborough `age` (Keeps) fixed to Sauvignon Blanc only (removed Pinot Noir and sparkling wine from `build_curated.py` & `p4_gaps.py`); search whitelist/exonyms via `pipeline/src/audit_p0.py`, `pipeline/config/english_search_names.json` and `app/search.js` so `Pinot Grigio` → Pinot gris #1, `Shiraz` → Syrah #1 (Durif removed), `Champagne` historical VIVC grape synonyms demoted below direct hits, and `Piedmont` / `Rhône` / `Rhône Valley` → Piemonte / Côtes du Rhône #1.
- SECOND LIST, GROUP 7, GEORGIA, GREECE, HUNGARY, SLOVENIA & CROATIA (ta-v10-194, 26 Dec): full guides for Tsinandali, Mukuzani, Kindzmarauli, Samos, Mantineia, Somló (`hu-somloi`), Szekszárd, Vipava (`si-vipavska-dolina`) and Dingač (311 curated areas, was 302 — completing Groups 4–7). Facts, history, recognition years/notes, producers and search aliases in `pipeline/src/t5_east2.py` (registered in `tests/rebuild_gate.py`); guides in `pipeline/src/build_curated.py`. Official National Wine Agency of Georgia, UK GI, Wines of Greece, Wines of Hungary (`bor.hu`), GOV.SI, Croatian Ministry of Agriculture, HGK, Udruženje Vino Dalmacije and eAmbrosia sources only; general guides labelled; no prices, no golden dots, ageing ≠ Keeps. 3D stability remains parked for Claude Duet (no 3D/WebGL files touched).
- SECOND LIST, GROUP 6, GERMANY & AUSTRIA (ta-v10-193, 26 Dec): full guides for Rheinhessen, Württemberg, Sachsen, Saale-Unstrut, Weinviertel, Wien, Wagram, Traisental and Neusiedlersee (302 curated areas, was 293). Facts, history, DAC decrees/recognition notes, producers and search names in `pipeline/src/t5_de_at.py` (registered in `tests/rebuild_gate.py`); guides in `pipeline/src/build_curated.py`. Official DWI, Weinbauverband, VDP, Austrian Wine, RIS, Weinkomitee and eAmbrosia sources only; general guides labelled; no prices, no golden dots, ageing ≠ Keeps. Piggyback fix in `pipeline/src/t5_france2.py`: cleared stale "Year the name was first recognised" gap note on Jurançon and Banyuls now that their 1936 decrees are recorded.
- SECOND LIST, GROUP 5, FRANCE (ta-v10-192, 26 Dec): full guides for Bandol, Tavel, Rasteau, Banyuls, Limoux, Jurançon, Arbois, Château-Chalon and Corse (293 curated areas, was 284). Facts, history, missing 1936 creation decrees (Banyuls 6 Aug 1936, Jurançon 8 Dec 1936), producers and search names in `pipeline/src/t5_france2.py` (registered in `tests/rebuild_gate.py`); guides in `pipeline/src/build_curated.py`. Official INAO, Légifrance, eAmbrosia and French interprofession/syndicat sources only; general guides labelled; cellar ageing before release kept in `levels`/`style`, never in `age` (Keeps for); Château-Chalon INAO 50–100 yr bottle keeping registered in `tests/facts_reviewed.json`.
  - Producers: Jurançon (56 entries verbatim from undated Route des Vins du Jurançon directory) and Corse (8 wineries from undated CIV Corse island-wide directory, with caveat); Bandol (5), Tavel (5, wider Inter Rhône portal caveat), Rasteau (5), Banyuls (4 from 2018/2019/2021/2022 CIVR articles), Limoux (5), Arbois (5, wider CIVJ caveat) and Château-Chalon (5, wider CIVJ caveat) keep their verified official lists with clarified source/date notes.
  - Gaps/caveats: pronunciation `Not available` for Rasteau and Château-Chalon; glass `Not available` for Tavel and Banyuls; food `Not available` for Bandol and Corse (Tavel notes Inter Rhône’s general table pairing); decanting `Not available` for Tavel, Banyuls, Limoux, Jurançon and Corse; keeping `Not available` for Banyuls and Corse.
  - Note on 3D stability (from `ta-v10-191`): owner reported live `ta-v10-191` now passes repeated 3D with no graphics interrupted; remaining 3D stability/blank-map-on-exit review remains parked for Claude Duet later (no 3D/WebGL files touched in `ta-v10-192`).
- SINGLE-CONTEXT WEBGL & EXIT-MAP STABILITY (ta-v10-191, 26 Dec): fixed all five live reviewer stability failures (closing 3D blank map, Bordeaux page load fail, Hillside graphics interrupted, retry fail, 2D map unavailable) while preserving accepted Mosel Hillside/Close framing and Beginner no-3D. Root cause: calling MapLibre's dynamic `setPixelRatio()` (or toggling `setTerrain()` while hidden) stalled MapLibre's compositor for 10s+ and left the canvas blank/transparent (`[0,0,0,0]`), while holding MapLibre + Three.js WebGL contexts simultaneously triggered GPU resets and WebGL blacklisting. Fix: `map.js` `rest(true)` now cleanly releases MapLibre via `map.remove()` before `makeRenderer({ antialias: false })` (so only 1 WebGL context is ever active at a time), `enterStudy()` saves `mapView` before `rest(true)`, `exitStudy()` unhides `#map` before `rest(false)` + `ensureAlive(mv)` remounting MapLibre directly at the saved center/zoom/pitch/bearing/theme, `showRegion`/`showCountry`/`showGlobe`/`route` catch map flight errors so a map hiccup can never fail loading a region page, `studyEpoch` prevents rapid retry/exit races, `retryWebGL()` disposes old GPU resources + waits 350ms + replaces `#gl` cleanly, and `vines.js` consolidates plain instanced organ materials and drops `roughnessMap` from `vineMat`. Verified end-to-end in headless Chromium WebGL across Mosel 3D -> exit (12/12 non-blank map pixels) -> Bordeaux load -> Bordeaux Hillside -> auto-retry -> manual Retry 3D view -> final Bordeaux map (12/12 non-blank pixels, 0 errors); guarded in `tests/vineyard_gate.mjs`.
- 3D STABILITY, HILLSIDE SIDE PROFILE & SOLO CLOSE VINE (ta-v10-190, 26 Dec): fixed all three live reviewer 3D findings before Group 5. (1) WebGL stability: `enterStudy()` in `app/main.js` now rests MapLibre (`M.rest(true)`) and caps pixel ratio (`<= 1.25`, no 4x MSAA on HiDPI) BEFORE calling `makeRenderer()`, `map.js` `rest(true)` stops active flights and pauses MapLibre's background 3D DEM terrain/hillshade (`applySaver()`) to eliminate background `ReadPixels`/GPU stalls, `bindContextEvents()` ignores stale `webglcontextlost` events from detached canvases after `releaseGL()` and performs one silent low-memory retry before falling back, and `loop()` no longer reallocates vineyard framebuffers upward mid-session. (2) Hillside true side profile: bounded cross-slope tilt (`Math.tanh(x / 5.5) * 5.5 * crossTan`) in `app/vines.js`, tucked `soilStrip` rim cleanly into higher-resolution `horizonHills`, and positioned `hillside` in `app/vinecam.js` strictly perpendicular (`theta = +90 deg`, level `phi ≈ 89 deg`, telephoto profile lens `fov = 22/25/34`) so rows and terraces step cleanly uphill left-to-right. (3) Close vine isolation: added `setSolo(on)` in `app/vines.js` wired from `app/main.js` so `Close vine` draws only the single centred vine (`v = 3`, `x = 0`) without neighbouring vines, back rows, or trellis posts, restoring the full vineyard on other views or manual zoom-out. Guarded in `tests/vineyard_gate.mjs`; visually verified in headless Chromium WebGL on Mosel & Bordeaux (1280×720 and 390×844) with 0 context losses across multi-region open/close cycles.
- SECOND LIST, GROUP 4, ITALY (ta-v10-189, 25 Dec): full guides for Amarone della Valpolicella, Valpolicella Ripasso, Montefalco Sagrantino, Nizza, Barbera d’Asti, Carmignano, Morellino di Scansano, Aglianico del Vulture and Vermentino di Gallura (284 curated areas, was 275). Facts, history, creation years, producers, search names and Nizza’s missing principal grape (`barbera-nera`) and styles (`Nizza`, `Nizza Riserva`) in `pipeline/src/t5_italy2.py` (registered in `tests/rebuild_gate.py`); guides in `pipeline/src/build_curated.py`. Official consortia, MASAF disciplinari and regional portals only; general guides labelled; ageing before sale kept in `levels`, never in `age` (Keeps for).
  - Producers: full consortium member lists for Nizza (89, undated), Carmignano (12, undated) and Vermentino di Gallura (24, undated, replacing the 2009 Sassari Chamber of Commerce PDF); Valpolicella Ripasso (5 from the Valpolicella consortium’s October 2026 list); Aglianico del Vulture (5 from the Basilicata Region press release of September 2019, noted in `list_dates.json` and page captions); Amarone (5, Oct 2026), Montefalco Sagrantino (5), Barbera d’Asti (3) and Morellino di Scansano (4) keep their verified official short lists with clarified notes.
  - Gaps/caveats: pronunciation `Not available` for Nizza, Carmignano, Morellino di Scansano, Aglianico del Vulture and Vermentino di Gallura (and Montefalco per Wiktionary); Vermentino di Gallura keeping and decanting `Not available`; Aglianico del Vulture producer list is a 2019 regional press release (5 Tre Bicchieri wineries), not a full consortium directory.
- P0 FOLLOW-UP: HILLSIDE SIDE SLOPE PROFILE, ISOLATED CLOSE VINE & NARROW CLEARANCE (ta-v10-188, 25 Dec): `app/vinecam.js` `hillside` now stands at low side-elevation height outside the lower flank (`-x`) looking across all 6 rows in true slope profile against the sky (flat on Bordeaux, terraced climb on Mosel); `CLOSE_X = 0` isolates the exact centre vine (1.8 m clear of both trellis posts) with adaptive straight-on distance fitting the full bilateral cordon and bunches at every width (320 px to 1920 px); `standBack()` now uses the real `setViewOffset`. On narrow screens (`<= 719px`), `.v-side` docks horizontally above `.v-dock`, `.v-hint` hides when the dock expands, and `frameVisible()`/`vineFrame()` measure `.v-dock`, `.v-hint` and narrow `.v-side` so zero panels obscure the rows. Guarded in `tests/vineyard_gate.mjs`; visually verified across 1280×720, 390×844 and 320×568.
- P0 3D STUDY FRAMING, CLOSE VINE & BEGINNER NO-3D (ta-v10-187, 25 Dec): `#app.mode-expert .expert-only { display: block }` in `app/app.css` overrode `#vine-ui { display: flex }` (`app/look.css`), causing the Expert BBCH dock to float mid-screen and crush vineyard camera framing. Restored `#app.mode-expert #vine-ui.expert-only { display: flex }` (and `.r-season` `display: grid`), widened desktop `.v-dock` to `min(980px, 100%)`, changed `.v-view` to `flex: 1 0 auto` so "Close vine" stays centred and unclipped, called `frameVisible()` and unobstructed-viewport camera sizing in `enterStudy('terrain')` / `buildTerrainScene()` (clearing stale vineyard viewOffset and unfolding `#toolbar`), aligned `#profile` left clear of `#rail`/`#legend`/`#sheet`/`#dock`, removed 3D text from `#app.no-gl #stage::after` and moved it clear of `#hero`, and kept `#gl` out of Beginner keyboard/a11y focus (`tabindex="-1" aria-hidden="true"` when study is closed). Guarded in `tests/vineyard_gate.mjs`; visually verified with headless Chrome WebGL screenshots on desktop (1280×720) and mobile (390×844).
- THREE MORE PHOTOS (ta-v10-186, 25 Dec; asked: "Release 3 photos after Group3"). Quebranta (Agroecologist14), Fetească Regală (SenatorulX) and Donauveltliner (Tsui), all CC BY-SA 4.0, each named on its Commons page, opened and looked at one by one. 16 hand-chosen photos, 511 paintings live, 12 paintings kept in `raw/grape_plates/spare/`. Looked at and not used: Teroldego, Grillo, Falanghina (bottles, glasses, a sign), Grolleau gris (leaves, flowers, a sign). NOT FINISHED: 14 likely grapes still to open, then the wider Commons lists; Commons holds back pages and pictures when asked too often, so one page about every 15 minutes, stopping at a refusal.
- SECOND LIST, GROUP 3, SPAIN AND PORTUGAL (ta-v10-185, 25 Dec; asked: "All seven groups, 1→7 order"; "Continue Group3 + Cafayate rain fix."): full guides for Porto, Setúbal, Manzanilla de Sanlúcar, Montilla-Moriles, Málaga, Navarra, Cariñena, Ribeira Sacra and Empordà. Facts in `pipeline/src/t5_iberia2.py`, guides in `build_curated.py`. Official wine sites read with the page reader, every figure twice; no tourism site.
  - Left out: hectares of Ribeira Sacra (two official readings, 2,500 and about 1,250); Málaga's own council site refuses the reader, so its page rests on ICEX and the EU rule book and names no producers.
  - Producers: whole named lists for Montilla (the council's fair, April 2026, 9), Cariñena 16, Ribeira Sacra 59 (private growers' names left off), Empordà 38, Navarra 10 (jury selection 2023; the full list could not be read). Porto, Setúbal and Manzanilla keep five names each.
- RAIN CONFLICT (ta-v10-185; "Cafayate Expert rain 186 vs 586/626mm reconcile/label, don't leave conflict"): 186 mm is the official figure (Wines of Argentina) and stays, first in the climate block. 586 mm (TerraClimate) and 626 mm (CHELSA) were averages of the whole outline, 1,413 to 5,022 m: both gone, because Cafayate is now averaged over its 183 mapped vineyards, 1,556 to 1,968 m, a method that gives no rain. The same conflict on Los Carneros, Red Mountain and Santa Lucia Highlands is labelled: official figure first, map average named as such. Guarded in `tests/vineyard_gate.mjs`.
- SWARTLAND IN 3D (ta-v10-185; "3 Yes Swartland red."): drawn with dark grapes.
- SECOND LIST, GROUP 2, UNITED STATES (ta-v10-184, 25 Dec; asked: "All seven groups, 1→7 order"): full guides for Sonoma Coast, Dry Creek Valley, Alexander Valley, Los Carneros, Howell Mountain, Santa Cruz Mountains, Santa Lucia Highlands, Red Mountain and Dundee Hills. Facts in `pipeline/src/t5_usa2.py`, guides in `build_curated.py`. Sources: growers' associations and state wine bodies only, read with the page reader and checked twice; no tourism site. Where the growers and the federal rule give different AVA years, the page states both. The federal rulings were not read. Producer lists follow the bodies' own lists; Los Carneros, Howell Mountain and Dundee Hills keep their five names each.
- SECOND LIST, GROUP 1, SOUTHERN HEMISPHERE (ta-v10-183, 25 Dec; asked: "All seven groups, 1→7 order", "Build all 7 groups 1→7 approved"): full guides for Franschhoek, Tulbagh, Darling, Heathcote, Great Southern, Waiheke Island, Maule, Aconcagua and Cafayate. Region facts and producer lists in `pipeline/src/t5_south2.py`, guides in `build_curated.py`.
  - Official wine sites were read with the page reader ("Use the page reader"; "Yes, all groups"), every figure twice. Left out because two readings or two official pages differ: number of Franschhoek Semillon makers, Heathcote mean temperature, share of País in Maule, older grape shares of Great Southern.
  - Producers: Tulbagh and Cafayate have none, no official list could be read. The older short lists of the other areas were replaced by the whole named list.
  - "Cafayate" alone is a trade mark in Argentina: labels may only say "Valle de Cafayate".
- GRAPE NAMES AS WRITTEN LOCALLY (ta-v10-183): `grapeKey` in `app/season.js` drops accents and puts Shiraz, Cinsault and Meunier to the atlas's own names, for the grape links and the vineyard row. 16 guide pages change; no drawn colour changes. Swartland: see 10.185. Guarded in `tests/vineyard_gate.mjs`. About 45 other local names (Spätburgunder, Garnacha, Monastrell …) still find no link; not changed.
- SEASON SOURCES (ta-v10-183; "Piggyback with Group 1, no separate deploy"): Beginner now names TerraClimate, CHELSA and OpenStreetMap on the 58 areas that show dates from vineyard averages. Guarded in `tests/vineyard_gate.mjs`.
- CLIMATE OVER THE VINEYARDS (ta-v10-182, 25 Dec; asked: "1 — climate figures first, they're live now"): the 80 areas of the season note below no longer average mountains or land without vines.
  - 68 areas: averages over their mapped vineyards (Overture Maps 2026-12-16.0, from OpenStreetMap), TerraClimate v1.1 per year 1991 to 2020, moved to the vineyards' height with CHELSA V2.1. 12 areas with fewer than 5 mapped parcels and under 100 ha show no climate figure and say why. How: `pipeline/checks/climate_vineyards_calc.py` -> `pipeline/content/climate_vineyards.json` -> `pipeline/src/climate_vineyards.py` (routine) -> `data/web/climate.json` and the Filter's facets -> `app/climate.js` puts them in place of the tile's old climate. The tiles themselves are unchanged and still hold the old figures.
  - Checked at 14 MeteoSwiss stations: season mean within 0.69 °C (mean difference −0.03), degree days within 16 %. No station in Argentina, Chile, New Zealand, Denmark, Britain, France, Austria or Italy was checked. The two maps are not independent (v1.1 is built on CHELSA): never write "datasets agree".
  - Rain: the same method gave 732 mm at Sion (measured 583) and 1,348 mm at Neuchâtel (measured 956), so rain is off on all 80. Köppen is given on 12 areas only: off where it changes with 30 % less or 20 % more rain, 0.7 °C more or less all year, or 2 °C more or less in the three coldest months (winter was not compared with stations).
  - Season dates come back only where they still hold with 0.69 °C less warmth; else general months.
  - Open: about 1,196 other areas with a climate also average the whole outline (their pages say "whole appellation"), and their rain comes from the older TerraClimate and has not been compared with stations.
- REVIEW FIXES (ta-v10-181, 24 Dec; the external reviewer did not accept 10.176 and 10.177 yet: "Live v177 Médoc says “Red wines only”, builder report said Médoc now covers white ... fix page/filter counts White 1,256 vs 1,263. ... Fix grouped, re-verify"):
  - Médoc: the page said red and white, but its folded French original was the EU document of 2011, for red only. It now shows the description from Official Journal C/2026/1140 (2 March 2026), which adds white wine. Gigondas had the same fault: original from C 211 (16 June 2023), and its white wine rule no longer rests on Decanter. Texts in `pipeline/text/official`.
  - The other 20 French and Italian pages whose English follows a newer rule book than the original carry `original_older`: the fold says “not the version in force”, with a line on what differs for Graves, Asti and Fiano di Avellino. The false line “The EU register still holds the version of 2011” is gone from 12 pages.
  - Style counts: `styleAreas()` in `app/util.js` is the one count for the styles list, the style page, the map frame and the Filter. The list was also behind the pages: `pipeline/src/style_lists.py` (routine, only adds) put in 42 entries for areas whose own official text names the wine. White 1,275 (1,268 + 7 typical), red 1,470, rosé 816, sparkling 521, sweet 602.
  - New check in `tests/content_gate.mjs`: equal counts everywhere, every wine on a page is in its style list, and no French original for red only under a page with white.
- TIER 5, FIFTH AND LAST NINE (ta-v10-180, 24 Dec; same order): full guides for Russian River Valley, Oakville, Rutherford, Stags Leap District, Sta. Rita Hills, Luján de Cuyo, Leyda, Rutherglen and Durbanville. Region facts in `pipeline/src/t5_new_world.py`, guides in `build_curated.py`.
- SEASON DATES (ta-v10-180, found while looking at Luján de Cuyo): the season model reads the average temperature of the whole area. 80 areas drawn as mountain districts or cold countries came out with ripe grapes in winter or never (e.g. Valle de Uco, Aconcagua, Ticino, Valais, Central Otago). `believable()` in `app/season.js` now rejects such dates; those pages show general months and say why. Guarded in `tests/vineyard_gate.mjs`. Their Expert climate figures were corrected in ta-v10-182 (above).
  - Sources: the federal rulings behind the five AVAs, the growers' own bodies (Napa Valley Vintners, Oakville, Rutherford Dust, Stags Leap, Russian River Valley, Santa Barbara), Wines of Argentina, INV, Government of Mendoza, Wines of Chile, Wine Australia, Winemakers of Rutherglen, WOSA and the Durbanville Wine Valley.
  - General guides, labelled: Napa serving, decanting and keeping (Napa Valley Vintners, for Cabernet of the whole valley), California temperatures, Rutherglen decanting (Wine Australia), Leyda and Durbanville serving (BIVB), food of Luján de Cuyo and Leyda (national wine bodies).
  - Not available: pronunciation for all nine; decanting for Russian River Valley, Sta. Rita Hills, Luján de Cuyo, Leyda and Durbanville; keeping for Russian River Valley, Sta. Rita Hills, Luján de Cuyo and Leyda.
  - Said openly: Leyda's taste, style and grape figures are for Chile or the whole San Antonio Valley; the Durbanville keeping figure is one winemaker's word. Producers added only for Luján de Cuyo (13 members of the D.O.C. council, Government of Mendoza, 2 Nov 2023) and Durbanville (12 farms of the valley's own list).
- TIER 5, FOURTH NINE (ta-v10-179, 24 Dec; same order): full guides for nine grapes: Touriga Franca, Encruzado, Nerello Mascalese, Dolcetto, Graciano, Bobal, Falanghina, Moschofilero and St. Laurent (160 guides, was 151). Written in `build_grape_guides.py`; the areas shown first are `T54_PLANTED` in `build_planted.py`.
  - Sources: official wine bodies, tourist boards, the national vineyard table of Portugal (IVV, 2025), the EU rule books and the VIVC catalogue. Wikipedia only for the sound of Dolcetto.
  - Not available: the sound of seven of the nine (only Dolcetto and Moschofilero have one), and food for Falanghina. Serving for six is the labelled general guide of Burgundy's wine board or the German Wine Institute.
  - Said openly on the pages: two grapes are called Falanghina and the wine rules do not say which; Austria and Germany disagree on the home of St. Laurent.
  - Touriga Franca was shown as Touriga Francesa, its older name. `t5_grapes.py` and `audit_fixes.json` hold the new one; the old one still finds the page.
  - The decanting rows of Bolgheri, Vino Nobile and Primitivo (10.178) rest on the general guide of the BIVB, the official Burgundy wine board. The six Italian pages not looked at before 10.178 were opened after it; no fault.
- TIER 5, THIRD NINE (ta-v10-178, 24 Dec; same order): full pages for Bolgheri, Vino Nobile di Montepulciano, Vernaccia di San Gimignano, Asti, Conegliano Valdobbiadene Prosecco, Greco di Tufo, Fiano di Avellino, Primitivo di Manduria and Marsala (239 curated areas, was 230). Written in `pipeline/src/t5_italy.py` (rules, history, grapes) and the Tier 5 Italy block of `build_curated.py`.
  - Rule books: the versions on the ministry's page on 24 December 2026. Newest: Asti (decree of 13 March 2026), Marsala (5 August 2026), Fiano (EU regulation 2025/1086), Vino Nobile (21 January 2025), Vernaccia (15 October 2024).
  - Corrected: Vernaccia listed four grapes its rule book bans (Moscato Bianco, Müller Thurgau, Malvasia Istriana, Incrocio Bruni 54). Vino Nobile listed the grape Montepulciano, only the town's name. Fiano now shows its sparkling wine (2025), and Asti may now be dry. Canelli has a name of its own and left the Asti wine list.
  - Producer lists that rest on an older source say its year: Greco and Fiano 2003 (Campania Region), Marsala 2023 (Sicily Region), Vino Nobile 2024 (consortium).
  - Not available, said on the page: food for Greco; keeping for Bolgheri, Asti, Conegliano, Greco and Primitivo; serving temperature and glass for Marsala; decanting for the six that are not red.
  - Not re-read: the consortium sites could not be opened from the build computer, so their producer lists rest on the reading of 13 December and the Fiano serving advice on 22 December.
  - Burgundy checked again (10.177): all nine decanting rows rest on BIVB's general guide and all nine keeping rows on the rule books; no row rests on a shop, producer or wine guide. Seven more pages read live, no fault.
  - The Eurostat server answered with an error, so `build_country_grapes.py` was not run; its file depends on Eurostat only and is unchanged.
- TIER 5, SECOND NINE (ta-v10-177, 24 Dec; same order): full pages for Gevrey-Chambertin, Chambolle-Musigny, Vosne-Romanée, Nuits-Saint-Georges, Beaune, Pommard, Volnay, Meursault and Puligny-Montrachet (230 curated areas, was 221). Written in `pipeline/src/t5_burgundy.py` (rules, history, grapes) and the Tier 5 block of `build_curated.py`.
  - Rule books in force: Vosne-Romanée and Nuits-Saint-Georges, orders of 24 December 2024; Volnay, 20 February 2026; Meursault, 4 June 2026 (Bulletin officiel). The other five still have their decree of 2011. The figures for alcohol, sugar, yield, density and sale dates are the same in old and new.
  - New in Meursault (June 2026): Aligoté, Melon, Sacy and César on trial under an agreement with INAO (at most 10% of an estate's vines and 1 hectare; at most 15% of a blend), and an option of 5,000 vines per hectare. Volnay 2026 bans weedkillers in premier cru vineyards.
  - Fixed on the way: the pages gave the 13.5% limit for enriched wine without the 14% for premier cru. The year of recognition of Vosne-Romanée and Nuits-Saint-Georges was missing and is now 1936.
  - The site of the Burgundy wine body (bourgogne-wines.com) could not be read on 24 December, so its village sheets are not used. Serving, decanting and food are its general guides read earlier, labelled as general. No rule book gives a number of years for keeping except Volnay.
  - Recheck of 10.176: every rule-book figure of its nine pages was read again in the rule book's own text; no wrong figure was found. The six pages not looked at before were opened live in Expert view.
- TIER 5, FIRST NINE (ta-v10-176, 24 Dec; order of 13:19 UTC): full pages for Margaux, Saint-Julien, Saint-Estèphe, Haut-Médoc, Médoc, Pessac-Léognan, Graves, Sauternes and Côte-Rôtie (221 curated areas, was 212). Written in `pipeline/src/t5_bordeaux_rhone.py` (rules, tasting, roles; safe to rerun) and `build_curated.py` (Beginner and Expert guide). Eight of the nine rested on rule books of 2011 or before; they now follow the newest national versions in the Ministry's Bulletin officiel (Saint-Julien: INAO still lists 2011). New in them: a white Médoc, a sweet white Graves, four villages for Margaux, 28 for Haut-Médoc, 50 for Médoc, 42 for Graves, 13.5% as the ceiling in Médoc and Haut-Médoc. The French original shown on each page is still the older EU text, and the source note says so. General guide rows for decanting come from the CIVB and Inter Rhône and are labelled. Not available: glass and decanting of Sauternes, keeping of Côte-Rôtie. The Graves names come from the growers' guide of 2021 (no newer one found) and say so. Some figures were read through a page reader, not from the PDF itself.
- BORROWED VIEWS AND PHOTOS (ta-v10-175, 24 Dec; the two minors of 10.171, and the 506 labels Hadoush added on 24 Dec, 13:17 UTC: "same trust/caption family, one grouped deploy/review"). 22 areas have no confirmed position, and all 22 opened on the whole country. Now the map opens on the nearest area they belong to: 17 South African wards on their district (Tradouw Highlands on Klein Karoo). Five belong to no larger area in the data and still open on the country: Central Western Australia, Eastern Plains Inland and North of Western Australia, Cercado de la Huerta Nueva, Oreovachko, Vrbichko (Vrbica). No pin was added. 187 areas have no photo of their own (75 show a larger area's, 110 the country's landmark, the 2 Indian pages a letter); each now says which, in Beginner and Expert. `borrowedNote()` in `app/util.js` writes both sentences from the functions that also choose the photo (`ownPhoto`) and the view (`placed`), so page files are unchanged and a caption goes by itself once an area gets a photo or a position. The three hand-written notes (Bottelary, Bovlei, Goedemoed) stay in the data and are no longer read. The strip names a borrowed photo in its alt text and tooltip (own photos used to be read out as a bare "Photo:"), and the list of pins for screen readers no longer lists a pin that does not exist. `tests/content_gate.mjs` works out again from the raw list what each page must say; it was tried on three broken copies and failed on each. THREE GRAPES: 506 pages called the first three names of a longer official list the "top 3", though that list is in no order of importance (Znojmo began Zweigelt, Vrboska, Veritas, the end of the alphabet). The label in `glanceRows()` now reads "3 of 56 main grapes, not a ranking"; the names themselves are unchanged.
- FIVE MORE PHOTOS, CREDITS (ta-v10-174, 24 Dec). Lambrusco Maestri, Fogarina and Termarina rossa show a Commons photo (Justlettersandnumbers, CC BY-SA 4.0, Rural Festival Gaiole in Chianti 2016, each with a name card in the picture) instead of a painting. Vermentino nero (Gianni Mattei) and Vinyater (Joandrés), both CC BY-SA 4.0, show one instead of the plain drawing: 13 hand-chosen photos, 512 paintings live, 11 paintings kept in `raw/grape_plates/spare/`. Commons was searched again for grapes painted in the earlier groups, by name in groups and through the categories for Italian wine grapes and that festival; nothing else usable. The first search had skipped files titled with the variety's name alone, and grapes that only have the plain drawing; that is how these two were missed. NOT FINISHED: not every painted grape was searched one by one, nor were the roughly 700 with the plain drawing; still to open: VILANA.jpg and the Monarch file (licence doubtful). Commons limits requests to about one page every few minutes. Five places in the Settings credits where two source names ran together now have a comma. Leaf outline counts: the gate counts a leaf as typical only when neither blade shape nor number of lobes is sourced (40 in the 10.173 group); the notes list 48 because they count every missing blade shape, and 8 of those have a sourced number of lobes.
- LAST SOURCED PLATES (ta-v10-173, 24 Dec). 129 more painted plates (515 in all), from official and university sources of Spain, Greece, Croatia, Romania, Hungary, Czechia, Georgia, Bulgaria, Switzerland and North America (each named on the page). The Beginner caption now says when the bunch shape is only typical, as it did for the leaf outline; `tests/plates_gate.mjs` checks it and prints the counts (all plates: bunch shape typical 180, leaf outline typical 59; this group: 90 and 40). 74 of the 129 have leaf, bunch and berries sourced. Commons was searched by name and by country list for this group with no usable photo; the Aleksandrouli category holds vineyard views only, and the one Frontenac Gris file shows a young vine without fruit. Still to search again: some of the grapes painted in earlier groups. Every grape with a shape source is now painted; about 700 grapes have no shape source and keep the plain drawing.
- FRENCH AND GERMAN PLATES (ta-v10-172, 24 Dec). 89 more painted plates (386 in all): 56 from Plantgrape (`raw/grape_plates/plantgrape.json`), 33 from the Bundessortenamt lists (`bundessortenamt.json`). For 11 German grapes the leaf (and for five the bunch form) was read from the JKI photos on vivc.de, looking only. No leaf source, so typical and captioned: Allegro, Piroso, Sauvitage, Cabernet Cantor, Cabernet Carbon, Neronet, Wildmuskat, Trousseau Gris. All 89 paintings compared with their traits. 129 sourced grapes left to paint. The Commons search by name is not finished for this group either; a plate gives way when a photo is found.
- SATELLITE PHOTOS (ta-v10-171, 24 Dec). The check of all 573 photos was accepted (24 Dec, 08:19 UTC): "Fix 6 wrong place/pins, 25 new photos sourced point, honest captions, remove Bovlei/Goedemoed photo+pin if no sourced point. GeoNames pin-only named, cross-check country/outline." `pipeline/src/p9_photo_pins.py` (safe to run again, in the rebuild gate): 24 pins on the named place, from GeoNames, 20 tested inside a parent outline (Salkhino, Beni Hasan, Cheyres and Vully have none: country or canton only). 25 views baked again with `bake_sat_light.py` (new: zone for areas at a UTM zone edge, Salkhino 37; `bright` for desert, Beni Hasan; one scene tile where it holds the whole square), served by the main site; the old files of the same names stay unused on the third site. Captions: `pipeline/content/photo_notes.json` to `location.photo_note`, 138 pages, Beginner and Expert. Bovlei and Goedemoed have no point and no photo; `look.js pic()` shows the parent's photo for every area without its own, as it does for Bottelary, and their captions say so. Open: Zandrivier's point is a farm outside Robertson (caption: not confirmed); Canota and Cordon el Cepillo show no vineyards; the limits of 8 Argentine areas are not confirmed.
- REVIEW SPLIT (Hadoush, 24 Dec), for every report: "builder reviews code/data/gates as professional developer, owner's external reviewer verifies live product/wine/Beginner-Expert. Builder must flag risks, regressions, performance, accessibility, security/privacy, data integrity in every report, not only successes. Neither accepts alone."
- PRODUCER LISTS, RULE (Hadoush, 24 Dec): "missing from newer official list ≠ closed, but producers list must follow its named official source — don't add back from fame. Caption can say list as per source/year, not complete ranking." So: a name stands on a page only when the source named under it lists it; when a list is read again from a newer source, a name that is not there goes, whatever its fame (La Versa, Las Marianas, Hounds of Erie, Salton, Almaúnica and Cave Geisse went in 10.162 and stay out); never write that a missing producer has closed.
- PHOTOS BEFORE PAINTINGS (ta-v10-170, 24 Dec). Rule (Hadoush, 24 Dec): "Any grape you find as a real photo, no need to make it as hand painting". Only a Commons file that names the variety, shows its bunch and has an open licence is used, opened and looked at one by one: `raw/commons/reviewed_files.json`, put in the manifest by `grape_images.py --reviewed` (never the full run: it undoes corrections made in the manifest since). Eight so far: Vinhão, Viosinho, Fonte Cal, Loureiro, Caracol, Verdelho Branco, Parellada, Sagrantino. The earlier rejection of Loureiro.jpg ("leaf only") was wrong, the photo shows bunch and leaf. Their paintings are kept in `raw/grape_plates/spare/`. Looked at and not used: Fumin, Verdejo, Prieto Picudo, Vespolina (bottles and glasses), Perruno and Siria (leaf only). NOT FINISHED, Commons refused further requests: the search by VIVC number (JKI photos) and by name for every painted grape; categories still to open: Albarola, Raboso, Frappato, Fogarina, Lambrusco, Malvasia, Termarina.
- ITALIAN PLATES (ta-v10-170, 24 Dec). 156 painted plates, traits from the Italian vine database (`raw/grape_plates/vitisdb.json`), 297 in all. Colour "dark red-violet" follows OIV code 5 where the database gives it. Official photos compared, looking only, for about 20 of them.
- PRONUNCIATION AND FOOD GAPS (ta-v10-169, 24 Dec). The 96 pronunciations and 19 food rows of the P0 audit, in `pipeline/src/p4_sounds.py` (areas applied by `p4_gaps.apply`, grapes by `build_grape_guides.py`). Filled: 11 areas and 21 grapes; food on 7 areas and 8 grapes. Still Not available: a pronunciation on 42 curated areas and 26 grapes, food on Criolla Grande, Beichun, Isabella, Caíño Tinto and Regner. Wiktionary is used for sound only, each entry opened and its IPA copied; the plain-English spelling beside it is this atlas’s own reading of that IPA. Partial or related words, said in the row: Duero, Borja, Krems, Salentino; Corvina from corvino; Vermentino and Carménère as the French say them. `content_gate` now wants the Corvina sound shown, where it used to want the gap stated.
- PORTUGUESE PLATES (ta-v10-168, 24 Dec). 126 more painted plates (149 in all), traits from the IVV variety sheets (`raw/grape_plates/ivv.json`). The sheets are text only and never give lobe depth, so that is typical on all 126; nine sheets have no leaf description (Alvadurão, Alvarelhão Ceitão, Amaral, Amostrinha, Arinto do Interior, Assaraka, Azal Branco, Barcelo, Barreto), so their whole leaf is typical. All 126 paintings were compared with their listed traits; official photos exist for few and were looked at for Alvarelhão, Cascal, Galego Dourado, Donzelinho Tinto and Vital (VIVC). Donzelinho Tinto: IVV says pentagonal leaf, the VIVC photo looks rounder; IVV followed. L'Acadie Blanc, Muscat Bailey A, Moscatel Rosado and Frappato repainted from sources found since 10.166. `titleCase` in `panel.js` no longer writes "Ingram'S".
- ACCEPTED by both sides: ta-v10-166 (24 Dec, 07:38 UTC), ta-v10-167 (24 Dec, 08:02 UTC), ta-v10-168 (24 Dec, 08:05 UTC) and ta-v10-169 (24 Dec, 08:24 UTC; "Paarl Wikipedia source noted acceptable pronunciation-only"). ta-v10-170 (24 Dec, 08:50 UTC) was accepted too. ta-v10-171 (24 Dec, 09:36 UTC) was accepted with minors: "Bovlei fallback caption honest, pin not visible/country zoom — fix opening view. Piggyback: 184 borrowed photos caption missing." ta-v10-172 and ta-v10-173 were accepted together (24 Dec, 13:15 UTC). ta-v10-174 was accepted live (24 Dec, 13:19 UTC). ta-v10-175 (24 Dec, 14:45 UTC: "v175 accepted live. Bovlei/Tradouw/Kent borrowed captions honest, Nashik placeholder, labels consistent") was accepted too.
- PAINTED GRAPE PLATES (ta-v10-166, 24 Dec). 23 grapes show a botanical plate painted by `pipeline/src/paint_plates.py` from the sourced traits in `grape_plates.py` (paint from the `--all` JSON, then rerun `grape_plates.py`). 19 have leaf, bunch and berries sourced, 3 partly, 1 (Frappato) typical only. The other grapes without a picture keep the plain colour drawing; 500 more have traits ready and follow in groups. Open: Cereza and Criolla Grande are pink per INV, black per VIVC, shown in Expert. `plates_gate.mjs` guards traits, stamp, weight and captions; the page lock does not cover `data/web/grape_plates/`.
- 310 ROWS (ta-v10-167, 24 Dec). Shown in Beginner too (Taste, Serving, Food pairings). Every food, temperature, taste, glass and other row that still cited a shop, a producer or a wine guide was replaced on 106 pages, in `pipeline/src/p4_rows.py` (applied by `p4_gaps.apply`, so a rebuild keeps it). Each is now a row from an official or regional page, a row labelled general guide, or "Not available". Where only a magazine or a newspaper was found (Nashik and Karnataka grapes, style and taste, Commandaria food, temperature and glass, and the figures of the Ningxia ranking), the row says so. Temperature guides: BIVB, and InterLoire for the Loire. Food by grape: Wine Australia, Wines of South Africa, Wines of BC, Wine Country Ontario, else Wine Folly, always labelled. Pronunciation: Wiktionary for Eger, Marino, Kakheti; none found for Bardolino, Collio, Lugana, Cotnari, Dealu Mare, Gimblett Gravels, Champigny. `tests/facts_reviewed.json` allows no such row any more, so a new one fails the facts gate.
- ACCEPTED by both sides: ta-v10-164 (24 Dec, 06:56 UTC) and ta-v10-165 (24 Dec, 07:27 UTC).
- US FARM BILL (ta-v10-165, "Update the pages", 24 Dec). Signed 23 December 2026 (White House statement). Nine Italian pages moved from pending to in force in `t3_rules.py`, sources: White House, enrolled text on govinfo, 27 CFR 4.91; the trade press source is gone. Open: public law number, any further terms the Secretary names, any trade agreement. Content gate v165 guards the nine items. Still pending on other pages: Port spirit, Seyssuel, Burgundy, Sancerre (last checked 23 December).
- CAPTION on producer lists (ta-v10-164). `listCaption()` in `app/panel.js` writes one paragraph above each of the 400 lists: names as given by the source, the year or "no year noted", not a complete ranking. The page's own `selection_note` keeps its words and only what it leaves unsaid is added; page files are unchanged. Years are in `data/web/list_dates.json` by source address, taken from the source's own title, or from the dated address where the title has none (Gaillac and La Mancha: date of upload). A new source that shows a year must be added there, `tests/facts_gate.py` stops otherwise; `tests/wines_node.mjs` reads the caption on every page. "No year noted" means that we have none, not that the source has none. The five magazine lists (Nashik, Helanshan, Huanren, Xinjiang, Shacheng) are not called official.
- 10.162 and 10.163 accepted by both sides (external reviewer, 24 Dec). Hadoush's own offline test of 10.163 passed on 24 Dec ("Works offline"; device and browser not named).
- OFFLINE PAGES (ta-v10-163). Found in the review of 10.158 to 10.160, reproduced on a local copy: every release emptied the store that held a saved page's text while its pictures and the "Saved for offline" button stayed; a save on the very first visit kept no text at all. Now `app/offline.js` keeps a saved area's page files in their own store (`ta-saved-1`), which `sw.js` and the reload buttons leave alone, with a written list of files and pictures. The button is built from what is really stored, never from the note in localStorage: "Save for offline", "Finish saving for offline" (says what is missing) or "Saved for offline". The page's files are kept all or none; a failed save leaves the earlier copy. `refresh()` runs 8 s after opening, when online and on the newest release: it fetches saved pages again after a release, so corrections arrive, and gives cleared pages their text back; their pictures are only listed after a new save, so the button then asks to finish. The street map's list and basic letters are saved too, and an older street piece is used when its address has changed. Check before every deploy: `tests/offline_gate.mjs` renders all pages and fails if one reads a file that `pageFiles()` leaves out (add new data files there), runs the real worker through releases and lost signal, and breaks 11 copies on purpose. The browser itself may still clear stored files when space is short, or (Safari, not on the Home Screen) after a week without a visit; the button then shows it.
- FACTS CHECK (ta-v10-162). 10.161 accepted by both sides (external reviewer 24 Dec, builder pass noted). New `tests/facts_gate.py`, before every deploy, with the reviewed values in `tests/facts_reviewed.json`; `tests/facts_gate_test.py` breaks 21 copies on purpose. It stops a guide figure that differs from the reviewed copy, a guide row that leaves out a main grape, a shop or an unreviewed site behind keeping, decanting or producers, a source without a date or kind, a list from 2024 or earlier (or a magazine) that hides its year, a repeated producer. It does NOT catch a figure misread the same way in both places, nor a wrong number under 30 years in a region's own sentence. New site: look at it, then `--site`. The guide rows are now written by `guide_row()` in `p4_gaps.py` from the page's own main grapes; a figure lives in `FIG` and in the reviewed copy. 19 producer lists read again from newer official sources, 21 more state their year or that they carry none. Gone from their lists because the newer source does not name them: La Versa, Bodega Las Marianas, Hounds of Erie, Salton, Almaúnica, Cave Geisse. Still on a magazine: Nashik, Helanshan, Huanren, Xinjiang, Shacheng (no official list found). Open for the food step: 68 food, 48 temperature, 21 taste rows rest only on a shop, producer or wine guide.
- REBUILD (ta-v10-161; no page text changed). The review of 10.158 to 10.160 found that `build_curated.py` brought older text back on 144 pages and deleted Prosecco, with every check still passing. Now it applies `p4_gaps.py` last, takes Prosecco from `pipeline/config/curated_pages/`, refuses to delete a page, and writes only when all pages have passed its checks. Change curated text in its source, never in `data/curated`. The same fault was in the first-pass steps (build_wines 557 files, spec_sommelier 312, spec_grape_names 414, data_gaps 267 and others): 34 of them now stop unless TERROIR_FULL_REBUILD=1, see `pipeline/src/published.py`. Two checks before every deploy: `tests/rebuild_gate.py` reruns 39 steps on a copy and compares every page file; `tests/page_lock.py` fails on any page file that nobody accepted by name. After an intended change to a page: `python3 tools/accept_pages.py <page id>`. Both were proved on broken copies (old script, old script with old pages, a figure typed into data only, a removed stop, a missing source). Not covered: the map and boundary steps, which need packages and downloads that are not in the repository; the page lock still sees what they change in data/regions and data/web.
- P0 audit accepted by the reviewer (counts by type and country; nothing deployed). Order: labels and photos/pins first; no mass-fill of pronunciation or food; Tier 5 after the visible polish.
- P5 labels + first photos (ta-v10-146): Expert notes no longer contradict the general guide shown above them (5,133 pages), 353 pages with label or spacing faults, 18 grape mismatches, own photos for Madeira, Santorini and Pomerol, Prosecco pronunciation, serving and food from the Consorzio. `pipeline/src/p5_labels.py` can be run again; `tools/area_thumbs.py` crops an area's own satellite image round its own point (`th` in data/web/regions.json).
- ta-v10-147: pins (`pipeline/src/p3_pins.py`): 177 areas, 154 placed, 4 wrong pins corrected, 19 left without a pin (no reliable place found; list in the script). Grapes (`pipeline/src/p5_grapes.py`): 29 pages read by hand: 16 reordered and 2 given a lead from their own rules, 9 say that the rules name no single lead grape (`grapes.no_lead`), 2 already right (Greco di Bianco, Navarra). Locride's Montonico passito now links to Montonico bianco, not Trebbiano.
- ta-v10-148: 549 flagged small photos replaced by a cut round the area's own point (`tools/area_thumbs.py`, settings in `tools/area_thumbs.json`, 554 with the 5 of 10.146). All seen on contact sheets; 29 cut with their own size or centre (islands, coast, Attica). The 17 Attica areas share one photo, as they share one approximate outline.
- ta-v10-149, part 1: Langhe one grape count (59 of 60 official names; Bonarda not linked); 352 other pages showed the count of one list and the names of another, now both lists are shown with their own counts (`twoLists` in app/panel.js); Bor and Zaječar pins and photos on their towns; `borders/labels.json` had not followed 10.147 (154 names missing on the map, 4 in the old place), now follows regions.json (`pipeline/src/p6_pins_langhe.py`). Left: Riesling read as Riesling Italico on it-colli-martani and it-merlara.
- ta-v10-149, part 2 (photos, after the 10.148 review): every area's photo is its own file (`a-<id>`, or a tile named after the area); 1,491 pages had shown a file named after another area. Framing by hand in `tools/area_thumbs.json` (`km`, `xy`, optional `tile`), views baked only for a photo in `tools/thumb_src/`. All pages with a photo looked at by eye. The five failures the reviewer saw matched the photos from before 10.148; the service worker and `getJSON` now check data files with the server (`no-cache`), so a new release does not show the old list. content_gate fails if a photo file belongs to another area. Kos shows its west: the satellite source has a gap in the middle. Za-bottelary had the point of a farm of the same name 113 km away: point removed, no source yet for the right one. All 158 pins of 10.147 cross-checked against country outline and parent area: none wrong. Island pins: see ta-v10-150.
- ta-v10-150, island pins (`pipeline/src/p7_island_pins.py`): 219 island pages checked; 28 pins that stood at the middle of a district or island group moved to their own island or named place, coordinates from Wikipedia (10) or GeoNames (18), named in `location.sources`; box, map name and, for eight Sardinian areas, photo follow. The rough district outlines are unchanged. Left as they were: whole-region pages (Aegean, Dodecanese, Cyclades), Lefkosia (in its district), Valle del Tirso. OPEN: fr-mediterranee is pinned on Corsica though the area also covers the mainland south-east; the same district-middle fault on some mainland Greek pages (Agio Oros, Sithonia, Attica retsinas).
- P6 3D vineyard UX (ta-v10-151), Expert only, still ONE scene, renderer and OrbitControls. Why it was hard: two near-identical views behind one toggle, no reset, maximum distance 9.5 m on a wider block, no limit on panning or on going below ground, jumps on buttons and keys, nothing explaining the gestures, 28 to 34 px buttons, 41% of a small phone under panels. Now `app/vinecam.js` holds the four views (Aerial, Rows, Hillside, Close vine), fits each to the free part of the screen, keeps the camera inside the block and above the soil, and eases every move (instant under reduced motion). `app/vines.js`: rows behind all 24 m long, posts between the vines, wires and mounds merged, hidden parts no longer sent to the graphics chip (45 to 25 draw calls; 96,915 to at most 79,863 triangles sent). `tests/vineyard_gate.mjs` drives the real camera code with simulated drags, pinches, wheel and keys on 12 screen sizes and 4 slopes. Phenology, BBCH data and Beginner untouched. NOT checked by the builder: real frame rate, real touch and real page layout (no browser here).
- ta-v10-152, three small fixes (`pipeline/src/p8_minors.py`, can be run again). Pins: 147 Greek pages checked, 48 mainland pins that stood at the middle of a district moved to the place they are named after or that their official text names (Wikipedia 45, GeoNames 3, named in `location.sources`), 33 photos recut. Left: Pisatis (all of Ileia), Korinthos (wide zone), Agora (no reliable place). Outside the rough outline, said in the note or on the coast: Agio Oros (outline is Chalkidiki, without the Athos peninsula), Plagies Kithairona (2.3 km), Plagies Knimidas (1.5 km). Riesling: 11 Italian pages corrected against their own rules (Riesling = riesling-weiss, Riesling Italico = welschriesling); the main lists of Collio, Trentino, Alto Adige and Oltrepo Pavese lose a Riesling Italico that a matching script had added. Langhe: both grape lists hold 59; the only 15 on the page is the number of WINES listed, each named after a grape, so the wine list now says that it is not the grape list (63 pages), and Beginner says 'top 3 of 59 grapes allowed'. OPEN: fr-mediterranee is still pinned on Corsica.
- ta-v10-153, 3D vineyard rows (`app/vines.js`), Expert only. The rows behind had always been two rounded lumps per vine (`buildCanopyPuffGeometry`, gone); not a result of the 10.151 trimming. Now all 107 vines are the front row's seven, stamped leaf by leaf, shoot by shoot and berry by berry into shared geometry (`fillVine`) and drawn as instances, one draw call per vine and distance in view. `DETAIL` sets how finely each leaf and berry is cut (near, mid, far); places and colours are the same at every distance, and only bunches past 8.5 m lose berries (10 of 16, larger). `fitDetail` runs from `scene.onBeforeRender`: vines out of view are not drawn, and past 7.5 m the front row is drawn this way too. Rows also got their second and third wire, a soft canopy shadow and leaf litter. Cost, counted with three.js's own renderer code on a stand-in graphics chip: 23 to 37 draw calls in the four views (was 21 to 27) and at most 276,000 triangles, 191,000 on an upright phone (was 80,000); the dearest angle anywhere round the block is 299,000 in 45 calls. Limits in `tests/vineyard_gate.mjs` 5c: 320,000 and 45, and every row must carry as many leaves as its front-row vine. A season step takes 2 to 4 ms in Node on a cloud computer. NOT measured: frame rate on a real phone or graphics chip.
- ta-v10-154, Beginner without 3D wording: `regionButton` writes " · 3D terrain" only in Expert (`terrainNote`, kept in step by `syncTerrainNotes` when the mode changes), so the words are not even hidden in the Beginner page; first page, tour, guide, data saver note and credits reworded or Expert-only. Checked in `tests/vineyard_gate.mjs`.
- P4 hero pages (ta-v10-155, `pipeline/src/p4_gaps.py`, can be run again; add the tier pages to its tables): official wine bodies only. 13 rows on 12 pages: decanting on 7 (one from the region's own body, Bourgogne; six from the body of a wider area, which keep the general guide label: Pauillac, Sancerre, Wachau, Barossa Valley, Châteauneuf-du-Pape, Stellenbosch), keeping on 6 (Mendoza, Priorat, Ribera del Duero and Marlborough about the area itself; Okanagan and Stellenbosch wider). Producers: Vale dos Vinhedos (APROVALE) and Yantai (city government), so all 24 hero pages have some. No official decanting advice found for 11 pages and no keeping advice for Maipo and Yantai: `SEARCHED` in the script says where we looked. The page's `checked` date is not changed by a single new row.
- Map behind the 3D vineyard (ta-v10-156, asked for after a short graphics drop-out on Aerial): while the vineyard is open the hidden map is drawn at a quarter of normal sharpness (`rest()` in `app/map.js`), so its picture memory falls to a small part; `exitStudy()` restores it after the vineyard has let go of its own memory and before the map shows. The vineyard is unchanged. Recovery was tested in a local browser with a software graphics driver (no real graphics chip), with simple stand-ins for the vineyard's shaders and draw calls and the app's own recovery code real: vineyard lost and restored, Retry, Back to region, hidden map lost, lost and restored, other region, turned phone, world view, data saver, five open and closes, switch to Beginner. How much memory a real phone frees, and whether the drop-out is gone there, only a phone can show.
- Decanting, keeping and producers, Tier 1 (ta-v10-157): rows live in `pipeline/src/p4_gaps.py` (TIER1, PRODUCERS), nothing is typed by hand in the page files. Hadoush chose "Replace them" for rows that rested only on a producer, shop or wine guide: on hero and Tier 1 pages 11 of 30 now quote an official body and 19 carry the labelled guide by grape or wine; none is left there. "Keeps for" no longer gives ageing before sale (Rioja and Vale rules moved to Oak). SEARCHED lists where nothing official was found. Tier 2 to 4 follow the same way.
- Decanting, keeping and producers, Tier 2 (ta-v10-158): the same way, block TIER2 in `pipeline/src/p4_gaps.py`. Ten rows rested only on a producer, shop or guide: six now quote an official body and four carry the labelled guide by grape; three mixed rows were cut back to their official part. Commandaria has two producers and Moravia four (the 2025 winners of its four sub-regions).
- Decanting, keeping and producers, Tier 3 (ta-v10-159): the same way, block TIER3 in `pipeline/src/p4_gaps.py`. 31 rows rested only on a producer, shop or guide: 15 now quote an official body and 16 carry the labelled guide by grape; four mixed rows were cut back to their official part and 12 empty rows were filled. Nine pages got a producer list; Marino has two and Cannonau di Sardegna three. Still open: decanting for Picpoul de Pinet, Frascati and Marino, keeping for Marino.
- Decanting, keeping and producers, Tier 4 (ta-v10-160): the same way, block TIER4 in `pipeline/src/p4_gaps.py`. 13 rows rested only on a producer, shop or guide: 10 now quote an official body and 3 carry the labelled guide by grape; four mixed rows were cut back to their official part and nine empty rows were filled. All 18 pages now have decanting, keeping and producers. Hero and Tier 1 to 4 together: 84 such rows replaced, 42 by an official body and 42 by a labelled guide; none is left. The other pages (about 5,110) were left out on purpose.

## Clear English for the official texts, C1 France (23 Dec, from ta-v10-110)

- Goal: replace the offline machine English of the Expert wine and land texts on all pages (1,392 in 17 countries on 23 December: Italy 492, France 370, Greece 143, Spain 107, Bulgaria 53, Romania 40, Portugal 33, Germany 31, Hungary 31, Austria 22, Slovenia 16, Czechia 12, Netherlands 12, Cyprus 10, Belgium 9, Slovakia 7, Denmark 4). At most 18 pages a deploy, best-known first.
- The English is written by hand in `pipeline/text/clean/*.txt`; `pipeline/src/clean_english.py` puts it on the pages named in `pipeline/text/clean/releases.list`, checks every figure against the original, and takes flattened tables out of the originals (`[table of figures left out]`). `--check` writes nothing. `--omitted` lists the figures the English leaves out. It prints the pages left per country. Run it last.
- The figure check cannot see a rule that is dropped when its figure appears elsewhere in the text (Saumur whites, corrected before release), so read each batch against its originals.
- French vineyard shares (`grapes.proportion_rules`) get English and keep `original`. `cut_short` marks texts whose original ends early in our copy; the page says so.
- The content gate runs `--check` and looks at every page in the list.
- C1a (ta-v10-110): the first 18 French pages. Left: 352 in France, 1,374 in all.
- C1b (ta-v10-111): 18 more pages, among them the nine of T4-1. Left: 334 in France, 1,356 in all.
- C1c (ta-v10-112): 18 more French pages. Left: 316 in France, 1,338 in all.
- C1d (ta-v10-113): 18 more French pages. Left: 298 in France, 1,320 in all.
- C1e (ta-v10-114): clean English, chunk 10/10. Left: 221 in this country, 1243 in all (earlier counts were 13 too low: 13 cleaned pages had no machine English to begin with).
- C1f (ta-v10-115): clean English, chunk 10/10. Left: 134 in this country, 1156 in all.
- C1g (ta-v10-116): clean English, chunk 10/10. Left: 44 in this country, 1066 in all.
- C1h (ta-v10-117): clean English, chunk 5/5. Left: 0 in this country, 1022 in all.
- T4-1 (ta-v10-118): nine French regions with full guides: Savennières, Bourgueil, Saumur-Champigny, Fleurie, Morgon, Moulin-à-Vent, Cornas, Condrieu, Château-Grillet. No substitutions. Clean-English count unchanged: 1022.
- C2a (ta-v10-119): clean English, chunk 10/10. Left: 402 in this country, 932 in all.
- C2b (ta-v10-120): clean English, chunk 10/10. Left: 312 in this country, 842 in all.
- C2c (ta-v10-121): clean English, chunk 10/10. Left: 222 in this country, 752 in all.
- C2d (ta-v10-122): clean English, chunk 10/10. Left: 132 in this country, 662 in all.
- C2e (ta-v10-123): clean English, chunk 10/10. Left: 42 in this country, 572 in all.
- C2f (ta-v10-124): clean English, chunk 5/5. Left: 0 in this country, 530 in all.
- T4-2 (ta-v10-125): nine Italian guides (Dogliani, Ghemme, Gattinara, Oltrepò Pavese, Collio, Alto Adige, Trentino, Bardolino, Custoza). Search: the list for a full name is shown at once, not after its related grapes load.
- T (ta-v10-127): clean English, chunk 2/2. Left: 0 in this country, 423 in all.
- T (ta-v10-127): clean English, chunk 1/2.
- S (ta-v10-126): clean English, chunk 10/10. Left: 17 in this country, 440 in all.
- S (ta-v10-126): clean English, chunk 9/10.
- S (ta-v10-126): clean English, chunk 8/10.
- S (ta-v10-126): clean English, chunk 7/10.
- S (ta-v10-126): clean English, chunk 6/10.
- S (ta-v10-126): clean English, chunk 5/10.
- S (ta-v10-126): clean English, chunk 4/10.
- S (ta-v10-126): clean English, chunk 3/10.
- S (ta-v10-126): clean English, chunk 2/10.
- S (ta-v10-126): clean English, chunk 1/10.
- T4-3 (ta-v10-128): nine grape guides: Romorantin, Pineau d'Aunis, Pinot Meunier, Auxerrois, Elbling, Huxelrebe, Regner, Phoenix, and Schönburger in place of Kerner, which already has a guide. Guides in `build_grape_guides.py`, places in `build_planted.py`, second names in `t4_grapes.py` (run after `t3_grapes.py`). Gaps shown as such: pronunciation of Romorantin, Huxelrebe, Regner, Phoenix and Schönburger; food for Regner; a serving temperature for Regner alone (general guide shown).
- C4a (ta-v10-129): clean English, chunk 4/4. Left: 0 in this country, 392 in all.
- C4b (ta-v10-130): clean English, chunk 3/3. Left: 0 in this country, 370 in all.
- C4c (ta-v10-131): clean English, chunk 4/4. Left: 0 in this country, 337 in all.
- C4d (ta-v10-132): clean English, chunk 10/10. Left: 53 in this country, 247 in all.
- C4e (ta-v10-133): clean English, chunk 6/6. Left: 0 in this country, 194 in all.
- C6a (ta-v10-134): clean English, chunk 6/6. Left: 0 in this country, 141 in all.
- C6b (ta-v10-135): clean English, chunk 5/5. Left: 0 in this country, 101 in all.
- C6c (ta-v10-136): clean English, chunk 4/4. Left: 0 in this country, 70 in all.
- C6d (ta-v10-137): clean English, chunk 2/2. Left: 0 in this country, 54 in all.
- C6e (ta-v10-138): clean English, chunk 2/2. Left: 0 in this country, 42 in all.
- C6f (ta-v10-139): clean English, chunk 2/2. Left: 0 in this country, 30 in all.
- C6g (ta-v10-140): clean English, chunk 2/2. Left: 0 in this country, 20 in all.
- C6h (ta-v10-141): clean English, chunk 1/1. Left: 0 in this country, 11 in all.
- C6i (ta-v10-142): clean English, chunk 1/1. Left: 0 in this country, 4 in all.
- C6j (ta-v10-143): clean English, chunk 1/1. Left: 0 in this country, 0 in all.
- Colour labels (ta-v10-144): English on the plain colour labels of 46 pages, AT 6, SI 11, BG 29.
- Colour labels (ta-v10-145): English on the plain colour labels of the last 9 pages, IT 5, FR 2, DE 2; second count over all 8,164 wine labels finds no more.

## Rule changes of late 2026 (23 Dec, prepared as ta-v10-109)

- `pipeline/src/t3_rules.py` writes `rule_updates` on 38 regions (status in_force or pending, text, sources, check date) and patches grape lists, facets, grape counts and search weights. The panel shows them first in the Expert legal section. Run it after `t3_land.py`. Recheck the pending items before each release: Portuguese bill 236/XVII (promulgation), Sancerre and Burgundy at the INAO.
- Côtes du Rhône Villages: grape roles, shares, yields and version now follow the rule book of 27 November 2026 (they rested on the 2011 one). Yields did not change.
- Fuller request of 23 December: the Villages page and the 20 named villages carry `styles.colours` with `colours_source`, so Beginner shows the colours (Visan has no page of its own). `effective` on a rule change is its start date: before it the page says “not in force yet”. Seyssuel is a search name of Côtes du Rhône only, with no page and no marker.
- Not on the pages, because no official text says it: the 2026 vintage as the first one (trade press), the ten-year agreement and Voltis plantings to 2037 (La Champagne Viticole), Chianti Classico as the only wine with a Gran Selezione, a Syrah and Viognier limit for Seyssuel, and Rolle as the required label name.
- Chardonnay Rose dates from the rules of 31 July 2025; the page said 2026.
- Champagne: Orellis and Serelis have no grape page (not in our VIVC list), so they are named in the text only.
- Gaps: the map does not reach Seyssuel (INAO file of 30 November 2026). The Farm Bill was signed on 23 December 2026 (ta-v10-165): section 3202 prints no grape names, it points to 27 CFR 4.91, where all six names were read. No public law number was out on 24 December.

## Clean-up after Tier 3 (23 Dec, ta-v10-108)

- `pipeline/src/t3_leftovers.py`: jumbled tables out of the French originals of the 16 pages listed below, with own English summaries (Alsace already had its own English).
- `pipeline/src/t3_land.py`: a wider check found three more such pages (Bourg, Muscat de Frontignan, Sainte-Foy-Bordeaux), done the same way. It also replaces the machine English of the land texts on those 18 pages and on nine Rhône pages (Vinsobres included). Run it after `t3_leftovers.py`.
- Grape names: 52 names no longer lead to a grape when they are the usual name of another one; the Expert page lists them as names of another variety. 13 pairs are kept, because the name is in real use for both (KEEP in the script). That list is our own judgement, not from a source.
- Still open: about 1,390 other pages keep machine English in their official texts, marked as machine translation. On some French pages (Cassis, Les Baux, Saumur and others) the grape rules in Expert are French text taken from a table and read badly.

## Tier 3-5: Australia, New Zealand and South Africa (23 Dec, ta-v10-107)

- Nine regions, no grapes: Adelaide Hills, Eden Valley, Mornington Peninsula, Wairarapa, Gimblett Gravels; Robertson, Elgin, Walker Bay, Hemel-en-Aarde Valley. `pipeline/src/t3_south.py` holds history, land, rules, wines and search names. Run it after `t3_grapes.py` and before `build_curated.py`.
- Gimblett Gravels is a new page inside Hawke's Bay. It is a trademark of its growers, not a registered name, and the page says so. The search name moved there from Hawke's Bay.
- Hemel-en-Aarde has three wards. The page is the Valley ward; Upper Hemel-en-Aarde Valley and Hemel-en-Aarde Ridge keep their own pages.
- Map check: Walker Bay stood in the sea, because the gazetteer's name is the bay. It now stands at Hermanus with a new satellite view, served by the main site (`bake_sat_light.py` now works south of the equator too).
- Sources disagree, and the pages say so: height of Eden Valley, start of Elgin (1986 or 1987) and its area (721 or 739 ha), start of Bouchard Finlayson (1989 or 1991).
- Gaps shown as such: pronunciation for all but Wairarapa; keeping time in years for Adelaide Hills and Eden Valley Shiraz; year of demarcation for the South African areas. Some advice comes from one producer, a wine guide or a shop and is named as such; South African serving and keeping advice is mostly the general guide by grape.
- Rhône, at the user's request (`t3_rhone.py`): jumbled tables taken out of the French originals of Côtes du Rhône, Côtes du Rhône Villages, Châtillon-en-Diois, Côtes du Vivarais, Luberon, Ventoux, Costières de Nîmes and Hermitage, stray letters repaired in Rasteau, and own English summaries for all but Côtes du Rhône. The machine English for Hermitage had turned a maximum into a minimum. Vinsobres was checked and needed no change.
- 16 pages outside the Rhône have a flattened table of figures in their French original (Ajaccio, Alsace, Bellet, Bordeaux, Bourgogne, Bourgogne Passe-tout-grains, Collioure, Côte de Beaune, Côte de Nuits-Villages, Coteaux Bourguignons, Côtes de Toul, Graves de Vayres, Limoux, Mâcon, Morey-Saint-Denis, Patrimonio); put right in ta-v10-108.
- Search: “Castelli di Jesi” now puts Verdicchio dei Castelli di Jesi first (it was second, after the Riserva).
- Marino (`t3_marino.py`): Beginner showed Trebbiano di Soave, Bombino and Bellone, because the EU document lists them first. The rules ask for at least 50% Malvasia Bianca di Candia, so it now leads; Trebbiano Verde has its right name. New Beginner entry with food, serving and pronunciation (from one producer and one wine guide, named as such; no phonetic spelling, decanting advice or keeping time found). Own summaries replace the machine English.
- Petite Arvine: VIVC lists the name under Silvaner too. Silvaner no longer answers to “Petite Arvine” or “Arvine”; its Expert page shows them as names of another variety. About 65 other searchable names are shared by two grapes in the same way (for example Savagnin under Gewürztraminer, Trousseau under Tempranillo); put right in ta-v10-108.

## Tier 3-4: grapes of Switzerland, the Jura and Savoy (23 Dec, ta-v10-106)

- Nine grapes: Chasselas, Petite Arvine, Savagnin, Poulsard, Trousseau, Mondeuse Noire, Altesse, and Jacquère and Gringet in place of Welschriesling and Gelber Muskateller, which already have guides (Welschriesling, and Muscat Blanc à Petits Grains).
- The guides are in `build_grape_guides.py`, the places where they grow in `build_planted.py`, the second names in `t3_grapes.py`. Run that one after `t2_grapes.py`.
- Parents, from VIVC: Trousseau (Savagnin and an unknown grape), Mondeuse Noire (Mondeuse Blanche and Tressot Noir; Wikipedia is less sure which Mondeuse is the parent), Jacquère (Gouais Blanc and an unknown grape). For the other six they are not known, and the pages say so.
- Gaps shown as such: pronunciation of Poulsard and Gringet; years of keeping for Altesse; a serving temperature for Jacquère alone (the figure is for white Savoy wines in general).
- Serving and food for the Savoy grapes rest partly on wine shops and a French teaching guide, named in the text.
- Fendant, Heida and Païen still open the Swiss wine pages of those names, not the grape.
- `content_gate` now runs the full page checks on the 27 regions and nine grapes of Tier 3 as well. That found a jumbled table in the original French text of Vacqueyras (live since 10.103); it is left out now. Seven other Rhône pages have a similar table in their original text (Côtes du Rhône, Côtes du Rhône Villages, Ventoux, Luberon, Vinsobres, Côtes du Vivarais, Châtillon-en-Diois); not changed.
- Next: T3-5 (Adelaide Hills, Eden Valley, Mornington Peninsula, Wairarapa, Gimblett Gravels, Robertson, Elgin, Walker Bay, Hemel-en-Aarde).

## Tier 3-3: Spain, from Somontano to La Mancha (23 Dec, ta-v10-105)

- Nine regions, no grapes, done in two chunks with a gate run and commit each: Somontano, Campo de Borja, Jumilla, Yecla, Bullas; Utiel-Requena, Manchuela, Almansa, La Mancha.
- `pipeline/src/t3_spain.py` holds history, land, rules, wines and search names. Run it after `t3_italy.py` and before `build_curated.py`.
- Map check: all nine points were compared with the municipalities on the official lists and none is out of place. La Mancha sits about 5 km from Villaescusa de Haro, in Cuenca, which is on the list; it was left alone.
- Marino (Italy), at the user's request: the marker moved from central Rome to the town of Marino. The outline is unchanged and the page says so.
- The rules come from the EU documents that could be read. Newer changes are listed in the register for seven of the nine (not Somontano or Bullas); they were not read, and the pages say so.
- Sources disagree on the founding year, and the pages say so: Jumilla (1961 or 1966), Manchuela (2000 or 2004), Almansa (1975 or 1966), Campo de Borja (1980 or 1977). Jumilla and Manchuela show no single year.
- Gaps shown as such: decanting for Jumilla, Yecla, Bullas, Utiel-Requena and Almansa; keeping time for Jumilla; pronunciation for Somontano, Campo de Borja, Bullas, Utiel-Requena and Manchuela; producers for Yecla, Bullas, Utiel-Requena, Manchuela and Almansa. Much of the serving advice comes from one producer or a wine shop and is named as such.
- Next: T3-4 grapes (Chasselas, Petite Arvine, Savagnin, Poulsard, Trousseau, Mondeuse, Altesse, with Jacquère and Gringet in place of Welschriesling and Gelber Muskateller, which already have guides).

## Tier 3-2: Italy, from Piedmont to Sardinia (23 Dec, ta-v10-104)

- Nine regions, no grapes, done in two chunks with a gate run and commit each: Roero, Valtellina Superiore, Lugana, Verdicchio dei Castelli di Jesi; Orvieto, Frascati, Taurasi, Salice Salentino, Cannonau di Sardegna.
- `pipeline/src/t3_italy.py` holds history, land, rules, wines and search names. Run it after `t3_france.py` and before `build_curated.py`.
- Map check: eight points are right. The marker of Frascati, Frascati Superiore and Cannellino di Frascati fell in central Rome, because the table draws the whole city. It now stands at the centre of the three towns that belong in full; the outline is unchanged and the page says so. Marino had the same fault; repaired in ta-v10-105.
- Repairs: Verdeca was shown as Pampanuto in Salice Salentino; the colour of Cannonau Classico was missing.
- The rules come from the EU single documents, mostly of 2014. Later changes (Orvieto July 2025, Salice Salentino May 2026) could not be read, and the pages say so.
- Gaps shown as such: keeping time for Frascati, decanting for Orvieto, Frascati and Salice Salentino, a serving temperature in figures for simple Frascati, producers for Orvieto, Frascati and Cannonau. Some advice comes from one producer or a wine shop and is named as such.
- Sources disagree: height of the Taurasi vineyards (400 to 700 m in the EU document, 300 to 700 m at Decanter).
- What’s new had no entry for 10.103; it has one now, and `content_gate` stops a release whose version has no entry on top.
- "Corbieres" without the accent was reported tenth in search. The live files put Corbières first, with and without the accent, so the fault was not reproduced. `content_gate` now types every hand-checked region name with and without accents and hyphens and expects it first.
- Next: T3-3 (Somontano, Campo de Borja, Jumilla, Yecla, Bullas, Utiel-Requena, Manchuela, Almansa, La Mancha).

## Tier 3-1: Loire, Rhône and Languedoc (23 Dec, ta-v10-103)

- Nine regions, no grapes, done in two chunks with a gate run and commit each: Vouvray, Pouilly-Fumé (in place of Sancerre, already done), Crozes-Hermitage, Saint-Joseph; Gigondas, Vacqueyras, Picpoul de Pinet, Minervois, Corbières.
- `pipeline/src/t3_france.py` holds history, land, rules, wines and search names. Run it after `t2_west.py` and before `build_curated.py`.
- All nine map points were compared with the outlines and villages of the official parcels; none is misplaced.
- Vouvray: the list of banned vine clones had run into the grape names. Minervois: Macabeu is now linked to its grape. Gigondas: white wine (approved 2022, first vintage 2023) is added, with Decanter as the source.
- The rule books in the EU register date from 2011. It holds none for Crozes-Hermitage, Picpoul de Pinet and Minervois, so those pages rest on the INAO product pages. Newer EU texts (Crozes and Minervois 2021, Corbières 2020, Picpoul 2017) could not be opened.
- Sources disagree, and the pages say so or keep to one named source: the serving temperature of Gigondas; how long dry Vouvray keeps; the date of the Vacqueyras decree (9 or 15 August 1990, both in the rule book). The share of white Vacqueyras is 3% in the rule book and 4% at INAO; the page gives only the red share.
- Gap shown as such: decanting for Picpoul de Pinet. Some serving advice comes from single producers or a wine shop and is named as such.
- Next: T3-2 (Roero, Valtellina, Lugana, Verdicchio dei Castelli di Jesi, Orvieto, Frascati, Taurasi, Salice Salentino, Cannonau di Sardegna).

## Two older faults (23 Dec, ta-v10-102)

- Valdeorras stood in Alicante. The Candiago table (`PDO_EU_id.csv`) has Alicante's municipality list in the Valdeorras row; no other Spanish area shared its list this way. `pipeline/src/fix_valdeorras_location.py` now places it at the centre of the eight municipalities named in the October 2024 single document. `add_es_us_au.py` uses the same position in a rebuild.
- Its satellite view was remade there with `pipeline/src/bake_sat_light.py` (numpy and Pillow only; same recipe as `bake_sat.py`). This one view is served by the main site. The third site still holds the old picture, which nothing points to; the next `deploy_tiles.sh` run drops it.
- The “3D study” label is centred on phones (`look.css`: the Expert rule changed the button to flex without centring).
- The content gate checks both.

## Tier 2-5: Portugal, Spain, Austria, Germany, Burgundy (22 Dec, ta-v10-101)

- Nine regions, no grapes, done in two chunks with a gate run and commit each: Bairrada, Lisboa, Alicante, Calatayud; Kremstal, Südsteiermark, Mittelrhein, Hessische Bergstraße, Aloxe-Corton.
- `pipeline/src/t2_west.py` holds history, land, rules, law and search names. Run it before `build_curated.py`.
- It also repairs main grapes: the German documents number their grapes (“03 Blauer Spätburgunder”), so four names per region had not been matched. The old EU text for Südsteiermark names only Grüner Veltliner; the page shows the five leading grapes of the regional wine body and says why. Riesling was missing for Kremstal.
- Gaps shown as such: the sound of Bairrada, Alicante and Kremstal; decanting for Lisboa; keeping years for the reds of Lisboa and for the Hessische Bergstraße; a founding year for Mittelrhein. The text of the current Kremstal decree could not be read, so its rules come from the EU document and wein.plus.
- Some serving advice comes from single producers and is named as such. The rest is a labelled general guide.
- Older faults seen (both fixed in ta-v10-102): `es-valdeorras` has Alicante’s map point; on a narrow phone in Expert the “3D study” label sits off centre in the map toolbar.
- Tier 2 is complete. Next, by date: Toro on or after 30 Dec 2026; Conneaut and Mendocino on or after 6 Jan 2027.

## Tier 2-4: Switzerland to Luxembourg (22 Dec, ta-v10-100)

- Eight regions, no grapes, done in three chunks with a gate run and commit each: Valais, Lavaux, Luxembourg Moselle; Goriška Brda (Slovenia), Moravia (Czechia), Small Carpathians (Slovakia); Commandaria (Cyprus), Thracian Lowlands (Bulgaria).
- `pipeline/src/t2_central.py` holds history, land, rules, law and search names. Run it before `build_curated.py`.
- The owner named Valais and Lavaux. The one region per other country was the builder's choice.
- Gaps shown as such: the sound of Lavaux, Brda, Malokarpatská, Commandaria and Trakiyska nizina; keeping times for the Small Carpathians; decanting for Lavaux and Commandaria; the founding year for Brda, Moravia, the Small Carpathians and Luxembourg; planted shares for the Small Carpathians.
- The Czech and Slovak official documents have no land text, so land comes from tourism bodies and the page names them.
- Some serving advice comes from single producers, importers or trade magazines, and is named as such. The rest is a labelled general guide.
- Next: T2-5 (Bairrada, Lisboa, Alicante, Calatayud, Kremstal, Südsteiermark, Mittelrhein, Hessische Bergstraße, Aloxe-Corton).

## Tier 2-3: Australia, New Zealand, South Africa (22 Dec, ta-v10-99)

- Nine regions, no grapes: McLaren Vale, Yarra Valley, Clare Valley, Coonawarra, Tasmania, Hawke’s Bay, Martinborough, Paarl, Constantia.
- `pipeline/src/t2_south.py` holds history, land, rules, law and search names. Run it before `build_curated.py`.
- Main sources: the Wine Australia regional guides, the Australian and New Zealand GI registers, the New Zealand wine textbook, Wines of South Africa.
- Gaps shown as such: the sound of Yarra, Coonawarra, Hawke’s Bay, Martinborough and Constantia; food for Paarl. Paarl has a taste note for one wine only, and the page says so.
- Sources disagree, and the page says so: the most planted grape in Wairarapa (New Zealand Winegrowers: Pinot Noir; Decanter: Sauvignon Blanc).
- Decanting is mostly a labelled general guide by grape.
- Next: T2-4 (Valais, Lavaux, and one region each for Slovenia, Cyprus, Czechia, Slovakia, Bulgaria, Luxembourg).

## Tier 2-2: nine grapes (22 Dec, ta-v10-98)

- Scope as the owner corrected it: nine pages per step. This step has grapes only, no regions.
- The guides are the last three `G.update` blocks in `build_grape_guides.py`. `t2_grapes.py` adds well-known second names to the search index; run it after `batch16_americas.py`.
- The map toolbar (“Layers” and “3D study”) is out of Beginner. The 3D button is taken out of the page there, not only hidden (`placeStudyPill` in `main.js`, one rule in `look.css`). The content gate checks both.
- Serving advice is mostly from Wine Folly; German Wine Institute for Portugieser, a South Tyrol guide for Müller-Thurgau, Guide Hachette for Alsace Muscat (which often holds Muscat Ottonel).
- Gaps shown as such: the sound of Portugieser; “Ottonel” (only “Muscat” has a source); parents of Trebbiano, Petit Verdot, Marsanne and Roussanne are not known.
- Sources disagree, and the pages say so: Müller-Thurgau 1882 or 1883; Muscat Ottonel 1839 or 1852, and its second parent.
- Next: T2-3 (McLaren Vale, Yarra Valley, Clare Valley, Coonawarra, Tasmania, Hawke’s Bay, Martinborough, Paarl, Constantia).

## Tier 2-1: gap fills (22 Dec, ta-v10-97)

- `pipeline/src/t2_gaps.py` holds the fills; `build_curated.py` applies them last. A fill may only go where a row was empty, or the build stops.
- Scope: the 130 full region pages. 257 empty rows at the start; 59 filled for the region, 159 filled with a labelled general guide, 39 left open.
- General guides by grape come from the “How to serve” cards of Wine Folly. They are always marked `general` and say “not a rule of the region”. The content gate checks this.
- A producer's advice is worded as that producer's advice, never as a rule of the region.
- Still open: decanting 8, keeping 12, pronunciation 14, food 5. Glass and temperature are complete.
- Service worker: on each visit `sw.js` reads `version.json`; if a newer release is out, the code of that visit comes from the network. An open page shows a bar with Reload (`main.js`), and reloads by itself only in its first 30 seconds, before the reader has touched it.
- `#/r/jp-yamanashi` is the public address of `jp-shan-li` (`plainId` and `storedId` in `util.js`). Old links still work.

## Batch 16: rest of the Americas (22 Dec, ta-v10-96)

- `pipeline/src/batch16_americas.py` holds the facts. Run it after `batch15_france_italy.py`.
- Serra Gaúcha is a new page (`br-serra-gaucha`). The region is not a protected name; six smaller areas inside it are. The page says so and sits on a point at Bento Gonçalves, without an outline.
- Substitutions, as the owner named them: Vale dos Vinhedos, Tannat and Torrontés were done already, so Campanha Gaúcha, Ancellotta and Pedro Giménez took their place.
  The owner's list had eight grapes; Cereza was added as the ninth. Tintorera is the page Alicante Bouschet.
- `build_curated.py` now stops when a page uses a food tag the filter does not know.
- Planted areas from the INV are written as hectares in the label, not as a share, because the share column means the part of the region's own vineyard.
- Gaps shown as “Not available”: food for Patagonia, Serra Gaúcha and Campanha Gaúcha; decanting for all nine areas; the sound of Biobío and Ancellotta; serving for Criolla Grande, Pedro Giménez, Moscatel Rosado, Isabella and Goethe; food for Criolla Grande and Isabella.

## Batch 15: France and Italy (22 Dec, ta-v10-95)

- `pipeline/src/batch15_france_italy.py` holds the facts; the original passages for the French areas are in `batch15_originals.json`. Run it after `batch14_asia.py`.
- `roles` replaces the grape roles of a French area by a clean reading of the rule book; `list` replaces the list of wine types.
- Substitutions, as the owner named them: Cabernet Franc, Malbec, Mourvèdre and Vermentino were done already, so Grolleau, Tannat, Carignan and Clairette took their place.
  Primitivo (with its Zinfandel note) was done in batch 9: Nero di Troia took its place.
- `batch8_portugal_greece.py` apply() no longer drops the irrigation and base-yield lines. Restored on Conca de Barberà, Montsant, Rueda, Cerasuolo di Vittoria, Cotnari and Dealu Mare.
- Umbria and Puglia (IGT) rest on the EU single documents: the Italian rule books could not be opened. The year 1995 comes from Italian Wine Central.
- Gaps shown as “Not available”: glass and decanting for most areas, keeping time for the three Italian ones, serving for red Abruzzo, producers, and the sound of Negroamaro, Susumaniello and Nero di Troia.

## Batch 14: Asia (22 Dec, ta-v10-94)

- `pipeline/src/batch14_asia.py` holds the facts and three new helpers: `latin` (plain names first), `new_grape` (a page for a grape from the vine catalogue) and `link_grapes`.
  Run it after `batch13_england_canada.py`. `add_india.py` runs last and needs the Natural Earth file; it was run once.
- Substitutions: Shandong (Yantai) was done already: Huanren took its place. Vidal and Cabernet Gernischt (Carménère) were done already, and Shine Muscat has no wine source: Kerner,
  Beichun (as asked) and Welschriesling (the “Italian Riesling” of China) complete the nine.
- New status `none_found` (“No protected name found”) for areas where the checked sources show no protected name, but where we cannot say that no rules exist: Xinjiang and Karnataka.
- New pages have one approximate point (GeoNames), no outline and no satellite tile. Ningxia now has a point on the map too.
- The English text of the Helan Mountain rules gives two different ageing times for red wine; the page says so.
- Gaps shown as “Not available”: serving for most areas, food for Xinjiang, taste, serving and food for Beichun, and several pronunciations.

## Batch 13: England and Canada (22 Dec, ta-v10-93)

- `pipeline/src/batch13_england_canada.py` holds the facts, and the helper that adds a page for an area without one (`new_area`). Run it after `batch12_east.py`,
  then `build_curated.py`, `build_grape_guides.py` and `build_planted.py`.
- Substitutions: Okanagan was done already (Prince Edward County took its place). Simcoe is only an emerging area without a name of its own in the VQA rules: Lake Erie North Shore was done instead.
  Vancouver Island was added as the ninth region. The Geisenheim 318 grown in Canada has no record in the atlas or in the vine catalogue searches: Solaris was done instead.
- New pages have one approximate point (GeoNames), no outline and no satellite tile.
- British Columbia changed the share of local grapes for a named area from 95% to 85% in July 2025 (B.C. Reg. 118/2025). Many web pages still give the old figure.
- Gaps shown as “Not available”: serving for the Canadian regions and most of the nine grapes, food for Hampshire and Fraser Valley, and the pronunciation of four grapes.

## Batch 12: East Europe, Georgia and Lebanon (22 Dec, ta-v10-92)

- `pipeline/src/batch12_east.py` holds the facts, wine lists, tasting words, ageing steps and search names. Run it after `batch11_spain_italy.py`,
  then `build_curated.py`, `build_grape_guides.py` and `build_planted.py`.
- Kartli is shown on the Atenuri page. Obaideh has no record in the vine catalogue: it is explained on the Bekaa page, and Chinuri takes its place as a grape guide.
- Bikavér and Csillag have had rule books of their own since 2023. They stay on the Eger page.
- Sources that differ: 24 or 6 months in wood for dry Szamorodni from Tokaj. Both are shown.
- Gaps shown as “Not available”: serving and food for Bekaa, a founding year for Dealu Mare and Cotnari, producers in Romania,
  decanting for most regions, and several pronunciations.

## Batch 11: Spain and Italy 2 (22 Dec, ta-v10-91)

- `pipeline/src/batch11_spain_italy.py` holds the facts, wine lists, tasting words, ageing steps and search names. Run it after `batch10_south.py`,
  then `build_curated.py`, `build_grape_guides.py` and `build_planted.py`.
- Txakoli = Getariako Txakolina; Caíño = Caíño Tinto (VIVC 1564, Borraçal); Hondarrabi Zuri = Courbu Blanc (VIVC 3211).
- Montefalco follows the 2023 rule book: the white is led by Trebbiano Spoletino, no longer by Grechetto.
- Sources that differ: Valdeorras gives 1945 on its website and 1957 in its rule book. Both are shown.
- Gaps shown as “Not available”: serving and food for Frappato and Caíño Tinto, food for Cerasuolo di Vittoria, decanting for all nine regions,
  and some pronunciations. The website of the Cerasuolo consortium answered with an error.

## Batch 10: Southern Hemisphere (22 Dec, ta-v10-90)

- `pipeline/src/batch10_south.py` holds history, land summary, label rules, Salta’s producers, search names and the corrections from the review of v89.
  Run it after `batch9_usa.py`, then `build_curated.py`, `build_grape_guides.py` and `build_planted.py`.
- Label law: Chile 75% (Decreto 464), Argentina 85% (INV Resolución 37/2025), South Africa 100% area and 85% grape or vintage, Australia and New Zealand 85%.
- Honest gaps: no taste for País, no taste or food for the Uco Valley, no food for Swartland or Margaret River, few serving temperatures, no
  sourced founding date for the Chilean areas, and no demarcation date for Swartland.
- Argentine Bonarda is the record `corbeau` (VIVC 2826). The bare name “Bonarda” opens it; “Bonarda Piemontese” opens the Italian grape.
- `countryCase` in `app/util.js` writes VIVC’s capital country names. A grape guide may now say why its taste is missing (`taste.na`).

## Batch 9: United States (22 Dec, ta-v10-89)

- `pipeline/src/batch9_usa.py` holds the history, land summary, label rules, start dates, producers (Texas Hill Country, Monticello, Long Island)
  and search names. Run it after any rebuild of the US region records or of `data/web/search.json`, then `build_curated.py`,
  `build_grape_guides.py` and `build_planted.py`.
- AVA start dates come from the “effective” line of each Federal Register ruling. The UC Davis dates were publication, approval or amendment
  dates for 7 of these 9 areas; the other US AVAs have not been checked yet and may have the same fault.
- An AVA sets only a boundary: no grape list, yield or ageing rule exists. The Expert rules are the label rules of 27 CFR 4.23 and 4.25–4.27.
- There is no Sonoma County record (the county is not an AVA), so a search for “Sonoma” opens Sonoma Valley.
- `a` in a grape’s search.json entry is a well-known second name (Zinfandel, Petite Sirah, Norton) and counts as its own name.
- virginiawine.org, willamettewines.com, sonomavalley.com, discovercaliforniawines.com and several others refuse automated reading; other official
  pages were used. No archive copies.
- Open gaps, shown on the pages: no typical taste for Paso Robles, Walla Walla or Monticello; no dishes for Sonoma, Paso Robles, Columbia Valley,
  Texas Hill Country, Monticello or Long Island; no decanting advice; no producer ranking; no sound guide for Sonoma, Paso Robles, Finger Lakes,
  Petite Sirah, Traminette or Blanc du Bois; no serving temperature for Petite Sirah, Cayuga White or Blanc du Bois; no parents in VIVC for
  Zinfandel or Blanc du Bois; State wine laws (Oregon, Washington, New York, Texas, Virginia) not loaded.

## Batch 8: Portugal and Greece (22 Dec, ta-v10-88)

- `pipeline/src/batch8_portugal_greece.py` holds the region, wine and `data/somm` edits for Douro, Dão, Vinho Verde, Alentejo, Madeira,
  Santorini, Nemea, Naoussa and Crete, and the English search names of Naoussa and Crete. Run it after any rebuild of those records, then
  `build_curated.py`, `build_grape_guides.py` and `build_planted.py`.
- Portuguese rules come from the IVV rule books (Douro also from IVDP), Greek ones from the EU technical files. Portuguese areas are IVV 2025.
- The Madeira PDF turned “≤” and “≥” into “£” and “³”; the script puts the signs back.
- minagric.gr, vinhosdoalentejo.pt, vinhomadeira.com, nemeanwineland.com and clubeviticultura.pt refuse or do not answer automated
  reading, so other official pages were used.
- Open gaps, shown on the pages: no founding year for Alentejo or Madeira; no governing body for the four Greek areas; no serving temperature
  for Madeira or for most of the grapes; no sound guide for Arinto; no dish named for Nemea or for red Crete; no decanting advice; no
  producer ranking; no maximum yield printed for Crete; five Cretan grape names not in VIVC; VIVC gives no or only one parent for most of the grapes.

## Batch 7: Germany and Austria (22 Dec, ta-v10-87)

- `pipeline/src/batch7_germany_austria.py` holds the region, wine and `data/somm` edits for Rheingau, Pfalz, Nahe, Franken, Baden, Ahr,
  Wachau, Kamptal and Burgenland. Run it after any rebuild of those records, then `build_curated.py`, `build_grape_guides.py` and
  `build_planted.py`. Mosel and Riesling were done earlier and are untouched.
- German rules come from the specifications published by the BLE, Austrian ones from the DAC decrees in RIS. For Kamptal the EU
  register still shows the older document (two grapes); the page follows the decree of 2024 and says so.
- austrianwine.com and oesterreichwein.at refuse automated reading, so Austria rests on RIS, Statistik Austria, the agriculture
  ministry, Vinea Wachau, Weinkultur Kamptal and Wein Burgenland.
- Open gaps, shown on the pages: no founding year for Franken, Baden or Burgenland; no keeping time for Franken, Baden or Ahr; no decanting advice for these areas; no IPA for Kamptal;
  Austrian serving advice is the German Wine Institute's general guide by wine type; VIVC gives only one parent for Grüner Veltliner.
- `app/search.js`: an exact grape synonym ranks before a longer one that contains it (Trollinger).

## Catch-up after Batch 6 (22 Dec, ta-v10-86)

- Muscadet: Sèvre et Maine, Coteaux de la Loire, Côtes de Grandlieu and the pages for Clisson, Gorges and Le Pallet follow the
  specifications approved on 26 November 2025. `pipeline/src/muscadet_subareas.py` holds the edits (region, wine and `data/somm`
  records and the two indexes); run it after `batch6_france.py` and after any `spec_sommelier.py` or `build_wines.py` rebuild.
  Sèvre et Maine now has seven complementary names; Château-Thébaud, Goulaine, Monnières–Saint-Fiacre and Mouzillon–Tillières
  are named on its page but have no boundary or page yet. The specification does not say when each name was first recognised.
  An order of 21 January 2026 on exceptional provisions for Côtes de Grandlieu could not be opened and is not used.
- Italy (Expert): consortia note in `GOVERNANCE` in `app/panel.js`. The decree is dated 17 November 2026; 3 December 2026 is its
  Gazette date. The text read gives no entry-into-force date, so none is shown.
- Grape pages: `try` picks in `grape_guides.json` were never rendered. They are now, in both views. The first 15 guides hold no
  picks, so Expert still says so there.
- `tests/somm_node.mjs` had failed since 10.70: it looked for the specification block as an h2 in both views, but the canonical
  template shows it as an h3 under "Legal rules and ageing", Expert only. It listed Austria, Belgium and Bulgaria because only
  the first 40 failures print; all 1,240 regions failed. No data was wrong. The test now checks the present layout and that
  Beginner does not show the block. `tests/wines_node.mjs` had the same fault and fix.
- Dated, not done early: Toro DO rules (in force 30 December 2026, with the Toro batch); Conneaut Creek AVA and the renaming of
  Mendocino Ridge to Mendocino Coast Ridge (6 January 2027).

## Batch 6: France, 9 regions and 9 grapes (22 Dec, ta-v10-85)

- Regions: Chablis, Sancerre, Alsace; Saint-Émilion, Pomerol, Châteauneuf-du-Pape; Beaujolais, Côtes du Rhône, Muscadet.
  Grapes: Viognier, Sémillon, Gamay; Pinot Gris, Gewürztraminer, Aligoté; Melon, Muscat Blanc à Petits Grains, Cinsaut.
- `pipeline/src/batch6_france.py` holds the edits to the region, wine, grape and `data/somm/fr-muscadet.json` records. Run it
  after any rebuild of those files (`spec_sommelier.py` would bring back the 2011 Muscadet text), then `build_curated.py`,
  `build_grape_guides.py` and `build_planted.py`.
- The EU register's copies of the French specifications are often old. Current ones used here: Saint-Émilion 2023 (the register
  files the Grand Cru text under plain Saint-Émilion), Beaujolais 2022, Muscadet 2025, Côtes du Rhône 27 November 2026.
- Honest gaps: Cinsaut food pairings, Côtes du Rhône keeping time, decanting for Beaujolais and Muscadet; DNA parents where
  VIVC records none (Viognier, Sémillon, Muscat, Cinsaut).
- The other Muscadet pages were brought to their 2025 specifications in ta-v10-86 (above).

## Tiles split over three sites (22 Dec, ta-v10-84)

- The main site was at 896 MB and the second at 934 MB of GitHub Pages' 1 GB limit (our guard: 950 MB). A third site,
  https://hadoush86.github.io/Terroir-Atlas-Tiles-2/ (repository hadoush86/Terroir-Atlas-Tiles-2), now takes 933 tiles
  (`pipeline/config/third_site_tiles.json`): the 573 flat satellite views and Argentina (70) from the second site, and
  Italy, France and Bulgaria (290) from the main site. Main keeps 248 tiles, the second site 560.
- `data/web/tile_sites.json` lists both tile sites (`remote_base`/`remote`, `third_base`/`third`). New tiles go to the second
  site unless they are added to `third_site_tiles.json`.
- 757 regions on tile-site tiles still showed the old note "OSM vineyard layer could not be fetched ... (to be refreshed)"; they now
  carry the wording the main-site tiles already had.
- Deploy order: `tools/deploy_tiles.sh third`, `tools/deploy_tiles.sh second` (first checks that every third-site tile
  answers), `tools/deploy_pages.sh`. The two tile deploys need all their tiles in `data/web/tiles`; those not in git can be
  copied from the `gh-pages` branches of the tile repositories.

## Map labels session (15 Dec): region names on the map, terrain-link fix (branch `claude/labels-terrain-fix`, not deployed)

- **ta-v9-10 (deployed 15 Dec):** region names on the map; broad official areas first. Nesting is by official delimited area (`pipeline/src/area_nesting.py`). Details in `tests/phase5_report.md` ("Region names on the map"). It was built on ta-v9-9, so the effects were kept; the wine styles (ta-v9-11) were merged on top of it afterwards.
- **Regression in ta-v9-10 and ta-v9-11:** 757 regions lost their 3D terrain link, because the data was rebuilt from a checkout without the second-site tiles. Fixed on the branch: `build_web.regions()` keeps links to tiles listed in `tile_sites.json`. **Ship this with the next release.**
- **Test suite:** grape page title expectation fixed; second-site tiles are fetched in tests. Three styling checks still fail (dark-theme contrast of the "Vineyards" chip and "Rose markers"; profile panel overlap), left for the redesign session.
- **Not done:** the French wine basins list (legifrance.gouv.fr is behind a Cloudflare bot challenge; faolex 403; franceagrimer 503).

## Second cloud session, part 5 (12 Dec, from about 17:40 UTC): grape pictures checked by eye

Hadoush asked (17:36 UTC): confirm every grape photo was gone through, delete any generic illustrations, and where no
real photo exists, a hand illustration close to the real grape's colour and shape is fine.

- **Every picture looked at.** All 534 picked pictures were looked at in Commons gallery previews (Special:ExpandTemplates
  with a `<gallery>`, which loads the thumbnails from Wikimedia). Log: `pipeline/raw/commons/grape_review_12dec.txt`
  (numbers index `grape_review_12dec_order.json`). Every picture shipped after the removals (replacements and new
  drawings) was looked at too.
- **Removed 52 pictures** (`pipeline/raw/commons/grape_images_rejected.json`, read by `grape_images.py`; a rejected file
  is passed over and the next candidate is tried): 45 were not the grapes (wine bottles and glasses, leaves only, vineyard
  signs and landscapes, a stamp, a map of Italy, a drying room); 2 used a name VIVC also gives another variety (the
  "Albillo" photo stays on Albillo Real, the "Muscat noir" plate on Muscat à petits grains noirs); 1 search hit was a
  different variety (Malvasia bianca di Candia on Malvasia bianca); 4 drawing matches were dropped (two too-common names,
  "Labrusca" and "King"; a white plate on pink Chasselas rose). The name search's rules now also drop "Malvasia" and
  titles about nebulae or the harvest.
- **Generic drawings deleted.** The five colour-only cluster drawings (`app/img/cluster-*.svg`) are gone. A grape with no
  picture of its own says "No freely licensed picture of X has been found yet." (guide and credits updated).
- **Hand drawings of the variety itself** (`pipeline/src/grape_drawings.py`): lists Commons' ampelography collections
  (Kreuzer, Felloni, Viala & Vermorel, USDA Pomological Watercolor collection, botanical illustrations; 861 files) and
  keeps a drawing only when its title, or for the USDA watercolours its description ("Image of the X variety of
  grapes"), names exactly one grape (name or a VIVC synonym no other grape has). 13 grapes gained one; each was checked
  against VIVC's berry colour. Commons' collections mostly hold well-known varieties that already had a picture.
- **No generated drawings.** Shape descriptors (OIV bunch and berry shape) are not available for these varieties here
  (VIVC passports give berry colour only), so a generated picture would be colour-only, the same as the generic one.
- **Counts (all 1,782 grapes, ta-v8-9):** 366 real photos; 142 illustrations of the named variety (hand-coloured plates,
  drawings, 1 painting); 1,274 without a picture (the page says so). Kinds fixed: Agawam (painting), Aligoté and
  Roussanne (Felloni drawings) count as illustrations.
- **Terrain fix:** the bake stopped on Copernicus squares that are not published because they are all ocean (Attica,
  Dodecanese, Zuid-Holland, Jylland, Dobrogea). `bake_tiles.py` now checks Copernicus' own tile lists (GLO-30 and
  GLO-90 `tileList.txt`, fetched when missing): a square absent from both lists is sea; any other absent square still
  stops the bake. Those tiles now build.
- **Colour drawings (Hadoush's decision, 18:17 UTC, ta-v8-10):** offered drawings in each grape's true berry colour with a
  standard bunch shape for the grapes without a picture, and he chose them ("Add colour drawings"). 1,224 grapes now
  show one of five drawings (`app/img/cluster-{blanc,noir,rouge,rose,gris}.svg`, made for this app, CC0) captioned
  "Illustration, not a photo: berry colour of X from VIVC …; standard bunch shape". VIVC gives no bunch or berry shape,
  so the shape is the same for all. The 50 grapes with no recorded colour keep the plain "no picture" line. Real photos
  (366) and drawings of the variety itself (142) still come first. Checked live on Abbuoto, Chardonnay Rose and Amos.
- **The 50 grapes with no colour (Hadoush, 18:23 UTC: "For these 50 grapes get the illustrated version once you update
  all the data and the specs"; ta-v8-11, about 19:30 UTC):** searched again for a berry colour before giving any a
  drawing. VIVC passport-data search of all 50 variety numbers, read in a browser on 12 Dec: the berry-colour column is
  empty for every one. Wikidata has no colour statement for any. Also checked: Hedrick, *The Grapes of New York* (1908;
  Amos is there but with no colour), the INRAE and Italian (Vitis Grinzane) collections for Gamay Teinturier
  Desbaillet-Garnier (only other Gamay teinturiers), Olmo's 1980 *California Agriculture* article for Olmo F 2-7 (not
  described). USDA GRIN's descriptor pages were down (test server only). No colour was guessed from a name ("Nero",
  "Teinturier") or from a species description (Riparia South Haven), so **none of the 50 gets a drawing**. Each of the
  50 now carries `berry_colour_search` (schema updated) listing where we looked, and the app says so under the "no
  picture" line. Data update from the same VIVC read: New York 10805 utilization is now "wine grape, table grape". VIVC
  lists the parents of most of these 50, but none is confirmed by DNA, and the app's parents line means DNA-confirmed,
  so they stay under "Pedigree as given". Script: `pipeline/src/colour_check_12dec.py`. The 50: Fresno x16,
  Arkansas x7, Elmer Swenson x5, Florida x4, New York x3, California x2, Seibel x2, and Amos, Nero Cappuccio, Dunstan
  210, Freiburg 147-66, Gamay Teinturier Desbaillet-Garnier, Ganzin 4, Geisenheim 6494 (the cross number behind Rondo),
  Herbemont d'Aurelles 1, Minnesota 1234, Olmo F 2-7, Riparia South Haven. Checked live on New York 10805.
- **Left over:** branch `grape-review` on GitHub (a temporary review page) could not be deleted from here; it can be
  deleted. The per-variety name search (`grape_image_search.py --name-search`) was at 530 of 1,369 grapes; new hits go
  through the same rules, and any new pick should be looked at before it ships.

## Second cloud session, part 4 (12 Dec, from about 12:50 UTC)

- **Renamed:** Hadoush renamed the repositories on 12 Dec: `hadoush86/Holo-Atlas` is now `hadoush86/Terroir-Atlas`
  (app at https://hadoush86.github.io/Terroir-Atlas/) and `Holo-Atlas-Tiles` is now `Terroir-Atlas-Tiles`. Set your
  remote: `git remote set-url origin https://github.com/hadoush86/Terroir-Atlas`. Scripts and the tile base URL use
  the new names (commit acbf71b).
- **Second Pages site for terrain (full quality, no downgrade):** `tools/tile_sites.py` splits tiles: the 559 in
  `pipeline/config/main_site_tiles.json` stay on the main site; every other baked tile goes to Terroir-Atlas-Tiles.
  The app picks the base per tile (`tileBase()` in `app/util.js`, list in `data/web/tile_sites.json`). Same origin
  (hadoush86.github.io), so no cross-origin issue and the service worker caches those tiles too. Deploy order:
  `tools/deploy_tiles.sh` first, then `tools/deploy_pages.sh`. Checked live: a new Chile tile's data loads from the
  second site in the app (ta-v8-6).
- **Portugal national tier:** DOC on all 30 Portuguese PDOs, from the IVV glossary ("DOC ou Denominação de Origem
  Controlada", DL 212/2004 art. 8 a)), www.ivv.gov.pt/glossario/, accessed 2026-12-12 (`pipeline/src/pt_tiers.py`,
  pages in `pipeline/raw/ivv/`, commit be9a9cc). PGIs left as they were.
- **Translations: done.** The remaining 837 single documents were translated offline with Argos (run with
  `ARGOS_CHUNK_TYPE=MINISBD`, because Argos's default sentence splitter, stanza, downloads from huggingface.co, which
  this workspace can't reach) and applied: 1,416 regions now show official texts (commit 860cab7, live in ta-v8-7).
- **Chianti Classico (Hadoush's decision):** the outline is now the union of the 8 municipalities that the Chianti
  Classico single document itself names (4 wholly, the others partly inside; legal zone 71,800 ha), copied from the
  Vin Santo del Chianti Classico record of the same dataset. The page says which communes are only partly inside.
  The oversized tile `it-chianti-classico` (161 km) was removed; its terrain, soil and climate figures are now
  computed on tile `t-it-0161` (`reuse_tiles.add_members`). Reproducible via `pipeline/src/boundary_overrides.py`
  (runs after `build_boundaries.py` in `pipeline/build_data.sh`). Live in ta-v8-7, checked on the page.
- **Grape photos:** Commons rate-limits this network to a few searches a minute, so a search per grape (1,386 without
  a photo) would take about two days. `pipeline/src/grape_image_search.py` reads each variety's own Commons category
  instead (Wikidata P373 categories, and categories under Commons' grape-variety parents). `grape_images.py` uses a
  category file only when its title names the variety, says it shows grapes, names no other variety and is not a
  drawing or book page; two ambiguous ones were left out by hand (Malvasia, Terret). Result: 12 drawings replaced by
  photos and 3 new photos (534 grapes with a picture, 411 photos). The per-variety name search keeps running with
  `--name-search` (it saves as it goes).
- **Terrain:** up to 8 bake workers (they mostly wait on downloads). New tiles are deployed to Terroir-Atlas-Tiles.
  Tiles built this session are not committed to git (they live on the tiles site and in the workspace); the
  main-site tiles stay in git as before.
- **Hosts this session:** reachable: argos-net.com, commons.wikimedia.org, www.wikidata.org, query.wikidata.org,
  ec.europa.eu, earth-search, Copernicus DEM and Sentinel S3, SoilGrids, TerraClimate, www.ivv.gov.pt,
  www.masaf.gov.it, www.gazzettaufficiale.it. Refused: upload.wikimedia.org, huggingface.co, overpass-api.de,
  assets.science.nasa.gov, playwright downloads (so the browser tests could not run here).

## Start here (for the Claude Code session, Monday 15 Dec)

Three cloud sessions worked on 12 Dec. The repository is now **hadoush86/Terroir-Atlas** (renamed from Holo-Atlas):
`git remote set-url origin https://github.com/hadoush86/Terroir-Atlas`, pull `feature/phase5-app`, then:

1. **Translations of official texts: done.** All 1,424 single documents are translated (cache committed in
   `pipeline/raw/specs_en/`); 1,416 regions show official texts. Croatian has no Argos model, so the 16 Croatian
   regions show the original text. When re-running `official_texts.py translate`, set `ARGOS_CHUNK_TYPE=MINISBD`
   if huggingface.co is not reachable.
2. **Grape pictures:** every picture was checked by eye on 12 Dec (part 5 above). 1,782 grapes: 366 real photos,
   142 illustrations of the named variety, 1,224 with a drawing in the variety's berry colour (standard
   bunch shape, captioned as an illustration; Hadoush's choice), 50 with no picture (no source gives their colour; where we looked is recorded per grape and shown in the app).
   Wrong pictures are listed in `pipeline/raw/commons/grape_images_rejected.json`. `grape_image_search.py
   --name-search` (slow on a rate-limited network; it saves as it goes) and `grape_drawings.py` feed
   `grape_images.py`; look at any new pick before shipping it.
3. **Terrain:** 983 of 1,025 tiles built and deployed at about 19:25 UTC on 12 Dec (main site 558, second site 425 =
   about 495 MB of its 950 MB), all at full quality with the same settings as
   before; 4 workers were still running in the cloud workspace. Whatever is built when that workspace stops is deployed.
   New tiles go to the second site (Terroir-Atlas-Tiles) automatically: run `tools/deploy_tiles.sh`, then
   `tools/deploy_pages.sh`. To continue: `bake_tiles.py --shard 0/1 --skip-vineyards --skip-tile cl-region-austral
   --worker N` with several workers (they wait on downloads, so 8 workers ran on 4 CPUs). `cl-region-austral` is
   still too large to bake in one go. The worker for tiles of 350 km and more was stopped by the workspace's memory limit on
   `ar-rio-negro` (780 km, over 12 GB); run the biggest tiles one at a time, with no other bake running.
4. **OSM vineyard layer** for tiles baked without it: `bake_tiles.py --refresh-vineyards` (needs overpass-api.de,
   which the cloud workspace could not reach on 12 Dec). It refreshes every tile whose meta has a `vineyards.error`,
   including the regions added to built tiles (they say so in `added_members`).
5. **Browser tests** (`tests/phase5.mjs`, `tests/smoke.mjs`, `tests/nogl.mjs`) still need Chromium (its download
   hosts were refused in the cloud workspace); run them on Monday. Also `node tests/version.mjs` and
   `.venv/bin/python tests/tile_codec_test.py`.
6. **Italian irrigation wording** still needs the MASAF disciplinari (7z archives; no 7z tool in the cloud workspace).

Decisions Hadoush made on 12 Dec:
- **Chianti Classico outline:** use the 8-commune outline (done in ta-v8-7, `pipeline/config/boundary_overrides.json`).
- **Second free GitHub Pages site** for the extra terrain tiles at full quality (done: Terroir-Atlas-Tiles).
- **Rename** both repositories to Terroir-Atlas and Terroir-Atlas-Tiles (done by Hadoush).

Still open: **Three.js trimming** needs an approved install of esbuild (npm) in the workspace that does it.

## Second cloud session, part 3 (12 Dec, about 11:15 to 12:40 UTC)

Live version now **`ta-v8-5`** (deployed about 12:35 UTC; checked live: service worker version, `countries.q.json`,
`grape_images/a.json`, and the Saint-Émilion Grand Cru page showing its grape roles and 46/55 hl/ha yields).
Commits on `feature/phase5-app`, in order: d9fb4cb, d8be12f, 5b8fb0a, 73c8fa6, f623a89, 182e34b, e3b2b51.

### Terrain: stopped for this session (d9fb4cb)

- Final count: **559 tiles, 2,165 of 3,140 regions with 3D terrain** (2,005 before 12 Dec). `data/web` is 585 MB;
  the deployed site is 781 MB, so about 120 MB (roughly 140 tiles at 0.85 MB) is left under the 900 MB bake cap.
- The bake workers were stopped on purpose to leave room for the translations. The last worker was stuck on
  `cl-region-austral` (about 1,950 km long; it never finished); it was stopped and its partial tile deleted. That tile
  is too large for one bake and should be split or skipped by the next session.
- Waiting: **467 planned tiles for 490 regions**: GR 109, IT 91, AR 68, FR 67, CL 27, DE 26, NL 12, RO 9, PT 8,
  ZA 7, BR 6, MD 5, HU 5, CY 4, DK 4, SI 3, AT 2, BG 2, CZ 2, SK 1, plus 9 tiles for 32 broad PGI-type areas.
  Resume with the same command as in "Start here" step 3; it continues in plan order and stops at the cap.
- CHECK: the Quillón outline (`cl-quillon`, Itata) has a stray part near Santiago (lon −70.61 to −70.44,
  lat −33.57 to −33.49). Not changed; needs the official Decreto 464 description.

### Heavy first load, audit item 12 (d8be12f)

- Country outlines: `data/web/countries.q.json`, the same coordinates as `countries.geojson` stored as integer
  deltas (exact, because the outlines were already rounded to 3 decimals). 321 → 184 kB gzipped. Built by
  `countries_q()` in `pipeline/src/build_web.py`, decoded by `decodeCountries()` in `app/globe.js`, checked point by
  point by `tests/countries_q_test.mjs` (56,877 points, no difference).
- Grape pictures list split by first letter: `data/web/grape_images/<letter>.json` (25 files) written by
  `grape_images.py` (`split_manifest()`, or `--split-only`); a grape page loads only its letter
  (`grapeBucket()` in `app/panel.js`). `grape_images.json` stays as the full list for the pipeline.
- Service worker (`sw.js`): app code is fetched fresh at install; the first-view files (three.js, controls, icon,
  outlines, region list, globe image) are cached from the browser's own cache, so they are not downloaded twice.
- Already lazy before today: `search.json` loads only when the search box gets focus, `facets.json` only in Explore.
- **Not done: trimming three.js** (tree-shaking with esbuild). Installing esbuild with npm was refused in this
  workspace; it needs an approved install. three.module.min.js is the largest file on first load.

### Wine-expert review: French rules from the official cahiers des charges (5b8fb0a, 73c8fa6, f623a89, e3b2b51)

Source: every registered French wine PDO's cahier des charges, as attached to its eAmbrosia record (European
Commission, ec.europa.eu, accessed 12 Dec). `pipeline/src/fetch_fr_cahiers.py` downloads them (365 cahiers) into
`pipeline/raw/fr_cahiers/` (gitignored); `pipeline/src/fr_cahier_rules.py` reads them and writes the data;
`pipeline/build_data.sh` runs it before `rule_notes.py`. Schema fields added in `schema/region.schema.json`.

- **Yields (127 PDOs):** base (rendement) and ceiling (rendement butoir) per wine, in `styles.rules.yields` with
  `yields_source`. Example: Saint-Émilion Grand Cru 46 base, 55 ceiling (the reviewer was right that 55 is the
  ceiling); Pauillac 57/63; Chambertin 42/49. A yield is written only when the old figure (Candiago) is one of the
  parsed numbers; 7 PDOs disagree and were left as they were: Haut-Montravel, Roussette du Bugey, La Livinière,
  Boutenac, Bourgueil, Crémant du Jura, Estaing.
- **Grape roles (166 PDOs):** principal, complementary and accessory varieties per wine (`grapes.roles`), the
  French proportion rules in the expert view (`grapes.proportion_rules`), and permitted varieties the cahier does not
  name in a role listed as "role not read from this cahier". Example: Chambertin red, Pinot noir principal with
  Chardonnay, Pinot blanc and Pinot gris accessory.
- **Irrigation (188 PDOs):** "prohibited" or "may be authorised in dry years (art. D. 645-5)" (`irrigation_rule`).
  3 PDOs disagree with the old data and were left: Coteaux du Giennois, Floc de Gascogne, Muscat de Rivesaltes.
- **Safety checks:** eAmbrosia sometimes attaches another AOC's cahier (Saint-Émilion's record carries the
  Saint-Émilion Grand Cru cahier), so a cahier is used only when its own title names the region. Skipped for that
  reason: Cabernet de Saumur, Anjou Brissac, Pouilly-sur-Loire, Saint-Émilion, Cabernet d'Anjou, Rosé d'Anjou,
  Duché d'Uzès and all 51 Alsace grands crus (their cahier has no title name to check).
- Every value says which cahier version it comes from ("homologated by decree of …; later amendments may change
  these figures"), because the attached versions date mostly from 2011.
- Not parsed (data left as it was): Bordeaux and Sauternes (no matching sentence; Bordeaux keeps its rule note),
  Châteauneuf-du-Pape roles (flat list in its cahier; its yield 35/35 and D. 645-5 irrigation were read), Chablis
  and Champagne yields (irrigation prohibited was read).
- **Saint-Émilion Grand Cru (E6):** a rule note says it is an AOC of its own, separate from the Saint-Émilion
  classification, and that "grand cru classé" and "premier grand cru classé" (A and B) are reserved for estates in
  the official classification approved by joint ministerial order on INAO's proposal (cahier PDO-FR-A0993,
  decree 2011-1779). `pipeline/config/rule_notes.json`.
- Panel: a "Grape roles" list under the grape list, a "Yield" row with base and ceiling per wine, and each source
  document listed once.

### Review items still open

- E1/E2 already done earlier on 12 Dec: PDO labels (AOC/AOP), Burgundy premier cru climats, all 40 Chablis premier
  cru climats, "Les Petis Monts" (INAO's own spelling, kept with a note).
- E2: grand crus as a tier linked to their village; Corton lieux-dits.
- E3: Bordeaux VIFA caps and Bordeaux and Sauternes roles (their cahiers did not parse); Italian roles and
  percentages (Chianti Classico 80 % Sangiovese) need the MASAF disciplinari, which come as 7z archives that this
  workspace could not open (installing py7zr was refused). Italian irrigation wording waits on the same files.
- E4: Tokaj yields by wine type; Alsace grand cru yields and roles.
- E5: Chianti Classico outline: Hadoush's decision (see Open decisions).
- E6: Sauternes 1855 and Barsac; Port categories and grading; nesting Médoc, Haut-Médoc and Pauillac under Bordeaux.
- E7: Brazil (Vale dos Vinhedos rules); altitude for Mendoza and the other Argentine areas comes with their terrain
  tiles (68 Argentine tiles still waiting).
- E8: cool night index, dryness index and diurnal range need TerraClimate minimum and maximum temperatures fetched
  again (only the means are kept); class names for Jones and Huglin.
- Additions 6 to 12 and the map note on the USA, Spain, Australia and Israel: not started.

## Second cloud session, part 2 (12 Dec, about 09:40 to 11:15 (bakes continuing) UTC)

Hadoush's rule kept throughout: no invented data. Every new value cites its source, licence and access date on the
page (expert view); where a source could not be read, the data was left as it was and the gap is listed below.

### Data from official, openly licensed sources (all live in `ta-v8-3`)

| What | Regions | Source and licence | Files |
|---|---|---|---|
| Georgia: wine types, sugar, per-variety yields, wine per tonne, minimum alcohol, method | 33 | National Wine Agency specifications (English; Georgian for Obcha, Lechkhumi, Racha, Sazanos Otskhanuri); UK GI register copy (DEFRA, OGL v3.0) cited for the 18 wines it lists | `data/regions/ge-*.json`, `app/panel.js` (commit 3d569f8) |
| France: Burgundy and Chablis premier cru climats read "Premier cru climat", the 7 Chablis Grand Cru climats "Grand cru climat" (legal level DGC kept); Chablis premier cru lists all 40 climats; "Les Petis Monts" checked (INAO's spelling, kept with a note) | 668 + 7 | INAO product register, www.inao.gouv.fr, Licence Ouverte / etalab-2.0 | `data/regions/fr-*.json`, `app/panel.js` (22f3347) |
| Italy: national tier DOCG or DOC | all 411 DOPs (79 DOCG) | MASAF "Elenco alfabetico dei vini DOP italiani", www.masaf.gov.it, texts CC BY 3.0 IT / 4.0 per the site's legal notes | `pipeline/src/it_tiers.py`, `pipeline/raw/masaf/elenco_vini_dop.*` (06c6dee) |
| Austria: DAC areas | 18 | RIS, the DAC regulations in force (www.ris.bka.gv.at); official texts are free of copyright under § 7 UrhG | `pipeline/src/at_dac.py`, `pipeline/raw/ris/dac_in_force_2026-12-12.json` (f4187fb) |
| Chile: label terms Andes / Entre Cordilleras / Costa | 82 | Decreto 464 art. 5 bis, consolidated text (BCN, 14 Jul 2026) | `pipeline/src/cl_terms.py` (15641d1) |
| Chile: creation years | 103 | Decreto 464: an amending decree's year no longer shows as the creation year; unsourced years use the schema's unknown form | `pipeline/src/cl_decreto464.py` (6bfec0e, 5600e8d) |
| Bordeaux: vine density and yields with their conditions | 1 | EU single document PDO-FR-A0821-AM01 (eAmbrosia, Ares(2013)3756484): 4,000 vines/ha for vines planted from 1 Aug 2008 (3,300 allowed with rows up to 3 m); yields white 67 (ceiling 77), rosé 62 (72), red 60 (68, or 64 below 4,000 vines/ha) hl/ha | `pipeline/config/rule_notes.json`, `pipeline/src/rule_notes.py`, `pipeline/raw/sd_check/` (265fa61) |
| Mosel must weights | 1 | Single document, section 5.1.2: Kabinett 73 °Oe for every variety except Elbling (70), Spätlese 80, Auslese 88 for Riesling. Data already matched; the label now says which varieties the 73 covers | (6bfec0e) |
| Bannockburn (Köppen) | 83 regions get the note | Shows when a Köppen D type is C under Köppen's original −3 °C rule (Bannockburn: July mean −0.2 °C). Data unchanged | `app/panel.js` `koppenBorder` (0b59abf) |

The panel shows the national tier first when it has a source (`national_tier_source`), e.g. "DOCG (EU PDO)", and
Chile's label term under the classification (`classification.label_term`, added to `schema/region.schema.json`).
`pipeline/build_data.sh` runs the new steps after `fr_tiers`: `it_tiers.py`, `at_dac.py`, `cl_terms.py`, and
`rule_notes.py` before `apply_content`. All region files validate against the schema (0 errors).

### CHECK items still unverified

- **Italian irrigation wording:** the MASAF disciplinari come as 7z archives (downloaded to `/tmp`, not kept); the
  workspace had no 7z tool and installing `py7zr` was not allowed. Data left as it was.
- **Portugal national tiers (IVV):** www.ivv.gov.pt answered 404 on its home page; not checked. All 30 Portuguese PDOs
  are most likely DOC, but that is not written into the data.
- **EUR-Lex** (sweetness terms, yields, Official Journal single documents): every scripted request got a robot
  check, so it was not used. The eAmbrosia API on ec.europa.eu was used instead where it had the document.
- **INAO open data on data.gouv.fr** (French tiers, commune lists): the connection was reset every time. French
  tiers came from www.inao.gouv.fr instead (above); commune-list checks of municipal outlines not done.
- **Bordeaux amendments of 2021, 2022 and 2026** in the Official Journal could not be read (EUR-Lex); amendments AM05
  and AM09 on eAmbrosia did not change the single document.
- **Méditerranée IGP outline:** its boundary in the data is an approximation that covers Corsica only (tier
  "approx"); the real IGP is much larger. It now shows on the Corsica tile because of that outline. Worth replacing.
- Grape roles with percentages (E3), Burgundy VIFA and accessory grapes: need the cahiers des charges (Légifrance
  answered 403).

### Terrain

**Smaller files, same data (Hadoush said yes, 12 Dec 10:17 UTC).** Every tile was re-encoded without changing a
single value:
- Heights: stored as the residual of the MED predictor (the one in JPEG-LS: left, up and up-left neighbours),
  zigzag-mapped, in lossless WebP (R = low byte, G = high byte). `meta.json` has `"height_predictor": "med"`; tiles
  without it keep the plain `R*256 + G` form, and the app reads both (`decodeHeights` in `app/util.js`). 5 to 11 %
  smaller on large tiles (Mosel 4,155 → 3,699 kB).
- Soil and vineyard layers: exact palette PNGs (35 to 40 % smaller).
- Checked: Python and the browser decoder give identical heights on Mosel, Champagne and an Italian tile (0
  mismatches in 7 million cells); `tests/tile_codec_test.py` covers it. Satellite images were not touched (AVIF gave
  no gain at the same quality).
- Code: `pipeline/src/tile_codec.py` (encoder, decoder, palette writer), `pipeline/src/repack_tiles.py` (re-encodes
  baked tiles in place, idempotent), `bake_tiles.py` and `build_web.py` write the new form directly.
- Total: 528 tiles re-encoded, heights + soil + vineyard files 300 → 271 MB; the deployed site is 743 MB with 528 tiles (it was about 719 MB with 483 tiles before).

**Reuse of built tiles.** `pipeline/src/reuse_tiles.py` adds a waiting region to a built tile when its whole outline
lies inside the tile, at least 1 km from the edge, and the tile's grid is at least as fine as its planned tile would
get (no loss of resolution). Its terrain, soil and climate figures are computed on that tile from the same sources
as a bake (TerraClimate, CHELSA in complex terrain, SoilGrids). The tile's OSM vineyard layer was drawn for its first
members only, so added regions say "vineyard layer to be refreshed" (`added_members` in `meta.json`).
Result: 21 regions on 16 built tiles (for example Steirerland on Steiermark, Terre Siciliane on Sicilia, Salento on Negroamaro di Terra d'Otranto, Benevento and Dugenta on an existing Campania tile, Maltese Islands, Península de Setúbal, English Regional, Welsh Regional); 18 planned tiles dropped (`pipeline/raw/reuse_assign.json`). The earlier estimate of ~150 regions counted regions without the resolution and edge rules; with them only
21 qualify. `build_web.py` now also maps regions to tiles from each tile's own member list.

**New tiles.** `plan_tiles.py --add-uncovered` made an incremental plan (keeps the 483 tiles, adds 561, appellations
first: GE, CH, CL, AR, ZA, BR, MD, IT, then broad PGI-type areas). `bake_tiles.py` gained `--max-site-mb` (stops at the
size cap) and `--skip-vineyards` (Overpass was unreachable, so tiles are baked without the OSM vineyard layer and
marked for `--refresh-vineyards`). Copernicus GLO-30's public release has no tiles on the Armenian and Azerbaijani
borders (N41 E044, N41 E045), which made three Georgian tiles read as sea level; `bake.py` now fills such gaps from
GLO-90 and `bake_tiles.py` refuses to bake a flat tile where the DEM has no data. The flat tiles were never committed.

Terrain status at 11:15 UTC: **528 tiles, 2,135 regions with 3D terrain** (live in ta-v8-3; 2,005 before today).
New today: 46 tiles (all of Georgia's waiting tiles, Switzerland, the first Chilean areas) plus the 21 reused regions.
Waiting: 494 planned tiles for 517 regions (GR 110, IT 96, AR 70, FR 67, CL 54, DE 26, NL 12, RO 9, PT 8, ZA 7, BR 7,
MD 5, HU 5, CY 4, DK 4, SI 3, AT 2, BG 2, CZ 2, SK 1). Room left under the 950 MB limit: about 200 MB, so roughly 230
more tiles at about 0.85 MB each; bakes stop at `--max-site-mb 900` to keep 50 MB for data growth (translations).
The rest (about 260 tiles, about 280 regions, mostly the broad PGI-type areas at the end of the plan) need the open
decision on a second GitHub Pages site. Bakes in this session continue in plan order; the "Terrain progress" line
at the end of this note says where they stopped.

Known duplicates: the Ticino DOC has three region records with the same outline (Bianco, Rosso, Rosato del Ticino)
and each got its own tile before reuse could catch it (about 2 MB). A later clean-up can keep one tile and list the
other two as members (`reuse_tiles.py` logic, same grid).

### Hosts in this cloud workspace (12 Dec)

Reachable: www.masaf.gov.it, www.ris.bka.gv.at, ec.europa.eu (eAmbrosia API), www.inao.gouv.fr,
www.gesetze-im-internet.de, copernicus-dem-30m / -90m S3, earth-search.aws.element84.com, files.isric.org,
thredds.northwestknowledge.net. Refused or not working: extranet.inao.gouv.fr, overpass-api.de (connection closes),
overpass.kumi.systems, www.data.gouv.fr (connection reset), eur-lex.europa.eu (robot check), www.legifrance.gouv.fr
(403), www.ivv.gov.pt (404), www.vivc.de. commons.wikimedia.org, www.wikidata.org, query.wikidata.org and argos-net.com
were allowed at 09:35 UTC and work only in sessions started after that, which is why translations and grape photos
are left for the next session (the earlier note that they are refused is out of date).

## First cloud session (12 Dec, to about 09:10 UTC): blocked list as written then

Much of this list was done later the same day; see the sections above.

The cloud workspace that did this round cannot reach the official EU register, the satellite and terrain services or
the national legal sites (the network refuses those hosts). So these were not done here:

1. **Translations of official texts.** The translation cache in the repo holds 587 of 1,424 single documents; all 587
   are now applied (586 regions carry official texts, up from 153). The other ~837 need
   `pipeline/src/fetch_specs.py` (eAmbrosia, `ec.europa.eu`) and then `official_texts.py translate` and `apply`.
   `pipeline/raw/specs/` is gitignored and was not in the repo, so the fetch has to run again.
2. **Terrain bakes.** `data/tiles_plan.json` has 483 tiles, all baked. 650 regions with a map point have no tile:
   GR 111, IT 103, CL 77, AR 70, FR 69, DE 26, CH 21, NL 12, PT 9, RO 9, BR 7, ZA 7, GE 6, HU 5, MD 5, CY 4, DK 4,
   AT 3, SI 3, BG 2, CZ 2, BE 2, GB 2, SK 1, MT 1. An incremental plan that keeps the 483 tiles and adds 561 new ones
   was drafted (not committed; it is a small change to `plan_tiles.py`: plan only regions not yet covered).
   Baking needs earth-search.aws.element84.com, registry.opendata.aws, files.isric.org, overpass-api.de and the
   TerraClimate/CHELSA hosts. **Size warning:** tiles are ~1 MB each; the site is 719 MB now, so ~561 more tiles would
   pass the 950 MB limit in `tools/deploy_pages.sh`. Decide first: lower tile resolution, host tiles elsewhere, or bake
   only the most important regions.
3. **CHECK items and official-source additions** (national tiers from MASAF/Weinverordnung/DAC/IVV/INAO, grape roles
   with percentages, rules with conditions, Burgundy premier crus, Chablis climats, Mosel must weights, Bordeaux
   density, Chile Decreto 464, Bannockburn Köppen, "Les Petis Monts"): none verified, data left as it was.
4. **Browser tests** (`tests/phase5.mjs`, `tests/smoke.mjs`, new `tests/nogl.mjs`) need Chromium, which could not be
   downloaded here. Only syntax checks and a Node render of 125 region pages, 3 grape pages and the filter ran.
   Run all three before the next deploy.

## Done

- **Pending work:** 587 cached translations applied; translation cleanup (doubled bullets, Genache, "allows him/his",
  repeated words; colour words kept). Rest blocked, see above.
- **Must-fix 1, no WebGL:** every globe/controls/renderer call guarded, sheets render before the globe moves, a 2D
  background with a note, pins list. Test `tests/nogl.mjs` (WebGL stubbed, 503 on a region file, Retry).
- **Must-fix 2:** plain error with a Retry button, details to the console, status cleared at every route.
- **Must-fix 3:** Beginner region page leads with "At a glance" (what it is, colour, style, main grapes, Sommelier's
  note), then grapes, then terroir; modelled data and the official text folded. Expert order unchanged.
- **Part 1 A:** region names beside markers, top-level first, sub-appellations as you zoom (same level-of-detail rule
  as the markers), no overlap with country names or each other, only the current country's names when zoomed in.
- **Part 1 B:** wine-label entry effect (`app/entry.js`): clouds part, gold hand-lettered name, country beneath,
  seal with the stamp code and year (national creation year, else "EU since" the EU protection date; omitted when
  neither exists). 2.6 s, 1 s for regions opened before (localStorage `ta-seen`), any tap or key skips, off under
  reduced motion. Terrain now loads during the flight.
- **Part 1 C:** "‹ Country" button in the 3D toolbar goes to the region's country view.
- **Audit 4:** Köppen, Winkler, Huglin and growing-season classes in words, WRB soils in plain words (codes in
  tooltips); soil filter grouped into plain families.
- **Audit 5:** aspect only when mean slope > 5° and one direction leads by 8+ points; soil boilerplate removed; empty
  "Key rules" hidden; status tags and irrigation in words; duplicated names ("Tupungato Tupungato Valley") removed.
- **Audit 6:** translation cleanup (see above); Mosel "Steilstlagen" glossed. Original-text toggle kept.
- **Audit 7 / E3 names:** grapes shown under the specification's own names with the international name in brackets
  (`pipeline/src/spec_grape_names.py`, 1,064 EU PDOs, from Candiago et al. PDO_EU_id.csv). Fixes Ugni Blanc,
  Alvarinho, Grenache, Mourvèdre, Kövérszölö, Weißer Riesling etc.
- **Audit 8:** grape pages grouped by country name with counts, home country first, folded, "Show all" past 30;
  display names in title and crumb; Grapes crumb opens the filter; synonyms and parents title-cased.
- **Audit 9:** Back follows in-app history (entries stamped with depth), fallback one level up; search debounced
  120 ms, trigrams precomputed, grape synonym matches rank below regions, box cleared after a pick.
- **Audit 10:** failed fetches are no longer cached.
- **Audit 11:** two-tone focus ring; arrows/+/-/Enter on the map; country pins at globe level; 44 px chips and mode
  buttons; labels 12.5 px or more.
- **Audit 13:** phone sheet opens at half; handle tap goes peek, half, full.
- **Audit 14:** tour says "Pinch or scroll to zoom" with a zoom icon.
- **E1 (display only):** French EU PDOs all read AOC/AOP; Serbia and Albania read "Geographical indication (as
  protected in the UK register)" instead of PGI. National tiers themselves are blocked (see above).
- **E5:** Chianti Classico boundary flagged on its page (source lists 76 municipalities; Vin Santo del Chianti
  Classico lists 8). Other large municipal outlines worth checking: Monferrato, Barbera del Monferrato (and
  Superiore), Barbera d'Asti (all ~255 × 165 km).
- **E8 (part):** climate class names and the "unvalidated" label on the page. Cool night index, dryness index and
  diurnal range not added (need daily or tmin data processing from TerraClimate, not done here).
- **Map note:** the globe says the USA, Spain, Australia and Israel are left out by choice.

## Left

- Audit 12 (heavy first load): not started.
- E2, E4, E6, E7, additions 1-12: need official sources (blocked here) except where noted above.
- Grape roles for Bordeaux VIFA varieties and accessory grapes (E3): need the cahiers.
- Decide whether to replace the Chianti Classico outline with the 8-municipality union (same communes as Vin Santo
  del Chianti Classico) or wait for the official delimitation.

## More trusted sources (proposed 12 Dec, not yet used)

Picked for open licences and official issuers. None is fetched yet: the cloud workspace's network does not reach
these hosts unless they are allowed (or run from the Claude Code session on Hadoush's machine). Cite the source and
access date on every page that uses them, as now.

1. **EU Official Journal C series on EUR-Lex** (eur-lex.europa.eu). Publications of wine PDO/PGI registrations and
   amendments, with the single document in English (example: C/2025/201, Entre-Deux-Mers amendment PDO-FR-A0406-AM04:
   colour, sugar limits, varieties, yields per colour, area). Licence: CC BY 4.0 under Commission Decision 2011/833/EU
   as amended. Fixes: official English text where the translation cache has none (pending translations), style and
   sweetness (addition 3, with Regulation (EU) 2019/33 Annex III terms), yields per colour and conditions (E4,
   addition 4).
2. **INAO open data on data.gouv.fr** (Licence Ouverte / Open Licence 2.0). Datasets "Aires et produits AOC/AOP et
   IGP", "Référentiel des produits sous SIQO" and "Aires géographiques des AOC/AOP" (communes by INSEE code), beside
   the parcel delimitation already used. Fixes, to be confirmed against the files: French national tier and product
   names (addition 1, E1), Burgundy premier cru and Chablis climat names (E2, addition 5, "Les Petis Monts" spelling),
   commune lists to check municipal outlines. Rules with conditions still need the cahiers (Journal officiel).
3. **UK GI register product specifications** (www.gov.uk, files on assets.publishing.service.gov.uk). English
   specifications, including Georgia's PDOs filed by the National Wine Agency (Khvanchkara: red, naturally
   semi-sweet, 30-45 g/l sugar, Aleksandrouli and Mujuretuli, 7 t/ha) and EU names such as Prosecco. Licence: Open
   Government Licence v3.0. Fixes: Georgia style and sweetness (E7, addition 8). For EU names the UK copy may be older
   than the current EU version, so use it only where EUR-Lex has nothing newer and show its date.

Not proposed: VIVC (JKI copyright, no open licence; ask JKI for permission first). Italy's disciplinari are official
acts and usable, but masaf.gov.it is blocked here; the Gazzetta Ufficiale texts are the fallback.

## Next session (handover, 12 Dec 09:10 UTC)

Hadoush allowed more sites in the workspace's Network access at about 09:06 UTC on 12 Dec; only sessions started after
that change can reach them. Start a new session and pick up in this order:

1. **Three new sources** (see "More trusted sources" above): eur-lex.europa.eu, www.data.gouv.fr,
   static.data.gouv.fr, www.gov.uk, assets.publishing.service.gov.uk. Cite source, licence and access date on each page.
2. **Translations** (~837 texts): ec.europa.eu. Run `pipeline/src/fetch_specs.py`, then
   `.venv/bin/python pipeline/src/official_texts.py translate` and `apply` (Argos models are installed offline).
3. **Terrain builds** (650 regions without a tile): earth-search.aws.element84.com, the Sentinel-2 asset host it
   returns (expected e84-earth-search-sentinel-data.s3.us-west-2.amazonaws.com), copernicus-dem-30m / -90m
   .s3.amazonaws.com, files.isric.org, overpass-api.de, thredds.northwestknowledge.net, os.zhdk.cloud.switch.ch.
   Plan only regions not yet covered, and mind the 950 MB Pages limit: bake the most important regions first.
4. **Wine-law CHECK items:** www.legifrance.gouv.fr, www.inao.gouv.fr, www.masaf.gov.it, www.gazzettaufficiale.it,
   www.gesetze-im-internet.de, www.ris.bka.gv.at, www.ivv.gov.pt, www.ivdp.pt, www.bcn.cl, wine.gov.ge.

If a host is still refused in the new session, note it here and leave that item for the Claude Code session on
Hadoush's machine. Run the browser tests before the next deploy, bump `VERSION` in sw.js, deploy with
`tools/deploy_pages.sh`. Decisions still open: Chianti Classico outline; how to fit more tiles under 950 MB.

## Second cloud session, part 1 (12 Dec, about 09:10 to 09:40 UTC)

**Deployed `ta-v8-2`.** New releases now take over without a manual refresh: the page reloads itself once when a new
service worker takes control (`controllerchange` in `app/main.js`), and checks for an update each time the tab comes
back into view. Only pages already running `ta-v8-2` or later do this, so a device still on `ta-v8-1` needs one refresh.
The version shows at the bottom of Settings ("…" button, top right). `tests/version.mjs` checks that `sw.js` VERSION and
`APP_VERSION` in `app/panel.js` match and that the auto-update code is there: bump both together.

Live recheck of the audit fixes (cloud browser, no WebGL, 1440 px wide). Worked: no-WebGL 2D fallback, Back button,
search ranking and clearing, Beginner page order, grape spec names with international name. Found broken and fixed,
then confirmed on the live `ta-v8-2`: home said "0 regions so far" without WebGL (now "2005 regions have 3D terrain on
devices that can show it"); breadcrumb unreadable over the map (now on a glass pill); map pins list kept the previous
country's regions after a search; Mosel said "No 3D terrain baked" without WebGL though it has a tile; long "Rules in
detail" labels pushed the sheet sideways; grape pages kept the old tab title or the slug. Not testable without WebGL:
3D entry effect, region labels, ‹ Country button, globe keyboard controls.

**Refused in this session:** argos-net.com (Argos language models, so no machine translation here), commons.wikimedia.org
and www.vivc.de (grape pictures), the download of Playwright's Chromium (so the browser tests did not run).
EUR-Lex answers every scripted request with a robot check, so it was not used; Légifrance returns 403.

**Official texts:** `fetch_specs.py` gained `--sd-only`, `--missing-translations` and `--shard i/n`. The single documents
for the 912 GIs without a translation were being downloaded into `pipeline/raw/specs/` (gitignored); a copy goes to
the project folder `terroir-atlas/specs-sd/` so a session that can reach argos-net.com can run
`official_texts.py translate` and `apply` without fetching again. Many French GIs have no single document on eAmbrosia.

**Grape pictures (request 12 Dec):** 531 of 1,782 grapes have a picture (396 photos, 135 Viala & Vermorel plates);
1,251 show the generic drawing. Best source: Wikimedia Commons. JKI, which runs VIVC, gave its field photos to Commons
under CC BY-SA 4.0 with a confirmed permission ticket (credit "www.vivc.de" and the JKI photographer); earlier searches
found 73 of them by VIVC number, and 381 grapes have a Commons category not yet searched for photos. The VIVC site
itself is JKI copyright with no open licence. Needs commons.wikimedia.org (and www.wikidata.org / query.wikidata.org)
allowed; images keep loading from upload.wikimedia.org in the reader's browser with the credit under each photo.

Terrain progress: 528 tiles at 11:15 UTC (ta-v8-3). Bakes running.

Terrain progress: stopped at 559 tiles, 12:05 UTC (ta-v8-5). Session part 3 ended 12:40 UTC.

- **ta-v10-198** (26 Dec 2026): Group 8 France (9 curated regions, 320 total: Chassagne-Montrachet, Saint-Aubin, Pouilly-Fuissé, Coteaux du Layon, Saumur, Beaumes de Venise, Cassis, Collioure, Monbazillac) + 3 piggybacked minor fixes (crumbs href escape, search empty-list ARIA guard, 7 mixed temp rows tagged general:true; MapLibre globe fog warning left untouched as upstream terrain-on-globe).
- **ta-v10-199** (26 Dec 2026): Group 9 Italy (9 curated regions, 329 total: Langhe, Barbera d'Alba, Trento, Friuli Colli Orientali, Montepulciano d'Abruzzo, Sicilia, Lambrusco di Sorbara, Verdicchio di Matelica, Rosso Conero) + 29 official IMT Rosso Conero producers.
- **ta-v10-200** (26 Dec 2026): Group 10 Spain & Portugal (9 curated regions, 338 total: Toro [Expert-only note on Orden AGR/1351/2026 entering into force 30 Dec 2026], Ribeiro, Lanzarote, Valle de La Orotava, Terra Alta, Tejo, Beira Interior, Colares, Pico).

- **ta-v10-224** (27 Dec 2026): Sixth list, Group 29 (France 9) — Patrimonio, Irouléguy, Gaillac, Faugères, Terrasses du Larzac, Quarts de Chaume, Mercurey, Irancy, Bugey (509 curated).
- **ta-v10-225** (27 Dec 2026): Sixth list, Group 30 (Italy 9) — Alta Langa, Colli Tortonesi, Valle d’Aosta, Cinque Terre, Romagna Albana, Offida, Campi Flegrei, Faro, Vernaccia di Oristano (518 curated).
- **ta-v10-226** (27 Dec 2026): Sixth list, Group 31 (Iberia 9) — Cangas, Sierra de Salamanca, Pla de Bages, Cebreros, La Palma, Óbidos, Alenquer, Lafões, Graciosa (527 curated).
- **ta-v10-227** (27 Dec 2026): Sixth list, Group 32 (Central & Eastern Europe 9) — Ruster Ausbruch DAC, Genève AOC, Sopron, Etyek-Buda, Bela krajina, Hrvatsko Podunavlje, Mikulovská, Nitrianska, Murfatlar (536 curated).
- **ta-v10-228** (27 Dec 2026): Sixth list, Group 33 (Mediterranean, Caucasus, N. Europe & Asia 9) — Amyntaio, Dafnes, Pitsilia, Gozo, Manavi, Valul lui Traian, Dolinata na Struma, Darnibole, Yamagata GI (545 curated).
- **ta-v10-229** (27 Dec 2026): Sixth list, Group 34 (North America 9) — West Sonoma Coast, Coombsville, Happy Canyon of Santa Barbara, Arroyo Grande Valley, Van Duzer Corridor, Snake River Valley, Texas High Plains, Seneca Lake, Leelanau Peninsula (554 curated).
- **ta-v10-230** (27 Dec 2026): Sixth list, Group 35 (Southern Hemisphere 9 — Groups 29–35 complete) — Gippsland, Granite Belt, Bannockburn, Cape Point, Ceres Plateau, Peumo, Valle de Osorno, Cachi, Vinhos de Altitude de Santa Catarina (563 curated).
- **ta-v10-231** (27 Dec 2026): Seventh list, Group 36 (France 18 — 1/6) — Coteaux bourguignons, Coteaux champenois, Côtes de Bordeaux, Blaye, Côtes de Bergerac, Floc de Gascogne, Béarn, Gros Plant du Pays nantais, Muscadet Côtes de Grandlieu, Fiefs Vendéens, Mâcon, Macvin du Jura, Moselle, Côtes d’Auvergne, Luberon, Coteaux d’Aix-en-Provence, Coteaux Varois en Provence, Côtes du Roussillon (581 curated).
- **ta-v10-232** (27 Dec 2026): Seventh list, Group 37 (Italy 18 — 2/6) — Piemonte, Monferrato, delle Venezie, Valdadige, Garda, Venezia, Friuli, Riviera Ligure di Ponente, Vin Santo del Chianti, Colli dell’Etruria Centrale, Rosso Piceno, Roma, Cerveteri, Molise, Terra d’Otranto, Matera, Terre di Cosenza, Cagliari (599 curated).
- **ta-v10-233** (27 Dec 2026): Seventh list, Group 38 (Iberia & Atlantic/Northern Europe 18 — 3/6) — Valencia, Cataluña, Tarragona, Valdepeñas, Ribera del Guadiana, Granada, León, Méntrida, Arlanza, Uclés, Madeirense, Encostas d’Aire, Lagoa, Torres Vedras, Hagelandse wijn, Achterhoek - Winterswijk, The Crouch Valley, Røsnæs (617 curated).
- **ta-v10-234** (27 Dec 2026): Seventh list, Group 39 (Central/Eastern Europe, Med, Caucasus & Asia 18 — 4/6) — Rosalia, Steiermark, Würzburger Stein-Berg, Bielersee / Lac de Bienne, Mátra, Balatonboglár, Dolenjska, Srednja i Južna Dalmacija, Velkopavlovická, Južnoslovenská, Târnave, Chernomorski rayon, Patra, Siteia, Laona Akama, Gurjaani, Stefan Voda, Osaka (635 curated).
- **ta-v10-235** (27 Dec 2026): Seventh list, Group 40 (North America 18 — 5/6) — Oak Knoll District of Napa Valley, Chiles Valley, Rockpile, Bennett Valley, Moon Mountain District Sonoma County, Yorkville Highlands, Livermore Valley, Carmel Valley, Los Olivos District, Temecula Valley, Rogue Valley, Umpqua Valley, Laurelwood District, Lake Chelan, Grand Valley, Sonoita, Cayuga Lake, Old Mission Peninsula (653 curated).
- **ta-v10-236** (27 Dec 2026): Seventh list, Group 41 (Southern Hemisphere 18 — 6/6, Seventh List complete) — Mount Barker, Padthaway, Alpine Valleys, Hilltops, Goulburn Valley, Matakana, Gladstone, Northland, Polkadraai Hills, Banghoek, Upper Hemel-en-Aarde Valley, Wellington, Pirque, Marchigüe, Valle del Huasco, Los Chacayes, San Rafael, Vale do São Francisco (671 curated).
- **ta-v10-237** (27 Dec 2026): Eighth list (France 108), Group 42 (Burgundy Grand Crus I — 1/6) — Chambertin, Chambertin-Clos de Bèze, Chapelle-Chambertin, Charmes-Chambertin, Griotte-Chambertin, Latricières-Chambertin, Mazis-Chambertin, Mazoyères-Chambertin, Ruchottes-Chambertin, Clos de la Roche, Clos Saint-Denis, Clos des Lambrays, Clos de Tart, Bonnes-Mares, Musigny, Clos de Vougeot, Echezeaux, Grands-Echezeaux (689 curated).
- **ta-v10-238** (27 Dec 2026): Eighth list (France 108), Group 43 (Burgundy Grand Crus II & Côte de Nuits — 2/6) — La Tâche, Romanée-Conti, La Romanée, Romanée-Saint-Vivant, Richebourg, La Grande Rue, Corton, Corton-Charlemagne, Charlemagne, Montrachet, Bâtard-Montrachet, Chevalier-Montrachet, Bienvenues-Bâtard-Montrachet, Criots-Bâtard-Montrachet, Chablis grand cru, Marsannay, Fixin, Morey-Saint-Denis (707 curated).
- **ta-v10-239** (27 Dec 2026): Eighth list (France 108), Group 44 (Burgundy Villages, Côte Chalonnaise & Mâconnais — 3/6) — Vougeot, Ladoix, Pernand-Vergelesses, Savigny-lès-Beaune, Chorey-lès-Beaune, Auxey-Duresses, Monthélie, Saint-Romain, Blagny, Santenay, Maranges, Bouzeron, Rully, Givry, Montagny, Pouilly-Loché, Pouilly-Vinzelles, Viré-Clessé (725 curated).
- **ta-v10-251 (Group 56 — Iberia II 12 ES + 4 PT = 16, 944 curated, Tenth List Non-Italy EU 2/9):** Added `t10_iberia_g56.py` + 16 curated pages, completing 100% of Spain and Portugal `data/somm` regions.
- **ta-v10-250 (Group 55 — Spain I 17, 928 curated, Tenth List Non-Italy EU 1/9):** Added `t10_es_g55.py` + 17 curated pages.
- **ta-v10-249 (Group 54 — France Alsace Grand Crus III 17, 911 curated, Ninth List 7/7 COMPLETE):** Added `t9_fr_g54.py` + 17 curated pages, completing 100% of French `data/somm` regions.
- **ta-v10-248 (Group 53 — France Alsace Grand Crus II 17, 894 curated, Ninth List 6/7):** Added `t9_fr_g53.py` + 17 curated pages.
- **ta-v10-247 (Group 52 — France Alsace Grand Crus I 17, 877 curated, Ninth List 5/7):** Added `t9_fr_g52.py` + 17 curated pages.
- **ta-v10-246 (Group 51 — France Aveyron, Languedoc-Roussillon, Muscats, Provence & Corsica 18, 860 curated, Ninth List 4/7):** Added `t9_fr_g51.py` + 18 curated pages.
- **ta-v10-245 (Group 50 — France Bordeaux, Charentes & South-West 21, 842 curated, Ninth List 3/7):** Added `t9_fr_g50.py` + 21 curated pages.
- **ta-v10-244 (Group 49 — France Loire Valley & Centre 22 incl. 3 Muscadet crus, 821 curated, Ninth List 2/7):** Added `t9_fr_g49.py` + 22 curated pages.
- **ta-v10-243 (Group 48 — France Burgundy, Champagne, Jura/Savoie, Lyonnais & Die 20, 799 curated, Ninth List 1/7):** Added `t9_fr_g48.py` + 20 curated pages.
- **ta-v10-242 (Group 47 — France Rhône, Languedoc-Roussillon, Provence & Crémants 18, 779 curated, Eighth List 6/6 COMPLETE):** Added `t8_fr_rhone_south_crem.py` + curated pages for Côtes du Rhône Villages, Lirac, Vinsobres, Costières de Nîmes, Grignan-les-Adhémar, Côtes du Vivarais, Muscat de Beaumes-de-Venise, Fitou, Saint-Chinian, La Livinière, Côtes du Roussillon Villages, Maury, Banyuls grand cru, Les Baux de Provence, Palette, Crémant d'Alsace, Crémant de Bourgogne, Crémant de Loire.
- **ta-v10-241 (Group 46 — France Beaujolais & Loire 18, 761 curated):** Added `t8_fr_bj_loire.py` + curated pages for Brouilly, Côte de Brouilly, Chénas, Chiroubles, Juliénas, Régnié, Saint-Amour, Menetou-Salon, Quincy, Reuilly, Montlouis-sur-Loire, Cheverny, Cour-Cheverny, Coteaux du Giennois, Coteaux du Loir, Jasnières, Coulée de Serrant, Savennières Roche aux Moines.
- **ta-v10-240** (27 Dec 2026): Eighth list (France 108), Group 45 (Bordeaux & South-West — 4/6) — Bordeaux supérieur, Fronsac, Lalande-de-Pomerol, Listrac-Médoc, Moulis, Saint-Emilion Grand Cru, Lussac Saint-Emilion, Montagne-Saint-Emilion, Puisseguin Saint-Emilion, Saint-Georges-Saint-Emilion, Cadillac, Cérons, Loupiac, Sainte-Croix-du-Mont, Bourg, Pécharmant, Buzet, Fronton (743 curated).
