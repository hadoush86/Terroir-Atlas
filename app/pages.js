// Reference pages (Phase 2, items 13 and 14): glossary, coverage, change log, how sources are kept up to date.
// Every definition rests on the official text linked beside it; nothing here is a tasting opinion.
import { getJSON, esc, escN, fmt, srcList } from './util.js';

const EU1308 = { url: 'https://eur-lex.europa.eu/eli/reg/2013/1308/oj', title: 'Regulation (EU) No 1308/2013 (common organisation of the markets), Article 93 and Annex VII Part II', publisher: 'European Union, EUR-Lex', tier: 'official' };
const EU2019_33 = { url: 'https://eur-lex.europa.eu/eli/reg_del/2019/33/oj', title: 'Delegated Regulation (EU) 2019/33, Annex III (sugar content terms)', publisher: 'European Union, EUR-Lex', tier: 'official' };
const EU1169 = { url: 'https://eur-lex.europa.eu/eli/reg/2011/1169/oj', title: 'Regulation (EU) No 1169/2011 (food information to consumers), Annex II point 12', publisher: 'European Union, EUR-Lex', tier: 'official' };
const EU2021_2117 = { url: 'https://eur-lex.europa.eu/eli/reg/2021/2117/oj', title: 'Regulation (EU) 2021/2117 (dealcoholised wines)', publisher: 'European Union, EUR-Lex', tier: 'official' };
const CFR425 = { url: 'https://www.ecfr.gov/current/title-27/chapter-I/subchapter-A/part-4/subpart-C/section-4.25', title: '27 CFR § 4.25 Appellations of origin', publisher: 'US Electronic Code of Federal Regulations (TTB)', tier: 'official' };
const CFR432 = { url: 'https://www.ecfr.gov/current/title-27/chapter-I/subchapter-A/part-4/subpart-D/section-4.32', title: '27 CFR § 4.32 Mandatory label information (sulfite declaration)', publisher: 'US Electronic Code of Federal Regulations (TTB)', tier: 'official' };
const CFR9 = { url: 'https://www.ecfr.gov/current/title-27/chapter-I/subchapter-A/part-9', title: '27 CFR Part 9 American Viticultural Areas', publisher: 'US Electronic Code of Federal Regulations (TTB)', tier: 'official' };
const INAO = { url: 'https://www.inao.gouv.fr/', title: 'INAO: AOC/AOP and IGP', publisher: "Institut national de l'origine et de la qualité (INAO)", tier: 'official' };
const KOPPEN = { url: 'https://doi.org/10.5194/hess-11-1633-2007', title: 'Peel, Finlayson and McMahon (2007), Updated world map of the Köppen-Geiger climate classification', publisher: 'Hydrology and Earth System Sciences 11:1633', tier: 'scholarly' };
const CFR427 = { url: 'https://www.ecfr.gov/current/title-27/chapter-I/subchapter-A/part-4/subpart-C/section-4.27', title: '27 CFR § 4.27 Vintage wine', publisher: 'US Electronic Code of Federal Regulations (TTB)', tier: 'official' };
const OIV333 = { url: 'https://www.oiv.int/public/medias/379/viti-2010-1-en.pdf', title: 'Resolution OIV/VITI 333/2010: definition of vitivinicultural terroir', publisher: 'International Organisation of Vine and Wine (OIV)', tier: 'official' };
// Tasting words (Phase 5): general reference, freely licensed (CC BY-SA 4.0), read 17 Dec 2026; reworded, not copied
const WP = (t, n) => ({ url: `https://en.wikipedia.org/wiki/${t}`, title: `Wikipedia: ${n}`, publisher: 'Wikipedia (CC BY-SA 4.0)', accessed: '2026-12-17', tier: 'reliable' });
const WSET_SAT = { url: 'https://www.wsetglobal.com/media/13156/wset_l2wines_sat_en_may2023_issue2.pdf', title: 'WSET Level 2 Systematic Approach to Tasting Wine (the scales wine courses use; linked, not reproduced)', publisher: 'Wine & Spirit Education Trust', accessed: '2026-12-17', tier: 'reliable' };
const WRB = { url: 'https://www.fao.org/soils-portal/data-hub/soil-classification/world-reference-base/en/', title: 'World Reference Base for Soil Resources', publisher: 'FAO / IUSS', tier: 'official' };

/** [term, plain-English meaning, sources]. Legal terms first, then the atlas's own measures. */
const GLOSSARY = [
  ['PDO (protected designation of origin)', 'An EU-protected wine name. All the grapes come from the named area, the wine is made there, and its character is due to that place. National names for it include AOC/AOP (France), DOC and DOCG (Italy) and DO (Spain).', [EU1308]],
  ['PGI (protected geographical indication)', 'A looser EU-protected wine name: at least 85% of the grapes come from the named area, and the wine is made there. National names include IGP (France and Spain) and IGT (Italy).', [EU1308]],
  ['AOC / AOP', 'France’s protected designations of origin (appellation d’origine contrôlée / protégée), run by INAO. Each has a cahier des charges, a rule book, setting its area, grapes, yields and methods.', [INAO]],
  ['AVA (American Viticultural Area)', 'A US grape-growing area defined by its boundary. A label naming an AVA needs at least 85% of the grapes from inside it. The AVA rules do not set grapes or wine styles.', [CFR9, CFR425]],
  ['Vintage', 'The year the grapes were picked. In the EU a label that shows a year needs at least 85% of the grapes harvested in that year. In the US it needs 95% when the label names an AVA, and 85% otherwise. The year alone says nothing about quality; where the atlas has official vintage reports, they are on the region page.', [EU2019_33, CFR427]],
  ['Typical (in this atlas)', 'What is usually planted or made, taken from official statistics, such as vineyard area by variety. Shown with a “typical” label, never as a rule.', []],
  ['Legal (in this atlas)', 'What the official rules for the area require or allow, read from its product specification or register.', []],
  ['Dry, medium dry, medium sweet, sweet', 'EU label terms for still wine. Dry: up to 4 g of sugar per litre (up to 9 g if the wine is acidic enough). Medium dry: up to 12 g (or 18 g). Medium sweet: up to 45 g. Sweet: at least 45 g.', [EU2019_33]],
  ['Brut nature to doux (sparkling)', 'EU label terms for sparkling wine, in grams of sugar per litre. Brut nature: under 3. Extra brut: 0 to 6. Brut: under 12. Extra dry: 12 to 17. Dry (sec): 17 to 32. Demi-sec: 32 to 50. Doux: over 50.', [EU2019_33]],
  ['Sparkling, quality sparkling, semi-sparkling', 'EU categories by bubble pressure. Sparkling wine has at least 3 bar, quality sparkling wine at least 3.5 bar, and semi-sparkling (lightly fizzy) wine 1 to 2.5 bar.', [EU1308]],
  ['Liqueur wine (fortified)', 'EU category for wine with grape spirit added, usually 15% to 22% alcohol. Port, Sherry, Madeira and the French vins doux naturels belong here.', [EU1308]],
  ['Wine from dried (raisined) grapes', 'EU category for wine made, without added sugar, from grapes left in the sun or shade to dry out partly. It must reach at least 16% potential alcohol (about 272 g of sugar per litre) and at least 9% actual alcohol, so most is sweet. Santorini’s sun-dried wines belong here.', [EU1308]],
  ['Wine of overripe grapes', 'EU category for wine made, without added sugar, from grapes picked so ripe that their natural potential alcohol is above 15%; the finished wine has at least 12% actual alcohol.', [EU1308]],
  ['Terroir', 'The OIV’s definition: an area where shared know-how about how the soil, landform, climate, landscape and living things interact with the way vines are grown gives its wines distinctive character. It is a descriptive idea, not a legal one; the legal side is the protected name (PDO, PGI, AVA).', [OIV333]],
  ['Tannin', 'Natural compounds from grape skins, seeds and stems (and from oak). In the mouth they cause the drying, puckering feeling you also get from strong tea or unripe fruit. Tasting courses rate it low, medium or high.', [WP('Tannin', 'Tannin'), WSET_SAT]],
  ['Acidity', 'The fresh, tart, mouth-watering side of a wine. Grapes bring three main acids (tartaric, malic and citric). Most wines sit between pH 2.9 and 3.9; the lower the pH, the stronger the acidity. Acidity balances sweetness and tannin. Tasting courses rate it low, medium or high.', [WP('Acids_in_wine', 'Acids in wine'), WSET_SAT]],
  ['Body', 'How heavy or full a wine feels in the mouth, much as whole milk feels fuller than skimmed. It comes from the sense of alcohol and of weight in the mouth. Described as light, medium or full.', [WP('Wine_tasting_descriptors', 'Wine tasting descriptors'), WSET_SAT]],
  ['Finish (length)', 'The taste that stays after you swallow or spit. How long it lasts is the wine’s length: short, medium or long.', [WP('Wine_tasting_descriptors', 'Wine tasting descriptors'), WSET_SAT]],
  ['Balance', 'A wine is balanced when none of its main parts (tannin, acidity, sweetness, alcohol) stands out over the others.', [WP('Wine_tasting_descriptors', 'Wine tasting descriptors')]],
  ['Decanting', 'Pouring wine slowly from the bottle into another vessel, a decanter, so that any sediment stays behind in the bottle. A decanter usually holds one bottle (0.75 litre). A long neck opening onto a wide body lets more of the wine meet the air.', [WP('Decanter', 'Decanter')]],
  ['Glassware', 'A wine glass has a bowl, a stem and a foot, and there are many shapes, some thought best for particular wines. Holding it by the stem keeps the wine from warming and the bowl clean. The general serving guide on each region page gives a glass by wine type.', [WP('Wine_glass', 'Wine glass')]],
  ['Dealcoholised', 'EU wine with no more than 0.5% alcohol. “Partially dealcoholised” means above 0.5% but below the usual minimum for its category. An area with a protected name allows either only if its own specification says so.', [EU2021_2117]],
  ['Contains sulphites', 'An allergen warning. EU labels must state it when wine has more than 10 mg of sulphur dioxide per litre; US labels must say “Contains sulfites” from 10 parts per million. Almost all wine carries it.', [EU1169, CFR432]],
  ['Winkler growing degree-days (GDD)', 'Season warmth: the sum of each day’s mean temperature above 10 °C, April to October in the north. Regions I (coolest) to V (hottest). The atlas computes it from monthly climate grids.', []],
  ['Huglin index', 'A warmth index like GDD that also weighs daytime highs and day length. Higher means warmer.', []],
  ['Köppen climate', 'A world climate code. Cfb is temperate oceanic, Csa hot-summer Mediterranean, Cfa humid subtropical.', [KOPPEN]],
  ['Soil group (WRB)', 'The international soil classification. Examples: Cambisols (young, little-developed soils), Luvisols (clay washed into the subsoil), Leptosols (shallow, stony).', [WRB]],
];

/** Plain meaning of a classification level, from the glossary, for the country page explainer (null when none is written). */
const LEVEL_KEY = { PDO: 'PDO (protected designation of origin)', 'AOC/AOP': 'AOC / AOP', PGI: 'PGI (protected geographical indication)', AVA: 'AVA (American Viticultural Area)' };
export function levelMeaning(lvl) {
  const k = LEVEL_KEY[lvl];  // exact labels only: a national term (Brazil's DO, Moldova's DOP) is not assumed to match the EU one
  const e = k && GLOSSARY.find(x => x[0] === k);
  return e ? { term: e[0], text: e[1], sources: e[2], anchor: 'g-' + e[0].replace(/[^a-z]+/gi, '-').toLowerCase() } : null;
}

export const PAGE_SEARCH = [
  ['#/glossary', 'Glossary', 'Wine terms explained', ['glossary', 'terms', 'pdo', 'pgi', 'aoc', 'ava', 'vintage', 'brut', 'sulphites', 'sulfites', 'allergen', 'dry', 'sweetness', 'terroir', 'raisined', 'dried grapes', 'overripe', 'pronunciation']],
  ['#/coverage', 'Coverage', 'What the atlas covers, and what not yet', ['coverage', 'missing countries', 'which countries', 'limits']],
  ['#/changes', 'What’s new', 'Change log', ['changes', 'change log', 'whats new', 'updates', 'version']],
  ['#/sources', 'How sources are kept up to date', 'Source refresh policy', ['sources', 'refresh', 'data policy', 'how up to date']],
];
export const PAGES = new Set(PAGE_SEARCH.map(p => p[0]));

/** One search entry per glossary term (Phase 5: "tannin" should open its definition, not just the page). */
export const GLOSS_SEARCH = () => GLOSSARY.map(([t, d]) => [`#/glossary?${t.replace(/[^a-z]+/gi, '-').toLowerCase()}`, t, d.length > 70 ? d.slice(0, d.lastIndexOf(' ', 68)) + '…' : d, [t.replace(/\s*\(.*\)/, '')]]);
export function glossarySheet() {
  return `<h1>Glossary</h1><p class="sub">Wine terms used in the atlas, in plain English</p>
    <dl class="gloss">${GLOSSARY.map(([t, d, s]) => `<dt id="g-${esc(t.replace(/[^a-z]+/gi, '-').toLowerCase())}">${esc(t)}</dt><dd>${esc(d)}${s.length ? srcList(s) : ''}</dd>`).join('')}</dl>
    <p class="note">Pronunciation: region pages with typical guidance (for example Champagne, Chablis, Barolo, Santorini) show how to say the name, from Wiktionary (CC BY-SA 4.0). Other names have no checked pronunciation yet.</p>`;
}

export async function coverageSheet() {
  const [rs, cs, cfull] = await Promise.all([getJSON('data/web/regions.json'), getJSON('data/web/countries.json'), getJSON('data/countries.json')]);
  const n = new Map();
  for (const r of rs) n.set(r.c, (n.get(r.c) || 0) + 1);
  const name = new Map(cs.map(c => [c.iso, c.name]));
  const have = [...n.entries()].sort((a, b) => b[1] - a[1]);
  const missing = cfull.filter(c => c.status === 'wine' && !n.get(c.iso2) && c.iso2 !== 'IL');
  const prod = c => c.oiv?.wine_production_khl?.value;
  const none = missing.filter(c => c.region_register?.status === 'none_exists');
  const todo = missing.filter(c => c.region_register?.status !== 'none_exists').sort((a, b) => (prod(b) || 0) - (prod(a) || 0));
  return `<h1>Coverage</h1><p class="sub">${fmt(rs.length)} wine areas in ${n.size} countries</p>
    <p>The atlas adds a wine area only from an official register: the EU register, a national register or the law that creates it. Some countries have hundreds of legally separate areas (France lists every village and climat), and others have only a few, so the counts show how each country organises its wine names, not how much wine it makes.</p>
    <h2>Areas by country</h2>
    <table class="cov"><thead><tr><th scope="col">Country</th><th scope="col">Areas</th></tr></thead><tbody>
      ${have.map(([c, k]) => `<tr><td><a class="link" href="#/c/${esc(c)}">${esc(name.get(c) || c)}</a></td><td>${fmt(k)}</td></tr>`).join('')}</tbody></table>
    <h2>Wine countries without areas yet (${todo.length})</h2>
    <p class="note">These countries make wine according to the OIV, but their official list of wine areas has not been loaded and checked yet, so the atlas shows no areas for them. Largest producers first.</p>
    <p>${todo.map(c => `${esc(c.name.en)}${prod(c) ? ` <span class="src">(${(prod(c) / 10).toFixed(prod(c) < 100 ? 1 : 0)} million litres a year)</span>` : ''}`).join(', ')}</p>
    ${none.length ? `<h2>No protected wine names (${none.length})</h2><p>${none.map(c => esc(c.name.en)).join(', ')}</p><p class="note">Checked: these EU countries have no wine PDO or PGI in the EU register.</p>` : ''}
    <h2>Asked about: Uruguay and Thailand</h2>
    <dl>
      <dt>Uruguay</dt><dd>Uruguay’s wine law lets a label name a geographical indication only for grapes grown in that zone, and INAVI (the national wine institute) keeps a register of the producers entitled to use them (Decreto 283/993, articles 15 to 17). The atlas has not found an official, published list of the zones with their limits, so no areas are shown yet.${srcList([{ url: 'https://www.impo.com.uy/bases/decretos/283-1993', title: 'Decreto 283/993, Capítulo IV: Indicaciones geográficas', publisher: 'IMPO (Uruguay’s official gazette)', accessed: '2026-12-17', tier: 'official' }])}</dd>
      <dt>Thailand</dt><dd>Thailand protects Khao Yai Wine as a geographical indication, granted in 2018. Thailand’s own register entry, with the area’s limits, has not been loaded and checked, so it is not on the map.${srcList([{ url: 'https://www.wipo.int/en/web/ip-advantage/w/stories/khao-yai-wine-thailand-s-award-winning-new-latitude-wine', title: 'Khao Yai Wine: Thailand’s award-winning new latitude wine', publisher: 'WIPO (World Intellectual Property Organization)', accessed: '2026-12-17', tier: 'reliable' }])}</dd>
    </dl>
    <h2>Israel</h2><p>Israel is not covered. Grapes that originate there still appear with their true origin.</p>
    ${srcList([{ url: 'https://www.oiv.int/what-we-do/data-discovery-report', title: 'OIV Statistical Database (wine production)', publisher: 'International Organisation of Vine and Wine (OIV)', tier: 'official' }])}`;
}

/** Dated, plain-English change log (newest first). */
const CHANGES = [
  ['23 December 2026', '10.156', ['In Expert, opening the 3D vineyard now frees most of the graphics memory that the map behind it was holding, to make a brief picture drop-out less likely on phones. The vineyard itself looks the same, and the map comes back sharp, at the same place, when you close it.']],
  ['23 December 2026', '10.155', ['On the best-known pages, Expert now shows what the official wine bodies say about decanting and keeping, for example in Pauillac, Bourgogne, Wachau, Barossa Valley, Marlborough and Priorat. Advice given for a whole country or a wider area is still marked as a general guide and names that area.', 'Vale dos Vinhedos and Yantai now each list five producers, taken from the local winegrowers’ association and the city government.', 'Where no official body gives advice, the page keeps the general guide by grape.']],
  ['23 December 2026', '10.154', ['In Beginner, the terrain note beside each area’s name is gone, under “If you like this” and in every list of areas. The first page, the quick tour, the guide and Settings no longer speak of 3D in Beginner either. Expert keeps its 3D terrain notes and the 3D study.']],
  ['23 December 2026', '10.153', ['In the 3D vineyard, under Expert, every row now has the same leaves, shoots and grapes as the front one. The rows behind used to be drawn as smooth green shapes, which showed most from the air and from the hillside. They now follow the season leaf by leaf, from winter buds and flowers to ripe bunches and autumn colour, in every region.']],
  ['23 December 2026', '10.152', ['48 areas on the Greek mainland now have their pin on the place they are named after, such as Agio Oros, Sithonia, Metsovo and Spata. The map opens there, and 33 of them have a new photo to match.', 'Riesling and Riesling Italico are two different grapes: eleven Italian pages now name the one, or both, that their rules name.', 'Langhe and similar pages now say clearly that the list of wines is not the list of grapes.']],
  ['23 December 2026', '10.151', ['The 3D vineyard in Expert is easier to move around: four ready views (Aerial, Rows, Hillside and Close vine), smooth turning, moving and zooming, and a Reset button. A short help explains the touch, mouse and keyboard controls.', 'On phones the season panel folds away, so more of the vineyard shows. Vine growth is still an illustration, labelled as such, and Beginner is unchanged.']],
  ['23 December 2026', '10.150', ['28 areas on islands now have their pin on the right island or place, such as Kos, Ikaria, Thasos, Salina and Epomeo. The map opens on the area itself, and eight areas of Sardinia have a new photo to match.']],
  ['23 December 2026', '10.149', ['Every small satellite photo now shows its own area: islands and coasts fill the frame, and no area borrows a picture from another.', 'About 150 more areas have their name and pin on the map, and about 350 pages now give one clear grape count for each list.']],
  ['23 December 2026', '10.148', ['549 areas now have a small satellite photo of their own place. Before, the photo showed a neighbouring area or mostly sea.']],
  ['23 December 2026', '10.147', ['About 160 wine areas gained a place on the map or had a wrong one corrected; 19 more still have none, because no source says where they are.', '27 Italian pages now name the grapes their own wine rules put first, or say plainly that the rules name no single lead grape.']],
  ['23 December 2026', '10.146', ['A tidy-up: notes about missing information now agree with the general guide shown beside them, about 350 pages lost cut-off labels, stray capitals and odd spacing, and 18 pages name their main grapes more clearly.', 'Madeira, Santorini and Pomerol have photos of the place itself. Prosecco has its pronunciation, serving and food guidance from its wine body.']],
  ['23 December 2026', '10.145', ['Italy, France and Germany: the last plain colour names of wines, such as Rosso frizzante, now carry their English on 9 pages.']],
  ['23 December 2026', '10.144', ['Austria, Slovenia and Bulgaria: plain colour names of wines, such as Rotwein, now carry their English on 46 pages.']],
  ['23 December 2026', '10.143', ['Denmark: its 4 wine areas are now in clear English in Expert, which finishes the clean-up. Plain colour names such as Rotwein also carry English in Germany, Spain, Portugal, Greece and Hungary, and the Romanian grape Băbească is spelled correctly']],
  ['23 December 2026', '10.142', ['Slovakia: the official wine rules and land descriptions of its 7 areas, Tokaj among them, are now in clear English in Expert, with the original Slovak text below']],
  ['23 December 2026', '10.141', ['Belgium: nine wine areas rewritten in clear English from the official texts, with the original wording kept alongside.']],
  ['23 December 2026', '10.140', ['Official wine and land text rewritten in clear English on the 10 Cypriot pages, with the Greek original behind a disclosure; main grape lists completed on Balaton and other pages where an official spelling had not been recognised.']],
  ['23 December 2026', '10.139', ['Dutch pages: the official wine and land texts now read in clear English, with the Dutch original below']],
  ['23 December 2026', '10.138', ['Czech pages: the official wine and land texts now read in clear English, with the original below. Romanian colour labels now come with English']],
  ['23 December 2026', '10.137', ['All 16 Slovenian pages now read in clear English, with the official original kept under each text.']],
  ['23 December 2026', '10.136', ['All 31 Hungarian pages now read in clear English, with the official original kept under each text. English place names such as Struma Valley, Danubian Plain, Tuscany and Sicily now find the right page first.']],
  ['23 December 2026', '10.135', ['Forty Romanian pages in Expert now have their official wine rules in clear English, from Murfatlar and Tarnave to Panciu; rosé is added to the Colour line where the rule book allows it']],
  ['23 December 2026', '10.134', ['All 53 Bulgarian pages now read in clear English, with the official original kept under each text. Colour and Serving were completed from the official documents on ten of them.']],
  ['23 December 2026', '10.133', ['The last 53 Greek pages now read in clear English, with the official original kept under each text. Greece is finished.']],
  ['23 December 2026', '10.132', ['Ninety Greek pages now read in clear English, with the official original kept under each text. Colour and serving lines were added where the rule book gives the colours. German grape names lost their list numbers, Schleswig-Holstein gained rosé and Saale-Unstrut now lists 14 main grapes of 62 allowed.']],
  ['23 December 2026', '10.131', ['Portugal: the official wine and land texts of all 33 pages are rewritten in clear English, and the Colour line is completed on 14 of them']],
  ['23 December 2026', '10.130', ['Clear English on all 22 Austrian areas, with the original German text one tap away, and the full list of wine colours on three of them.']],
  ['23 December 2026', '10.129', ['Clear English for all 31 German pages, Mosel, Rheinhessen and Württemberg among them, with the German original one tap away; 26 Landwein pages now show their official colours']],
  ['23 December 2026', '10.128', ['Guides for nine more grapes: Romorantin, Pineau d’Aunis, Pinot Meunier, Auxerrois, Elbling, Huxelrebe, Regner, Phoenix and Schönburger.']],
  ['23 December 2026', '10.127', ['The last 17 Spanish pages now have clear English in Expert. Znojmo, Piccadilly Valley and La Livinière now list their own page first in the search.']],
  ['23 December 2026', '10.126', ['Ninety Spanish pages now read in clear English, with the official original kept under each text. Colour and serving lines were added where the rule book gives the colours.']],
  ['23 December 2026', '10.125', ['Nine new Italian guides: Dogliani, Ghemme, Gattinara, Oltrepò Pavese, Collio, Alto Adige, Trentino, Bardolino and Custoza.', 'Search: the list for a full name such as Dolcetto d’Asti now appears at once, with that area first.']],
  ['23 December 2026', '10.124', ['Clean English for the last 42 Italian areas, among them Atina, Grance Senesi, Costa Viola, Frusinate, Valcamonica and Val di Magra: the official wine and place texts are rewritten in plain words, with the original one tap below. Italy is now finished.']],
  ['23 December 2026', '10.123', ['Clean English for 90 more Italian areas, among them Colli Albani, Velletri, Cesanese di Olevano Romano, Avola, Colli Perugini, Friuli Annia, Rubicone and Paestum: the official wine and place texts are rewritten in plain words, with the original one tap below.']],
  ['23 December 2026', '10.122', ['Clean English for 90 more Italian areas, among them Emilia, Marche, Campania, Alghero, Cagliari, Brindisi, Locorotondo and Torgiano: the official wine and place texts are rewritten in plain words, with the original one tap below.']],
  ['23 December 2026', '10.121', ['Clean English for 90 more Italian areas, among them Alta Langa, Dolcetto d’Asti, Freisa, Grignolino, the Oltrepò Pavese wines, Gutturnio and Modena: the official wine and place texts are rewritten in plain words, with the original one tap below.']],
  ['23 December 2026', '10.120', ['Clean English for 90 more Italian areas, among them Romagna, Verona, Elba and the Euganean Hills: the official wine and place texts are rewritten in plain words, with the original one tap below. Romagna and Verona now name their wine colours.']],
  ['23 December 2026', '10.119', ['Clean English for the first 90 Italian areas: the official wine and place texts are rewritten in plain words, with the original one tap below. Prosecco, Veneto and Trevenezie now name their wine colours.']],
  ['23 December 2026', '10.118', ['Nine French regions now have a full guide with food, serving and buying tips: Savennières, Bourgueil, Saumur-Champigny, Fleurie, Morgon, Moulin-à-Vent, Cornas, Condrieu and Château-Grillet.']],
  ['23 December 2026', '10.117', ['Clear English for the official wine and land rules of the last 44 French pages, among them most Alsace Grand Cru sites. Every French page now has its official text in clear English.']],
  ['23 December 2026', '10.116', ['Clear English for the official wine and land rules of 90 more French pages, most of them IGP areas. The IGP areas, among them Pays d’Oc, Val de Loire, Méditerranée, Côtes de Gascogne and Île de Beauté, now show their official colours and kinds of wine, with serving advice.']],
  ['23 December 2026', '10.115', ['Clear English for the official wine and land rules of 90 more French pages, among them Pauillac, Saint-Estèphe, Saint-Julien, Sauternes, Pommard, Volnay, Vosne-Romanée, Romanée-Conti, Pouilly-Fuissé, Touraine and Vin de Savoie. Quincy and Saint-Mont now have a Colour line and serving advice. Outside Provence, the rosé line from the Provence wine board now says that it is a general guide, not a local rule.']],
  ['23 December 2026', '10.114', ['Clear English for the official wine and land rules of 90 more French pages, among them Margaux, Médoc, Meursault, Montrachet, La Tâche, Mercurey, Beaujolais, Gaillac and Jurançon. The Colour line names every still colour the official text allows, as on Bandol and Limoux, and Serving now has a line for rosé, with the Provence wine board as its source.']],
  ['23 December 2026', '10.113', ['Clear English instead of machine English in the official wine and land texts of these French pages: Banyuls Grand Cru, Clos Saint-Denis, Clos des Lambrays, Grands-Échezeaux, Bienvenues-Bâtard-Montrachet, Criots-Bâtard-Montrachet, Charmes-Chambertin, Chapelle-Chambertin, Chambertin-Clos de Bèze, Faugères, Château-Chalon, Bonnezeaux, Coulée de Serrant, Savennières Roche aux Moines, Crémant de Die, Crémant de Limoux, Crémant de Bordeaux and Canon-Fronsac. The French original stays under each text.']],
  ['23 December 2026', '10.112', ['Clear English instead of machine English in the official wine and land texts of these French pages: Arbois, Fronsac, Bergerac, Crémant d’Alsace, Crémant de Loire, Crémant de Bourgogne, Coteaux d’Aix-en-Provence, Palette, Coteaux Varois en Provence, Chénas, Côte de Brouilly, Saint-Péray, Beaumes de Venise, Clos de Tart, Clos de la Roche, Chevalier-Montrachet, Crémant du Jura and Côtes du Roussillon. The French original stays under each text.']],
  ['23 December 2026', '10.111', ['Clear English instead of machine English in the official wine and land texts of these French pages: Savennières, Bourgueil, Saumur-Champigny, Fleurie, Morgon, Moulin-à-Vent, Cornas, Condrieu, Château-Grillet, Lirac, Barsac, Brouilly, Corton, Bâtard-Montrachet, Échezeaux, Bonnes-Mares, Banyuls and Coteaux du Layon. The French original stays under each text.']],
  ['23 December 2026', '10.110', ['The first 18 French pages have their official wine and land texts in clear English instead of machine English: Cassis, Les Baux de Provence, Saumur, Bandol, Champagne, Beaune, Gevrey-Chambertin, Chambolle-Musigny, Chassagne-Montrachet, Bordeaux Supérieur, Chablis Grand Cru, Corton-Charlemagne, Chambertin, Côte Rôtie, Tavel, Entre-deux-Mers, Corse and Clos de Vougeot. The French original stays under each text. More pages follow in groups.',
    'On these pages the vineyard shares of each grape are in English too. Before, they were French text taken from a table.',
    'Where our copy of an official text stops early, the note under it now says so.']],
  ['23 December 2026', '10.109', ['Expert pages now show recent rule changes under the legal rules, each marked “In force” or “Pending, not law yet”, with its source and the day it was checked.',
    'In force: Vermentino (Rolle) in Côtes du Rhône and Côtes du Rhône Villages, white wine in eleven more named villages, Seyssuel and Vienne in Côtes du Rhône, and the trial grapes Orellis and Serelis in Champagne. The term Gran Selezione is reserved from 24 December 2026.',
    'The named villages of Côtes du Rhône Villages now show their wine colours to Beginners too: ten make red, white and rosé, ten make red and white.',
    'A search for Seyssuel or Vienne-Seyssuel leads to Côtes du Rhône.',
    'Champagne: Chardonnay Rose joined the rules in 2025, not 2026. That year is put right.',
    'Pending: a cru for Seyssuel, more grapes in Bourgogne and Coteaux Bourguignons, bottling inside Sancerre, Douro-only spirit for Port, and Italian wine names in the US Farm Bill.',
    'The grape rules of Côtes du Rhône Villages now follow the rule book of November 2026 instead of the one of 2011.']],
  ['23 December 2026', '10.108', ['Eighteen more French pages: jumbled tables of figures are taken out of the French wine texts, and clear summaries replace the machine English: Ajaccio, Bellet, Bordeaux, Bourg, Bourgogne, Bourgogne Passe-tout-grains, Collioure, Côte de Beaune, Côte de Nuits-Villages, Coteaux Bourguignons, Côtes de Toul, Graves de Vayres, Limoux, Mâcon, Morey-Saint-Denis, Muscat de Frontignan, Patrimonio and Sainte-Foy-Bordeaux. Alsace lost only its jumbled tables.',
    'The texts about the land are now clear English on those eighteen pages, and on Côtes du Rhône Villages, Châtillon-en-Diois, Côtes du Vivarais, Luberon, Ventoux, Rasteau, Costières de Nîmes, Hermitage and Vinsobres.',
    'A search for a grape no longer brings up a different grape that only shares an old name with it. Savagnin, Trousseau, Merlot, Malbec and Riesling are among those put right.']],
  ['23 December 2026', '10.107', ['Complete pages for nine more regions: Adelaide Hills, Eden Valley and Mornington Peninsula in Australia, Wairarapa and Gimblett Gravels in New Zealand, and Robertson, Elgin, Walker Bay and Hemel-en-Aarde Valley in South Africa. Gimblett Gravels is a new page of its own.',
    'Walker Bay now stands at the town of Hermanus on the map, with a new satellite picture. Its marker used to stand in the sea.',
    'Nine pages in and around the Rhône: jumbled tables of figures are taken out of the French texts, and clear summaries replace the machine English: Côtes du Rhône Villages, Châtillon-en-Diois, Côtes du Vivarais, Luberon, Ventoux, Rasteau, Costières de Nîmes and Hermitage. Côtes du Rhône lost only its jumbled table.',
    'A search for Castelli di Jesi now opens on Verdicchio dei Castelli di Jesi, before its Riserva.',
    'Marino, near Rome: Beginner now has the right main grape, Malvasia Bianca di Candia, with food, serving and pronunciation. Clear summaries replace the machine English in Expert.',
    'A search for Petite Arvine no longer brings up Silvaner, which is a different grape.']],
  ['23 December 2026', '10.106', ['Guides for nine more grapes, from Switzerland, the Jura and Savoy: Chasselas, Petite Arvine, Savagnin, Poulsard, Trousseau, Mondeuse Noire, Altesse, Jacquère and Gringet.',
    'More search names, such as Gutedel, Perlan, Ploussard, Bastardo and Merenzao.',
    'Vacqueyras: a jumbled table is taken out of the original French text.']],
  ['23 December 2026', '10.105', ['Complete pages for nine more regions of Spain: Somontano, Campo de Borja, Jumilla, Yecla, Bullas, Utiel-Requena, Manchuela, Almansa and La Mancha.',
    'Marino, south of Rome, now stands at its own town on the map. Its marker used to fall in the centre of Rome.']],
  ['23 December 2026', '10.104', ['Complete pages for nine more regions of Italy: Roero, Valtellina Superiore, Lugana, Verdicchio dei Castelli di Jesi, Orvieto, Frascati, Taurasi, Salice Salentino and Cannonau di Sardegna.',
    'Frascati, Frascati Superiore and Cannellino di Frascati now stand on the Alban Hills on the map. Their marker used to fall in the centre of Rome.']],
  ['23 December 2026', '10.103', ['Complete pages for nine more regions of France: Vouvray, Pouilly-Fumé, Crozes-Hermitage, Saint-Joseph, Gigondas, Vacqueyras, Picpoul de Pinet, Minervois and Corbières.']],
  ['23 December 2026', '10.102', ['Valdeorras now stands in its right place on the map, in Galicia, with a new satellite picture. It was shown in Alicante by mistake.',
    'On phones, the “3D study” label sits in the middle of its button.']],
  ['22 December 2026', '10.101', ['Complete pages for nine more regions: Bairrada and Lisboa in Portugal, Alicante and Calatayud in Spain, Kremstal and Südsteiermark in Austria, Mittelrhein and Hessische Bergstraße in Germany, and Aloxe-Corton in Burgundy.',
    'More search names, such as Fondillón, Estremadura, South Styria, Middle Rhine and Heppenheim.']],
  ['22 December 2026', '10.100', ['Complete pages for eight more regions: Valais and Lavaux in Switzerland, Goriška Brda in Slovenia, Commandaria in Cyprus, Moravia in Czechia, the Small Carpathians in Slovakia, the Thracian Lowlands in Bulgaria and the Luxembourg Moselle.',
    'You can search for Wallis, Mikulov, Znojmo or Thracian Valley and find the right page.']],
  ['22 December 2026', '10.99', ['Complete pages for nine more regions: McLaren Vale, Yarra Valley, Clare Valley, Coonawarra and Tasmania in Australia; Hawke’s Bay and Martinborough in New Zealand; Paarl and Constantia in South Africa.',
    'You can search for places such as Watervale or Gimblett Gravels and find the region they belong to.']],
  ['22 December 2026', '10.98', ['Grape guides for Pinot Blanc, Müller-Thurgau, Blauer Portugieser, Trebbiano, Muscat Ottonel, Petit Verdot, Grenache Blanc, Marsanne and Roussanne.',
    'You can search for Pinot Bianco, Weissburgunder, Rivaner, Ugni Blanc or Garnacha Blanca and find the right page first.',
    'The “Layers” and “3D study” buttons on the map are now only in Expert.']],
  ['22 December 2026', '10.97', ['The 130 complete region pages have fewer gaps: 218 empty rows for decanting, keeping, glass, pronunciation, food and temperature now have an answer. 59 answers speak of the region or one of its wines. 159 are general guides and say so.',
    '39 rows still say “Not available”, because no good source was found.',
    'A new version now loads at once. If a page is already open, a small bar offers “Reload”.',
    'Corrected: dates on this page, “United States of America”, “Pineau d’Anjou”, the parents of Bacchus, the address and register label of Yamanashi, and the decanting advice for Tannat.']],
  ['22 December 2026', '10.96', ['Batch 16 (Argentina, Brazil and Chile): complete pages for Patagonia, San Juan, La Rioja Argentina, Serra Gaúcha, Campanha Gaúcha, Elqui, Limarí, Itata and Biobío.',
    'Grape guides for Criolla Grande, Pedro Giménez, Moscatel Rosado, Ancellotta, Isabella, Niagara, Goethe, Alicante Bouschet and Cereza.',
    'You can search for Tintorera, Isabel, Bio Bio or Serra Gaucha and find the right page. “La Rioja” finds the Spanish region first.',
    'Corrected: Anjou, Languedoc, Côtes de Provence and Puglia are back in the food filter for vegetables.']],
  ['22 December 2026', '10.95', ['Batch 15 (France and Italy): complete pages for Anjou, Chinon, Cahors, Madiran, Languedoc, Côtes de Provence, Umbria, Abruzzo and Puglia.',
    'Grape guides for Grolleau, Tannat, Carignan, Clairette, Pecorino, Montepulciano, Negroamaro, Susumaniello and Nero di Troia.',
    'You can search for Provence, Apulia, Clairette, Cariñena or Nero di Troia and find the right page.',
    'Corrected: Abruzzo now follows the rules of 2024. The irrigation rule is back on six pages that had lost it.']],
  ['22 December 2026', '10.94', ['Batch 14 (Asia): complete pages for Yamanashi, Nagano, Hokkaido, Ningxia, Shacheng (Hebei) and Huanren Icewine, and new pages for Xinjiang, Nashik and Karnataka. India is now the 47th country.',
    'Grape guides for Koshu, Muscat Bailey A, Kerner, Marselan, Petit Manseng, Longyan, Delaware, Beichun and Welschriesling. Longyan and Beichun are new to the atlas.',
    'Japanese and Chinese areas show a plain English name first, with the original name beside it. You can search for Ningxia, Hebei or Shandong.',
    'Corrected: Huanren ice wine is made from Vidal, not Merlot. A text is now called “official” only when all its sources are official.']],
  ['22 December 2026', '10.93', ['Batch 13 (England and Canada): complete pages for Sussex, Niagara Peninsula, Fraser Valley, Lake Erie North Shore and Vancouver Island, and new pages for Kent, Hampshire, Prince Edward County and the Annapolis Valley.',
    'The four new pages are marked with one approximate point on the map. They have no outline and no satellite view yet. Lake Erie North Shore now has a point on the map too.',
    'Grape guides for Bacchus, Ortega, Siegerrebe, Maréchal Foch, Baco Noir, Frontenac, Marquette, L’Acadie Blanc and Solaris. “Bacchus” now finds the white grape first.']],
  ['22 December 2026', '10.92', ['Batch 12 (East Europe, Georgia and Lebanon): complete pages for Kakheti, Atenuri (Kartli), Bekaa, Tokaj, Eger, Villány, Dealu Mare, Cotnari and Istria. Facts were read from the current rule books and wine offices.',
    'Grape guides for Saperavi, Rkatsiteli, Chinuri, Furmint, Hárslevelű, Kadarka, Fetească neagră, Fetească albă and Malvazija.',
    '“Istria”, “Malvazija” and “Leányka” now find the right page first. Hungarian letters are restored in grape names.']],
  ['22 December 2026', '10.91', ['Batch 11 (Spain and Italy): complete pages for Rueda, Cava, Montsant, Valdeorras, Getariako Txakolina and Conca de Barberà in Spain, and for Montefalco, Cerasuolo di Vittoria and Gavi in Italy. Wine lists, grape shares and ageing rules were read again from the current rule books.',
    'Grape guides for Xarel·lo, Macabeo, Parellada, Trepat, Hondarrabi Zuri, Caíño Tinto, Sagrantino, Frappato and Cortese.',
    '“Txakoli” now finds the wine of Getaria first, and “Caíño” finds the red grape of Galicia.']],
  ['22 December 2026', '10.90', ['Batch 10 (Southern Hemisphere): complete pages for Maipo, Colchagua and Casablanca in Chile, the Uco Valley and Salta in Argentina, Swartland in South Africa, Hunter Valley and Margaret River in Australia, and Central Otago in New Zealand. The label laws of the five countries are under Expert.',
    'Grape guides for Carménère, País, Torrontés, Bonarda, Pinotage, Muscat of Alexandria, Fiano, Vermentino and Arneis.',
    'Small corrections: “Cayuga” finds the grape first; Petite Sirah no longer points to Syrah as well; País has its accent; country names on grape pages are written properly, as in United States of America; and Willamette Valley explains its nine sub-regions and the two inside Chehalem Mountains.']],
  ['22 December 2026', '10.89', ['Batch 9 (United States): complete pages for Sonoma Valley, Paso Robles, Willamette Valley, Columbia Valley, Walla Walla Valley, Finger Lakes, Texas Hill Country, Monticello and Long Island, from the federal rulings that set up each wine area, the TTB label rules and the wine bodies. Start dates that were wrong are corrected; Texas Hill Country dates from 1991, not 1993.',
    'Grape guides for Zinfandel, Petite Sirah, Vidal Blanc, Cayuga White, Traminette, Norton, Blanc du Bois, Chambourcin and Seyval Blanc.',
    'Search now says “also called” when you type a grape’s second name, such as Loureiro, Zinfandel, Petite Sirah or Norton. The photo credit for Assyrtiko shows its Greek letters again.']],
  ['22 December 2026', '10.88', ['Batch 8 (Portugal and Greece): complete pages for Douro, Dão, Vinho Verde, Alentejo, Madeira, Santorini, Nemea, Naoussa and Crete, from their official rule books and wine bodies, with clean English in place of the machine-translated official texts.',
    'Grape guides for Touriga Nacional, Loureiro, Baga, Arinto, Assyrtiko, Agiorgitiko, Xinomavro and Vidiano. Tempranillo now explains its Portuguese names, Tinta Roriz and Aragonez.',
    'Search finds Crete and Naoussa under these spellings. Beginner grape pages now say when the parents, or a serving temperature, are not recorded.']],
  ['22 December 2026', '10.87', ['Batch 7 (Germany and Austria): complete pages for Rheingau, Pfalz, Nahe, Franken, Baden, Ahr, Wachau, Kamptal and Burgenland, from their wine bodies and official rules, with clean English in place of the machine-translated official texts. Kamptal now follows its 2024 decree: five grapes and three levels of origin.',
    'Grape guides for Silvaner, Rieslaner, Scheurebe, Dornfelder, Trollinger (Schiava Grossa), Grüner Veltliner, Zweigelt and Blaufränkisch. Pinot Noir now explains its German name, Spätburgunder.',
    'Muscadet Sèvre et Maine: food pairings from the growers’ federation. Search: a grape’s full second name now comes before longer names that contain it.']],
  ['22 December 2026', '10.86', ['Muscadet Sèvre et Maine, Coteaux de la Loire and Côtes de Grandlieu, and the named areas Clisson, Gorges and Le Pallet, now follow their official rules of November 2025, with clean English texts, history and tasting words.',
    'Grape pages now show the regions to try under “If you like this”; they were stored but not displayed.',
    'Italy (Expert): a note on the new rules for the consortia that protect wine names, published in the Gazzetta Ufficiale on 3 December 2026.']],
  ['22 December 2026', '10.85', ['Batch 6 (France): complete pages for Chablis, Sancerre, Alsace, Saint-Émilion, Pomerol, Châteauneuf-du-Pape, Beaujolais, Côtes du Rhône and Muscadet, from their wine bodies and official production rules, with clean English in place of the machine-translated official texts.',
    'Grape guides for Viognier, Sémillon, Gamay, Pinot Gris, Gewürztraminer, Aligoté, Melon de Bourgogne, Muscat Blanc à Petits Grains and Cinsaut. Grapes that are a mutation of another grape now say so.',
    'Corrected: Saint-Émilion showed the founding year and rules of Saint-Émilion Grand Cru; it now has its own (1936). Muscadet now follows its 2025 rules, which allow a little Chardonnay and no longer include “sur lie”.']],
  ['22 December 2026', '10.84', ['Terrain is now shared over three sites, at the same full quality; nothing changes on the map. Where no OpenStreetMap vineyard parcels were available, 757 region pages now say so plainly.']],
  ['22 December 2026', '10.83', ['Terrain for 20 Chilean areas is now served from the atlas’s second terrain site, at the same full quality; nothing changes on the map. The 3D terrain of Chile’s Atacama region, which could not open, is repaired.',
    'Corvina, Glera and Franciacorta say in Beginner too when no pronunciation was found; Valpolicella names appassimento (drying the grapes) and Franciacorta the traditional method.']],
  ['22 December 2026', '10.82', ['Batch 5 Chunk 1 (Italy): Barbaresco, Brunello di Montalcino and Valpolicella (with Amarone and Ripasso) from their consortia and official production rules, plus grape guides for Corvina, Aglianico and Nero d’Avola. The machine-translated official texts on these pages are replaced by clean English.',
    'Batch 5 Chunk 2 (Italy): Etna, Franciacorta and Soave from their consortia and official production rules, plus grape guides for Garganega, Glera and Verdicchio.',
    'Grape pages with a guide can show “Grown mainly in” at a glance, now also on Godello.']],
  ['21 December 2026', '10.81', ['Batch 4 fixes: garbled machine-translated and run-together text replaced on the six Spanish regions and their grapes, food pairings and serving advice added for Beginner, and clearer names in search (Monastrell, Mencía, Albariño, DO Tejo).',
    '3D vineyard: better framing on phones, a visible slope for the Mosel, and recovery when the graphics card drops out.']],
  ['20 December 2026', '10.80', ['v79 checkpoint: improved narrow 3D default framing so trunk bases and fruiting zone stay unoccluded on phones, steeper lateral cross-slope and oblique camera for Mosel legibility, higher narrow sheet contrast, hero top-margin fix, and empty Places strip hidden until populated.',
    'Batch 4 (Spain, 6+6): Ribera del Duero, Priorat, Jerez-Xérès-Sherry, Rías Baixas, Bierzo and Penedès (noting Clàssic Penedès and linking the separate Cava DO page without duplicating it), plus grape guides for Monastrell, Palomino Fino, Mencía, Albariño / Alvarinho, Verdejo and Godello, cited from each DO Consejo Regulador, Foods and Wines from Spain / ICEX (citing MAPA), VIVC and Wiktionary.']],
  ['20 December 2026', '10.79', ['Fixed 3D vineyard grounding and shading: trunks and posts now use outward-facing bark geometry extending 35 cm into continuous tilled soil with earth contact mounds and directional cast shadows, removed the floating collar ring and pale spur caps, and replaced hairline trellis lines with dark galvanized wire tubes.',
    'Canopy, berries, slope and reliability fixes: denser layered 3D leaves with no dark silhouettes, smoother spherical grape bunches in the open fruiting zone, visible sourced vineyard slope (12.8° mean slope on Mosel), consistent modelled/illustrative badges and Harvest marker at BBCH 89, live parcel variety header updates, calmer playback speed with Paused badge, compact framing for 822×900 and 390px screens, hardened WebGL context-loss retry and map return (keeping the map canvas sized behind the study), and Beginner-friendly “terrain data” labels.']],
  ['20 December 2026', '10.78', ['Rebuilt the 3D vineyard growing-season study as one reusable, grounded, human-scale 3D row on the shared graphics canvas (eliminating the overlaid second canvas, floating vines, terrain border crossings, and white-screen GPU context loss). Features planted posts and gnarled trunks with soft shadows, depth rows fading into rolling hills, 3D curved palmate leaves, helical tendrils, floral panicles at flowering with no berries, packed variety-accurate grape clusters through ripening, crop removal at harvest, autumn colour and leaf fall, and winter pruned wood.',
    'Expert mode now gates 3D study, Window view, and the seven principal BBCH growth stages (00–97) with vineyard tasks and citations (Lorenz et al. 1995 / Meier 2018, Parker et al. 2020 GFV/GSR, Comité Champagne), including Southern Hemisphere season offsets (pilot verified across Bordeaux, Mosel and Mendoza). Beginner shows a plain-English seasonal summary in text only, with no BBCH codes or 3D controls.']],
  ['20 December 2026', '10.77', ['Added a publish check verifying that all Vitaceae Observatory commune map links use properly hyphenated commune slugs.']],
  ['20 December 2026', '10.76', ['Fixed Sangiovese, Carménère and Alvadurao Expert DNA parentage lines (replaced VIVC “See below: Bibliography” text with honest non-consensus notes); fixed inline spacing in the Vitaceae commune-map intro on all 35 pages and kept canonical https://vitaceae.fr/en/observatory/ URLs; cleaned raw French fragments in Bourgogne Expert grape roles using the INAO cahier des charges.']],
  ['20 December 2026', '10.75', ['Added Expert-only “Commune maps (Vitaceae)” section linking to exact Vitaceae Observatory CC BY 4.0 commune pages for Champagne, Bourgogne and 33 matching commune/sub-region pages (including Gevrey-Chambertin, Vosne-Romanée, Meursault, Puligny-Montrachet, Chablis and Les Riceys), with three lightweight pilot lieux-dits map embeds (Épernay on Champagne, Gevrey-Chambertin and Chablis) and plain-English descriptions of lieux-dits, relief, hillside profiles, geology and natural areas. Beginner shows one simple pointer sentence with no maps.']],
  ['18 December 2026', '10.74', ['Batch 3 regions completed to the canonical template: Yantai (EU eAmbrosia GI history, mica-schist brunisolic soil, maritime monsoon climate, Chinese/English pronunciation and honest Expert-only Not available notes for food and producers), Bourgogne (parent AOC Bourgogne guidance from BIVB without duplicating sub-region pages, plus five verified BIVB producers and “Burgundy” search alias), and Pauillac (CIVB Medoc tasting, Garonne gravel terroir, food pairings and French pronunciation, with 1936 AOC decree and legal rules strictly Expert-only alongside five 1855 Grand Cru Classé estates).',
    'Three new full grape guides from official Italian consortia and Wiktionary: Sangiovese (Consorzio Vino Chianti, Consorzio Vino Chianti Classico, Consorzio del Vino Brunello di Montalcino, Visit Tuscany), Nebbiolo (Consorzio di Tutela Barolo Barbaresco Alba Langhe e Dogliani) and Barbera (Consorzio Barbera d’Asti e Vini del Monferrato, Langhe Vini).']],
  ['18 December 2026', '10.73', ['Mendoza Expert: indexed the five verified Bodegas de Argentina producers in data/web/wines.json so “Producers to know (5)” renders live, and added a publish gate checking that every producer file is indexed.']],
  ['18 December 2026', '10.72', ['Batch 2 regions completed to the canonical template: Stellenbosch (WOSA and Stellenbosch Wine Routes history, climate, sub-routes and Cape Recipes food pairings), Okanagan Valley (Wines of British Columbia history, provincial-scope planting breakdown and food pairings) and Vale dos Vinhedos (INPI technical-sheet tasting, area rules, Portuguese pronunciation and settlement history, with honest Expert-only Not available where official food or winery lists could not be reached).',
    'Three new full grape guides from official wine bodies: Garnacha / Grenache (Inter Rhône, Consejo Regulador DOCa Rioja, Wine Australia), Cabernet Franc (Vins de Loire / InterLoire, CIVB Bordeaux, Wines of British Columbia) and Malbec / Côt (Vins de Cahors, CIVB Bordeaux, Wines of Argentina).',
    'Additional updates: verified Mendoza producers from Bodegas de Argentina, Wine Australia history on the Barossa parent zone, and exact search ranking for Cot, Grenache / Garnacha, Cabernet Franc and DO Vale dos Vinhedos.']],
  ['18 December 2026', '10.71', ['Batch 1 content expansion: sourced official Story and history completed for Mendoza (Wines of Argentina), Barossa Valley (Wine Australia and Barossa Australia) and Marlborough (Wine Marlborough and New Zealand Winegrowers), plus general white-wine glass guidance added on Marlborough.',
    'Three new full grape guides from official wine bodies and verified references: Merlot (CIVB Bordeaux, Napa Valley Vintners, Wine Australia, New Zealand Winegrowers), Syrah / Shiraz (Inter Rhône, Wine Australia, New Zealand Winegrowers) and Chenin Blanc / Steen (Vins de Loire, Wines of South Africa, Wikipedia, Wiktionary).',
    'Pre-Batch-1 quality fixes: verified all 1,597 producer entries carry real sources and added a producer-citation gate; clarified county/department-level scope on official planting shares in grape guides and At a glance; centred Tempranillo and other multi-territory origin maps on their mainland wine regions rather than distant island territories.']],
  ['18 December 2026', '10.70', ['Consistent canonical page templates across all 5,507 country, region, sub-region and grape pages: uniform heading order and fonts, no empty headings, simplified Beginner vs loaded Expert with honest source-backed “Not available” notes under Expert only.',
    'Search ranking & map fixes: “Sauvignon” and “Sauvignon Blanc” now rank Sauvignon blanc first; grape pages centre the map on the variety’s true origin (or main planting where uncovered), so Tempranillo centres Spain instead of Napa; sourced Story and history added across all six grape guides.',
    'Upgraded publish gate enforcing citations, max-3 Beginner grapes, canonical heading order, zero empty headings, exact-search ranking and grape map origin centering, plus a full consistency inventory audit.']],
  ['18 December 2026', '10.69', ['Barolo, Champagne and Napa Valley updated from their official wine bodies: Champagne adds Comité Champagne aroma and climate notes, Pinot Meunier link and Taste France food pairings; Barolo aligns ageing and 11-commune notes with the Consorzio; Napa Valley adds Napa Valley Vintners serving, decanting, ageing, food and AVA story.',
    'New grape guides for Riesling, Sauvignon Blanc and Tempranillo: how each tastes, food pairings and pronunciation from Deutsches Weininstitut, Moselwein e.V., CIVB, New Zealand Winegrowers, Consejo Regulador DOCa Rioja and Wiktionary.']],
  ['18 December 2026', '10.68', ['Bordeaux: Beginner shows the three main red grapes from the CIVB (Merlot, Cabernet Sauvignon, Cabernet Franc), pronunciation and food pairings; the full 19-grape legal list stays under Expert.',
    'Chianti (DOCG): curated separately from the Consorzio Vino Chianti and Visit Tuscany with pronunciation and food pairings, and the main grape reads Sangiovese rather than Prugnolo Gentile.',
    'Hermitage: sourced French pronunciation (Wiktionary and Wikipedia) and food pairings (Ardèche Hermitage Tourisme).',
    'Tightened the publish check to block any bottle-cost fields or currency ranges from appearing in the app or region guidance.']],
  ['17 December 2026', '10.67', ['Grape guides re-checked line by line against their sources: Cabernet Sauvignon and Chardonnay background and Pinot Noir growing notes now say only what the CIVB and BIVB pages say; the Chardonnay food link points to the BIVB Bourgogne appellation sheet.']],
  ['17 December 2026', '10.66', ['Beginner “At a glance”: where a region’s wine body names its main grape, that is shown (for example Riesling for the Mosel) instead of the first three names on the official list, which is not ranked.']],
  ['17 December 2026', '10.65', ['New typical guidance from the regions’ own wine bodies: Rioja, Mosel, Chianti Classico and Hermitage, with a source on every line.',
    'Grape guides for Cabernet Sauvignon, Chardonnay and Pinot Noir: how each usually tastes, food and how to say it.',
    'Beginner keeps taste, serving, food and how to say it; style, grapes grown, the area and keeping move to Expert.']],
  ['17 December 2026', '10.64', ['Beginner never shows an empty heading (Brazil and China signature grapes); a grape’s legal list is Expert-only.',
    'Choosing a village in search names it on the area page it opens (Épernay — a village in Champagne).',
    'A glossary link (for example Tannin) scrolls the word into view below the Beginner/Expert switch.',
    'Keyboard: the arrow keys move between Beginner and Expert, and between the appearance options.',
    'The slope key in the 3D study keeps each label on one line.']],
  ['17 December 2026', '10.63', ['The border key in the panel spaces its three line styles apart.']],
  ['17 December 2026', '10.62', ['Beginner is simpler: legal details, sub-region lists, synonyms, grape families and long grape lists move to Expert; Beginner keeps taste, main grapes, serving, food, how to say it and the story.',
    'Village search finds villages beside their vineyards too (Pauillac, Chablis, Beaune), marked “next to”.',
    'Compare fills an area’s main wine, grapes and style from its official rules when there is no typical guidance (Hermitage).',
    'Producer lists use plain names (Most celebrated, Classic, Worth discovering).',
    'On phones the border key sits in the panel, under the Borders button, so it never covers the map.',
    'At world scale a scroll zooms on the middle of the screen rather than toward the South Pole; the guide and home page describe the Borders switch correctly.']],
  ['17 December 2026', '10.61', ['Village search covers 1,916 French villages inside official or village-list boundaries.']],
  ['17 December 2026', '10.60', ['Borders: off by default, with a Borders switch in Expert, a key saying which lines are official maps, built from village lists or estimated, sea and lakes drawn over the lines, and calmer outlines for neighbouring areas. Beginner shows the pin only.',
    'Grape pages show where a grape is planted (official statistics) apart from where the rules allow it, with a clear note on New World areas that set no grape rules.',
    'Compare: the same lines for every area (main grapes, taste, serving), each marked rules, official, typical or general guide.',
    'Wine styles say which names are legal (orange, pét-nat, dealcoholised); the sparkling count explains lightly sparkling areas.',
    'Glossary: tannin, acidity, body, finish, balance, decanting and glassware. Search finds glossary terms and French villages (Épernay).',
    'Filter: sort, show more, and save the list as a spreadsheet. New Explore menu: Countries, Regions, Grapes, Styles, Learn.',
    'Vale dos Vinhedos and Yantai: what their official rules say. Country pages no longer show “not available” lines in Beginner.']],
  ['17 December 2026', '10.59', ['Beginner pages: what the wine tastes like (summary of the official tasting text), a general serving guide by colour, a link to every area with the same main grape, and the official story of the place, folded. No “not available” lines in Beginner.', 'Typical guidance added for Santorini (Wines of Greece) and Stellenbosch (Wines of South Africa).', 'China and Brazil pages say what the atlas covers there and its limits; the Coverage page explains Uruguay, India and Thailand.', 'Glossary: wine from dried grapes, wine of overripe grapes, terroir; pronunciation note updated.']],
  ['17 December 2026', '10.58', ['On a phone the open area’s pin moves clear of the title, the Layers button and the photo strip (also in landscape), and its name is written once.']],
  ['17 December 2026', '10.56', ['The Filter lists are now the app’s own lists, so a choice works the same with a mouse, a finger or the keyboard.',
    'Search with no match shows the words you typed.',
    'Expert has a Map borders switch in the panel too; sub-regions are drawn in white so they stand out from the open area’s gold border.',
    'A filter over a whole country is a soft tint from afar instead of hundreds of outlines.',
    'Pins that would lie on each other join into one, and they stand above their place so the names beneath stay readable.',
    'Country names are larger and none is cut at the globe’s edge; the photo strip names are larger too.',
    'The title has a frosted backing over busy maps, and the credit button is a full 44 points.']],
  ['17 December 2026', '10.55', ['Choosing from a list on the Filter page with the mouse now always sticks: an older update finishing late could put the list back to Any.',
    'Pins are drawn by the map: an area that is open, a favourite and in Compare shows one pin with the star and the number side by side above it; pins on the far side of the globe are hidden, and other names move out from under a pin.',
    'Borders are calmer: the country outline and the open area’s border only; Expert has a Sub-regions switch for every outline.',
    'Beginner pages are shorter: colour, grapes, taste, serving, food and one story. Producers, vintages, soil, climate and the legal texts are under Expert.',
    'The whole globe fits above the photo strip.', 'The Filter and Favourites buttons show a number instead of a dot.', 'The credit button, the title links and the map’s layer buttons answer a full 44-point touch.', 'After the map flies to an area, its pin is moved clear of the photo strip and the panel.']],
  ['17 December 2026', '10.50', ['The globe is one even sphere: the sea in the globe picture is one colour (its depth shading read as cut slices), the poles no longer show a pinwheel, and the atmosphere is lit evenly all round.', 'Whole-country views use the seamless globe picture a little longer, close-up aerial photos appear only in flat views, and the haze band along the horizon is gone.', 'Pins: the open area has a wine-red pin with its name; favourites show a star and compared regions their number 1, 2 or 3. Tap a star or number to open that area.', 'Over the globe the title sits on a frosted card; map names have a stronger outline; small grey source text is larger; the Winkler buttons and range sliders answer a 44-point touch.', 'Compare lists its regions as buttons above the table, each with a remove cross, plus Clear all.']],
  ['17 December 2026', '10.48', ['No more gold dots: wine-style and filter maps outline their areas instead of covering them in pins, and the dot before the place name, the count badges on the strip and the tour bullets are gone.', 'The welcome tour uses one style on all five steps: a serif title, plain text, the same size and alignment.', 'The compass opens pointing north, with a red north half.', 'Compare: Beginner shows plain-language lines only; where a figure is missing the table says why instead of a dash.', 'The map title has a solid outline so it reads over pale ground; button names no longer cover the panel; the last small links answer a 44-point touch.', 'Search forgives a typo in the first word of a name (Barosa finds Barossa Valley).', 'The sea is one even colour (no darker patches or seams), close views are sharper on Retina screens, and the hill shading is lighter.']],
  ['17 December 2026', '10.45', ['Choosing a country or other filter with the mouse now works: the form stays in place and only the results change.', 'Wine style, filter and compare pages put a gold pin on every matching area, at any zoom.', 'Southern regions such as Barossa and Marlborough open with north up, like everywhere else, and a compass shows which way north is; tap it to turn back.', 'Compare shows each region’s typical wine, most planted grapes, style, taste, serving and food where the atlas has them; Beginner shows the main lines only.', 'No more dark band behind the title or gloss on the panels; ground still loading shows a soft picture of itself; the sky around the globe is pale in the light theme.', 'Save for offline remembers areas already saved, and Remove offline copy takes them off the device; the System appearance follows the device again after the app returns from the background.', 'The typical guidance for Napa Valley, Barossa Valley, Marlborough, Mendoza, Champagne, Barolo and Chablis now reaches the published site (it was missing there).', 'Barossa Valley: its climate in figures, food and glass, each labelled typical with its source; red wines get general glass guidance.', 'Icon buttons show their name on hover, keyboard focus or a long press; on the 3D study a tap names the slope, facing and soil under the key; lakes show as water; leaving the 3D study returns to the exact same view.']],
  ['17 December 2026', '10.38', ['Save for offline on every region page: its map pictures are kept on this device for cellars and places with no signal. Map pictures already seen are kept too, and a notice shows when you are offline.', 'Settings: Text size (follows the iPhone or iPad text size, or choose Large to Largest) and Data saver (no 3D relief or close-up aerial photos, less battery).', 'The welcome tour and a few panels lose lines about how the atlas is made, keeping only what helps you read the page.', 'Every button answers a touch of at least 44 points; the map credit button no longer sits under the panel or on the strip of places; grey lines show where a page will appear while it loads.']],
  ['16 December 2026', '10.34', ['Country pages explain PDO and PGI only where those exact terms apply; national terms such as Brazil’s DO are not assumed to mean the same.']],
  ['16 December 2026', '10.33', ['The page title stays readable over space when the map is zoomed out, in the light theme too.', 'The filter page opens at the top.']],
  ['16 December 2026', '10.32', ['Typical serving, glass, decanting, ageing, food, pronunciation, “if you like this, try” and producer tiers for Napa Valley, Barossa Valley, Marlborough, Mendoza, Champagne, Barolo and Chablis, each line with its source and labelled typical, not legal.',
    'Chablis page no longer contradicts itself about grapes, sub-regions and serving advice.',
    'Filter by wine style, country and food.',
    'Country pages: signature grapes (Eurostat), how the classification works, and where to start.',
    'Glossary: vintage.',
    'Fixes: the Settings dialog closes when you follow a link in it; Filter, Favourites and other pages open the side panel when it is folded; style pages move the map to their areas; no dark band over space when zoomed out; softer glass highlight on large panels; land colour shows while map tiles load.']],
  ['16 December 2026', '10.31', ['Region pages say plainly that tasting notes, serving advice, food pairings and producer rankings are not available, and why.']],
  ['16 December 2026', '10.29–10.30', ['Typical grapes, from official planting statistics, for 152 Californian and 105 Argentine wine areas, labelled as typical, not legal.',
    'Wine style pages: red, white, rosé, sparkling, sweet, fortified, orange (amber), pét-nat and low-alcohol, listed only from official texts.',
    'New glossary, coverage page, this change log and the source policy.',
    'France’s areas grouped by official wine basin; long sub-region lists fold away so the summary comes first.']],
  ['16 December 2026', '10.27–10.28', ['Pages no longer carry old searches or pins from the last page; a clear “Page not found” page.',
    'Clearer borders and names on the map; small countries name every area.', 'Better search ranking, with the reason shown for synonyms.',
    'A clearer Filter with labelled counts; Compare shows country names and full grape lists.', 'The 3D study and window view reset properly; the soil key shows only soils present, with shares.']],
  ['16 December 2026', '10.25–10.26', ['The globe stays whole and round while turning, with a seamless picture.']],
  ['16 December 2026', '10.17–10.24', ['One continuous map from globe to vineyard.', 'Notes rewritten in plain English.', 'The window view shows the vines through the year.']],
  ['16 December 2026', '10.16', ['Satellite views for all 573 areas with imagery, and a country photo strip.']],
];
export function changesSheet() {
  return `<h1>What’s new</h1><p class="sub">Changes to the atlas, newest first</p>
    ${CHANGES.map(([d, v, items]) => `<h2>Version ${esc(v)} <span class="src">· ${esc(d)}</span></h2><ul class="list">${items.map(x => `<li>${esc(x)}</li>`).join('')}</ul>`).join('')}`;
}

export function sourcesSheet() {
  return `<h1>How sources are kept up to date</h1><p class="sub">Where the facts come from, and when they are checked again</p>
    <h2>What counts as a source</h2>
    <p>Official texts come first: EU and national registers, product specifications and laws. Then official statistics, such as vineyard area by variety, and scholarly datasets. Encyclopaedias are used only for names and pictures, and are labelled as secondary. Every fact shows its source and the date it was checked.</p>
    <h2>When sources are checked again</h2>
    <ul class="list">
      <li><b>Registers and specifications</b> (EU eAmbrosia, INAO, MASAF, TTB, national registers): checked before each content release; any change to an area’s rules replaces the old text.</li>
      <li><b>Planting statistics</b> (USDA NASS, INV Argentina): once a year, when the new report is published. Each page shows the year the figures describe.</li>
      <li><b>Climate, terrain and soil models</b> (TerraClimate, CHELSA, Copernicus DEM, SoilGrids): when the provider publishes a new version.</li>
      <li><b>Producers</b>: re-checked against the listing body named under each one before each content release.</li>
    </ul>
    <h2>What is never published</h2>
    <p>Guesses, invented tasting notes and working notes. When no reliable source exists, the page says “Not available” and gives the reason. A check runs before every release and stops it if working notes or placeholders are found.</p>
    <p><a class="link" href="#/changes">What’s new ›</a> · <a class="link" href="#/coverage">Coverage ›</a></p>`;
}
