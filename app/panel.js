// Info sheets (level 4). Only data from the pipeline is shown.
import { getJSON, esc, escN, countryCase, plainNote, fmt, srcList, httpsUrl, rname, nname, localAlt, lvlName, ownPhoto, nearestArea, borrowedNote } from './util.js';
import { SLOPE_STOPS, ASPECT_COLS } from './terrain.js';
import { sommData, sommBlock, familyLink, vintageBlock } from './somm.js';
import { levelMeaning } from './pages.js';
import * as Season from './season.js';
import { tileSources } from './climate.js';

const STATUS_TXT = {
  wine: 'Wine-producing country.',
  wine_unverified: 'Listed as wine-producing; OIV records no wine production.',
  viticulture_only: 'OIV records vineyards (mainly table or drying grapes) but no wine production.',
  historical_wine: 'Historical wine culture; no current commercial wine production.',
};
const COUNTRY_SUMMARY = {
  US: 'Wine-producing country whose federally recognised wine-growing areas are American Viticultural Areas (AVAs), designated by the Alcohol and Tobacco Tax and Trade Bureau (TTB) under 27 CFR part 9.',
};
const COUNTRY_GRAPE_LABEL = {
  FR: { 'trebbiano-toscano': 'Ugni Blanc' },
};
const NO_GRAPES = '<p class="note">No permitted-variety list for this area in the sources loaded so far.</p>';
const NO_TEXT = '<p class="note">No official description of this area is available. Descriptions in the atlas come only from the official product specification (the EU single document) or from reviewed, published sources.</p>';
const REG_TXT = { official_loaded: 'official register loaded', official_partial: 'official register partly included', none_exists: 'no national register exists', pending: 'national register not included' };
const LANG_EN = { ca: 'Catalan', gl: 'Galician', eu: 'Basque', de: 'German', it: 'Italian', fr: 'French', el: 'Greek', pt: 'Portuguese', ro: 'Romanian', hu: 'Hungarian', cs: 'Czech', sk: 'Slovak', sl: 'Slovenian', bg: 'Bulgarian', nl: 'Dutch', da: 'Danish', pl: 'Polish', es: 'Spanish', sv: 'Swedish', lt: 'Lithuanian', et: 'Estonian', lv: 'Latvian', hr: 'Croatian', tr: 'Turkish', en: 'English' };
function officialText(t) {
  const paras = t.text.split(/\n\n+/).map(x => `<p>${esc(x)}</p>`).join('');
  const lang = LANG_EN[t.lang] || t.lang;
  return `${paras}${t.machine_translated ? `<p class="note">${(t.translated_by === 'editorial' || t.translated_by === 'assistant') ? `${t.summary ? 'Summed up in English' : 'Translated'} from the ${t.original_older ? 'older ' : ''}official ${esc(lang)} text for this atlas${t.cut_short ? ', from the part of it that our copy holds' : ''}${t.original_older ? ', then checked against the version in force' : ''}` : `Machine translation (offline) of the official ${esc(lang)} text; wording may be awkward`}. ${t.original_older ? 'The version in force' : 'The original'} is authoritative.</p>
    <details class="orig"><summary>${t.original_older ? `Older ${esc(lang)} text, not the version in force` : `Original ${esc(lang)} text`}</summary>${typeof t.original_older === 'string' ? `<p class="note">${esc(t.original_older)}</p>` : ''}${t.original.split(/\n\n+/).map(x => `<p lang="${esc(t.lang)}">${esc(x)}</p>`).join('')}</details>`
    : t.lang && t.lang !== 'en' ? `<p class="note">The official ${esc(lang)} text, as published. No English translation is available.</p>` : ''}${srcList(t.sources)}`;
}

// Plain words for codes (audit item 4); the code stays in a tooltip. Class bounds are the published definitions:
// Köppen-Geiger (Beck et al. 2018), Winkler regions (Amerine & Winkler 1944, Ia from Jones et al. 2010),
// Huglin classes (Tonietto & Carbonneau 2004), growing-season temperature classes (Jones 2006).
const KOPPEN = { Af: 'tropical rainforest', Am: 'tropical monsoon', Aw: 'tropical savanna', As: 'tropical savanna', BWh: 'hot desert', BWk: 'cold desert',
  BSh: 'hot semi-arid', BSk: 'cold semi-arid', Csa: 'Mediterranean, hot summer', Csb: 'Mediterranean, warm summer', Csc: 'Mediterranean, cool summer',
  Cwa: 'humid subtropical, dry winter', Cwb: 'subtropical highland', Cwc: 'subtropical highland, cold', Cfa: 'humid subtropical', Cfb: 'temperate oceanic',
  Cfc: 'subpolar oceanic', Dsa: 'continental, hot dry summer', Dsb: 'continental, warm dry summer', Dsc: 'continental, cool dry summer',
  Dwa: 'continental, hot summer, dry winter', Dwb: 'continental, warm summer, dry winter', Dfa: 'continental, hot summer', Dfb: 'continental, warm summer',
  Dfc: 'subarctic', ET: 'tundra' };
const cls = (v, bands) => { if (v == null) return null; for (const [max, l] of bands) if (v < max) return l; return null; };
const winkler = v => cls(v, [[850, 'below region Ia (very cool)'], [1111, 'region Ia (very cool)'], [1389, 'region Ib (cool)'], [1667, 'region II (moderately cool)'],
  [1944, 'region III (warm)'], [2222, 'region IV (moderately hot)'], [2700, 'region V (hot)'], [1e9, 'above region V (very hot)']]);
const huglinCls = v => cls(v, [[1500, 'very cool'], [1800, 'cool'], [2100, 'temperate'], [2400, 'warm temperate'], [3000, 'warm'], [1e9, 'very warm']]);
const gstCls = v => cls(v, [[13, 'too cool for most wine grapes'], [15, 'cool'], [17, 'intermediate'], [19, 'warm'], [21, 'hot'], [24, 'very hot'], [1e9, 'too hot']]);
const koppen = k => `<abbr title="Köppen-Geiger ${esc(k)}">${esc(KOPPEN[k] || k)}</abbr>`;
// WRB reference soil groups in plain words (FAO/IUSS WRB 2022 definitions, shortened)
const WRB_PLAIN = { Acrisols: 'weathered acid clay soils', Alisols: 'acid clay soils', Andosols: 'volcanic soils', Anthrosols: 'man-made soils', Arenosols: 'sandy soils',
  Calcisols: 'lime-rich soils', Cambisols: 'young brown soils', Chernozems: 'black humus-rich soils', Cryosols: 'frozen soils', Durisols: 'silica-cemented soils',
  Ferralsols: 'deeply weathered red soils', Fluvisols: 'river-deposit soils', Gleysols: 'waterlogged soils', Gypsisols: 'gypsum-rich soils', Histosols: 'peat soils',
  Kastanozems: 'dark steppe soils', Leptosols: 'thin stony soils', Lixisols: 'weathered clay soils', Luvisols: 'clay-enriched soils', Nitisols: 'deep red clay soils',
  Phaeozems: 'dark humus-rich soils', Planosols: 'soils over a dense subsoil', Plinthosols: 'iron-mottled soils', Podzols: 'acid sandy soils',
  Regosols: 'loose weakly developed soils', Retisols: 'soils with tongued clay', Solonchaks: 'salty soils', Solonetz: 'sodium-rich soils',
  Stagnosols: 'soils with stagnant water', Technosols: 'artificial soils', Umbrisols: 'dark acid soils', Vertisols: 'swelling clay soils' };
export const wrbPlain = c => WRB_PLAIN[c] || c;
// the word “official” only where every source of the text is a register, a rule book or a public body
const isOfficial = t => !!t.sources?.length && t.sources.every(s => s.tier === 'official');
const STATUS_LABEL = { registered: 'Registered', national_only: 'National name (no separate EU registration)', unregulated: 'Not regulated', none_found: 'No protected name found',
  applied: 'Application pending', published: 'Published, not yet registered' };
const statusLabel = s => STATUS_LABEL[s] || s;
const IRRIGATION = { allowed: 'Allowed (conditions in the specification)', prohibited: 'Not allowed', 'allowed/prohibited': 'Depends on the wine (see the specification)' };
function irrigationText(v, country) {
  // French AOC wines: irrigation is banned unless authorised for a vintage under art. D. 645-5 of the Rural Code
  if (v === 'allowed' && country === 'FR') return 'May be authorised in dry years (art. D. 645-5 of the Rural Code)';
  return IRRIGATION[v] || v;
}
const sameName = (a, b) => !a || !b || a.toLowerCase().includes(b.toLowerCase()) || b.toLowerCase().includes(a.toLowerCase());

let regionsP = null;
const regions = () => (regionsP ||= getJSON('data/web/regions.json'));
const countries = () => getJSON('data/web/countries.json');
let banksP;
const banks = () => (banksP ||= getJSON('data/web/banks.json').catch(() => null));

export const CANONICAL_TEMPLATES = {
  country: {
    beginner: ['At a glance', 'Main grapes', 'Taste, serving and food', 'Story and history', 'Where to start', 'Wine regions'],
    expert: ['At a glance', 'Main grapes', 'Taste, serving and food', 'Story and history', 'Classification and legal register', 'Where to start', 'Wine regions', 'Sources'],
  },
  region: {
    beginner: ['At a glance', 'Pronunciation', 'Taste', 'Serving', 'Food pairings', 'Story and history', 'Growing season', 'If you like this'],
    expert: ['Sub-regions and hierarchy', 'At a glance', 'Pronunciation', 'Taste', 'Serving', 'Food pairings', 'Story and history', 'If you like this', 'Grapes and planting', 'Legal rules and ageing', 'Climate, topography and soil', 'Growing season', 'Commune maps (Vitaceae)', 'Wines and producers', 'Sources'],
  },
  subregion: {
    beginner: ['Parent region', 'At a glance', 'Pronunciation', 'Taste', 'Serving', 'Food pairings', 'Story and history', 'Growing season', 'If you like this'],
    expert: ['Parent region', 'Sub-regions and hierarchy', 'At a glance', 'Pronunciation', 'Taste', 'Serving', 'Food pairings', 'Story and history', 'If you like this', 'Grapes and planting', 'Legal rules and ageing', 'Climate, topography and soil', 'Growing season', 'Commune maps (Vitaceae)', 'Wines and producers', 'Sources'],
  },
  grape: {
    beginner: ['At a glance', 'Pronunciation', 'Taste', 'Serving', 'Food pairings', 'Story and history', 'Where it is planted', 'If you like this'],
    expert: ['At a glance', 'Pronunciation', 'Taste', 'Serving', 'Food pairings', 'Story and history', 'Where it is planted', 'If you like this', 'Synonyms', 'Where the rules allow it', 'Sources'],
  },
};

const sec = (title, body) => (body && body.trim() ? `<h2>${title}</h2>${body}` : '');
function collectSources(...lists) {
  const out = [], seen = new Set();
  const push = s => {
    if (Array.isArray(s)) s.forEach(push);
    else if (s && typeof s === 'object') {
      if (s.url && s.publisher) { if (!seen.has(s.url)) { seen.add(s.url); out.push(s); } }
      else Object.values(s).forEach(push);
    }
  };
  lists.forEach(push);
  return out;
}

/** Bordeaux's Left Bank, Right Bank and Entre-Deux-Mers: the three ensembles of the Bordeaux AOC specification. */
function bankBlock(id, bk, rs, heading = 'h2') {
  if (!bk) return '';
  const Hsub = heading === 'h3' ? 'h4' : 'h3';
  const Z = bk.zones, a = bk.areas[id];
  const src = `<p class="note">The three ensembles are defined in ${esc(bk.source.title)} (${esc(bk.source.publisher)}). ${esc(bk.source.method)}
    The banks are a way of reading Bordeaux, not appellations of their own.</p>`;
  if (id === 'fr-bordeaux') {
    const group = k => rs.filter(x => bk.areas[x.id]?.bank === k).sort((x, y) => (y.rk || 0) - (x.rk || 0));
    return `<${heading}>Left Bank, Right Bank</${heading}>
      <p>The Garonne and the Dordogne meet at the Bec d'Ambès to form the Gironde estuary, and the specification reads the vineyard as three ensembles.
      In the appellations' own specifications, the <b>Left Bank</b> is gravel terraces along the estuary (Margaux, Pauillac); the <b>Right Bank</b> is
      Saint-Émilion's limestone plateau with its clay-limestone soils and Pomerol's gravel over clay; <b>Entre-Deux-Mers</b>, between the rivers, is a
      clay-limestone plateau whose appellation makes dry white wines, while Cadillac, facing Sauternes across the Garonne, makes sweet ones.</p>
      ${['left', 'right', 'between'].map(k => `<${Hsub}>${esc(Z[k].name)} <span class="sub">${esc(Z[k].fr)}</span></${Hsub}><p class="note">${esc(Z[k].says)}</p>
        ${group(k).map(x => regionButton(x)).join('')}`).join('')}${src}`;
  }
  if (!a) return '';
  if (a.bank) return `<p>Bordeaux <b>${esc(Z[a.bank].name)}</b> (${esc(Z[a.bank].fr)}): ${esc(Z[a.bank].says)}.</p>${src}`;
  if (a.spans?.length) return `<p>Covers ${a.spans.map(k => `the <b>${esc(Z[k].name)}</b>`).join(', ').replace(/, ([^,]*)$/, ' and $1')} of Bordeaux.</p>${src}`;
  return '';
}

/** The "3D terrain" note after an area's name belongs to Expert: in Beginner the words are not in the page at all (ta-v10-154). */
const terrainNote = () => globalThis.document?.getElementById?.('app')?.classList?.contains('mode-expert') ? ' · 3D terrain' : '';
export function syncTerrainNotes() { document.querySelectorAll('.t3d').forEach(x => { x.textContent = terrainNote(); }); }
function regionButton(r, cname) {
  const n = rname(r);
  return `<button class="rowbtn" data-go="#/r/${esc(r.id)}">${esc(n)}${r.tr && localAlt(r.local, r.c) ? `&nbsp;<wbr><span class="src">${esc(r.local)}</span>` : r.en && !sameName(r.en, n) ? `&nbsp;<wbr><span class="src">${esc(r.en)}</span>` : ''}
   &nbsp;<wbr><span class="src"> · ${esc(r.nt || lvlName(r.lvl, r.c))}${r.st !== 'registered' && r.st !== 'national_only' ? ' (' + esc(statusLabel(r.st).toLowerCase()) + ')' : ''}${cname ? ' · ' + esc(cname) : ''}${r.tile ? `<span class="t3d">${terrainNote()}</span>` : r.sat ? ' · satellite view' : ''}</span></button>`;
}

// Phase 4 (17 Dec 2026): depth and limits, stated on the page for countries with thin official sources.
const EAMB = { url: 'https://ec.europa.eu/agriculture/eambrosia/geographical-indications-register/', title: 'eAmbrosia, EU register of geographical indications (wine)', publisher: 'European Commission', accessed: '2026-12-17', tier: 'official' };
const INPI = { url: 'https://www.gov.br/inpi/pt-br/servicos/indicacoes-geograficas/fichas-tecnicas-de-indicacoes-geograficas', title: 'Fichas técnicas de indicações geográficas', publisher: 'INPI (Brazil’s industrial property institute)', accessed: '2026-12-17', tier: 'official' };
const COVER = {
  CN: `<p>4 areas: the Chinese wine names protected in the EU and listed in its register. For each, the atlas shows the name, its protection and the grapes named in the register file. China’s own national list of geographical indications has not been loaded and checked, so other Chinese wine areas are not shown.</p>
    <p class="expert-only">Not shown, and why: official boundaries (positions are approximate), tasting descriptions, ageing rules and serving guidance. None has been read from a checked official source yet.</p>${srcList([EAMB])}`,
  BR: `<p>13 areas: every wine geographical indication registered by INPI (10 indications of provenance, 3 designations of origin), found by reading all of INPI’s technical sheets. Grapes are those each area’s technical specification authorises; outlines are drawn from IBGE municipal and district limits, so they are approximate.</p>
    <p class="expert-only">Not shown, and why: tasting descriptions, ageing rules and serving guidance. The specifications have not yet been read for them.</p>${srcList([INPI])}` };
export async function countrySheet(iso) {
  const [cs, rs] = await Promise.all([countries(), regions()]);
  const c = cs.find(x => x.iso === iso);
  if (!c) return `<h1>Unknown country</h1>`;
  const list = rs.filter(r => r.c === iso).sort((a, b) => (b.tile - a.tile) || (rname(a)).localeCompare(rname(b)));
  const w = c.oiv.wine_production_khl, v = c.oiv.vineyard_area_ha;
  const g = await countryGuideData(iso, c, list);
  const oivDL = (w.value != null || v.value != null)
    ? `<dl><dt>Wine production</dt><dd>${w.value != null ? fmt(w.value) + ' thousand hl (' + w.year + ')' : '—'}</dd>
        <dt>Vineyard area</dt><dd>${v.value != null ? fmt(v.value) + ' ha (' + v.year + ')' : '—'}</dd></dl>` : '';
  const statusLine = COUNTRY_SUMMARY[iso] || STATUS_TXT[c.status];
  const begAtAGlance = (oivDL || c.status)
    ? `${oivDL ? oivDL + '<p class="note">The OIV vineyard area includes table and drying grapes, not only wine grapes.</p>' : `<p>${esc(statusLine)}</p>`}` : '';
  const expAtAGlance = (oivDL || '<p class="note na">Not available: OIV records no wine production or vineyard area figures for this country in the loaded table.</p>')
    + `<p>${esc(statusLine)}${c.note ? ' ' + escN(c.note) : ''}</p>`;
  const begBody = [
    sec('At a glance', begAtAGlance),
    sec('Main grapes', g.begGrapes),
    sec('Where to start', g.start),
  ].join('');
  const expBody = [
    sec('At a glance', expAtAGlance),
    sec('Main grapes', g.expGrapes),
    sec('Taste, serving and food', '<p class="note na">Not available: tasting, serving and food guidance is curated at region and grape level because styles vary across regions.</p>'),
    sec('Story and history', '<p class="note na">Not available: no country-level wine history from an official source has been added yet.</p>'),
    sec('Classification and legal register', g.classification),
    sec('Where to start', g.start || '<p class="note na">Not available: no regions here have sourced tasting or grape detail for a starter list yet.</p>'),
  ].join('');
  const regCountNote = `<p class="note">The count shows how finely the law divides the land, not how important the wine is. ${iso === 'FR' ? 'France lists every appellation, village and named site (climat, premier cru, “dénomination géographique complémentaire”) as its own name, so it has far more entries than any other country.' : 'Some countries list every village and named site; others have a few large regions.'} <a class="link" href="#/coverage">How areas are counted</a></p>`;
  const regFind = list.length > 12 ? `<label class="list-find"><span class="sr-only">Find a wine region in ${esc(c.name)}</span>
    <input type="search" data-find="#c-list" data-find-all="#c-all" placeholder="Find a region in ${esc(c.name)}" autocomplete="off" spellcheck="false"></label>
    <p class="note" data-find-count aria-live="polite" hidden></p>` : '';
  const regList = list.length ? groupedList(list, iso) : '<div id="c-list"><p class="note">' + escN(c.register?.note || 'No wine areas are listed for this country.') + '</p></div>';
  const cLocal = localAlt(c.local, iso);
  const cSub = cLocal && cLocal.trim().toLowerCase() !== c.name.trim().toLowerCase() ? `<p class="sub">${esc(cLocal)}</p>` : '';
  return `<div class="sheet-tpl" data-page-kind="country">
    <h1>${esc(c.name)}</h1>${cSub}
    <div class="tags"><span class="tag">${c.world === 'old' ? 'Old World' : 'New World'}</span>
      <span class="tag ${c.status === 'wine' ? '' : 'warn'}">${esc(c.status.replace('_', ' '))}</span>
      ${c.overseas_of ? `<span class="tag">overseas, shown with ${esc(c.overseas_of)}</span>` : ''}</div>
    <p class="beginner-only">${esc(statusLine)}${c.note ? ' ' + escN(c.note) : ''}</p>
    ${c.political_note ? `<p class="note">${escN(c.political_note)}</p>` : ''}
    ${COVER[iso] ? `<details class="fold" open><summary>What the atlas covers here, and its limits</summary>${COVER[iso]}</details>` : ''}
    <div class="beginner-only">${begBody}</div>
    <div class="expert-only">${expBody}</div>
    <h2>Wine regions (${fmt(list.length)})</h2>${regCountNote}${regFind}${regList}
    <div class="expert-only"><h2>Sources</h2>${srcList(c.sources)}</div>
    <details class="fold beginner-only"><summary>Sources for this page</summary>${srcList(c.sources)}</details>
  </div>`;
}

// ---- Country guide: signature grapes (Eurostat vineyard survey, CC BY 4.0), classification & starter list
let cgP = null, startP = null;
const NON_EU_DEF = {
  PDO: 'A protected designation of origin: all the grapes come from the named area, the wine is made there, and its character is due to that place. The atlas takes these names from the EU or UK register of protected names, which both use this definition.',
  PGI: 'A protected geographical indication: at least 85% of the grapes come from the named area, and the wine is made there. The atlas takes these names from the EU or UK register of protected names, which both use this definition.' };
const EU_MEMBERS = new Set(['AT', 'BE', 'BG', 'HR', 'CY', 'CZ', 'DK', 'EE', 'FI', 'FR', 'DE', 'GR', 'HU', 'IE', 'IT', 'LV', 'LT', 'LU', 'MT', 'NL', 'PL', 'PT', 'RO', 'SK', 'SI', 'ES', 'SE']);
/** Expert-only notes on who looks after a country's protected names. Italy: decree and Gazette notice read 22 Dec 2026. */
const GOVERNANCE = {
  IT: `<h3>Who protects the names: the consortia</h3>
    <p>Italy’s wine PDOs and PGIs are looked after by recognised protection consortia (consorzi di tutela). A ministry decree of 17 November 2026, published in the Gazzetta Ufficiale no. 282 of 3 December 2026, sets new rules for how they are formed, recognised and supervised. It replaces the decree of 18 July 2018.</p>
    <ul class="list"><li><b>Supervision</b>: the consortia’s checks are aimed mainly at the trade stage and are coordinated by ICQRF, the ministry’s fraud inspectorate. They may not check the bodies that certify the wines.</li>
    <li><b>Online</b>: they also watch how the names are used on online interfaces and in internet domain names, and can act against registrations that break the protection.</li>
    <li><b>Existing consortia</b>: they have until 14 May 2027 to bring their statutes into line and send in their documents.</li></ul>
    ${srcList([{ url: 'https://www.masaf.gov.it/flex/cm/pages/ServeBLOB.php/L/IT/IDPagina/25485', title: 'Decreto ministeriale n. 633587 of 17 November 2026: consorzi di tutela for wine PDOs and PGIs', publisher: 'Ministero dell’agricoltura, della sovranità alimentare e delle foreste (MASAF)', accessed: '2026-12-22', tier: 'official' },
      { url: 'https://www.gazzettaufficiale.it/gazzetta/serie_generale/caricaDettaglio?dataPubblicazioneGazzetta=2026-12-03&numeroGazzetta=282', title: 'Gazzetta Ufficiale, Serie generale no. 282 of 3 December 2026 (contents)', publisher: 'Istituto Poligrafico e Zecca dello Stato', accessed: '2026-12-22', tier: 'official' }])}`,
};
async function countryGuideData(iso, c, list) {
  const [cg, st] = await Promise.all([(cgP ||= getJSON('data/web/country_grapes.json').catch(() => null)),
    (startP ||= Promise.all(['curated', 'wines', 'typical'].map(f => getJSON(`data/web/${f}.json`).catch(() => [])))
      .then(([cu, wi, ty]) => ({ cu: new Set(cu), wi: new Set(Array.isArray(wi) ? wi : Object.keys(wi)), ty: new Set(ty) })))]);
  const g = cg?.countries?.[iso];
  const grapeRows = (xs, maxPct) => xs.map(x => { const nm = COUNTRY_GRAPE_LABEL[iso]?.[x.id] || x.name; return `<li><span class="gname">${x.id ? `<a class="link" href="#/g/${esc(x.id)}">${esc(nm)}</a>` : esc(nm)}</span>
    <span class="gbar" aria-hidden="true"><i style="width:${Math.round(100 * x.pct / maxPct)}%"></i></span><span class="gpct">${x.pct < 10 ? x.pct.toFixed(1) : Math.round(x.pct)}%</span></li>`; }).join('');
  const begGrapes = g?.grapes?.length ? `<p class="typ-label"><span class="typ">Typical, not a rule</span> Top planted wine grapes, ${g.year} survey (share of ${fmt(g.total_ha)} ha)</p>
    <ul class="typical">${grapeRows(g.grapes.slice(0, 3), g.grapes[0].pct)}</ul>${srcList([cg.source])}` : '';
  const expGrapes = g?.grapes?.length ? `<p class="typ-label"><span class="typ">Typical, not a rule</span> The most planted wine grapes, ${g.year} survey: share of ${fmt(g.total_ha)} ha of surveyed main varieties</p>
    <ul class="typical">${grapeRows(g.grapes, g.grapes[0].pct)}</ul><p class="note">Each bar is drawn against the most planted grape.</p>${srcList([cg.source])}`
    : `<p class="note na">Not available: the national planting statistics loaded so far (Eurostat's vineyard survey) cover EU countries only.${['US', 'AR'].includes(iso) ? ' Some region pages show what is planted under Grapes and planting, from official state or national statistics.' : ''}</p>`;
  const lv = new Map(); for (const r of list) lv.set(r.lvl, (lv.get(r.lvl) || 0) + 1);
  const inEU = EU_MEMBERS.has(iso);
  const lvDL = lv.size ? `<dl>${[...lv].sort((a, b) => b[1] - a[1]).map(([l, n]) => {
    const m = levelMeaning(l);
    const txt = m && !inEU && NON_EU_DEF[l] ? NON_EU_DEF[l] : m?.text;
    return `<dt>${esc(l)} · ${fmt(n)} area${n === 1 ? '' : 's'}</dt><dd>${m ? `${esc(txt)} <a class="link" href="#/glossary">Glossary</a>` : '<span class="na">A national level: its official definition is in the register linked on each area’s page.</span>'}</dd>`;
  }).join('')}</dl>` : '';
  const regLine = `<p class="note">Register status: <b>${esc(REG_TXT[c.register.status] || c.register.status)}</b>${c.register.note && !/^National register or regulator/.test(c.register.note) ? ' · ' + escN(c.register.note) : ''}</p>`;
  const classification = lvDL + regLine + (GOVERNANCE[iso] || '');
  const score = r => (st.cu.has(r.id) ? 4 : 0) + (st.wi.has(r.id) ? 2 : 0) + (st.ty.has(r.id) ? 1 : 0) + (r.tile ? 1 : 0);
  const top = list.filter(r => score(r) > 1).sort((a, b) => score(b) - score(a) || (a.rk ?? 1e9) - (b.rk ?? 1e9) || rname(a).localeCompare(rname(b))).slice(0, 5);
  const start = top.length ? `<div>${top.map(r => regionButton(r)).join('')}</div><p class="note">Ranked by how much each page can show a beginner, not by wine quality.</p>` : '';
  return { begGrapes, expGrapes, classification, start };
}

/** A country's areas as a hierarchy (Phase 2, item 12): top-level areas only, each with the count of named sites
 *  (e.g. premier cru climats) inside it; France grouped by its official wine basins (Décret n° 2008-1359).
 *  #c-all is the full flat list, shown only while the find box has text. */
function groupedList(list, iso) {
  const ids = new Set(list.map(r => r.id)), byId = new Map(list.map(r => [r.id, r])), direct = new Map();
  const addEdge = (a, b) => { if (a !== b && ids.has(a) && ids.has(b)) (direct.get(a) || direct.set(a, new Set()).get(a)).add(b); };
  for (const r of list) {
    if (r.parent) addEdge(r.parent, r.id);
    for (const k of r.kids || []) addEdge(r.id, k);
  }
  const kids = new Map();
  for (const r of list) {
    const seen = new Set(), q = [...(direct.get(r.id) || [])];
    while (q.length) {
      const cur = q.shift();
      if (cur === r.id || seen.has(cur)) continue;
      seen.add(cur);
      for (const nxt of direct.get(cur) || []) if (!seen.has(nxt)) q.push(nxt);
    }
    if (seen.size) kids.set(r.id, seen.size);
  }
  const top = list.filter(r => !r.parent || !ids.has(r.parent));
  const flat = `<div id="c-all" hidden>${list.map(r => regionButton(r)).join('')}</div>`;
  const btn = r => kids.get(r.id) ? regionButton(r).replace('</button>', `<span class="src"> · ${fmt(kids.get(r.id))} named site${kids.get(r.id) === 1 ? '' : 's'} inside</span></button>`) : regionButton(r);
  if (top.length === list.length && iso !== 'FR') return `<div id="c-list">${list.map(r => regionButton(r)).join('')}</div>${flat}`;
  const byName = (a, b) => rname(a).localeCompare(rname(b));
  if (iso !== 'FR') return `<p class="note">${fmt(top.length)} main areas; ${fmt(list.length - top.length)} named sites sit inside them and are listed on each area’s page.</p>
    <div id="c-list">${top.sort((a, b) => (b.tile - a.tile) || byName(a, b)).map(btn).join('')}</div>${flat}`;
  const groups = new Map();
  for (const r of top) {
    const k = r.bs?.length === 1 ? r.bs[0] : r.bs?.length > 1 ? 'multi' : 'none';
    (groups.get(k) || groups.set(k, []).get(k)).push(r);
  }
  const label = k => k === 'multi' ? 'Across two wine basins' : k === 'none' ? 'Not yet placed in a wine basin' : FR_BASINS[k] || k;
  const order = [...groups.keys()].sort((a, b) => (a === 'none') - (b === 'none') || (a === 'multi') - (b === 'multi') || groups.get(b).length - groups.get(a).length);
  return `<p class="note">${fmt(top.length)} appellations and IGP names, grouped by France’s official wine basins. The ${fmt(list.length - top.length)} premier cru climats and other named sites (dénominations géographiques complémentaires) are listed on the page of the appellation they belong to.</p>
    <div id="c-list">${order.map(k => {
      const g = groups.get(k).sort(byName), inner = g.reduce((n, r) => n + (kids.get(r.id) || 0), 0);
      return `<details class="fold"><summary>${esc(label(k))} · ${fmt(g.length)}${inner ? `&nbsp;<wbr><span class="src">+ ${fmt(inner)} named sites</span>` : ''}</summary>${g.map(btn).join('')}</details>`;
    }).join('')}</div>${flat}`;
}

// Köppen C/D boundary: Beck et al. 2018 (used in the pipeline) put it at 0 °C for the coldest month, Köppen's original at -3 °C.
function koppenBorder(cl) {
  const t = cl.monthly_tmean_c?.length === 12 ? Math.min(...cl.monthly_tmean_c) : null;
  if (t == null || !/^D/.test(cl.koppen || '') || t <= -3) return '';
  return `<p class="note">Borderline climate type: the coldest month averages ${t} °C. With the 0 °C boundary used here (Beck et al. 2018) that makes it ${esc(cl.koppen)}; with Köppen's original −3 °C boundary it would be ${esc('C' + cl.koppen.slice(1))}.</p>`;
}

/** Rain: the wine body's own figure comes first where the climate map says something else, and the map's figure says what it covers. */
function rainRows(cl) {
  const o = cl.rain_official;
  if (cl.rain_na) return `<dt>Rain</dt><dd${o ? '' : ' class="na"'}>${o ? `${esc(o.text)}. ` : ''}${esc(cl.rain_na)}</dd>`;
  if (o) return `<dt>Rain, annual</dt><dd>${esc(o.text)}</dd>
      <dt>Rain, map average</dt><dd>${fmt(cl.rain_annual_mm)} mm a year, ${fmt(cl.rain_gs_mm)} mm in the growing season. This is an average of map squares of about 4 km over the whole area inside the outline, not a measurement in the vineyards, so it differs from the figure above</dd>`;
  return `<dt>Rain, annual</dt><dd>${fmt(cl.rain_annual_mm)} mm</dd>
      <dt>Rain, growing season</dt><dd>${fmt(cl.rain_gs_mm)} mm</dd>`;
}

function climateBlock(cl, heading = 'h3') {
  if (cl.na) return `<${heading}>Climate</${heading}>\n    <p class="note na">Not available. ${esc(cl.na)}</p>`;
  const x = cl.cross_check;
  const flags = [...(cl.review?.notes || [])];
  return `<${heading}>Climate (${esc(cl.period || '')})</${heading}>
    ${cl.review?.status === 'unvalidated' ? '<p class="note">These figures come from one gridded climate dataset and are not compared here with weather-station records.</p>' : ''}
    ${koppenBorder(cl)}
    <dl>
      <dt>Growing-season mean</dt><dd>${cl.gst_c} °C (σ ${cl.interannual_sd?.gst_c ?? '—'})${gstCls(cl.gst_c) ? `, ${gstCls(cl.gst_c)} (Jones 2006)` : ''}</dd>
      <dt>Winkler GDD</dt><dd>${fmt(cl.gdd_winkler)} (σ ${fmt(cl.interannual_sd?.gdd_winkler)})${winkler(cl.gdd_winkler) ? `, ${winkler(cl.gdd_winkler)}` : ''}</dd>
      <dt>Huglin index</dt><dd>${fmt(cl.huglin)} (σ ${fmt(cl.interannual_sd?.huglin)})${huglinCls(cl.huglin) ? `, ${huglinCls(cl.huglin)} (Tonietto &amp; Carbonneau 2004)` : ''}</dd>
      <dt>Validation</dt><dd>${esc(cl.check || ({ unvalidated: 'one dataset, not compared with a second', cross_checked_agree: 'cross-checked, datasets agree', disagreement: 'datasets disagree' })[cl.review?.status] || cl.review?.status || '—')}</dd>
      ${rainRows(cl)}
      <dt>Köppen</dt>${cl.koppen ? `<dd>${esc(cl.koppen)} (${esc(KOPPEN[cl.koppen] || '?')})</dd>` : `<dd class="na">${esc(cl.koppen_na || 'Not available')}</dd>`}
      <dt>Dataset</dt><dd>${esc(cl.dataset)}</dd>
      <dt>Weighting</dt><dd>${esc(cl.method?.weighting || '')}</dd>
      ${x ? `<dt>Cross-check</dt><dd>${esc(x.dataset)}: GDD ${fmt(x.gdd_winkler)}, Huglin ${fmt(x.huglin)}, rain ${fmt(x.rain_annual_mm)} mm${cl.rain_official ? ' (map average)' : ''}
        (${x.flags.length ? 'disagrees' : 'agrees'})</dd>` : ''}
    </dl>
    ${flags.map(f => `<p class="flag">${escN(f)}</p>`).join('')}
    <p class="note">${esc(cl.method?.gdd || '')}. Grid values (1–4 km) do not capture slope microclimates.</p>
    ${srcList(cl.sources.concat(x ? x.sources : []))}`;
}

/** State a facing only when slopes are steep enough to matter (mean above 5°) and one direction clearly leads. */
function aspectWords(v) {
  const sh = Object.entries(v.aspect_shares_pct || {}).sort((a, b) => b[1] - a[1]);
  if (v.slope_mean_deg > 5 && sh.length && sh[0][1] >= 25 && sh[0][1] - (sh[1]?.[1] || 0) >= 8) return `mostly facing ${esc(sh[0][0])}`;
  return v.slope_mean_deg <= 5 ? 'gentle enough that no facing dominates' : 'with no dominant direction';
}
function terrainBlock(st, meta, heading = 'h3') {
  const v = st.vineyard && st.vineyard.alt_min_m != null ? st.vineyard : null;
  const asp = (s) => Object.entries(s.aspect_shares_pct).sort((a, b) => b[1] - a[1]).slice(0, 3).map(([k, p]) => `${k} ${p}%`).join(', ');
  return `<${heading}>Topography</${heading}>
    <dl>
      ${v ? `<dt>Vineyards (OSM)</dt><dd>${v.alt_min_m}–${v.alt_max_m} m, p10–p90 ${v.alt_p10_m}–${v.alt_p90_m}, mean ${v.alt_mean_m} m</dd>
      <dt>Vineyard slope</dt><dd>mean ${v.slope_mean_deg}°, p90 ${v.slope_p90_deg}°</dd>
      <dt>Vineyard aspect</dt><dd>${asp(v)}</dd>
      ${v.osm ? `<dt>Parcels</dt><dd>${fmt(v.osm.features)} OSM polygons (${esc((v.osm.osm_timestamp || '').slice(0, 10))})</dd>` : ''}` : ''}
      <dt>Appellation</dt><dd>${st.alt_min_m}–${st.alt_max_m} m, mean ${st.alt_mean_m} m, slope ${st.slope_mean_deg}°</dd>
      <dt>Terrain model</dt><dd>${esc(meta.dem.product)}, ${meta.grid.res_m} m grid, vertical ×${meta.exaggeration}</dd>
      <dt>Imagery</dt><dd>Sentinel-2 L2A median of ${meta.imagery.n_used} scenes, ${esc(meta.imagery.date_range)}</dd>
    </dl>
    ${v ? '' : `<p class="note">${escN(st.vineyard?.note || 'No vineyard parcel layer for this region.')}</p>`}
    <p class="note">${esc(v ? v.scope : st.scope)}</p>`;
}

function soilBlock(soil, heading = 'h3') {
  const s = soil.summary, top = s.wrb_shares.filter(x => x.share_pct >= 1);
  return `<${heading}>Soil (modelled)</${heading}>
    <dl>
      <dt>WRB groups</dt><dd>${top.map(x => `${esc(x.class)} ${x.share_pct}%`).join(', ')}</dd>
      ${['clay', 'sand', 'silt', 'phh2o', 'soc'].map(k => s[k]?.mean != null ? `<dt>${esc(s[k].label)}</dt><dd>${s[k].mean} ${esc(s[k].unit)} (p10–p90 ${s[k].p10}–${s[k].p90}), ${esc(s[k].depth)}</dd>` : '').join('')}
    </dl>
    <p class="note">ISRIC SoilGrids is a 250 m machine-learning model. It cannot resolve terraces or the parent rock that defines many crus.</p>`;
}

function memberBlocks(id, meta, heading = 'h3') {
  const m = meta?.members?.[id];
  if (!meta) return '<p class="note na">Not available: climate, terrain and soil statistics are computed from a 3D terrain model, and this area does not have one yet.</p>';
  if (meta.flat) return `<p class="note">Satellite view: Sentinel-2 L2A, median of ${meta.imagery.n_used} cloud-free growing-season scenes (${esc(meta.imagery.date_range.replace('/', ' to '))}), about ${Math.round(meta.imagery.res_m)} m per pixel, centred on the area's approximate position. There is no official outline for this area, so there is no 3D terrain and no climate, slope or soil statistics.</p>`;
  if (!m || m.note) return `<p class="note na">${escN(m?.note || 'Not available: no climate, terrain or soil statistics for this appellation in this tile.')}</p>`;
  return climateBlock(m.climate, heading) + terrainBlock(m.elevation_stats, meta, heading) + soilBlock({ summary: m.soil_summary, legend: meta.soil.legend }, heading);
}

/** At-a-glance facts for both Beginner (max 3 grapes) and Expert. */
function glanceRows(r, c, gn, t, cu, sd) {
  const cl = r.classification, st = r.styles, g = r.grapes;
  const rows = [];
  rows.push(`<dt>What it is</dt><dd>${esc(tierLabel(cl, r.country))}${c ? ' in ' + (/^United /.test(c.name) ? 'the ' : '') + esc(c.name) : ''}</dd>`);
  if (cl.year_created?.value != null) rows.push(`<dt>Year created</dt><dd>${esc(String(cl.year_created.value))}</dd>`);
  if (cu?.colour) rows.push(`<dt>Colour&nbsp;<wbr><span class="typ">typical</span></dt><dd>${esc(CU_COLOUR[cu.colour] || cu.colour)}</dd>`);
  else if (st?.colours?.length) rows.push(`<dt>Colour</dt><dd>${st.colours.map(x => esc(COLOUR_WORD[x] || x)).join(', ')}</dd>`);
  if (st?.types?.length) rows.push(`<dt>Wine types</dt><dd>${st.types.map(typeLabel).map(esc).join('; ')}</dd>`);
  if (st?.eu_categories?.length && !cu) rows.push(`<dt>Style</dt><dd>${st.eu_categories.map(x => esc(STYLE_WORD[x] || x)).join(', ')}</dd>`);
  const main = g?.principal?.length ? g.principal : null;
  // lead: the grape or grapes the page's own official rules require for all its wines; the longer list stays under Expert
  if (g?.lead?.length && !cu?.grape) rows.push(`<dt>Main grapes</dt><dd>${g.lead.map(esc).join(', ')}&nbsp;<wbr><span class="src">(set by the wine rules; more under Expert)</span></dd>`);
  // no_lead: the official rules were read and give no share to any one grape, so three names off a long list would mislead
  else if (g?.no_lead && main && !cu?.grape) rows.push(`<dt>Main grapes</dt><dd>No single lead grape in the wine rules&nbsp;<wbr><span class="src">(the full list is under Expert)</span></dd>`);
  // the first three names off the official list: that order says nothing about importance, so never call them the top three
  else if (main && !cu?.grape) rows.push(`<dt>Main grapes</dt><dd>${main.slice(0, 3).map(x => esc(g.spec_names?.[x] || gn[x]?.[0] || x.replace(/-/g, ' '))).join(', ')}${main.length > 3 ? `&nbsp;<wbr><span class="src">(3 of ${twoLists(g) || !g.permitted?.length ? `${main.length} main grapes` : `${main.length} grapes allowed`}, not a ranking; the full list is under Expert)</span>` : ''}</dd>`);
  else if (g?.permitted?.length && g.permitted.length <= 3 && !cu?.grape) rows.push(`<dt>Grapes allowed</dt><dd>${g.permitted.slice(0, 3).map(x => esc(g.spec_names?.[x] || gn[x]?.[0] || x.replace(/-/g, ' '))).join(', ')}</dd>`);
  const sdCol = ['red', 'white', 'rose', 'orange'].filter(k => sd?.colours ? sd.colours.includes(k) : (sd?.wines || []).some(w => colsOf(w).includes(k)));
  if (!cu?.colour && !st?.colours?.length && sdCol.length) rows.push(`<dt>Colour&nbsp;<wbr><span class="typ">official</span></dt><dd>${sdCol.map(x => esc(COLOUR_WORD[x] || x)).join(', ')}&nbsp;<wbr><span class="src">(the wines the official rule book describes)</span></dd>`);
  else if (t && !cu?.colour && !st?.colours?.length) rows.push(`<dt>Colour&nbsp;<wbr><span class="typ">typical</span></dt><dd>${colourWords(t.colours)}</dd>`);
  if (t && !main && !g?.permitted?.length) rows.push(`<dt>Most planted&nbsp;<wbr><span class="typ">typical</span></dt><dd>${t.grapes.slice(0, 3).map(x => esc(x.name)).join(', ')}${t.area?.label ? `&nbsp;<wbr><span class="src">(${esc(t.area.label)} figure)</span>` : ''}</dd>`);
  const said = rows.join('');
  if (cu?.grape && !/<dt>(Main grapes|Most planted)/.test(said)) rows.push(`<dt>Main grape${/[,;]| and /.test(cu.grape) ? 's' : ''}&nbsp;<wbr><span class="typ">${cu.kind === 'legal' ? 'official' : 'typical'}</span></dt><dd>${esc(cu.grape)}</dd>`);
  return `<dl>${rows.join('')}</dl>`;
}
const BIVB_TEMP = { url: 'https://www.bourgogne-wines.com/tips-and-tastings/choosing-and-serving-wine/serving-wine/what-temperature/serving-temperature-revealing-aromas,3465,17603.html', title: 'Serving temperature, revealing aromas (general guide by wine type)', publisher: 'BIVB (Burgundy wine board), bourgogne-wines.com', accessed: '2026-12-17', tier: 'reliable' };
const BIVB_GLASS = { url: 'https://www.bourgogne-wines.com/tips-and-tastings/choosing-and-serving-wine/serving-wine/what-kind-of-glass/choosing-the-right-wine-glass-for-an-intense-tasting-experience,3464,17602.html', title: 'Choosing the right wine glass (general guide)', publisher: 'BIVB (Burgundy wine board), bourgogne-wines.com', accessed: '2026-12-17', tier: 'reliable' };
const CIVP_ROSE = { url: 'https://www.vinsdeprovence.com/en/a-table-neutral/les-5-regles-pour-un-aperitif-rose-reussi', title: 'The 5 rules of a successful rosé aperitif (temperature and glass)', publisher: 'CIVP (Provence wine board), vinsdeprovence.com', accessed: '2026-12-23', tier: 'official' };
// the areas of Provence, where that line is local advice; everywhere else it is only a general guide, and says so
const PROVENCE = new Set(['fr-cotes-de-provence', 'fr-cotes-de-provence-la-londe', 'fr-cotes-de-provence-sainte-victoire', 'fr-coteaux-d-aix-en-provence', 'fr-coteaux-varois-en-provence', 'fr-les-baux-de-provence', 'fr-bandol', 'fr-bellet', 'fr-cassis', 'fr-palette', 'fr-pierrevert',
  'fr-alpes-de-haute-provence', 'fr-alpes-maritimes', 'fr-alpilles', 'fr-maures', 'fr-mont-caume', 'fr-pays-des-bouches-du-rhone', 'fr-var']);
const SERVE = {
  sparkling: ['Sparkling', '6–8 °C, in a narrow glass such as a flute, which keeps the bubbles and aromas longer.'],
  white: ['White', '10–12 °C for lively, fruity whites, 12–14 °C for fuller ones, in a glass with a narrower bowl than a red-wine glass.'],
  rose: ['Rosé', '8–10 °C, in a stemmed glass that narrows at the top, as the Provence wine board advises for its rosés.'],
  red: ['Red', '16–17 °C, in a glass with a wide, rounded bowl that closes in at the top; above about 18 °C the alcohol starts to taste hot.'] };
/** Colours of one wine the official text describes: its colour field, else the words of its English name ("Red and rosé"). */
const colsOf = w => w.colour ? [w.colour] : ['red', 'white', 'rose'].filter(k => (k === 'rose' ? /ros[eé]/i : new RegExp(`\\b${k}\\b`, 'i')).test(w.name_en || ''));
const CU_COLOUR = { red: 'Red', white: 'White', sparkling: 'Sparkling (white or rosé)', rose: 'Rosé' };
const SWEET_KINDS = new Set(['fortified', 'dried-grape', 'late-harvest', 'noble-rot', 'sweet']);
function generalServeRows(r, sd) {
  const w = sd?.wines || [], st = r.styles;
  const still = w.filter(x => !SWEET_KINDS.has(x.kind));
  const kinds = new Set([...(w.length ? still : []).flatMap(x => (x.kind === 'sparkling' || x.kind === 'semi-sparkling') ? ['sparkling'] : sd.colours || colsOf(x)),
    ...(!w.length && !SWEET_KINDS.has(sd?.colours_kind) ? (sd?.colours || st?.serve_colours || st?.colours || []) : []),
    ...(!w.length && (st?.eu_categories || []).some(x => /sparkling/i.test(x)) ? ['sparkling'] : [])]);
  const on = ['sparkling', 'white', 'rose', 'red'].filter(k => kinds.has(k));
  const far = !PROVENCE.has(r.id);
  return on.length ? `<dl>${on.map(k => `<dt>${SERVE[k][0]}</dt><dd>${k === 'rose' && far ? 'General guide, not a local rule: ' : ''}${SERVE[k][1]}</dd>`).join('')}</dl>${srcList([...(on.some(k => k !== 'rose') ? [BIVB_TEMP, BIVB_GLASS] : []), ...(on.includes('rose') ? [far ? { ...CIVP_ROSE, title: `${CIVP_ROSE.title}: a general guide here, not a local rule` } : CIVP_ROSE] : [])])}` : '';
}
const COLOUR_WORD = { red: 'Red', white: 'White', rose: 'Rosé', orange: 'Amber (orange)' };
/** One wine type as the specification names it: colour, then sweetness or style (e.g. "Red, naturally semi-sweet"). */
const typeLabel = t => (COLOUR_WORD[t.colour] || t.colour || '') + (t.sweetness ? ', ' + t.sweetness : '');
const STYLE_WORD = { 'Wine': 'Still wine', 'Sparkling wine': 'Sparkling wine', 'Quality sparkling wine': 'Quality sparkling wine', 'Liqueur wine': 'Fortified (liqueur) wine',
  'Wine of overripe grapes': 'Wine from overripe grapes', 'Wine from raisined grapes': 'Wine from dried grapes', 'Semi-sparkling wine': 'Semi-sparkling wine' };
/** The level as shown: France's EU PDOs all read AOC/AOP (audit E1: one term, not two); a GI known only from the UK
 *  register (Serbia, Albania) is not called PGI, which would read as an EU registration. */
export function levelLabel(cl, country) {
  if (country === 'FR' && cl.level === 'PDO' && cl.eu_type === 'PDO') return 'AOC/AOP';
  if (!cl.eu_type && /UK GI register/.test(cl.scheme || '') && (cl.level === 'PGI' || cl.level === 'PDO')) return 'Geographical indication (as protected in the UK register)';
  if (country === 'FR' && /DGC/.test(cl.level || '') && cl.national_tier) return cl.national_tier;  // audit E2: premier/grand cru climats
  if (cl.national_tier && cl.national_tier_source) return cl.national_tier;  // official national tier: IT DOCG/DOC (MASAF), AT DAC (RIS)
  return lvlName(cl.level, country);
}
/** National quality tier where the record has one, else the EU term (PDO/PGI) as registered. */
export function tierLabel(cl, country) {
  const lv = levelLabel(cl, country);
  if (cl.national_tier_source && lv === cl.national_tier && cl.eu_type) return `${lv} (EU ${cl.eu_type})`;
  if (lv !== cl.level) return lv === 'AOC/AOP' ? 'AOC/AOP (EU protected designation of origin)' : lv;
  if (cl.national_tier) return cl.national_tier + (cl.eu_type && cl.eu_type !== cl.national_tier ? ` (EU ${cl.eu_type})` : '');
  if (cl.level === 'AVA') return 'American Viticultural Area (AVA)';
  if (country === 'AU') return `Australian geographical indication (${cl.level.toLowerCase()})`;
  return cl.level === 'PDO' || cl.level === 'PGI' ? `${cl.level === 'PDO' ? 'Protected designation of origin' : 'Protected geographical indication'} (${cl.level})` : cl.level;
}

let grapeNamesP = null;
const grapeNames = () => (grapeNamesP ||= getJSON('data/web/grapes.json'));

// named sites inside an appellation (DGC) are not sub-regions in law: say what they are, and how many the rules name
const kidsTitle = kids => kids.every(k => /^Dénomination géographique complémentaire/.test(k.lvl || k.classification?.level || '')) ? 'Named sites with their own boundary' : 'Sub-regions';
function kidsNote(kids, r) {
  const m = (r?.sommelier?.label_terms || []).map(x => x.meaning || '').join(' ').match(/one of the (\d+) named climats/);
  return m && +m[1] > kids.length ? `<p class="note">The rules name ${m[1]} premier cru climats; ${kids.filter(k => !/premier-cru$/.test(k.id)).length} of them have their own boundary in the atlas.</p>` : '';
}

/** Pages with two official lists that differ: the main grapes (EU single document) and the grapes the national rules name. */
const twoLists = g => g?.principal?.length > 3 && g.permitted?.length > 0 && (g.principal.length !== g.permitted.length || g.principal.some(x => !g.permitted.includes(x)));

function grapeBlock(r, gn = {}, heading = 'h3') {
  const g = r.grapes, st = r.styles;
  const Hsub = heading === 'h3' ? 'h4' : 'h3';
  const why = r.gaps?.items?.find(x => x.what === 'Grape varieties')?.why;
  if (!g) return why ? `<p class="note">${esc(why)}</p>` : '';
  const gname = x => g.spec_names?.[x] || gn[x]?.[0] || x.replace(/-\d+$/, '').replace(/-/g, ' ');
  // both lists, each with its own count, so the number in the summary is always the number shown here
  const two = twoLists(g), wider = two && g.principal.some(x => !g.permitted.includes(x));
  const mainList = two ? `<details class="fold"><summary>Main grapes on the official list (${g.principal.length})</summary><p>${g.principal.map(x => [x, gname(x)]).sort((a, b) => a[1].localeCompare(b[1]))
    .map(([x, n]) => `<a class="link" href="#/g/${esc(x)}">${esc(n)}</a>`).join(', ')}</p></details>` : '';
  const note = !wider ? g.note : (g.note || '')
    .replace(/the full list is every variety the product specification permits\./, 'the production rules, as read here, name a different set, so both lists are shown.')
    .replace(/^Permitted grapes are the varieties article 2 of the disciplinare names\./, 'The first list holds the varieties article 2 of the disciplinare names.');
  return `<${heading}>${g.permitted?.length ? `${wider ? 'Grapes named in the production rules' : 'Permitted grapes'} (${g.permitted.length})` : g.principal?.length ? 'Main grapes' : 'Grapes'}</${heading}>
    ${!g?.permitted?.length && g?.principal?.length ? `<p>${g.principal.map(x => `<a class="link" href="#/g/${esc(x)}">${esc(gname(x))}</a>`).join(', ')}</p>` : ''}
    ${g?.permitted?.length ? `<p>${g.permitted.map(x => [x, g.spec_names?.[x] || gn[x]?.[0] || x.replace(/-\d+$/, '').replace(/-/g, ' '), gn[x]?.[0]])
      .sort((a, b) => a[1].localeCompare(b[1]))
      .map(([x, n, intl]) => `<a class="link" href="#/g/${esc(x)}">${esc(n)}</a>${intl && !sameName(intl, n) ? `&nbsp;<wbr><span class="src">(${esc(intl)})</span>` : ''}${g.named_as?.[x] && !sameName(g.named_as[x], n) ? `&nbsp;<wbr><span class="src">(named in the rules as ${esc(g.named_as[x])})</span>` : ''}`).join(', ')}</p>
      ${g.spec_names ? '<p class="note">Names from the product specification; the international variety name follows in brackets where it differs.</p>' : ''}` : ''}
    ${mainList}
    ${grapeRoles(g, Hsub)}
    ${g?.proportion_rules?.lang === 'it' ? `<details class="fold"><summary>Grape rules, in the disciplinare's Italian (article 2)</summary><p class="note">${esc(g.proportion_rules.text)}</p></details>` : ''}
    ${note && !g?.roles ? `<p class="note">${g.permitted?.length === 1 && /leaves its list of main grapes empty/.test(g.note)
      ? 'The only variety the product specification permits.' : escN(note)}</p>` : ''}
    ${srcList((g?.sources || []).concat(st?.sources || [], g?.roles_source ? [g.roles_source] : []))}`;
}
const wineLabel = (en, fr) => en ? en.charAt(0).toUpperCase() + en.slice(1) : `“${fr}” (as written in the cahier)`;
// principal / complementary / accessory varieties per wine, from the cahier des charges (fr_cahier_rules.py; review E3)
function grapeRoles(g, H = 'h3') {
  if (!g?.roles?.length) return '';
  const names = l => l.map(x => x.id ? `<a class="link" href="#/g/${esc(x.id)}">${esc(x.name)}</a>` : esc(x.name)).join(', ');
  const ROLE = [['principal', 'principal'], ['complementary', 'complementary'], ['accessory', 'accessory (minor share)'], ['other', 'permitted']];
  return `<${H}>Grape roles</${H}><ul class="list">${g.roles.map(x => `<li><b>${esc(wineLabel(x.wine_en, x.wine))}</b>: ${ROLE.filter(([k]) => x[k]?.length)
    .map(([k, lab]) => `${lab} ${names(x[k])}`).join('; ')}</li>`).join('')}</ul>
    ${g.roles_not_in_version?.length ? `<p class="note">Also permitted (role not read from this cahier): ${g.roles_not_in_version.map(id => `<a class="link" href="#/g/${esc(id)}">${esc(g.spec_names?.[id] || id.replace(/-\d+$/, '').replace(/-/g, ' '))}</a>`).join(', ')}.</p>` : ''}
    <p class="note">As the cahier des charges${g.roles_version ? ` homologated on ${esc(g.roles_version)}` : ''} lists them; later amendments may differ. Accessory varieties may only make up a minor share of the vineyard or blend.</p>
    ${g.proportion_rules?.original ? `${g.proportion_rules.text.split(/\n\n+/).map(x => `<p>${esc(x)}</p>`).join('')}<p class="note">Vineyard shares, summed up in English from the cahier des charges. The original is authoritative.</p>
    <details class="orig"><summary>Original French text of the shares</summary><p lang="fr">${esc(g.proportion_rules.original)}</p></details>`
    : g.proportion_rules && g.proportion_rules.lang !== 'it' ? `<p class="note">Proportion rules, in the cahier's French: ${esc(g.proportion_rules.text)}</p>` : ''}`;
}
function yieldRows(ru) {
  return `<dt>Yield</dt><dd>${ru.yields.map(y => `${esc(wineLabel(y.wine_en, y.wine))}: ${y.base_hl_ha} hl/ha${y.ceiling_hl_ha !== y.base_hl_ha ? `, ceiling ${y.ceiling_hl_ha}` : ' (no higher ceiling)'}`).join('; ')}
   &nbsp;<wbr><span class="src">Base yield (rendement) and ceiling (rendement butoir) from the cahier des charges${ru.yields_source?.note ? '. ' + escN(ru.yields_source.note) : ''}</span></dd>`;
}

function keyRules(r, heading = 'h3') {
  const st = r.styles, ru = st?.rules || {};
  const rows = `${st?.eu_categories?.length ? `<dt>EU categories</dt><dd>${st.eu_categories.map(esc).join(', ')}</dd>` : ''}
      ${ru.yields?.length ? yieldRows(ru) : ru.max_yield_hl_ha != null ? `<dt>Maximum yield</dt><dd>${ru.max_yield_hl_ha} hl/ha${ru.max_yield_kg_ha ? ` (${ru.max_yield_kg_ha} kg/ha)` : ''}${ru.note ? '' : '&nbsp;<wbr><span class="src">highest limit in the specification; a colour or wine type may have a lower one</span>'}</dd>`
        : ru.max_yield_kg_ha != null ? `<dt>Maximum yield</dt><dd>${ru.max_yield_kg_ha.toLocaleString('en')} kg of grapes/ha</dd>` : ''}
      ${ru.min_planting_density_vines_ha != null ? `<dt>Minimum density</dt><dd>${ru.min_planting_density_vines_ha} vines/ha</dd>` : ''}
      ${ru.max_yield_by_variety?.length ? `<dt>Maximum yield</dt><dd>${ru.max_yield_by_variety.map(v => `${esc(v.variety)} ${v.kg_ha.toLocaleString('en')} kg/ha`).join('; ')}</dd>` : ''}
      ${ru.max_wine_l_per_t != null ? `<dt>Maximum wine</dt><dd>${ru.max_wine_l_per_t} litres per tonne of grapes</dd>` : ''}
      ${ru.max_wine_l_per_ha != null ? `<dt>Maximum wine</dt><dd>${ru.max_wine_l_per_ha.toLocaleString('en')} litres per hectare</dd>` : ''}
      ${st?.types?.some(t => t.sugar) ? `<dt>Sugar in the wine</dt><dd>${st.types.filter(t => t.sugar).map(t => `${esc(typeLabel(t))}: ${esc(t.sugar)}`).join('; ')}</dd>` : ''}
      ${typeof ru.min_alcohol === 'string' ? `<dt>Minimum alcohol</dt><dd>${esc(ru.min_alcohol)}</dd>` : ''}
      ${ru.method ? `<dt>Winemaking</dt><dd>${esc(ru.method)}</dd>` : ''}
      ${ru.irrigation ? `<dt>Irrigation</dt><dd>${esc(irrigationText(ru.irrigation, r.country))}</dd>` : ''}`;
  if (!rows.trim()) return '';
  const rsrc = collectSources(st?.rules?.yields_source, st?.rules?.irrigation_source);
  return `<${heading}>Key rules</${heading}><dl>${rows}</dl>${rsrc.length ? srcList(rsrc) : ''}`;
}

function geoSoilClimateBlocks(r) {
  const out = [], so = r.soil, cl = r.climate, tp = r.topography;
  if (so?.main) out.push(`<h3>Soils and geology</h3><ul class="list">${[...so.main, ...(so.secondary || [])].map(u =>
      `<li><b>${esc(u.plain)}</b>${u.geological_age ? ` · ${esc(u.geological_age)}` : ''}${u.origin ? `&nbsp;<wbr><span class="src">${esc(u.origin)}</span>` : ''}</li>`).join('')}</ul>
      ${so.drainage_note ? `<p class="note">${escN(so.drainage_note)}</p>` : ''}${srcList(so.sources)}`);
  if (cl?.official_reference) {
    const o = cl.official_reference;
    out.push(`<h3>Climate (official description)</h3><dl>
      ${o.type ? `<dt>Type</dt><dd>${esc(o.type)}</dd>` : ''}
      ${o.growing_season_mean_c != null ? `<dt>Growing-season mean</dt><dd>${o.growing_season_mean_c} °C</dd>` : ''}
      ${o.annual_mean_c != null ? `<dt>Annual mean</dt><dd>${o.annual_mean_c} °C</dd>` : ''}
      ${o.annual_mean_c_range ? `<dt>Annual mean</dt><dd>${o.annual_mean_c_range.join('–')} °C</dd>` : ''}
      ${o.rain_annual_mm != null ? `<dt>Rain</dt><dd>${o.rain_annual_mm} mm</dd>` : ''}
      ${o.rain_annual_mm_range ? `<dt>Rain</dt><dd>${o.rain_annual_mm_range.join('–')} mm (${escN(o.rain_note || '')})</dd>` : ''}
      ${o.gdd_by_site ? `<dt>Degree-days</dt><dd>${Object.entries(o.gdd_by_site).map(([k, v]) => `${esc(k)} ${v}`).join(', ')}</dd>` : ''}</dl>
      ${o.note ? `<p class="note">${escN(o.note)}</p>` : ''}${o.gdd_note ? `<p class="note">${escN(o.gdd_note)}</p>` : ''}
      ${cl.influences?.length ? `<p>Influences: ${cl.influences.map(esc).join('; ')}</p>` : ''}
      ${cl.review_note ? `<p class="flag">${escN(cl.review_note)}</p>` : ''}${srcList(cl.sources)}`);
  }
  if (tp && (tp.alt_min_m != null || tp.terracing || tp.units)) out.push(`<h3>Topography (official description)</h3>
      ${tp.alt_min_m != null ? `<p>Vineyards at ${tp.alt_min_m}–${tp.alt_max_m} m${tp.alt_mean_m ? `, average ${tp.alt_mean_m} m` : ''}.</p>` : ''}
      ${tp.aspect_note ? `<p>${escN(tp.aspect_note)}</p>` : ''}${tp.note ? `<p>${escN(tp.note)}</p>` : ''}
      ${tp.units ? `<p>Landscape units: ${tp.units.map(esc).join('; ')}</p>` : ''}
      ${tp.terracing ? `<ul class="list">${tp.terracing.map(x => `<li><b>${esc(x.name)}</b>: ${escN(x.note)}</li>`).join('')}</ul>` : ''}
      ${tp.named_areas ? `<p>Named areas: ${tp.named_areas.map(esc).join(', ')}. ${escN(tp.named_areas_note || '')}</p>` : ''}${srcList(tp.sources)}`);
  return out.join('');
}

// dated rule changes and proposals (t3_rules.py): each says whether it is in force or still pending
const longDay = d => esc(new Date(d + 'T12:00:00Z').toLocaleDateString('en-GB', { day: 'numeric', month: 'long', year: 'numeric', timeZone: 'UTC' }));
function ruleUpdates(r) {
  const u = r.rule_updates;
  if (!u?.length) return '';
  return `<h3>Recent rule changes</h3>${u.map(x => `<p><span class="typ">${x.status === 'pending' ? 'Pending, not law yet' : x.effective && new Date().toISOString().slice(0, 10) < x.effective ? `Effective ${longDay(x.effective)}, not in force yet` : 'In force'}</span> <b>${esc(x.title)}.</b> ${esc(x.text)}</p>`).join('')}
    <p class="note">Checked on ${longDay(u[0].checked)}.</p>
    ${srcList(u.flatMap(x => x.sources).filter((s, i, a) => a.findIndex(y => y.url === s.url) === i))}`;
}

/** The limits an area page holds outside a rule block, each with its official source (pipeline/src/t16_legal_limits.py). */
function legalLimits(r) {
  const l = r.legal_limits;
  return l?.rows?.length ? `<h3>Limits in the official document</h3><dl class="cu">${l.rows.map(x => cuRow(esc(x.term), x)).join('')}</dl>${l.note ? `<p class="note">${escN(l.note)}</p>` : ''}` : '';
}

function rulesDetailBlock(r, sd) {
  const ru = r.styles?.rules, sm = r.sommelier, ot = r.official_texts;
  const out = [];
  const hasLadderMust = !!sd?.ladder?.some(l => l.min_must_weight);
  const showMust = ru?.must_weight && !hasLadderMust;
  if (ru && (showMust || ru.ageing || ru.enrichment || ru.note)) out.push(`<h3>Rules in detail</h3>
      ${showMust ? `<dl>${ru.must_weight.map(m => `<dt>${esc(m.term)}</dt><dd>≥ ${m.value}${m.unit === 'Oechsle' || m.unit === 'KMW' || m.unit === 'Baume' ? '° ' : ' '}${esc(m.unit)}</dd>`).join('')}</dl>` : ''}
      ${ru.ageing ? `<dl>${ru.ageing.map(m => `<dt>${esc(m.term)}</dt><dd>${esc(m.rule)}</dd>`).join('')}</dl>` : ''}
      ${[['enrichment', 'Enrichment'], ['sweetening', 'Sweetening'], ['prohibited_for_praedikat', 'Not allowed for Prädikatswein'],
         ['blending', 'Blending'], ['min_alcohol_detail', 'Minimum alcohol'], ['harvest', 'Harvest'],
         ['varieties_note', 'Variety list changes'], ['single_vineyard', 'Single-vineyard wines'], ['vineyard_practice', 'Vineyard rules'], ['note', 'Note']].filter(([k]) => ru[k])
         .map(([k, lbl]) => `<p><b>${lbl}:</b> ${esc(ru[k])}</p>`).join('')}${['US', 'CL', 'AR', 'ZA', 'AU', 'NZ'].includes(r.country) && r.styles?.sources?.length ? srcList(r.styles.sources) : ''}`);
  if (sm?.label_terms?.length) out.push(`<h3>Label decoder</h3><dl>${sm.label_terms.map(t => `<dt lang="${esc(t.lang || '')}">${esc(t.term)}</dt><dd>${t.en && t.en.toLowerCase() !== t.term.toLowerCase() ? esc(t.en) + ': ' : ''}${esc(t.meaning)}</dd>`).join('')}</dl>`);
  if (sm?.winemaking?.length) out.push(`<h3>Winemaking</h3><ul class="list">${sm.winemaking.map(w => `<li><b>${esc(w.method)}</b>: ${escN(w.note)}</li>`).join('')}</ul>`);
  if (sm && (sm.label_terms?.length || sm.winemaking?.length)) out.push(srcList(sm.sources));
  if (ot?.boundary) out.push(`<h3>Official boundary${r.classification?.register_id ? ` (${esc(registerLabel(r.classification.register_id, r))})` : ''}</h3>
    <details class="fold"><summary>Read the legal boundary description</summary>${officialText(ot.boundary)}</details>`);
  return out.join('');
}


// ---- Typical grapes (Phase 2, 16 Dec 2026): what is planted, from official vineyard statistics, for areas whose rules
// do not list grapes (US AVAs, Argentine IGs). Built by pipeline/src/build_typical.py; never shown as a rule.
let typicalIxP = null;
async function typicalData(id) {
  const ix = await (typicalIxP ||= getJSON('data/web/typical.json').then(a => new Set(a)).catch(() => new Set()));
  return ix.has(id) ? getJSON(`data/typical/${id}.json`).catch(() => null) : null;
}
const SKIN = { red: 'Red', white: 'White', pink: 'Pink-skinned' };
const SKIN_DOT = { red: 'var(--wine-red, #8e2b3a)', white: 'var(--wine-white, #9ab08a)', pink: 'var(--wine-pink, #d58a9a)' };
/** "Mostly red (78%); white 22%" from the planted colour split. */
function colourWords(cs) {
  const e = Object.entries(cs).filter(([, v]) => v >= 1);
  if (!e.length) return '';
  const [k0, v0] = e[0];
  const lead = v0 >= 60 ? `Mostly ${(SKIN[k0] || k0).toLowerCase()} grapes (${fmt(Math.round(v0))}%)` : `${SKIN[k0] || k0} grapes ${fmt(Math.round(v0))}%`;
  return esc([lead, ...e.slice(1).map(([k, v]) => `${(SKIN[k] || k).toLowerCase()} ${fmt(Math.round(v))}%`)].join('; '));
}
function typicalBlock(t, heading = 'h3') {
  if (!t) return '';
  const bar = `<div class="cbar" role="img" aria-label="${esc(Object.entries(t.colours).map(([k, v]) => `${SKIN[k] || k} grapes ${Math.round(v)} percent`).join(', '))}">${
    Object.entries(t.colours).map(([k, v]) => `<i style="width:${v}%;background:${SKIN_DOT[k] || '#999'}"></i>`).join('')}</div>`;
  const rows = t.grapes.map(x => `<li><span class="gname">${x.id ? `<a class="link" href="#/g/${esc(x.id)}">${esc(x.name)}</a>` : esc(x.name)}</span>
      <span class="gbar" aria-hidden="true"><i style="width:${Math.min(100, x.pct)}%"></i></span><span class="gpct">${x.pct < 10 ? x.pct.toFixed(1) : Math.round(x.pct)}%</span></li>`).join('');
  return `<${heading}>Typical grapes: what is planted</${heading}>
    <p class="typ-label"><span class="typ">Typical, not a rule</span> ${esc(t.area.label.charAt(0).toUpperCase() + t.area.label.slice(1))}, ${t.year} · ${fmt(t.total_ha)} ha of wine grapes</p>
    ${bar}<ul class="typical">${rows}${t.other_pct >= 0.5 ? `<li class="other"><span class="gname">All other varieties</span><span class="gbar" aria-hidden="true"><i style="width:${t.other_pct}%"></i></span><span class="gpct">${Math.round(t.other_pct)}%</span></li>` : ''}</ul>
    <p class="note">${escN(t.note)}</p>${srcList(t.sources)}`;
}

// ---- Typical guidance (Phase 2 rework, 16 Dec 2026): how a region's wine is usually tasted, served and matched with
// food, from the region's own wine body or another named source (never prices: tests/content_gate.mjs fails on any).
// Built by pipeline/src/build_curated.py. Typical, never a rule.
let curatedIxP = null;
async function curatedData(id) {
  const ix = await (curatedIxP ||= getJSON('data/web/curated.json').then(a => new Set(a)).catch(() => new Set()));
  return ix.has(id) ? getJSON(`data/curated/${id}.json`).catch(() => null) : null;
}
/** "BIVB: Serving · Ageing" — the publisher once, then each page checked, each a link. */
const pubShort = p => p.replace(/\s*\([^)]*\)/g, '').replace(/,.*$/, '').trim();
const srcMini = src => {
  const g = new Map();
  for (const x of src || []) { const k = pubShort(x.publisher); (g.get(k) || g.set(k, []).get(k)).push(x); }
  return [...g].map(([k, xs]) => `${esc(k)}: ${xs.map(x => `<a href="${esc(httpsUrl(x.url))}" target="_blank" rel="noopener">${esc(x.title.replace(/^“|”, pronunciation$/g, '').replace(/ \(.*\)$/, ''))}</a>`).join(', ')}`).join(' · ');
};
/** One row: the text, or "Not available" with the reason; every row names its source. */
function cuRow(label, v, extraSrc) {
  if (!v) return '';
  if (v.na) return `<dt>${label}</dt><dd class="na">${esc(v.na)}${extraSrc ? `<span class="cu-src">Source: ${srcMini(extraSrc)}</span>` : ''}</dd>`;
  return `<dt>${label}</dt><dd>${esc(v.text)}${v.general ? '&nbsp;<wbr><span class="typ typ-general">general guide</span>' : ''}<span class="cu-src">Source: ${srcMini(v.src)}</span></dd>`;
}
const cuGrapeIds = (cu, gn = {}) => (cu?.grape || '').split(/[,;()]| and /).map(Season.grapeKey).filter(Boolean)
  .map(k => Object.keys(gn).find(id => Season.grapeKey(gn[id]?.[0]) === k)).filter(Boolean);
const sayRowsHTML = cu => (cu?.say || []).filter(x => !x.na && (x.easy || x.ipa)).map(x => `<b>${esc(x.text)}</b>${x.easy ? ` “${esc(x.easy)}”` : ''}${x.ipa ? ` <span class="ipa">${esc(x.ipa)}</span>` : ''}<span class="cu-src">Source: ${srcMini(x.src)}</span>`).join('<br>');

// ---- Wines and producers (13 Dec 2026, owner request): one small file per region, data/wines/<id>.json, fetched only
// when that region's page opens; data/web/wines.json lists which regions have one. Built by pipeline/src/build_wines.py.
let winesIndexP = null;
const winesIndex = () => (winesIndexP ||= getJSON('data/web/wines.json').catch(() => ({})));
async function wineData(id) {
  const ix = await winesIndex();
  const w = ix[id] ? await getJSON(`data/wines/${id}.json`).catch(() => null) : null;
  return w?.producers?.list?.length ? { ...w, listDates: await getJSON('data/web/list_dates.json').catch(() => null) } : w;
}
/** What a producer list is, in one short paragraph: names as its source gives them, from which year, and not a complete
 *  ranking (Hadoush, 24 Dec 2026). The page's own note keeps its words; only what it leaves unsaid is added. The years are in
 *  data/web/list_dates.json, by the address of the source; a source that is not there shows no year that we noted. */
export function listCaption(pr, dates) {
  const std = /^(?:A selection of well-known producers|A selection, not a ranking); each one is named (?:on|in) the (official )?source shown under it\.\s*/;
  const m = (pr.selection_note || '').match(std), own = m ? pr.selection_note.slice(m[0].length) : pr.selection_note || '';
  const years = pr.list.map(p => dates?.[p.source?.url]), known = [...new Set(years.filter(Boolean))].sort();
  const from = !known.length ? 'no year noted' : `from ${known.length > 1 ? `${known.slice(0, -1).join(', ')} and ${known.at(-1)}` : known[0]}${years.every(Boolean) ? '' : ', no year noted for the rest'}`;
  const ownNoAccess = own.replace(/\((?:read|checked)[^)]*\b20\d\d\b[^)]*\)|\b(?:read|checked)\s+(?:on\s+|in\s+)?[^.,;]*\b20\d\d\b/gi, '');
  const told = !dates || /\b20\d\d\b|carries no date/.test(ownNoAccess); // the note gives the publication year itself, or the years did not load
  const plain = /not a ranking|order of quality/.test(own);
  if (m || !own) return `As given by the ${m?.[1] || ''}source under each name${told ? '' : `, ${from}`}. ${own ? own.trim() + ' ' : ''}A selection, not a complete ranking.`;
  return `${own.trim()}${told ? '' : ` Year of the list: ${known.length ? from.replace(/^from /, '') : 'not noted'}.`}${plain ? '' : ' Not a complete ranking.'}`;
}
const KIND_WORD = { still: 'Still', sparkling: 'Sparkling', 'semi-sparkling': 'Semi-sparkling', fortified: 'Fortified', sweet: 'Sweet',
  'dried-grape': 'From dried grapes', 'late-harvest': 'Late harvest', 'noble-rot': 'Botrytis (noble rot)', flor: 'Aged under flor', oxidative: 'Oxidative ageing' };
function styleLine(x, gn) {
  const tags = [x.colour && (COLOUR_WORD[x.colour] || x.colour) + (x.colour_basis === 'grapes' ? ' (the rules name only white grapes)' : ''), ...(x.kinds || []).map(k => KIND_WORD[k] || k)].filter(Boolean);
  const grapes = x.grapes?.length ? x.grapes.map(gr => gr.id ? `<a class="link" href="#/g/${esc(gr.id)}">${esc(gr.name)}</a>` : esc(gr.name)).join(', ') : '';
  return `<li><b>${esc(x.name)}</b>${x.name_en ? `&nbsp;<wbr><span class="src">(${esc(x.name_en)})</span>` : ''}${tags.length ? ` · ${tags.map(esc).join(', ')}` : ''}
    ${x.grapes_rule ? `<br><span class="wine-grapes">${esc(x.grapes_rule)}</span>` : grapes ? `<br><span class="wine-grapes">${grapes}</span>` : ''}
    ${plainNote(x.note) ? `<br><span class="src">${escN(x.note)}</span>` : ''}</li>`;
}
function producerCard(p, dates) {
  const host = p.website ? (() => { try { return new URL(p.website).hostname.replace(/^www\./, ''); } catch { return null; } })() : null;
  const ph = p.photo;
  const pic = ph ? `<img src="${esc(ph.src)}" width="${ph.w || 120}" height="${ph.h || 90}" loading="lazy" decoding="async" referrerpolicy="no-referrer"
      alt="${esc(ph.alt || 'Photo of ' + p.name)}" data-err="hide-prod">` : '';
  const pubYear = p.source ? (dates?.[p.source.url] || p.source.year || '') : '';
  const srcMeta = p.source ? [pubYear ? `published ${pubYear}` : 'no publication year noted', p.source.accessed ? `checked ${p.source.accessed}` : ''].filter(Boolean).join(', ') : '';
  return `<li class="producer">${ph ? `<figure class="prod-pic">${pic}<figcaption>${ph.author ? `${esc(ph.author)} · ` : ''}
        ${ph.licence_url ? `<a href="${esc(httpsUrl(ph.licence_url))}" rel="license noopener" target="_blank">${esc(ph.licence)}</a>` : esc(ph.licence)} ·
        <a href="${esc(httpsUrl(ph.source_url))}" target="_blank" rel="noopener">Wikimedia Commons</a></figcaption></figure>` : ''}
    <b>${esc(p.name)}</b>${host ? ` · <a class="prod-site" href="${esc(httpsUrl(p.website))}" target="_blank" rel="noopener">${esc(host)}</a>` : ''}
    ${p.source ? `<br><span class="src">Listed by <a href="${esc(httpsUrl(p.source.url))}" target="_blank" rel="noopener">${esc(p.source.publisher || p.source.title)}</a>${srcMeta ? ` (${esc(srcMeta)})` : ''}</span>` : ''}</li>`;
}
function winesBlock(w, gn, r, t, heading = 'h3') {
  if (!w) return `<p class="note na">Not available: ${t ? 'the rules for this area do not define wine styles, and the atlas has no official or reviewed source naming its producers. What is planted is shown under Grapes and planting.' : 'no official or reviewed source describing wine styles or producers is published for this area.'}</p>`;
  const st = w.styles, pr = w.producers;
  const out = [];
  if (st?.list?.length) {
    // a list of wines each named after a grape reads like a short grape list (Langhe: 15 wines, 59 grapes): say which list this is
    const all = r?.grapes?.permitted?.length || 0, L = st.list.length;
    const notGrapes = L > 2 && all > L && st.list.filter(x => x.grapes?.length === 1).length * 2 >= L
      ? `<p class="note">This is a list of ${L} wines, not of grapes. The rules allow ${all} grapes, and all ${all} are named under Grapes and planting.</p>` : '';
    out.push(`<${heading}>Wines of this appellation</${heading}>${notGrapes}<ul class="list wines">${st.list.map(x => styleLine(x, gn)).join('')}</ul>
      ${st.main_grapes?.length && !r?.grapes?.principal?.length ? `<p><b>${/leaves its list of main grapes empty/.test(r?.grapes?.note || '') ? 'Grapes named for these wines' : 'Main grapes'}:</b> ${st.main_grapes.map(gr => gr.id ? `<a class="link" href="#/g/${esc(gr.id)}">${esc(gr.name)}</a>` : esc(gr.name)).join(', ')}</p>` : ''}
      ${st.note ? `<p class="note">${escN(st.note)}</p>` : ''}${srcList(st.sources)}`);
  } else if (st?.note) out.push(`<${heading}>Wines of this appellation</${heading}><p class="note">${escN(st.note)}${t ? ' What is planted is shown under Grapes and planting.' : ''}</p>${srcList(st.sources)}`);
  if (pr?.list?.length) {
    out.push(`<${heading}>Producers to know (${pr.list.length})</${heading}><p class="note list-from">${escN(listCaption(pr, w.listDates))}</p>
      <ul class="list producers">${pr.list.map(p => producerCard(p, w.listDates)).join('')}</ul>
      ${pr.note ? `<p class="note">${escN(pr.note)}</p>` : ''}`);
  } else if (pr?.note) out.push(`<${heading}>Producers to know</${heading}><p class="note">${escN(pr.note)}</p>`);
  return out.join('');
}

// French wine basins (bassins viticoles), annex of Décret n° 2008-1359; codes from data/derived/fr_basins.json
const FR_BASINS = {
  'alsace-est': 'Alsace Est', 'aquitaine': 'Aquitaine', 'bourgogne-beaujolais-savoie-jura': 'Bourgogne – Beaujolais – Savoie – Jura',
  'champagne': 'Champagne', 'charentes-cognac': 'Charentes – Cognac', 'corse': 'Corse', 'languedoc-roussillon': 'Languedoc-Roussillon',
  'sud-ouest': 'Sud-Ouest', 'val-de-loire-centre': 'Val de Loire – Centre', 'vallee-du-rhone-provence': 'Vallée du Rhône – Provence',
};

let vitP = null;
const vitaceae = () => (vitP ||= getJSON('data/web/vitaceae.json').catch(() => null));
function vitaceaeBlock(vit, entry) {
  if (!vit || !entry) return '';
  const pic = entry.pilot
    ? `<figure class="grape-pic"><img src="${esc(entry.pilot.img)}" loading="lazy" decoding="async" referrerpolicy="no-referrer" data-err="hide-fig" alt="${esc(entry.pilot.alt)}"><figcaption>${esc(entry.pilot.commune)} lieux-dits map — Maps © <a href="${esc(entry.pilot.url)}" target="_blank" rel="noopener">Vitaceae Observatory</a> (vitaceae.fr), <a href="${esc(vit.licence_url)}" rel="license noopener" target="_blank">CC BY 4.0</a>.</figcaption></figure>`
    : '';
  const list = entry.communes?.length
    ? `<p>Selected commune pages: ${entry.communes.map(x => `<a class="link" href="${esc(x.url)}" target="_blank" rel="noopener">${esc(x.name)}</a>`).join(', ')}.</p>`
    : '';
  return `<p>Detailed open-access commune maps covering lieux-dits, relief, hillside profile, geology and natural areas on IGN topographic base maps.</p>
    ${pic}
    <p><a class="link" href="${esc(entry.url)}" target="_blank" rel="noopener">${esc(entry.label)} ›</a></p>
    ${list}
    <p class="src">Maps © <a href="${esc(entry.url)}" target="_blank" rel="noopener">Vitaceae Observatory</a> (credit: ${esc(vit.source_credit)}), <a href="${esc(vit.licence_url)}" rel="license noopener" target="_blank">${esc(vit.licence)}</a> · <a href="${esc(vit.observatory_url)}" target="_blank" rel="noopener">Observatory</a> · Checked ${esc(vit.accessed)}.</p>`;
}

export async function regionSheet(id, meta) {
  const r0 = id.startsWith('fr-') ? 'FR' : '';
  const [r, rs, cs, gn, w, sd, vb, bk, t, cu, vit] = await Promise.all([getJSON(`data/regions/${id}.json`), regions(), countries(), grapeNames(), wineData(id), sommData(id), vintageBlock(id, { heading: 'h3' }).catch(() => ''), r0 === 'FR' ? banks() : null, typicalData(id), curatedData(id), r0 === 'FR' ? vitaceae() : null]);
  const vitEntry = vit?.regions?.[id] || null;
  const c = cs.find(x => x.iso === r.country), cl = r.classification, name = nname(r.name), by = new Map(rs.map(x => [x.id, x]));
  const me = by.get(id), parent = r.parent ? by.get(r.parent) : null;
  const alsoParents = (cl.also_within || []).map(x => by.get(x)).filter(x => x && x.id !== parent?.id);
  const allParents = parent ? [parent, ...alsoParents] : alsoParents;
  const isSub = allParents.length > 0, kind = isSub ? 'subregion' : 'region';
  const inside = me?.in ? by.get(me.in) : null, inner = rs.filter(x => x.in === id);
  // Collect all descendant sub-regions via both kids[] and parent pointers (grouped by nesting tier)
  const descIds = new Set(), qDesc = [...(r.children || []), ...(me?.kids || []), ...rs.filter(x => x.parent === id).map(x => x.id)];
  while (qDesc.length) {
    const cur = qDesc.shift();
    if (!cur || cur === id || descIds.has(cur) || !by.has(cur)) continue;
    descIds.add(cur);
    const node = by.get(cur);
    for (const k of node.kids || []) if (!descIds.has(k)) qDesc.push(k);
    for (const x of rs) if (x.parent === cur && !descIds.has(x.id)) qDesc.push(x.id);
  }
  const byName = (a, b) => rname(a).localeCompare(rname(b));
  const kids = [...descIds].map(x => by.get(x)).sort(byName);
  const childOf = new Map();
  for (const a of descIds) {
    const na = by.get(a);
    for (const b of na.kids || []) if (descIds.has(b) && b !== a) (childOf.get(b) || childOf.set(b, new Set()).get(b)).add(a);
    if (na.parent && descIds.has(na.parent) && na.parent !== a) (childOf.get(a) || childOf.set(a, new Set()).get(a)).add(na.parent);
  }
  const depthMemo = new Map();
  const depthOf = (x, stack = new Set()) => {
    if (depthMemo.has(x)) return depthMemo.get(x);
    if (stack.has(x)) return 0;
    stack.add(x);
    let d = 0;
    for (const p0 of childOf.get(x) || []) d = Math.max(d, 1 + depthOf(p0, stack));
    stack.delete(x);
    depthMemo.set(x, d);
    return d;
  };
  const kidTiers = [];
  for (const k of kids) { const d = depthOf(k.id); (kidTiers[d] || (kidTiers[d] = [])).push(k); }
  const isUS = r.country === 'US';
  const tierLabel = i => isUS
    ? (i === 0 ? 'Direct sub-AVAs' : `Tier ${i + 1} nested sub-AVAs`)
    : (i === 0 ? 'Direct sub-regions' : `Tier ${i + 1} nested sub-regions`);
  const kidsBody = kidTiers.length > 1
    ? kidTiers.map((t0, i) => `<h4>${tierLabel(i)} (${t0.length})</h4>${t0.map(k => regionButton(k)).join('')}`).join('')
    : kids.map(k => regionButton(k)).join('');
  // a picture or an opening view that is not the area's own is said so, in both modes; an area with its own keeps its own note
  const land = me && !nearestArea(me, by, ownPhoto) ? await getJSON('data/web/badges.json').then(b => b.countries?.[me.c]?.landmark || '', () => null) : null;
  const photoNote = (me && borrowedNote(me, by, land)) || r.location?.photo_note;
  const loc = r.location || {}, sm = r.sommelier, ot = r.official_texts, hi = r.history, hl = r.highlights;
  const gIds = cuGrapeIds(cu, gn).slice(0, 3);
  const legal = cu?.kind === 'legal';

  // ---- Shared canonical building blocks
  const parentHTML = isSub ? `<p>Part of ${allParents.map(regionButton).join(' · ')}</p>` : '';
  const bankHTML = bankBlock(id, bk, rs, 'h3');
  const hierarchyParts = [];
  if (kids.length) hierarchyParts.push(kids.length > 6
    ? `<details class="fold"><summary>${kidsTitle(kids)} (${kids.length})</summary>${kidsNote(kids, r)}${kidsBody}</details>`
    : `<h3>${kidsTitle(kids)}</h3>${kidsNote(kids, r)}${kidsBody}`);
  const overlaps = (cl.partial_overlaps || []).map(x => by.get(x)).filter(Boolean).sort(byName);
  if (overlaps.length) hierarchyParts.push(`<h3>Partial overlaps</h3><p class="note">Partially overlaps these areas (neither wholly contains the other):</p>${overlaps.map(k => regionButton(k)).join('')}`);
  if (me?.bs?.length) hierarchyParts.push(`<p>Wine basin: ${me.bs.map(b => esc(FR_BASINS[b] || b)).join(' and ')}</p><p class="note">Under the annex of Décret n° 2008-1359 (Journal officiel, 20 December 2008), placed from the départements and cantons the area covers.</p>`);
  if (bankHTML) hierarchyParts.push(bankHTML);
  if (!isSub && inside) hierarchyParts.push(`<p>Lies within the official area of ${regionButton(inside)}</p>`);
  if (inner.length) hierarchyParts.push(inner.length > 6
    ? `<details class="fold"><summary>Appellations within this area (${inner.length})</summary>${inner.map(k => regionButton(k)).join('')}<p class="note">Found by comparing the officially delimited areas; each is a separate appellation, not a legal sub-region.</p></details>`
    : `<h3>Appellations within this area (${inner.length})</h3>${inner.map(k => regionButton(k)).join('')}<p class="note">Found by comparing the officially delimited areas; each is a separate appellation, not a legal sub-region.</p>`);
  if (cl.climats?.length) hierarchyParts.push(`<h3>Premier cru climats (${cl.climats.length})</h3><p>${cl.climats.map(x => x.region ? `<a class="link" href="#/r/${esc(x.region)}">${esc(x.name)}</a>` : esc(x.name)).join(', ')}</p>
    <p class="note">Linked names have their own page with INAO's parcel boundary; the others are named in INAO's register but have no separate boundary in the atlas.</p>${srcList(cl.climats_sources)}`);
  const hierarchyHTML = hierarchyParts.join('');

  // ---- At a glance (Beginner & Expert)
  const glance = glanceRows(r, c, gn, t, cu, sd);
  const begAtAGlance = glance + (sm?.note?.beginner ? `<p>${escN(sm.note.beginner)}</p>` : '');
  const expAtAGlance = glance
    + (cl.tier_note ? `<p class="note">${escN(cl.tier_note)}</p>${cl.national_tier_source ? srcList([cl.national_tier_source]) : ''}` : '')
    + (cl.label_term ? `<p class="note">${escN(cl.label_term.note)}</p>${srcList(cl.label_term.sources)}` : '')
    + (cl.name_check ? `<p class="note">${esc(cl.name_check)}</p>${srcList([cl.name_check_source])}` : '')
    + (sm?.note ? `<p>${escN(sm.note.expert || sm.note.beginner)}</p>` : '');

  // ---- Pronunciation
  const sayStr = sayRowsHTML(cu);
  const sayNa = (cu?.say || []).filter(x => x.na);
  const begPron = sayStr ? `<p>${sayStr}</p>` : '';
  const expPron = sayStr ? `<p>${sayStr}</p>`
    : sayNa.length ? `<p class="note na">${sayNa.map(x => esc(x.na)).join(' ')}</p>`
    : '<p class="note na">Not available: no sourced pronunciation has been added for this area yet.</p>';

  // ---- Taste
  const begTaste = cu?.taste?.text && !cu.taste.na
    ? `<p class="typ-label"><span class="typ ${legal ? 'typ-official' : 'typ-general'}">${legal ? 'Official rules' : 'Typical, not a rule'}</span> ${legal ? 'Read from the area’s own rule book.' : 'What the region’s wine bodies and named sources say is usual.'}</p>
       <p>${esc(cu.taste.text)}</p>${cu.taste.src?.length ? `<p class="cu-src">Source: ${srcMini(cu.taste.src)}</p>` : ''}`
    : sd?.summary ? `<p class="typ-label"><span class="typ typ-official">Official</span> Plain-English summary of the tasting description in the area’s official rule book.</p>
       <p>${esc(sd.summary)}</p>${srcList([{ ...sd.source, tier: 'official' }])}` : '';
  const expTasteParts = [];
  if (cu && (cu.look || cu.smell || cu.taste || cu.style || cu.oak)) {
    const rows = [cuRow('Appearance', cu.look), cuRow('Aroma', cu.smell), cuRow('Taste', cu.taste), cuRow('Style', cu.style), cuRow('Oak', cu.oak)].filter(Boolean).join('');
    const label = [cu.look, cu.smell, cu.taste, cu.style, cu.oak].some(x => x?.text) ? `<p class="typ-label"><span class="typ ${legal ? 'typ-official' : 'typ-general'}">${legal ? 'Official rules' : 'Typical, not a rule'}</span></p>` : '';  // no label over "Not available" alone
    if (rows) expTasteParts.push(`${label}<dl class="cu">${rows}</dl>`);
  }
  if (!cu?.taste && sd?.summary) expTasteParts.push(`<p>${esc(sd.summary)}</p>${srcList([{ ...sd.source, tier: 'official' }])}`);
  let hasSommTaste = false;
  if (sm?.tasting) {
    const tt = sm.tasting, nose = [...(tt.nose?.primary || []), ...(tt.nose?.tertiary || [])];
    if (nose.length || tt.quality_readiness) {
      hasSommTaste = true;
      expTasteParts.push(`<h3>Official tasting profile</h3>${nose.length ? `<p>${nose.map(esc).join('; ')}.</p>` : ''}${tt.quality_readiness ? `<p>${esc(tt.quality_readiness)}</p>` : ''}`);
    }
  }
  if (ot?.wine) {
    expTasteParts.push(hasSommTaste
      ? `<details class="fold"><summary>The wine (full official specification text)</summary>${officialText(ot.wine)}</details>`
      : `<h3>The wine${isOfficial(ot.wine) ? ' (official description)' : ''}</h3>${officialText(ot.wine)}`);
  }
  const expTaste = expTasteParts.join('') || '<p class="note na">Not available: no tasting description from an official or regional wine body has been added for this area yet.</p>';

  // ---- Serving
  const cuBegServe = cu ? [cu.temp?.text && !cu.temp.na ? cuRow('Serve at', cu.temp) : '', cu.glass?.text && !cu.glass.na ? cuRow('Glass', cu.glass) : ''].filter(Boolean).join('') : '';
  const genServe = generalServeRows(r, sd);
  const begServing = cuBegServe ? `<dl class="cu">${cuBegServe}</dl>`
    : (!cu && genServe) ? `<p class="typ-label"><span class="typ typ-general">General guide</span> By wine colour, not specific to this area. Fill the glass to about a third and hold it by the foot.</p>${genServe}` : '';
  const expServingParts = [];
  if (cu && (cu.temp || cu.glass || cu.decant || cu.age)) {
    const rows = [cuRow('Serve at', cu.temp), cuRow('Glass', cu.glass), cuRow('Decanting', cu.decant), cuRow('Keeps for', cu.age, cu.age_src)].filter(Boolean).join('');
    if (rows) expServingParts.push(`<dl class="cu">${rows}</dl>`);
  } else if (genServe) expServingParts.push(`<p class="typ-label"><span class="typ typ-general">General guide</span> By wine colour, not specific to this area.</p>${genServe}`);
  if (sm?.service && (sm.service.windows?.length || sm.service.temp_c || sm.service.glass || sm.service.decant_minutes != null)) {
    const sv = sm.service, TIER = { entry: 'Entry level', village_regional: 'Village / regional', premier_grand_top: 'Premier, grand cru or top' };
    expServingParts.push(`<h3>Service (official specification)</h3><dl>${sv.temp_c ? `<dt>Serving temperature</dt><dd>${sv.temp_c[0]}–${sv.temp_c[1]} °C</dd>` : ''}
      ${sv.glass ? `<dt>Glass</dt><dd>${esc(sv.glass)}</dd>` : ''}${sv.decant_minutes != null ? `<dt>Decant</dt><dd>${sv.decant_minutes} min</dd>` : ''}
      ${(sv.windows || []).map(x => `<dt>Drinking window: ${esc(TIER[x.tier] || x.tier)}</dt><dd>${/^[\d\s–-]+$/.test(x.years) ? esc(x.years) + ' years' : esc(x.years)}</dd>`).join('')}</dl>`);
  }
  const expServing = expServingParts.join('') || '<p class="note na">Not available: wine colours are not specified in the official register here, so even a general colour-based serving guide cannot be assigned.</p>';

  // ---- Food pairings
  const begFood = cu?.food?.text && !cu.food.na
    ? `<p class="typ-label"><span class="typ typ-general">${cu.food.general ? 'General food guide' : 'Typical, not a rule'}</span></p><p>${esc(cu.food.text)}</p><p class="cu-src">Source: ${srcMini(cu.food.src)}</p>`
    : sd?.pairings?.length ? `<p class="typ-label"><span class="typ typ-official">Official</span> Food pairings named in the area’s official specification.</p><ul class="list">${sd.pairings.map(p => `<li>${esc(p.dish)}</li>`).join('')}</ul>${srcList([{ ...sd.source, tier: 'official' }])}` : '';
  const expFoodParts = [];
  if (cu?.food) expFoodParts.push(`<dl class="cu">${cuRow('With food', cu.food)}</dl>`);
  if (sd?.pairings?.length) expFoodParts.push(`<h3>Food the specification names</h3><ul class="list">${sd.pairings.map(p => `<li>${esc(p.dish)}</li>`).join('')}</ul>${srcList([{ ...sd.source, tier: 'official' }])}`);
  const expFood = expFoodParts.join('') || '<p class="note na">Not available: no food pairing guide from an official or regional wine body has been added for this area yet.</p>';

  // ---- Story and history
  const hiHTML = hi ? `<p>${esc(hi.text)}</p>${hi.key_dates ? `<ul class="list">${hi.key_dates.map(k => `<li><b>${k.year}</b> ${esc(k.event)}</li>`).join('')}</ul>` : ''}` : '';
  const hlHTML = hl ? `<p>${(hl.styles || []).map(esc).join('; ')}</p>${hl.note ? `<p class="note">${escN(hl.note)}</p>` : ''}` : '';
  const begOtLink = (!hi && ot?.link?.text) ? ot.link.text.split(/\n\n+/).map(x => `<p>${esc(x)}</p>`).join('') : '';
  const begStory = [hiHTML + (hi ? srcList(hi.sources) : ''), hlHTML, begOtLink].filter(Boolean).join('');
  const expStoryParts = [];
  if (cu && (cu.story || cu.area || cu.oldvines)) {
    const storyRow = cu.story ? (typeof cu.story === 'string' ? `<dt>Overview</dt><dd>${esc(cu.story)}</dd>` : cuRow('Overview', cu.story)) : '';
    expStoryParts.push(`<dl class="cu">${storyRow}${cuRow('The area', cu.area)}${cuRow('Old vines', cu.oldvines)}</dl>`);
  }
  if (hiHTML) expStoryParts.push(`<h3>History</h3>${hiHTML}${hi.expert_note ? `<p class="note">${escN(hi.expert_note)}</p>` : ''}${srcList(hi.sources)}`);
  if (ot?.link) expStoryParts.push(`<h3>Link to the place: history and land${isOfficial(ot.link) ? ' (official)' : ''}</h3>${officialText(ot.link)}`);
  if (hlHTML) expStoryParts.push(`<h3>Highlights</h3>${hlHTML}`);
  if (cl.year_created?.value != null) expStoryParts.push(`<p class="note">Established: ${cl.year_created.value}.${cl.year_created?.note ? ' ' + escN(cl.year_created.note) : ''}</p>`);
  const expStory = expStoryParts.join('') || '<p class="note na">Not available: no history or background from an official or regional wine body has been added for this area yet.</p>';

  // ---- If you like this
  const gPick = (r.grapes?.principal?.length && r.grapes.principal.length <= 3) ? r.grapes.principal.map(x => [x, r.grapes.spec_names?.[x] || gn[x]?.[0] || x.replace(/-/g, ' ')]) : t?.grapes?.[0]?.id ? [[t.grapes[0].id, t.grapes[0].name]] : [];
  const tryHTML = cu?.try?.length
    ? `<ul class="list">${cu.try.map(tr => `<li>${by.get(tr.id) ? regionButton(by.get(tr.id)) : esc(tr.id)}<span class="src">${esc(tr.why)}</span></li>`).join('')}</ul>
       <p class="note">${cu.origin_only || cu.doc_only ? 'Chosen by place, not by taste: areas around it, inside it or near it.' : 'Suggested only where the rules of both wines name the same grape or style.'}</p>
       ${gIds.length ? `<p>See every area whose rules name ${gIds.map(gid => `<a class="link" href="#/g/${esc(gid)}">${esc(gn[gid][0])}</a>`).join(', ')}.</p>` : ''}`
    : (gIds.length || gPick.length)
      ? `<p>See every area whose rules name ${(gIds.length ? gIds.map(gid => [gid, gn[gid][0]]) : gPick).map(([gid, n]) => `<a class="link" href="#/g/${esc(gid)}">${esc(n)}</a>`).join(', ')}.</p>
         <p class="note">${gPick.length && !t?.grapes?.[0]?.id ? 'Main grape as named in the official rule book.' : '<span class="typ">Typical</span> Most planted grape, from official planting statistics.'} Areas are listed on the grape's page; no taste ranking is implied.</p>` : '';
  const expTry = tryHTML || '<p class="note na">Not available: neither main grapes nor curated regional comparisons are recorded in the official register for this area yet.</p>';

  // ---- Expert-only deeper sections
  const gpParts = [];
  const gBlk = grapeBlock(r, gn, 'h3');
  if (gBlk) gpParts.push(gBlk);
  const legalParts = [ruleUpdates(r), legalLimits(r), keyRules(r, 'h3'), rulesDetailBlock(r, sd), sommBlock(sd, r, gn, { heading: 'h3' })].filter(Boolean);
  // Regulated areas with no structured rule block: the guide's "Levels" row holds the sourced limits, so it stands under "Legal rules and ageing" there (ta-v10-433; origin-only New World countries keep the register fallback)
  const ORIGIN_ONLY_CC = new Set(['AR', 'AU', 'CL', 'NZ', 'US', 'ZA']);
  const regLimits = !legalParts.length && !cu?.origin_only && !ORIGIN_ONLY_CC.has(r.country) && cl.status !== 'unregulated' && cl.status !== 'none_found' && cu?.levels?.text;
  const cuRulesRow = cu?.rules?.text ? cuRow('Rules', cu.rules) : '';
  if (cu && (cu.grapes || (cu.levels && !regLimits))) gpParts.push(`<dl class="cu">${cuRow('Grapes grown', cu.grapes)}${regLimits ? '' : cuRow('Levels', cu.levels)}</dl>`);
  if (t) gpParts.push(typicalBlock(t, 'h3'));
  const expGrapes = gpParts.join('') || `<p class="note na">Not available: ${esc(r.gaps?.items?.find(x => x.what === 'Grape varieties')?.why || 'no permitted-variety list or vineyard planting breakdown has been added for this area yet.')}</p>`;

  const cuLegalDL = (cuRulesRow || regLimits) ? `<dl class="cu">${cuRulesRow}${regLimits ? cuRow('Levels and limits', cu.levels) : ''}${regLimits && cu?.age?.text ? cuRow('Keeps for', cu.age, cu.age_src) : ''}</dl>` : '';
  const expLegal = [...legalParts, cuLegalDL].filter(Boolean).join('') || (cl.status === 'none_found' ? '<p class="note na">Not available: no wine rules for this area were found in the checked sources.</p>' : cl.status === 'unregulated' ? '<p class="note na">Not available: no wine law sets rules for this area, so there are no limits on yield, alcohol or ageing to show.</p>' : r.country === 'FR' ? '<p class="note na">Not available: the atlas does not hold the yield, alcohol and ageing rules for this name yet. This does not mean that there are none.</p>' : (ORIGIN_ONLY_CC.has(r.country) || cu?.origin_only) ? '<p class="note na">Not available: this area’s official register entry sets geographic boundaries without published yield, alcohol or ageing rules (common in New World AVAs and GIs). Checked: official national register.</p>' : '<p class="note na">Not available: the atlas does not hold the yield, alcohol or ageing rules for this area yet. This does not mean that there are none. Checked: official register summary.</p>');

  const ctsParts = [memberBlocks(id, meta, 'h3'), geoSoilClimateBlocks(r), vb].filter(Boolean);
  const expCTS = ctsParts.join('');

  const seasonCfg = Season.buildRegionSeason({ id, r, me, meta, gn, cu, typ: t });
  const begSeason = Season.beginnerSummaryHTML(seasonCfg);
  const expSeason = Season.expertSummaryHTML(seasonCfg);

  const cuProds = cu?.producers;
  const tiers = cuProds?.tiers || [];
  const cuProdHTML = (tiers.length || cuProds?.note) ? `<h3>Producers by tier</h3>
    ${tiers.length ? `<ul class="list tiers">${tiers.map(x => `<li><span class="typ">${esc(x.tier)}</span> <b>${esc(x.name)}</b><br><span class="src">${esc(x.why)} Source: ${srcMini(x.src)}</span></li>`).join('')}</ul>` : ''}
    ${cuProds?.note ? `<p class="note">${esc(cuProds.note)}</p>` : '<p class="note">Groups as given by the source in each line, not a complete ranking.</p>'}` : '';
  const expWines = [winesBlock(w, gn, r, t, 'h3'), cuProdHTML].filter(Boolean).join('');

  const vitHTML = vitaceaeBlock(vit, vitEntry);
  const vitSrc = vitEntry ? [{ url: vitEntry.url, title: `Atlas of wine communes: ${vitEntry.label} (Maps © Vitaceae Observatory, ${vit.licence})`, publisher: 'VITACEAE Observatory (vitaceae.fr)', accessed: vit.accessed, tier: 'reliable' }] : [];
  const allCuSrc = collectSources(cu);
  const expSources = `${allCuSrc.length ? `<details class="fold"><summary>All sources for typical guidance (${allCuSrc.length})</summary>${srcList(allCuSrc)}<p class="note">Checked ${esc(cu.checked)}. Summaries are in our own words; figures marked “our division” or “our weighting” are worked out from the published totals.</p></details>` : ''}
    ${srcList(collectSources(r.identity_sources, seasonCfg.sources))}${vitSrc.length ? srcList(vitSrc) : ''}${meta ? srcList(tileSources(meta, r.id)) : ''}${gapsBlock(r.gaps)}`;
  const begSources = collectSources(r.identity_sources, r.styles?.colours_source, cu, sd?.source, seasonCfg.begSources);

  const begBody = [
    isSub ? sec('Parent region', parentHTML) : '',
    sec('At a glance', begAtAGlance),
    sec('Pronunciation', begPron),
    sec('Taste', begTaste),
    sec('Serving', begServing),
    sec('Food pairings', begFood),
    sec('Story and history', begStory),
    sec('Growing season', begSeason),
    sec('If you like this', tryHTML),
  ].join('');
  const expBody = [
    isSub ? sec('Parent region', parentHTML + (inside ? `<p>Lies within the official area of ${regionButton(inside)}</p>` : '')) : '',
    sec('Sub-regions and hierarchy', hierarchyHTML),
    sec('At a glance', expAtAGlance),
    sec('Pronunciation', expPron),
    sec('Taste', expTaste),
    sec('Serving', expServing),
    sec('Food pairings', expFood),
    sec('Story and history', expStory),
    sec('If you like this', expTry),
    sec('Grapes and planting', expGrapes),
    sec('Legal rules and ageing', expLegal),
    sec('Climate, topography and soil', expCTS),
    sec('Growing season', expSeason),
    sec('Commune maps (Vitaceae)', vitHTML),
    sec('Wines and producers', expWines),
    sec('Sources', expSources),
  ].join('');

  return `<div class="sheet-tpl" data-page-kind="${kind}" data-level="${esc(levelLabel(cl, r.country))}">
    <h1>${esc(name)}</h1>
    <p class="sub">${r.name.translit && localAlt(r.name.local, r.country) ? esc(r.name.local) + " · " : r.name.en && !sameName(r.name.en, name) ? esc(r.name.en) + ' · ' : ''}${esc(levelLabel(cl, r.country))} · <a class="link" href="#/c/${esc(r.country)}">${esc(c?.name || r.country)}</a>
      ${r.name.alt?.length ? '<br>Also: ' + r.name.alt.map(esc).join(', ') : ''}</p>
    <div class="tags">${cl.register_id ? `<span class="tag expert-only">${esc(registerLabel(cl.register_id, r))}</span>` : ''} <span class="tag expert-only">${esc(statusLabel(cl.status))}</span>
      ${cl.eu_protection_date ? `<span class="tag expert-only">EU protection ${esc(cl.eu_protection_date)}</span>` : ''}
      ${bk?.areas[id]?.bank ? `<span class="tag bank">${esc(bk.zones[bk.areas[id].bank].name)}</span>` : ''}
      ${loc.boundary_source_tier === 'approx' && !loc.boundary_file ? '<span class="tag no-boundary expert-only"><span aria-hidden="true">◌</span> approximate position: no official boundary</span>' : loc.boundary_source_tier ? `<span class="tag expert-only">boundary: ${esc(loc.boundary_source_tier.replace('_', ' '))}</span>` : '<span class="tag no-boundary expert-only"><span aria-hidden="true">◌</span> no official boundary</span>'}</div>
    ${r.political_note ? `<p class="note">${escN(r.political_note)}</p>` : ''}
    ${['unregulated', 'none_found'].includes(cl.status) && cl.status_note ? `<p class="note">${escN(cl.status_note)}</p>` : ''}
    ${photoNote ? `<p class="note">${escN(photoNote)}</p>` : ''}
    ${loc.boundary_note ? `<p class="note expert-only">${escN(loc.boundary_note)}</p>` : ''}
    ${loc.boundary_warning ? `<p class="flag expert-only">${esc(loc.boundary_warning)}</p>` : ''}
    <div class="beginner-only">
      ${begBody}
      ${vitEntry ? `<p class="note">Detailed commune vineyard maps are available under Expert (Maps © <a href="${esc(vitEntry.url)}" target="_blank" rel="noopener">Vitaceae Observatory</a>, <a href="${esc(vit.licence_url)}" rel="license noopener" target="_blank">${esc(vit.licence)}</a>).</p>` : ''}
      <p class="mode-nudge"><button type="button" class="chip sm" data-switch-mode="expert">Switch to Expert for rules, climate &amp; terrain</button></p>
      <details class="fold"><summary>Sources for this page</summary>${srcList(begSources)}</details>
    </div>
    <div class="expert-only">
      <nav class="sec-jump" aria-label="Jump to section">
        <button type="button" class="chip sm" data-jump="At a glance">Overview</button>
        <button type="button" class="chip sm" data-jump="Grapes and planting">Grapes</button>
        <button type="button" class="chip sm" data-jump="Legal rules and ageing">Rules</button>
        <button type="button" class="chip sm" data-jump="Climate, topography and soil">Climate</button>
        <button type="button" class="chip sm" data-jump="Wines and producers">Producers</button>
        <button type="button" class="chip sm" data-jump="Sources">Sources</button>
      </nav>
      ${(() => {
        const m = !meta?.flat ? meta?.members?.[id] : null;
        const mc = m?.climate && !m.climate.na ? m.climate : null;
        const meEl = m?.elevation_stats;
        const mv = meEl?.vineyard && meEl.vineyard.alt_min_m != null ? meEl.vineyard : meEl;
        const offC = r.climate?.official_reference;
        const alt = mv?.alt_min_m != null ? `${fmt(mv.alt_min_m)}–${fmt(mv.alt_max_m)} m`
          : r.topography?.alt_min_m != null ? `${fmt(r.topography.alt_min_m)}–${fmt(r.topography.alt_max_m)} m`
          : 'Not available';
        const gdd = mc?.gdd_winkler != null ? `${fmt(Math.round(mc.gdd_winkler))} GDD`
          : offC?.growing_season_mean_c != null ? `${offC.growing_season_mean_c} °C (GS)`
          : offC?.annual_mean_c != null ? `${offC.annual_mean_c} °C/yr`
          : 'Not available';
        const rain = mc?.rain_official?.text ? mc.rain_official.text
          : (!mc?.rain_na && mc?.rain_annual_mm != null) ? `${fmt(Math.round(mc.rain_annual_mm))} mm/yr`
          : offC?.rain_annual_mm != null ? `${fmt(Math.round(offC.rain_annual_mm))} mm/yr`
          : offC?.rain_annual_mm_range ? `${offC.rain_annual_mm_range.join('–')} mm/yr`
          : 'Not available';
        const topWrb = m?.soil_summary?.wrb_shares?.find(x => x.share_pct >= 1);
        const domSoil = r.soil?.main?.[0]?.plain
          || (topWrb ? `${topWrb.class} (${topWrb.share_pct}%)` : 'Not available');
        return `<div class="kpi-grid" aria-label="Key terroir metrics">
          <div class="kpi-card"><span class="kpi-k">Altitude</span><b class="kpi-v">${esc(alt)}</b></div>
          <div class="kpi-card"><span class="kpi-k">Heat sum</span><b class="kpi-v">${esc(gdd)}</b></div>
          <div class="kpi-card"><span class="kpi-k">Rainfall</span><b class="kpi-v">${esc(rain)}</b></div>
          <div class="kpi-card"><span class="kpi-k">Dominant soil</span><b class="kpi-v">${esc(domSoil)}</b></div>
        </div>`;
      })()}
      ${expBody}
    </div>
  </div>`;
}

// What the page does not have, and why; and figures shown as the source gives them although they look unusual.
// Written by pipeline/src/data_gaps.py (wine data audit, 15 Dec 2026). Shown to everyone, folded.
function gapsBlock(gp) {
  if (!gp || !(gp.items?.length || gp.checks?.length)) return '';
  const li = x => `<li><b>${esc(x.what)}</b>${x.names?.length ? `: ${x.names.map(esc).join(', ')}` : ''}<br><span class="src">${esc(x.why)}</span></li>`;
  return `<details class="fold gaps expert-only"><summary>About this page's data: what is not shown, and why (${(gp.items?.length || 0) + (gp.checks?.length || 0)})</summary>
    ${gp.items?.length ? `<ul class="list">${gp.items.map(li).join('')}</ul>` : ''}
    ${gp.checks?.length ? `<h3>Shown as the official source gives it</h3><ul class="list">${gp.checks.map(li).join('')}</ul>` : ''}
    <p class="note">Checked on ${esc(gp.checked)}. Nothing missing is filled in by guesswork.</p></details>`;
}

/** Appellations permitting a grape, grouped by country name with counts; the grape's home country first, then by size.
 *  Each group is folded; long groups show the first 30 and keep the rest behind "Show all". */
/** Long lists are built only when opened (Phase 5: family pages put thousands of links in the page). */
if (typeof document !== 'undefined') document.addEventListener('toggle', async e => {
  const d = e.target; if (!(d instanceof HTMLDetailsElement) || !d.open) return;
  for (const el of d.querySelectorAll(':scope > [data-lazy-links], :scope > [data-lazy-plain]')) {
    const ids = (el.dataset.lazyLinks ?? el.dataset.lazyPlain).split(',').filter(Boolean);
    if (el.dataset.lazyLinks != null) { delete el.dataset.lazyLinks; el.innerHTML = await regionLinks(ids, el.dataset.home || undefined); }
    else { delete el.dataset.lazyPlain; const by = new Map((await regions()).map(r => [r.id, r]));
      el.innerHTML = ids.map(id => by.get(id)).filter(Boolean).map(r => `<a class="link" href="#/r/${esc(r.id)}">${esc(rname(r))}</a>`).join(', '); }
  }
}, true);
export async function regionLinks(ids, home) {
  const [rs, cs] = await Promise.all([regions(), countries()]);
  const by = new Map(rs.map(r => [r.id, r])), cname = new Map(cs.map(c => [c.iso, c.name]));
  const groups = {};
  for (const id of ids) { const r = by.get(id); if (r) (groups[r.c] ||= []).push(r); }
  const homeIso = home ? cs.find(c => c.name.toLowerCase() === home.toLowerCase())?.iso : null;
  const link = r => `<a class="link" href="#/r/${esc(r.id)}">${esc(rname(r))}</a>`;
  return Object.entries(groups).sort((a, b) => (b[0] === homeIso) - (a[0] === homeIso) || b[1].length - a[1].length).map(([c, list], i) => {
    list.sort((a, b) => (rname(a)).localeCompare(rname(b)));
    const head = list.slice(0, 30), rest = list.slice(30);
    return `<details class="fold"${i === 0 ? ' open' : ''}><summary>${esc(cname.get(c) || c)} (${list.length})${c === homeIso ? ' · home country' : ''}</summary>
      <p>${head.map(link).join(', ')}</p>
      ${rest.length ? `<details class="more"><summary>Show all ${list.length}</summary><p data-lazy-plain="${esc(rest.map(r => r.id).join(','))}"></p></details>` : ''}</details>`;
  }).join('');
}
const titleCase = n => /[a-z]/.test(n) ? n : n.toLowerCase().replace(/(^|[\s\-'’(.])(\p{L})/gu, (m, a, b) => a + b.toUpperCase()).replace(/(\p{L}['’])S(?![\p{L}])/gu, '$1s')
  .replace(/ X /g, ' × ').replace(/([ (-])([DL])(?=['’]\p{L})/gu, (m, a, b) => a + b.toLowerCase()).replace(/ (De|Du|Des|Di|Del|Della|Of)(?= )/g, m => m.toLowerCase());
/** One parent of a grape: a parent that is itself a cross goes in brackets, "(Silvaner × Riesling)". */
const PARENT_NAME = { 'MUELLER THURGAU WEISS': 'Müller-Thurgau', 'MUELLER THURGAU': 'Müller-Thurgau' };
const parentName = p => {
  if (PARENT_NAME[p]) return PARENT_NAME[p];
  if (!/ X /.test(p)) return titleCase(p);
  const wrong = / \(FALSE\)$/.test(p);
  return `(${titleCase(p.replace(/ \(FALSE\)$/, ''))}${wrong ? '; VIVC marks this cross as false' : ''})`;
};

/** The UK register has no file numbers, only web slugs ("UK shan-li-slash-yamanashi"), so its entries are shown by name. */
const registerLabel = (id, r) => /^UK [a-z]/.test(id) ? `UK GI register: ${nname(r.name) || r.id}` : id;

const SKIN_WORD = { blanc: 'white (blanc)', noir: 'black (noir)', rouge: 'red (rouge)', rose: 'pink (rose)', gris: 'grey (gris)' };
const plateMod = () => (plateMod.p ||= import('./plate.js'));
/** Painted botanical plate (app/img/plates) with its caption from the traits in data/web/grape_plates: sourced ones per grape, the rest typical. */
function platePic({ mod, id, own, skin }, name, colour) {
  const tint = skin?.colour || colour, w = mod.plateWords(name, tint, own.t, skin ? skin.name : 'VIVC'), [wide, high] = own.pic;
  const link = x => `<a href="${esc(x.url)}" target="_blank" rel="noopener">${esc(x.name)}</a> (checked ${esc(x.checked)})`;
  const src = `${own.s.length ? ` Shape from: ${own.s.map(link).join('; ')}.` : ''}${skin ? ` Colour from: ${link(skin)}; VIVC lists ${esc(SKIN_WORD[colour] || 'no colour')}.` : ''}`;
  return `<figure class="grape-pic plate-pic"><img src="app/img/plates/${esc(id)}.webp" width="${wide}" height="${high}" decoding="async" alt="${esc(mod.plateAlt(name, tint, own.t))}"
      data-err="no-pic">
    <p class="plate-missing" role="status">The illustration could not be loaded. It shows the next time you open this page with a connection.</p>
    <p class="plate-name"><i>${esc(name)}</i> <span>Illustration</span></p>
    <figcaption><span>${esc(w.begin)}</span><span class="expert-only"> ${esc(w.expert)}${w.typical ? ` ${esc(w.typical)}` : ''}${src}</span></figcaption></figure>`;
}
function grapePic(p, name, colour, search, plate) {
  if (!p && plate && SKIN_WORD[plate.skin?.colour || colour]) return platePic(plate, name, colour);
  if (!p) {
    // Owner's decision (12 Dec 2026): where no photo or drawing of the variety itself exists, show a drawing in the
    // variety's berry colour from VIVC, labelled as an illustration. VIVC gives no bunch shape, so the shape is standard.
    const none = `No freely licensed picture of ${esc(name)} has been found yet.`;
    // 12 Dec 2026: the grapes still without a colour were searched again; say where, so the gap is not a guess.
    if (!SKIN_WORD[colour]) return `<p class="note grape-nopic">${none}${search ? ` No source gives its berry colour either (checked ${esc(search.accessed)}: ${search.checked.map(esc).join('; ')}), so there is no colour drawing.` : ''}</p>`;
    return `<figure class="grape-pic colour-drawing"><img src="app/img/cluster-${colour}.svg" width="480" height="520"
        alt="Illustration of a grape bunch in ${SKIN_WORD[colour]} berry colour, not a photo of ${esc(name)}">
      <figcaption>Illustration, not a photo: berry colour of ${esc(name)} from VIVC, ${SKIN_WORD[colour]}; standard bunch shape. ${none}</figcaption></figure>`;
  }
  const what = p.kind === 'illustration' ? 'Illustration' : 'Photo';
  const lic = p.licence_url ? `<a href="${esc(p.licence_url)}" rel="license noopener" target="_blank">${esc(p.licence)}</a>` : esc(p.licence);
  return `<figure class="grape-pic"><img src="${esc(p.src)}" srcset="${esc(p.src)} 1x, ${esc(p.src2x)} 2x" width="${p.w}" height="${p.h}"
      loading="lazy" decoding="async" referrerpolicy="no-referrer" data-err="hide-fig"
      alt="${esc(what)} of ${esc(name)} grapes">
    <figcaption>${p.via?.startsWith('JKI') ? 'Reference photo (JKI grapevine collection)' : p.via?.startsWith('Viala') ? 'Plate from Viala &amp; Vermorel, <i>Ampélographie</i>' : what}: ${esc(p.title)}${p.author ? ` · ${esc(p.author)}` : ''} · ${lic} ·
      <a href="${esc(p.source_url)}" target="_blank" rel="noopener">Wikimedia Commons</a></figcaption></figure>`;
}

// same rule as bucket() in pipeline/src/grape_images.py
const grapeBucket = id => (/^[a-z]/.test(id) ? id[0] : '_');

let plantedP = null, guidesP = null;
async function plantedBody(id) {
  const pl = (await (plantedP ||= getJSON('data/web/planted.json').catch(() => ({}))))[id];
  if (!pl?.length) return '';
  const rs = await regions(), by = new Map(rs.map(r => [r.id, r]));
  const rows = pl.filter(([rid]) => by.has(rid));
  if (!rows.length) return '';
  const head = rows.slice(0, 12), rest = rows.slice(12);
  const li = ([rid, pct, areaLabel]) => {
    const isDO = areaLabel && /\bDOP?\b|\(ICEX\)|\(CRDO/i.test(areaLabel);
    const note = pct != null
      ? (isDO ? `${pct}% in ${esc(areaLabel)}` : (areaLabel ? `${pct}% across ${esc(areaLabel)} (county/department-level official statistics, not sub-area-specific)` : `${pct}% of the vineyard (official planting statistics)`))
      : (areaLabel ? esc(areaLabel) : 'Named as the main grape by the region’s wine body');
    return `<li>${regionButton(by.get(rid))}<span class="src">${note}</span></li>`;
  };
  return `<p class="typ-label"><span class="typ">Typical, not a rule</span> ${rows.length} area${rows.length === 1 ? '' : 's'} in official vineyard statistics and wine-body reports (official DO/ICEX reports, USDA NASS for California, INV for Argentina) and regions with typical guidance. County- or department-level figures cover the entire administrative area, so sub-areas inside it share that figure. Other countries’ planting figures are not in the atlas, and American areas (AVAs) whose pages state origin only are left out.</p>
    <ul class="list">${head.map(li).join('')}</ul>${rest.length ? `<details class="fold"><summary>Show all ${rows.length}</summary><ul class="list">${rest.map(li).join('')}</ul></details>` : ''}`;
}
const ORIGIN_ISO_ALIAS = {
  'united states of america': 'US',
  'united states': 'US',
  'usa': 'US',
  'dalmatien': 'HR',
  'slovenia/croatia': 'SI',
  'great britain': 'GB',
};
export function corePointsBox(pts) {
  if (!pts?.length) return null;
  const med = a => { const s = [...a].sort((x, y) => x - y); return s[Math.floor(s.length / 2)]; };
  let use = pts;
  if (pts.length >= 6) {
    const mx = med(pts.map(p => p[0])), my = med(pts.map(p => p[1]));
    const near = pts.filter(p => Math.abs(p[0] - mx) <= 10 && Math.abs(p[1] - my) <= 10);
    if (near.length >= Math.ceil(pts.length * 0.5)) use = near;
  }
  const q = (a, f) => a[Math.min(a.length - 1, Math.max(0, Math.round(f * (a.length - 1))))];
  const xs = use.map(p => p[0]).sort((a, b) => a - b), ys = use.map(p => p[1]).sort((a, b) => a - b);
  const lo = use.length > 20 ? 0.05 : 0, hi = 1 - lo;
  const b = [q(xs, lo), q(ys, lo), q(xs, hi), q(ys, hi)];
  const m = Math.max(0.5, (b[2] - b[0] + b[3] - b[1]) * 0.08);
  return [b[0] - m, b[1] - m, b[2] + m, b[3] + m];
}
export function grapeMapOrigin(grape, countriesList, regionsList, plantedMap) {
  if (!grape) return null;
  const covered = new Set((countriesList || []).map(c => c.iso));
  const byName = new Map((countriesList || []).map(c => [c.name.toLowerCase(), c.iso]));
  const byRegId = new Map((regionsList || []).map(r => [r.id, r]));
  const hasGeo = iso => iso && iso !== 'IL' && covered.has(iso) && (regionsList || []).some(r => r.c === iso && r.xy);
  const raw = String(grape.origin?.country || '').trim().toLowerCase();
  if (raw) {
    const iso = byName.get(raw) || ORIGIN_ISO_ALIAS[raw] || null;
    if (hasGeo(iso)) return { iso, basis: 'origin' };
  }
  for (const [rid] of (plantedMap?.[grape.id] || [])) {
    const r = byRegId.get(rid);
    if (r && hasGeo(r.c)) return { iso: r.c, basis: 'planted' };
  }
  const counts = new Map();
  for (const rid of (grape.regions || [])) {
    const r = byRegId.get(rid);
    if (r && hasGeo(r.c)) counts.set(r.c, (counts.get(r.c) || 0) + 1);
  }
  const top = [...counts].sort((a, b) => b[1] - a[1])[0];
  return top ? { iso: top[0], basis: 'legal' } : null;
}
export function grapeMapBox(grape, countriesList, regionsList, plantedMap) {
  const target = grapeMapOrigin(grape, countriesList, regionsList, plantedMap);
  if (!target?.iso) return null;
  const byRegId = new Map((regionsList || []).map(r => [r.id, r]));
  const ids = new Set([...(grape.regions || []), ...((plantedMap?.[grape.id] || []).map(x => x[0]))]);
  let pts = [...ids].map(rid => byRegId.get(rid)).filter(r => r && r.c === target.iso && r.xy).map(r => r.xy);
  if (!pts.length) pts = (regionsList || []).filter(r => r.c === target.iso && r.xy).map(r => r.xy);
  const bbox = corePointsBox(pts);
  return bbox ? { ...target, bbox } : null;
}

export async function grapeSheet(id) {
  guidesP ||= getJSON('data/web/grape_guides.json').catch(() => ({ grapes: {} }));
  const [g, pics, plates, allGuides, plantedHTML, famHTML, rs] = await Promise.all([
    getJSON(`data/grapes/${id}.json`),
    getJSON(`data/web/grape_images/${grapeBucket(id)}.json`).catch(() => ({})),
    getJSON(`data/web/grape_plates/${grapeBucket(id)}.json`).catch(() => ({})),
    guidesP,
    plantedBody(id),
    familyLink(id, { heading: 'h3' }).catch(() => ''),
    regions(),
  ]);
  // the caption code is loaded only for a grape that needs it; if it cannot load, the plain drawing shows instead
  const plate = !pics[id] && plates[id] ? await plateMod().then(mod => ({ mod, id, own: plates[id], skin: plates[id].skin }), () => { plateMod.p = null; return null; }) : null;
  const by = new Map(rs.map(x => [x.id, x]));
  const gg = allGuides.grapes?.[id] || null;
  const o = g.origin || {};
  const syn = (g.synonyms || []).filter(s => s.search !== false), conf = (g.synonyms || []).filter(s => s.search === false);
  const originCountry = o.country ? countryCase(o.country) : null;

  const cleanParents = (o.parents || []).filter(x => x && !/see below|bibliography to pedigree/i.test(x));
  const parentsText = cleanParents.map(x => esc(parentName(x))).join(' × ') + (cleanParents.length && o.pedigree_note ? ` (${esc(o.pedigree_note)})` : '');
  const mutationText = `Not a cross: a natural mutation of ${o.mutation_of}`;
  const begGlanceRows = [
    gg?.also_called ? `<dt>Also called</dt><dd>${esc(gg.also_called)}</dd>` : '',
    originCountry ? `<dt>Origin</dt><dd>${esc(originCountry)}</dd>` : '',
    gg?.grown_in ? `<dt>Typically grown in</dt><dd>${esc(gg.grown_in)}</dd>` : '',
    cleanParents.length ? `<dt>Parents</dt><dd>${parentsText}</dd>`
      : o.mutation_of ? `<dt>Parents</dt><dd>${esc(mutationText)}</dd>`
      : `<dt>Parents</dt><dd>Not recorded in VIVC</dd>`,
    SKIN_WORD[g.berry_colour] ? `<dt>Berry colour</dt><dd>${plate?.skin ? `${esc(SKIN_WORD[plate.skin.colour])} by the ${esc(plate.skin.name.split(',')[0])}; VIVC says ${esc(SKIN_WORD[g.berry_colour])}` : esc(SKIN_WORD[g.berry_colour])}</dd>` : '',
  ].filter(Boolean).join('');
  const expGlanceRows = `<dt>Country/area</dt><dd>${esc(originCountry || 'not recorded in VIVC')}</dd>
    ${gg?.also_called ? `<dt>Also called</dt><dd>${esc(gg.also_called)}</dd>` : ''}
    ${gg?.grown_in ? `<dt>Typically grown in</dt><dd>${esc(gg.grown_in)}</dd>` : ''}
    ${cleanParents.length ? `<dt>Parents (DNA)</dt><dd>${parentsText}</dd>`
      : o.mutation_of ? `<dt>Parents (DNA)</dt><dd>${esc(mutationText)}, confirmed by DNA markers (VIVC)</dd>`
      : o.pedigree_note ? `<dt>Parents (DNA)</dt><dd class="na">${esc(o.pedigree_note)}</dd>`
      : `<dt>Parents (DNA)</dt><dd class="na">Not available: no DNA-confirmed parent varieties recorded in VIVC.</dd>`}
    ${o.pedigree_as_given ? `<dt>Pedigree as given</dt><dd>${esc(o.pedigree_as_given.replace(/ X /g, ' × '))}</dd>` : ''}
    ${o.breeder ? `<dt>Breeder</dt><dd>${esc(o.breeder)}</dd>` : ''}${o.year_crossed ? `<dt>Crossed</dt><dd>${o.year_crossed}</dd>` : ''}`;

  const pronHTML = (gg?.say && !gg.say.na && (gg.say.easy || gg.say.ipa))
    ? `<p><b>${esc(gg.say.text)}</b>${gg.say.easy ? ` “${esc(gg.say.easy)}”` : ''}${gg.say.ipa ? ` <span class="ipa">${esc(gg.say.ipa)}</span>` : ''}<br><span class="cu-src">Source: ${srcMini(gg.say.src)}</span></p>`
    : '';
  const begPronHTML = pronHTML;
  const expPronHTML = pronHTML
    || (gg?.say?.na ? `<p class="note na">Not available: ${esc(gg.say.na)}${gg.say.src?.length ? ` <span class="cu-src">Source: ${srcMini(gg.say.src)}</span>` : ''}</p>`
    : '<p class="note na">Not available: no sourced pronunciation has been added for this grape yet.</p>');
  const begTasteHTML = gg?.taste?.text ? `<p class="typ-label"><span class="typ typ-general">Typical, not a rule</span> What wine bodies say is usual; place, producer and vintage change it.</p><p>${esc(gg.taste.text)}</p><p class="cu-src">Source: ${srcMini(gg.taste.src)}</p>` : '';
  const expTasteHTML = begTasteHTML || (gg?.taste?.na ? `<p class="note na">Not available: ${esc(gg.taste.na)}${gg.taste.src?.length ? ` <span class="cu-src">Source: ${srcMini(gg.taste.src)}</span>` : ''}</p>` : '');
  const servingHTML = gg?.serving?.text ? `<p class="typ-label"><span class="typ typ-general">Typical, not a rule</span></p><p>${esc(gg.serving.text)}</p><p class="cu-src">Source: ${srcMini(gg.serving.src)}</p>` : '';
  const begServingHTML = servingHTML;
  const expServingHTML = servingHTML || (gg?.serving?.na ? `<p class="note na">Not available: ${esc(gg.serving.na.replace(/^Not available\s*[:—–-]\s*/i, ''))}${gg.serving.src?.length ? ` <span class="cu-src">Source: ${srcMini(gg.serving.src)}</span>` : ''}</p>` : '');
  const foodHTML = gg?.food?.text ? `<p class="typ-label"><span class="typ typ-general">Typical, not a rule</span></p><p>${esc(gg.food.text)}</p><p class="cu-src">Source: ${srcMini(gg.food.src)}</p>` : '';
  const begFoodHTML = foodHTML;
  const expFoodHTML = foodHTML || (gg?.food?.na ? `<p class="note na">Not available: ${esc(gg.food.na)}${gg.food.src?.length ? ` <span class="cu-src">Source: ${srcMini(gg.food.src)}</span>` : ''}</p>` : '');
  const begStory = gg?.history?.text ? `<p>${esc(gg.history.text)}</p><p class="cu-src">Source: ${srcMini(gg.history.src)}</p>` : '';
  const expStory = (gg?.history?.text || gg?.about?.text)
    ? [gg.history?.text ? `<p>${esc(gg.history.text)}</p><p class="cu-src">Source: ${srcMini(gg.history.src)}</p>` : '',
       gg.about?.text ? `<h3>In the vineyard</h3><p>${esc(gg.about.text)}</p><p class="cu-src">Source: ${srcMini(gg.about.src)}</p>` : ''].filter(Boolean).join('')
    : '<p class="note na">Not available: no historical profile from an official wine body has been loaded for this variety yet. Passport metadata comes from VIVC.</p>';

  const synHTML = `${syn.length ? `<p class="note">Other names, as listed by the Vitis International Variety Catalogue (VIVC).</p><p>${syn.map(s => esc(titleCase(s.name))).join(', ')}</p>` : '<p class="note">No synonyms recorded in VIVC.</p>'}
    ${conf.length ? `<p class="flag">Excluded from search (name of a different variety in VIVC): ${conf.map(s => esc(titleCase(s.name))).join(', ')}</p>` : ''}`;
  const legalHTML = `<p class="flag">This list is about the law, not about where the grape is grown. It counts areas whose official rules name the grape. Many New World areas (US AVAs, Australian, New Zealand, Chilean and South African regions) set no grape rules, so they never appear here, however much they grow. “Where it is planted” above covers some of them.</p>
    ${g.regions.length ? `${await regionLinks(g.regions, o.country)}` : '<p class="note">No appellation in the atlas lists this variety among its permitted grapes.</p>'}
    <p class="note">From the permitted-variety lists of product specifications: EU PDOs (Candiago et al. 2022) and PGIs (main varieties in their eAmbrosia single documents), Georgia (National Wine Agency), Moldova (AGEPI) and Brazil (INPI Cadernos); premiers crus and other French named units take their appellation's list.</p>`;
  const picks = (gg?.try || []).filter(x => by.has(x.id));
  const tryHTML = picks.length ? `<ul class="list">${picks.map(x => `<li>${regionButton(by.get(x.id))}<span class="src">${esc(x.why)}</span><span class="cu-src">Source: ${srcMini(x.src)}</span></li>`).join('')}</ul>` : '';
  const allSrc = collectSources(g.identity_sources, gg);

  const begBody = [
    sec('At a glance', begGlanceRows ? `<dl>${begGlanceRows}</dl>` : ''),
    sec('Pronunciation', begPronHTML),
    sec('Taste', begTasteHTML),
    sec('Serving', begServingHTML),
    sec('Food pairings', begFoodHTML),
    sec('Story and history', begStory),
    sec('Where it is planted', plantedHTML),
    sec('If you like this', tryHTML),
  ].join('');
  const expBody = [
    sec('At a glance', `<dl>${expGlanceRows}</dl>`),
    sec('Pronunciation', expPronHTML),
    sec('Taste', expTasteHTML || '<p class="note na">Not available: no tasting description from an official wine body has been added for this variety yet.</p>'),
    sec('Serving', expServingHTML || '<p class="note na">Not available: no variety-specific serving guide from an official wine body has been added yet; the region pages where this grape is grown may have one.</p>'),
    sec('Food pairings', expFoodHTML || '<p class="note na">Not available: no food pairing guide from an official wine body has been added for this variety yet.</p>'),
    sec('Story and history', expStory),
    sec('Where it is planted', plantedHTML || '<p class="note na">Not available: no area listed here has an official planting figure for this variety, and no area’s main-grape guidance names it.</p>'),
    sec('If you like this', (tryHTML + famHTML) || '<p class="note na">Not available: no grape family group or curated regional suggestions are recorded for this variety.</p>'),
    sec(`Synonyms (${syn.length})`, synHTML),
    sec(`Where the rules allow it (${g.regions.length} appellation${g.regions.length === 1 ? '' : 's'})`, legalHTML),
    sec('Sources', srcList(allSrc)),
  ].join('');

  return `<div class="sheet-tpl" data-page-kind="grape">
    <h1>${esc(g.display_name)}</h1><p class="sub expert-only">VIVC prime name ${esc(titleCase(g.prime_name))} · VIVC ${g.vivc}</p>
    ${grapePic(pics[id], g.display_name, g.berry_colour, g.berry_colour_search, plate)}
    <div class="tags expert-only"><span class="tag">${esc(g.berry_colour || 'berry colour not recorded in VIVC')}</span> <span class="tag">${esc(g.species_class || 'species not recorded in VIVC')}</span>
      ${g.utilization ? `<span class="tag">${esc(g.utilization.toLowerCase())}</span>` : ''}</div>
    <div class="beginner-only">
      ${begBody}
      <p class="note">Legal appellation lists, synonyms and VIVC passport metadata are under Expert (top of this panel).</p>
      <details class="fold"><summary>Sources for this page</summary>${srcList(allSrc)}</details>
    </div>
    <div class="expert-only">${expBody}</div>
  </div>`;
}

export function legendHTML(layers, meta, id) {
  if (meta.flat) return '<b>Satellite view</b><div class="row">Sentinel-2, growing-season composite</div><div class="row">The name marks an approximate position; no official outline</div>';
  const ct = layers.contours ? contourRow(meta) : '';
  return legendBase(layers, meta, id) + ct;
}
/** Contour interval: the same rule as the terrain shader (fx.js), about 24 lines or fewer over the tile's relief. */
function contourRow(meta) {
  const relief = Math.max(1, meta.z_range_m[1] - meta.z_range_m[0]);
  const step = [5, 10, 20, 25, 50, 100, 200, 250, 500].find(v => relief / v <= 24) || 1000;
  return `<div class="row"><i style="background:#3a2a18;height:2px"></i>Contours every ${step} m, bold every ${step * 5} m</div>`;
}
/** Soil key: only the classes found inside the open area, largest first, with their share and a plain name; classes the
 *  map shows only outside the area are named after them, without a share. Shares: SoilGrids 2.0 most probable WRB group. */
function soilLegend(meta, id) {
  const col = Object.fromEntries(meta.soil.legend.map(l => [l.class, l.color]));
  const m = meta.members?.[id] || Object.values(meta.members || {})[0];
  const shares = (m?.soil_summary?.wrb_shares || []).filter(x => x.share_pct >= 0.5).sort((a, b) => b.share_pct - a.share_pct);
  if (!shares.length) return '<b>Soil (SoilGrids WRB)</b>' + meta.soil.legend.map(l => `<div class="row"><i style="background:${esc(l.color)}"></i>${esc(l.class)}</div>`).join('');
  const inside = new Set(shares.map(x => x.class));
  const rest = meta.soil.legend.filter(l => !inside.has(l.class));
  const pct = v => v >= 10 ? Math.round(v) : v.toFixed(1).replace(/\.0$/, '');
  return `<b>Soil inside the area</b>` + shares.map(x => `<div class="row"><i style="background:${esc(col[x.class] || '#888')}"></i>
      <span><b>${esc(x.class)}</b> ${pct(x.share_pct)}%<br><span class="src">${esc(wrbPlain(x.class))}</span></span></div>`).join('') +
    (rest.length ? `<details class="lg-more"><summary>Outside the area (${rest.length})</summary>${rest.map(l => `<div class="row"><i style="background:${esc(l.color)}"></i>${esc(l.class)}</div>`).join('')}</details>` : '') +
    '<div class="row src">SoilGrids 2.0, most likely soil group</div>';
}
const VY_SWATCH = '<i class="vy-sw"></i>';
function legendBase(layers, meta, id) {
  if (layers.soil) return soilLegend(meta, id);
  if (layers.slope) return '<b>Slope</b>' + SLOPE_STOPS.map(([d, c]) => `<div class="row" style="white-space:nowrap"><i style="background:rgb(${c})"></i>${d}°+</div>`).join('');
  if (layers.aspect) return '<b>Aspect (facing)</b>' + Object.entries(ASPECT_COLS).map(([k, c]) => `<div class="row"><i style="background:rgb(${c})"></i>${k}</div>`).join('') +
    '<div class="row"><i style="background:rgb(200,200,200)"></i>flat (&lt;2°)</div>';
  if (layers.vineyards && meta.files.vineyards) return `<div class="row">${VY_SWATCH}Vineyards (OpenStreetMap)</div><div class="row"><i style="background:#f4f1ec;border:1px solid rgba(0,0,0,.35)"></i>Appellation boundary</div>`;
  return '<div class="row"><i style="background:#f4f1ec;border:1px solid rgba(0,0,0,.35)"></i>Appellation boundary</div>';
}

/** Release shown in Settings; keep equal to VERSION in sw.js (tests/version.mjs checks it). */
export const APP_VERSION = 'ta-v10-448';

export function aboutHTML(themePref = 'system') {
  const seg = [['system', 'System'], ['light', 'Light'], ['dark', 'Dark']]
    .map(([k, l]) => `<button role="radio" aria-checked="${k === themePref}" data-theme-pref="${k}">${l}</button>`).join('');
  return `<h2 id="about-title" class="dt">Settings</h2>
  <h2 id="appearance-label">Appearance</h2>
  <div class="seg" role="radiogroup" aria-labelledby="appearance-label">${seg}</div>
  <p class="src">System follows your device's light or dark setting.</p>
  <h2>Help</h2>
  <div class="btn-row"><button class="btn" data-guide="tour">Show the quick tour</button><a class="btn" href="#/help" data-guide="full" style="display:inline-grid;place-items:center;text-decoration:none;color:inherit">Full guide</a></div>
  <h2>About Terroir Atlas</h2>
  <p>The world's wine regions on real terrain: Copernicus elevation under Sentinel-2 true-colour imagery.
  Israel is not covered; grapes that originate there still appear with their true origin.</p>
  <p><a class="link" href="#/glossary">Glossary</a> · <a class="link" href="#/coverage">Coverage</a> · <a class="link" href="#/changes">What's new</a> · <a class="link" href="#/sources">How sources are kept up to date</a></p>
  <h2>Data and licences</h2><ul class="list">
  <li>Copernicus DEM GLO-30/GLO-90 © DLR e.V. 2010–2014 and © Airbus Defence and Space GmbH 2014–2018, provided under COPERNICUS by the European Union and ESA.</li>
  <li>Contains modified Copernicus Sentinel data (Sentinel-2 L2A), via Earth Search (Element 84) on AWS Open Data. This includes the flat satellite views of areas without an official outline; their approximate positions come from the official registers or from GeoNames (CC BY 4.0), as each area's sources say.</li>
  <li>Globe imagery: Blue Marble: Next Generation, shaded relief and bathymetry, by Reto Stöckli, NASA Earth Observatory (https://science.nasa.gov/earth/earth-observatory/blue-marble-next-generation/), tiles from NASA GIBS (https://gibs.earthdata.nasa.gov). NASA images are generally not subject to copyright in the United States; credit: NASA Earth Observatory (NASA Images and Media Usage Guidelines, https://www.nasa.gov/nasa-brand-center/images-and-media/).</li>
  <li>Map imagery: EOxCloudless 2016 (https://cloudless.eox.at) by EOX IT Services GmbH (contains modified Copernicus Sentinel data 2016), CC BY 4.0.</li>
  <li>Aerial photographs of France: IGN BD ORTHO via the Géoplateforme, Licence Ouverte 2.0 (Etalab). Aerial photographs of the United States: USGS The National Map, public domain.</li>
  <li>Map relief: AWS Terrain Tiles (Mapzen terrarium; SRTM, GMTED2010, ETOPO1, USGS 3DEP and other national models), via the Registry of Open Data on AWS.</li>
  <li>Rivers, towns, roads and country borders on the map © OpenStreetMap contributors (ODbL 1.0), © OpenMapTiles, served by OpenFreeMap.</li>
  <li>Map engine: MapLibre GL JS (BSD 3-Clause).</li>
  <li>ISRIC SoilGrids 2.0 (CC BY 4.0).</li>
  <li>Climate: TerraClimate (Abatzoglou et al. 2018, CC0); for 69 areas averaged over their vineyards, TerraClimate v1.1 (Abatzoglou et al. 2026, CC BY 4.0); CHELSA V2.1 (Karger et al. 2017, CC BY 4.0). Weather station averages used as a check: MeteoSwiss.</li>
  <li class="expert-only">3D study growing season (Expert only): seven principal BBCH grapevine stages (codes 00–97) from Lorenz et al. (1995), Australian Journal of Grape and Wine Research 1(2):100–103 (doi 10.1111/j.1755-0238.1995.tb00085.x) and Meier (ed., 2018), BBCH Monograph (Julius Kühn-Institut); modelled flowering, véraison and 200 g/L sugar dates from the GFV and GSR models in Parker et al. (2020), OENO One 54(4) (doi 10.20870/oeno-one.2020.54.4.3861), run on TerraClimate 1991–2020 normals (Southern Hemisphere uses an explicit six-month offset); annual vineyard tasks summarised from Comité Interprofessionnel du Vin de Champagne, “The vine growth cycle and tasks in the vineyard”. Budbreak, harvest, autumn leaf colour, leaf fall, winter pruning and the 3D trellis row are illustrative, not a scan of a specific parcel.</li>
  <li>Vineyard parcels © OpenStreetMap contributors, ODbL 1.0; for the climate of 69 areas as released by the Overture Maps Foundation.</li>
  <li>Appellations: European Commission eAmbrosia; EU PDO boundaries from Candiago et al. 2022 (Sci Data, CC0); IPONZ New Zealand GI register and boundary data.</li>
  <li>Commune maps (Champagne and Burgundy, Expert only): Maps © Vitaceae Observatory (vitaceae.fr), CC BY 4.0 — commune maps of lieux-dits, relief, hillside profiles, geology and natural areas (https://vitaceae.fr/en/observatory/, https://creativecommons.org/licenses/by/4.0/).</li>
  <li>Statistics: OIV (International Organisation of Vine and Wine).</li>
  <li>Typical grapes: California Grape Acreage Report, USDA National Agricultural Statistics Service (public domain); vineyard area by variety, Instituto Nacional de Vitivinicultura, Argentina (CC BY 4.0); AVA county lists from the UC Davis Library AVA project (CC0).</li>
  <li>Signature grapes on country pages: Eurostat, Main vine varieties by age group (vit_t4), vineyard surveys 2015 and 2020 (CC BY 4.0).</li>
  <li>Pronunciations: Wiktionary (CC BY-SA 4.0), entries Bordeaux, Bourgogne, Burgundy, Chablis, Champagne, Pauillac, Rioja, Ribera, Priorat, Jerez, Sherry, Mourvèdre, Palomino, Mencía, Albariño, Verdejo, Penedès, Chianti, Barolo, Barbaresco, Brunello, Valpolicella, Amarone, Etna, Soave, Aglianico, Nero d’Avola, Garganega, Verdicchio, Sancerre, Alsace, Saint-Émilion, Pomerol, Châteauneuf-du-Pape, Beaujolais, Côtes du Rhône, Muscadet, Viognier, Sémillon, Gamay, Pinot Gris, Gewürztraminer, Melon de Bourgogne, Muscat Blanc à Petits Grains and Cinsaut (Wikipedia CC BY-SA 4.0), Aligoté, Nebbiolo, Sangiovese, Barbera, Mosel, Riesling, Hermitage, Sauvignon blanc, Tempranillo, Merlot, Syrah, Shiraz, Chenin blanc, Grenache, Garnacha, Cabernet franc, Malbec, Côt (with Wikipedia CC BY-SA 4.0), Stellenbosch (Wikipedia CC BY-SA 4.0), Okanagan, Vale dos Vinhedos, Marlborough, Mendoza, Napa, Yantai and Santorini.</li>
  <li>Typical serving, food and producer guidance: summarised in our own words, with a link on every line, from the regions' wine bodies (CIVB Bordeaux, Inter Rhône, Vins de Loire / InterLoire, Vins de Cahors, Consejo Regulador DOCa Rioja, Consejo Regulador DO Ribera del Duero, Ribera y Rueda, Consell Regulador DOQ Priorat, Consejo Regulador Jerez-Xérès-Sherry, Consejo Regulador DO Rías Baixas, Consejo Regulador DO Bierzo, Consell Regulador DO Penedès, Consejo Regulador DOP Jumilla, Consejo Regulador DO Rueda, Consejo Regulador DO Valdeorras, Consejo Regulador DO Ribeira Sacra, Consorzio Vino Chianti, Consorzio Vino Chianti Classico, Consorzio del Vino Brunello di Montalcino, Consorzio Tutela Vini Valpolicella, Consorzio Etna DOC, Consorzio per la Tutela del Franciacorta, Consorzio Tutela Vini Soave, Consorzio Barbera d’Asti e Vini del Monferrato, Deutsches Weininstitut, Moselwein e.V., Wines of British Columbia, Comité Champagne, BIVB, Consorzio di Tutela Barolo Barbaresco Alba Langhe e Dogliani, New Zealand Winegrowers, Wine Marlborough, Wines of Argentina, Bodegas de Argentina, APROVALE (Vale dos Vinhedos), the Yantai Municipal Government, Barossa Australia, Wine Australia, Napa Valley Vintners, Wines of Greece, Wines of South Africa, Stellenbosch Wine Routes, Bureau Interprofessionnel des Vins du Centre-Loire, Conseil Interprofessionnel des Vins d’Alsace, Inter Beaujolais, Conseil des Vins de Saint-Émilion, ODG Châteauneuf-du-Pape, Syndicat Général des Vignerons des Côtes du Rhône, Fédération des Vins de Nantes, VDP.Die Prädikatsweingüter, Weinland Nahe e.V., Pfalzwein, Vinea Wachau, Austrian Wine, Weinkultur Kamptal, Wein Burgenland, Wines of Portugal (ViniPortugal), IVDP (Douro and Port), CVR do Dão, CVRVV (Vinho Verde), IVBAM (Madeira), Wines of Crete, the Naoussa winegrowers’ association, Sonoma County Vintners, Sonoma Valley Vintners &amp; Growers Alliance, Paso Robles Wine Country Alliance, Oregon Wine Board, Washington State Wine Commission, Walla Walla Valley Wine Alliance, New York Wine &amp; Grape Foundation, Long Island Wine Country, Texas Hill Country Wineries, Texas Wine and Grape Growers Association, Monticello Wine Trail, Missouri Wine &amp; Grape Board, Zinfandel Advocates &amp; Producers, P.S. I Love You, the University of Florida, the US Federal Register and TTB rules (27 CFR parts 4 and 9), the published German and Austrian rules (Bundesanstalt für Landwirtschaft und Ernährung; RIS, Austria), Statistik Austria, the Portuguese rule books and vineyard areas of the IVV, the Greek technical files in the EU register, the Austrian Federal Ministry of Agriculture, Foods and Wines from Spain / ICEX (citing MAPA), Taste France (French Ministry of Agriculture and Food Sovereignty), Visit Napa Valley, Visit Tuscany (Tuscany Region) and Ardèche Hermitage Tourisme. Grape guides (Cabernet Sauvignon, Chardonnay, Pinot Noir, Riesling, Sauvignon Blanc, Tempranillo, Merlot, Syrah, Chenin Blanc, Garnacha / Grenache, Cabernet Franc, Malbec / Côt, Sangiovese, Nebbiolo, Barbera, Monastrell, Palomino Fino, Mencía, Albariño / Alvarinho, Verdejo, Godello, Corvina, Aglianico, Nero d’Avola, Garganega, Glera, Verdicchio, Viognier, Sémillon, Gamay, Pinot Gris, Gewürztraminer, Aligoté, Melon de Bourgogne, Muscat Blanc à Petits Grains, Cinsaut, Silvaner, Rieslaner, Scheurebe, Dornfelder, Trollinger / Schiava Grossa, Grüner Veltliner, Zweigelt, Blaufränkisch, Touriga Nacional, Loureiro, Baga, Arinto, Assyrtiko, Agiorgitiko, Xinomavro, Vidiano): from the CIVB (Bordeaux), the BIVB (Bourgogne), the Deutsches Weininstitut, Moselwein e.V., Inter Rhône, Vins de Loire (InterLoire), Vins de Cahors, New Zealand Winegrowers, Wine Australia, Wines of British Columbia, Wines of Argentina, Wines of South Africa, the Consejo Regulador DOCa Rioja, Consejo Regulador DOP Jumilla, Consejo Regulador Jerez-Xérès-Sherry, Consejo Regulador DO Rías Baixas, Consejo Regulador DO Bierzo, Consejo Regulador DO Rueda, Consejo Regulador DO Valdeorras, Consejo Regulador DO Ribeira Sacra, Foods and Wines from Spain (ICEX), Consorzio Vino Chianti, Consorzio Vino Chianti Classico, Consorzio del Vino Brunello di Montalcino, Consorzio di Tutela Barolo Barbaresco Alba Langhe e Dogliani, Consorzio Barbera d’Asti e Vini del Monferrato, Consorzio Tutela Vini Valpolicella, Consorzio Tutela Vini d’Irpinia, Consorzio Tutela Grana Padano, Consorzio Tutela Vini Soave, Consorzio di Tutela della DOC Prosecco, Consorzio Tutela Conegliano Valdobbiadene Prosecco, Istituto Marchigiano di Tutela Vini, Inter Beaujolais, the Conseil Interprofessionnel des Vins d’Alsace, the Conseil Interprofessionnel des Vins de Provence, the Fédération des Vins de Nantes, the Syndicat Général des Vignerons des Côtes du Rhône, Vins du Languedoc, Wein Burgenland, the Austrian Federal Ministry of Agriculture, Wines of Chile, Chile Travel, Marca Chile, INDAP, Wines of Argentina, Visit Argentina, Wines of South Africa (WOSA), the Pinotage Association, Wine Australia, the Hunter Valley Wine &amp; Tourism Association, the Margaret River Wine Association, New Zealand Winegrowers, Sardegna Turismo, Sardegna Agricoltura, Consorzio Tutela Roero, INCAVI (Catalan Institute of Vine and Wine), Consejo Regulador DO Rueda, DO Cava, DO Montsant, DO Valdeorras, DO Getariako Txakolina, DO Conca de Barberà, Museo do Viño de Galicia, Consorzio Tutela Vini Montefalco, Consorzio Tutela del Gavi, Umbriatourism, Regione Siciliana, Ente Turismo Langhe Monferrato Roero, National Wine Agency of Georgia, Wines of Georgia, Georgian National Tourism Administration, ONVPV (Romania), Revino, Cotnari winery, Castel Mimi, Vinistra (Istria), Agrolaguna, Ministry of Agriculture of Croatia, UK geographical indications register (GOV.UK), Sussex Wine Producers, Kent Downs National Landscape, Visit Hampshire, Ontario Wine Appellation Authority, Destination Ontario, Government of British Columbia, Wine Growers British Columbia, Wine Growers Nova Scotia, University of Minnesota, German Wine Institute, Missouri Wine and Grape Board, National Tax Agency of Japan, Yamanashi Prefecture, Nagano Appellation Control Committee, GI Hokkaido Use Management Committee, Town of Yoichi, People’s Governments of Ningxia, Huailai and Huanren (via eAmbrosia), Intellectual Property India, Karnataka Tourism, Australian Wine Research Institute, ISHS, InterLoire, Union Interprofessionnelle du Vin de Cahors, French Ministry of Agriculture, Conseil Interprofessionnel des Vins du Languedoc, Conseil Interprofessionnel des Vins de Provence, Inter Rhône, Hachette Vins, Associazione Italiana Sommelier, Italian Wine Central, Gambero Rosso, Instituto Nacional de Vitivinicultura (Argentina), Wines of Argentina, Embrapa Uva e Vinho, INPI (Brazil), Wines of Chile, ProGoethe, D.O. Almansa, Cellar Tours, South America Wine Guide, Vinerra, Wine Folly, InterLoire, Wines of Greece, Basque Government Tourism, Paso Robles Wine Country Alliance, Hambledon Vineyard, Bolney Wine Estate, Cossart Gordon, Chateau Musar, Bodegas Salentein, Vasse Felix, Sula Vineyards, Casa Valduga, St. Francis Winery, Napa Valley Vintners, Visit Napa Valley and Visit Tuscany; pronunciations from Wiktionary (CC BY-SA 4.0) and Wikipedia (CC BY-SA 4.0) (with Chenin Blanc taste and food guidance also drawing on Wikipedia). Vale dos Vinhedos and Yantai show what their own official rules say (INPI, Brazil; the EU eAmbrosia register). Glossary tasting words are reworded from Wikipedia (CC BY-SA 4.0). The general serving guide by wine colour on other region pages is summarised from BIVB. No text is copied.</li>
  <li>Grapes: VIVC, Vitis International Variety Catalogue (JKI Geilweilerhof).</li>
  <li>Country borders: Natural Earth (public domain); Eurostat GISCO for checks. Names: Wikidata (CC0).</li>
  <li>National registers and boundaries: Chile, Decreto 464 and Biblioteca del Congreso Nacional (BCN) administrative limits; Argentina, INV and
  Instituto Geográfico Nacional (IGN) departments and BAHRA localities; Switzerland, Federal Office for Agriculture (BLW) AOC directory and
  swisstopo swissBOUNDARIES3D; Georgia, National Wine Agency product specifications; Moldova, AGEPI register of appellations and geographical indications; South Africa, Wine of Origin production areas (February 2026) as published by Wines of South Africa (WOSA);
  village locations from GeoNames (CC BY 4.0) and districts from Natural Earth; United Kingdom GI register for other origins.</li>
  <li>Grape pictures: Wikimedia Commons, each under the free licence named in its caption (public domain, CC0, CC BY or CC BY-SA);
  images found through Wikidata (CC0) and loaded from Wikimedia's servers when you open a grape. Some are reference photos from the JKI grapevine collection (VIVC); many are plates from Viala &amp; Vermorel, <i>Ampélographie</i> (1901–1910, public domain); a few are the Kreuzers' ampelographic drawings or USDA pomological watercolours (public domain).
  Every picture was checked by eye. Where no free picture of the variety itself exists, an original drawing made for this app (CC0) is shown,
  captioned as an illustration: a botanical plate painted by our own program from official descriptions and photos of that grape, or a standard bunch in the berry colour VIVC gives. No plate copies or traces a photo or another drawing.</li>
  <li id="badge-credits">Country photos in the round badges: landmark photos from Wikimedia Commons, each under its own free licence, cropped for this app.</li>
  <li>Window view: sun position from the low-precision formulas of the Astronomical Almanac. Ambient sound is made in the browser,
  with no recordings.</li></ul>
  <p class="note">Boundaries marked "scholarly municipal" are reconstructed from municipality lists and can be larger than the legal area.
  Climate values describe 1–4 km grid cells, not individual slopes.</p>
  <p class="src" id="app-version">Version ${APP_VERSION}</p>`;
}
