// Info sheets (level 4). Only data from the pipeline is shown.
import { getJSON, esc, escN, plainNote, fmt, srcList, rname, nname, localAlt, lvlName } from './util.js';
import { SLOPE_STOPS, ASPECT_COLS } from './terrain.js';
import { sommData, sommBlock, familyLink, vintageBlock } from './somm.js';
import { levelMeaning } from './pages.js';

const STATUS_TXT = {
  wine: 'Wine-producing country.',
  wine_unverified: 'Listed as wine-producing; OIV records no wine production.',
  viticulture_only: 'OIV records vineyards (mainly table or drying grapes) but no wine production.',
  historical_wine: 'Historical wine culture; no current commercial wine production.',
};
const NO_GRAPES = '<p class="note">No permitted-variety list for this area in the sources loaded so far.</p>';
const NO_TEXT = '<p class="note">No official description of this area is available. Descriptions in the atlas come only from the official product specification (the EU single document) or from reviewed, published sources.</p>';
const REG_TXT = { official_loaded: 'official register loaded', official_partial: 'official register partly included', none_exists: 'no national register exists', pending: 'national register not included' };
const LANG_EN = { ca: 'Catalan', gl: 'Galician', eu: 'Basque', de: 'German', it: 'Italian', fr: 'French', el: 'Greek', pt: 'Portuguese', ro: 'Romanian', hu: 'Hungarian', cs: 'Czech', sk: 'Slovak', sl: 'Slovenian', bg: 'Bulgarian', nl: 'Dutch', da: 'Danish', pl: 'Polish', es: 'Spanish', sv: 'Swedish', lt: 'Lithuanian', et: 'Estonian', lv: 'Latvian', hr: 'Croatian', tr: 'Turkish', en: 'English' };
function officialText(t) {
  const paras = t.text.split(/\n\n+/).map(x => `<p>${esc(x)}</p>`).join('');
  const lang = LANG_EN[t.lang] || t.lang;
  return `${paras}${t.machine_translated ? `<p class="note">${t.translated_by === 'assistant' ? `Translated from the official ${esc(lang)} text for this atlas` : `Machine translation (offline) of the official ${esc(lang)} text; wording may be awkward`}. The original is authoritative.</p>
    <details class="orig"><summary>Original ${esc(lang)} text</summary>${t.original.split(/\n\n+/).map(x => `<p lang="${esc(t.lang)}">${esc(x)}</p>`).join('')}</details>`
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
const STATUS_LABEL = { registered: 'Registered', national_only: 'National name (no separate EU registration)', unregulated: 'Not regulated',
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

/** Bordeaux's Left Bank, Right Bank and Entre-Deux-Mers: the three ensembles of the Bordeaux AOC specification. */
function bankBlock(id, bk, rs) {
  if (!bk) return '';
  const Z = bk.zones, a = bk.areas[id];
  const src = `<p class="note expert-only">The three ensembles are defined in ${esc(bk.source.title)} (${esc(bk.source.publisher)}). ${esc(bk.source.method)}
    The banks are a way of reading Bordeaux, not appellations of their own.</p>`;
  if (id === 'fr-bordeaux') {
    const group = k => rs.filter(x => bk.areas[x.id]?.bank === k).sort((x, y) => (y.rk || 0) - (x.rk || 0));
    return `<h2>Left Bank, Right Bank</h2>
      <p>The Garonne and the Dordogne meet at the Bec d'Ambès to form the Gironde estuary, and the specification reads the vineyard as three ensembles.
      In the appellations' own specifications, the <b>Left Bank</b> is gravel terraces along the estuary (Margaux, Pauillac); the <b>Right Bank</b> is
      Saint-Émilion's limestone plateau with its clay-limestone soils and Pomerol's gravel over clay; <b>Entre-Deux-Mers</b>, between the rivers, is a
      clay-limestone plateau whose appellation makes dry white wines, while Cadillac, facing Sauternes across the Garonne, makes sweet ones.</p>
      ${['left', 'right', 'between'].map(k => `<h3>${esc(Z[k].name)} <span class="sub">${esc(Z[k].fr)}</span></h3><p class="note">${esc(Z[k].says)}</p>
        ${group(k).map(x => regionButton(x)).join('')}`).join('')}${src}`;
  }
  if (!a) return '';
  if (a.bank) return `<p>Bordeaux <b>${esc(Z[a.bank].name)}</b> (${esc(Z[a.bank].fr)}): ${esc(Z[a.bank].says)}.</p>${src}`;
  if (a.spans?.length) return `<p>Covers ${a.spans.map(k => `the <b>${esc(Z[k].name)}</b>`).join(', ').replace(/, ([^,]*)$/, ' and $1')} of Bordeaux.</p>${src}`;
  return '';
}

function regionButton(r, cname) {
  const n = rname(r);
  return `<button class="rowbtn" data-go="#/r/${esc(r.id)}">${esc(n)}${r.tr && localAlt(r.local, r.c) ? ` <span class="src">${esc(r.local)}</span>` : r.en && !sameName(r.en, n) ? ` <span class="src">${esc(r.en)}</span>` : ''}
    <span class="src"> · ${esc(lvlName(r.lvl, r.c))}${r.st !== 'registered' && r.st !== 'national_only' ? ' (' + esc(statusLabel(r.st).toLowerCase()) + ')' : ''}${cname ? ' · ' + esc(cname) : ''}${r.tile ? ' · 3D terrain' : r.sat ? ' · satellite view' : ''}</span></button>`;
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
  const guide = list.length ? await countryGuide(iso, c, list) : '';
  return `<h1>${esc(c.name)}</h1><p class="sub">${esc(localAlt(c.local, iso))}</p>
    <div class="tags"><span class="tag">${c.world === 'old' ? 'Old World' : 'New World'}</span>
      <span class="tag ${c.status === 'wine' ? '' : 'warn'}">${esc(c.status.replace('_', ' '))}</span>
      ${c.overseas_of ? `<span class="tag">overseas, shown with ${esc(c.overseas_of)}</span>` : ''}</div>
    <p>${esc(STATUS_TXT[c.status])}${c.note ? ' ' + escN(c.note) : ''}</p>
    ${c.political_note ? `<p class="note">${escN(c.political_note)}</p>` : ''}
    <h2>OIV statistics</h2>
    <dl><dt>Wine production</dt><dd>${w.value != null ? fmt(w.value) + ' thousand hl (' + w.year + ')' : '—'}</dd>
        <dt>Vineyard area</dt><dd>${v.value != null ? fmt(v.value) + ' ha (' + v.year + ')' : '—'}</dd></dl>
    <p class="note beginner-only">The OIV vineyard area includes table and drying grapes, not only wine grapes.</p>
    ${COVER[iso] ? `<details class="fold" open><summary>What the atlas covers here, and its limits</summary>${COVER[iso]}</details>` : ''}
    ${guide}
    <h2>Wine regions (${fmt(list.length)})</h2>
    <p class="note">The count shows how finely the law divides the land, not how important the wine is. ${iso === 'FR' ? 'France lists every appellation, village and named site (climat, premier cru, “dénomination géographique complémentaire”) as its own name, so it has far more entries than any other country.' : 'Some countries list every village and named site; others have a few large regions.'} <a class="link" href="#/coverage">How areas are counted</a></p>
    ${list.length > 12 ? `<label class="list-find"><span class="sr-only">Find a wine region in ${esc(c.name)}</span>
      <input type="search" data-find="#c-list" data-find-all="#c-all" placeholder="Find a region in ${esc(c.name)}" autocomplete="off" spellcheck="false"></label>
      <p class="note" data-find-count aria-live="polite" hidden></p>` : ''}
    ${list.length ? groupedList(list, iso) : '<div id="c-list"><p class="note">' + escN(c.register?.note || 'No wine areas are listed for this country.') + '</p></div>'}
    <p class="note expert-only">Register status: <b>${esc(REG_TXT[c.register.status] || c.register.status)}</b>${c.register.note && !/^National register or regulator/.test(c.register.note) ? ' · ' + escN(c.register.note) : ''}</p>
    ${srcList(c.sources)}`;
}

// ---- Country guide (Phase 2 rework, 16 Dec 2026): signature grapes (Eurostat vineyard survey, CC BY 4.0), how the
// country's classification works (glossary definitions), and where a beginner can start (a stated, data-only rule).
let cgP = null, startP = null;
// outside the EU the atlas takes PDO/PGI names from the EU or UK register; both define the terms the same way
const NON_EU_DEF = {
  PDO: 'A protected designation of origin: all the grapes come from the named area, the wine is made there, and its character is due to that place. The atlas takes these names from the EU or UK register of protected names, which both use this definition.',
  PGI: 'A protected geographical indication: at least 85% of the grapes come from the named area, and the wine is made there. The atlas takes these names from the EU or UK register of protected names, which both use this definition.' };
const EU_MEMBERS = new Set(['AT', 'BE', 'BG', 'HR', 'CY', 'CZ', 'DK', 'EE', 'FI', 'FR', 'DE', 'GR', 'HU', 'IE', 'IT', 'LV', 'LT', 'LU', 'MT', 'NL', 'PL', 'PT', 'RO', 'SK', 'SI', 'ES', 'SE']);
async function countryGuide(iso, c, list) {
  const [cg, st] = await Promise.all([(cgP ||= getJSON('data/web/country_grapes.json').catch(() => null)),
    (startP ||= Promise.all(['curated', 'wines', 'typical'].map(f => getJSON(`data/web/${f}.json`).catch(() => [])))
      .then(([cu, wi, ty]) => ({ cu: new Set(cu), wi: new Set(Array.isArray(wi) ? wi : Object.keys(wi)), ty: new Set(ty) })))]);
  const out = [];
  const g = cg?.countries?.[iso];
  if (g) out.push(`<h2>Signature grapes</h2><p class="typ-label"><span class="typ">Typical, not a rule</span> The most planted wine grapes, ${g.year} survey: share of ${fmt(g.total_ha)} ha of surveyed main varieties</p>
    <ul class="typical">${g.grapes.map(x => `<li><span class="gname">${x.id ? `<a class="link" href="#/g/${esc(x.id)}">${esc(x.name)}</a>` : esc(x.name)}</span>
      <span class="gbar" aria-hidden="true"><i style="width:${Math.round(100 * x.pct / g.grapes[0].pct)}%"></i></span><span class="gpct">${x.pct < 10 ? x.pct.toFixed(1) : Math.round(x.pct)}%</span></li>`).join('')}</ul>
    <p class="note">Each bar is drawn against the most planted grape.</p>${srcList([cg.source])}`);
  else out.push(`<h2 class="expert-only">Signature grapes</h2><p class="note expert-only">Not available: the national planting statistics loaded so far (Eurostat's vineyard survey) cover EU countries only.${['US', 'AR'].includes(iso) ? ' Region pages show what is planted under Typical grapes, from official state or national statistics.' : ''}</p>`);
  // classification explainer: the levels this country uses in the atlas, with their legal meaning where the glossary has one
  const lv = new Map(); for (const r of list) lv.set(r.lvl, (lv.get(r.lvl) || 0) + 1);
  const inEU = EU_MEMBERS.has(iso);
  out.push(`<h2>How the classification works</h2><dl>${[...lv].sort((a, b) => b[1] - a[1]).map(([l, n]) => {
    const m = levelMeaning(l);
        const txt = m && !inEU && NON_EU_DEF[l] ? NON_EU_DEF[l] : m?.text;
    return `<dt>${esc(l)} · ${fmt(n)} area${n === 1 ? '' : 's'}</dt><dd>${m ? `${esc(txt)} <a class="link" href="#/glossary">Glossary</a>` : '<span class="na">A national level: its official definition is in the register linked on each area’s page.</span>'}</dd>`;
  }).join('')}</dl>`);
  // where to start: ranked only by how much the atlas can show, never by wine quality
  const score = r => (st.cu.has(r.id) ? 4 : 0) + (st.wi.has(r.id) ? 2 : 0) + (st.ty.has(r.id) ? 1 : 0) + (r.tile ? 1 : 0);
  const top = list.filter(r => score(r) > 1).sort((a, b) => score(b) - score(a) || (a.rk ?? 1e9) - (b.rk ?? 1e9) || rname(a).localeCompare(rname(b))).slice(0, 5);
  if (top.length) out.push(`<h2>Where to start</h2><div>${top.map(r => regionButton(r)).join('')}</div>
    <p class="note">Ranked by how much each page can show a beginner, not by wine quality.</p>`);
  return `<div class="beginner-only">${out.join('')}</div><details class="fold expert-only"><summary>Signature grapes, classification and where to start</summary>${out.join('')}</details>`;
}

/** A country's areas as a hierarchy (Phase 2, item 12): top-level areas only, each with the count of named sites
 *  (e.g. premier cru climats) inside it; France grouped by its official wine basins (Décret n° 2008-1359).
 *  #c-all is the full flat list, shown only while the find box has text. */
function groupedList(list, iso) {
  const ids = new Set(list.map(r => r.id)), kids = new Map();
  for (const r of list) if (r.parent && ids.has(r.parent)) kids.set(r.parent, (kids.get(r.parent) || 0) + 1);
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
      return `<details class="fold"><summary>${esc(label(k))} · ${fmt(g.length)}${inner ? ` <span class="src">+ ${fmt(inner)} named sites</span>` : ''}</summary>${g.map(btn).join('')}</details>`;
    }).join('')}</div>${flat}`;
}

// Köppen C/D boundary: Beck et al. 2018 (used in the pipeline) put it at 0 °C for the coldest month, Köppen's original at -3 °C.
function koppenBorder(cl) {
  const t = cl.monthly_tmean_c?.length === 12 ? Math.min(...cl.monthly_tmean_c) : null;
  if (t == null || !/^D/.test(cl.koppen || '') || t <= -3) return '';
  return `<p class="note">Borderline climate type: the coldest month averages ${t} °C. With the 0 °C boundary used here (Beck et al. 2018) that makes it ${esc(cl.koppen)}; with Köppen's original −3 °C boundary it would be ${esc('C' + cl.koppen.slice(1))}.</p>`;
}

function climateBlock(cl) {
  const x = cl.cross_check;
  const flags = [...(cl.review?.notes || [])];
  return `<h2>Climate (${esc(cl.period || '')})</h2>
    <p class="beginner-only">Growing-season average <b>${cl.gst_c} °C</b>; heat summation (Winkler) <b>${fmt(cl.gdd_winkler)}</b> degree-days;
      about <b>${fmt(cl.rain_annual_mm)} mm</b> of rain a year, ${fmt(cl.rain_gs_mm)} mm of it in the growing season. Climate type: ${koppen(cl.koppen)}.
      ${gstCls(cl.gst_c) ? `In wine terms the growing season is <b>${gstCls(cl.gst_c)}</b> (Winkler ${winkler(cl.gdd_winkler)}).` : ''}</p>
    ${cl.review?.status === 'unvalidated' ? '<p class="note expert-only">These figures come from one gridded climate dataset and are not compared here with weather-station records.</p>' : ''}
    ${koppenBorder(cl)}
    <dl class="expert-only">
      <dt>Growing-season mean</dt><dd>${cl.gst_c} °C (σ ${cl.interannual_sd?.gst_c ?? '—'})${gstCls(cl.gst_c) ? `, ${gstCls(cl.gst_c)} (Jones 2006)` : ''}</dd>
      <dt>Winkler GDD</dt><dd>${fmt(cl.gdd_winkler)} (σ ${fmt(cl.interannual_sd?.gdd_winkler)})${winkler(cl.gdd_winkler) ? `, ${winkler(cl.gdd_winkler)}` : ''}</dd>
      <dt>Huglin index</dt><dd>${fmt(cl.huglin)} (σ ${fmt(cl.interannual_sd?.huglin)})${huglinCls(cl.huglin) ? `, ${huglinCls(cl.huglin)} (Tonietto &amp; Carbonneau 2004)` : ''}</dd>
      <dt>Validation</dt><dd>${esc(({ unvalidated: 'one dataset, not compared with a second', cross_checked_agree: 'cross-checked, datasets agree', disagreement: 'datasets disagree' })[cl.review?.status] || cl.review?.status || '—')}</dd>
      <dt>Rain, annual</dt><dd>${fmt(cl.rain_annual_mm)} mm</dd>
      <dt>Rain, growing season</dt><dd>${fmt(cl.rain_gs_mm)} mm</dd>
      <dt>Köppen</dt><dd>${esc(cl.koppen)} (${esc(KOPPEN[cl.koppen] || '?')})</dd>
      <dt>Dataset</dt><dd>${esc(cl.dataset)}</dd>
      <dt>Weighting</dt><dd>${esc(cl.method?.weighting || '')}</dd>
      ${x ? `<dt>Cross-check</dt><dd>${esc(x.dataset)}: GDD ${fmt(x.gdd_winkler)}, Huglin ${fmt(x.huglin)}, rain ${fmt(x.rain_annual_mm)} mm
        (${x.flags.length ? 'disagrees' : 'agrees'})</dd>` : ''}
    </dl>
    ${flags.map(f => `<p class="flag">${escN(f)}</p>`).join('')}
    <p class="note expert-only">${esc(cl.method?.gdd || '')}. Grid values (1–4 km) do not capture slope microclimates.</p>
    ${srcList(cl.sources.concat(x ? x.sources : []))}`;
}

/** State a facing only when slopes are steep enough to matter (mean above 5°) and one direction clearly leads. */
function aspectWords(v) {
  const sh = Object.entries(v.aspect_shares_pct || {}).sort((a, b) => b[1] - a[1]);
  if (v.slope_mean_deg > 5 && sh.length && sh[0][1] >= 25 && sh[0][1] - (sh[1]?.[1] || 0) >= 8) return `mostly facing ${esc(sh[0][0])}`;
  return v.slope_mean_deg <= 5 ? 'gentle enough that no facing dominates' : 'with no dominant direction';
}
function terrainBlock(st, meta) {
  const v = st.vineyard && st.vineyard.alt_min_m != null ? st.vineyard : null;
  const asp = (s) => Object.entries(s.aspect_shares_pct).sort((a, b) => b[1] - a[1]).slice(0, 3).map(([k, p]) => `${k} ${p}%`).join(', ');
  return `<h2>Topography</h2>
    ${v ? `<p class="beginner-only">Vines grow mostly between <b>${v.alt_p10_m}</b> and <b>${v.alt_p90_m} m</b>, on slopes averaging ${v.slope_mean_deg}°,
      ${aspectWords(v)}.</p>` : ''}
    <dl class="expert-only">
      ${v ? `<dt>Vineyards (OSM)</dt><dd>${v.alt_min_m}–${v.alt_max_m} m, p10–p90 ${v.alt_p10_m}–${v.alt_p90_m}, mean ${v.alt_mean_m} m</dd>
      <dt>Vineyard slope</dt><dd>mean ${v.slope_mean_deg}°, p90 ${v.slope_p90_deg}°</dd>
      <dt>Vineyard aspect</dt><dd>${asp(v)}</dd>
      ${v.osm ? `<dt>Parcels</dt><dd>${fmt(v.osm.features)} OSM polygons (${esc((v.osm.osm_timestamp || '').slice(0, 10))})</dd>` : ''}` : ''}
      <dt>Appellation</dt><dd>${st.alt_min_m}–${st.alt_max_m} m, mean ${st.alt_mean_m} m, slope ${st.slope_mean_deg}°</dd>
      <dt>Terrain model</dt><dd>${esc(meta.dem.product)}, ${meta.grid.res_m} m grid, vertical ×${meta.exaggeration}</dd>
      <dt>Imagery</dt><dd>Sentinel-2 L2A median of ${meta.imagery.n_used} scenes, ${esc(meta.imagery.date_range)}</dd>
    </dl>
    ${v ? '' : `<p class="note">${escN(st.vineyard?.note || 'No vineyard parcel layer for this region.')}</p>`}
    <p class="note expert-only">${esc(v ? v.scope : st.scope)}</p>`;
}

function soilBlock(soil) {
  const s = soil.summary, top = s.wrb_shares.filter(x => x.share_pct >= 1);
  return `<h2>Soil (modelled)</h2>
    <p class="beginner-only">Satellite-and-model soil map: mostly ${top.slice(0, 2).map(x => `<b><abbr title="WRB ${esc(x.class)}">${esc(wrbPlain(x.class))}</abbr></b>`).join(' and ')}.</p>
    <dl class="expert-only">
      <dt>WRB groups</dt><dd>${top.map(x => `${esc(x.class)} ${x.share_pct}%`).join(', ')}</dd>
      ${['clay', 'sand', 'silt', 'phh2o', 'soc'].map(k => s[k]?.mean != null ? `<dt>${esc(s[k].label)}</dt><dd>${s[k].mean} ${esc(s[k].unit)} (p10–p90 ${s[k].p10}–${s[k].p90}), ${esc(s[k].depth)}</dd>` : '').join('')}
    </dl>
    <p class="note">ISRIC SoilGrids is a 250 m machine-learning model. It cannot resolve terraces or the parent rock that defines many crus.</p>`;
}

function memberBlocks(id, meta) {
  const m = meta?.members?.[id];
  if (!meta) return '<p class="note">Not available: the climate, terrain and soil figures are computed from a 3D terrain model, and this area does not have one.</p>';
  if (meta.flat) return `<p class="note">Satellite view: Sentinel-2 L2A, median of ${meta.imagery.n_used} cloud-free growing-season scenes (${esc(meta.imagery.date_range.replace('/', ' to '))}), about ${Math.round(meta.imagery.res_m)} m per pixel, centred on the area's approximate position. There is no official outline for this area, so there is no 3D terrain and no climate, slope or soil statistics.</p>`;
  if (!m || m.note) return `<p class="note">${escN(m?.note || 'No statistics for this appellation in this tile.')}</p>`;
  return climateBlock(m.climate) + terrainBlock(m.elevation_stats, meta) + soilBlock({ summary: m.soil_summary, legend: meta.soil.legend });
}

/** Beginner summary: what the wine is, from the record's own fields only (nothing inferred). */
function glanceBlock(r, c, gn, t, cu, sd) {
  const cl = r.classification, st = r.styles, g = r.grapes, sm = r.sommelier;
  const rows = [];
  rows.push(`<dt>What it is</dt><dd>${esc(tierLabel(cl, r.country))}${c ? ' in ' + esc(c.name) : ''}</dd>`);
  if (st?.colours?.length) rows.push(`<dt>Colour</dt><dd>${st.colours.map(x => esc(COLOUR_WORD[x] || x)).join(', ')}</dd>`);
  if (st?.types?.length) rows.push(`<dt>Wine types</dt><dd>${st.types.map(typeLabel).map(esc).join('; ')}</dd>`);
  if (st?.eu_categories?.length && !cu) rows.push(`<dt>Style</dt><dd>${st.eu_categories.map(x => esc(STYLE_WORD[x] || x)).join(', ')}</dd>`);
  const main = g?.principal?.length ? g.principal : null;
  // The official list of main grapes is not ranked, so where the region's wine body names its main grape, Beginner shows that instead.
  if (main && !cu?.grape) rows.push(`<dt>Main grapes</dt><dd>${main.slice(0, 3).map(x => esc(g.spec_names?.[x] || gn[x]?.[0] || x.replace(/-/g, ' '))).join(', ')}${main.length > 3 ? ` and ${main.length - 3} more (all under Expert)` : ''}</dd>`);
  else if (g?.permitted?.length && g.permitted.length <= 3 && !cu?.grape) rows.push(`<dt>Grapes allowed</dt><dd>${g.permitted.slice(0, 3).map(x => esc(g.spec_names?.[x] || gn[x]?.[0] || x.replace(/-/g, ' '))).join(', ')}</dd>`);
  const sdCol = ['red', 'white', 'rose', 'orange'].filter(k => (sd?.wines || []).some(w => colsOf(w).includes(k)));
  if (!st?.colours?.length && sdCol.length) rows.push(`<dt>Colour <span class="typ">official</span></dt><dd>${sdCol.map(x => esc(COLOUR_WORD[x] || x)).join(', ')} <span class="src">(the wines the official rule book describes)</span></dd>`);
  else if (t && !st?.colours?.length) rows.push(`<dt>Colour <span class="typ">typical</span></dt><dd>${colourWords(t.colours)}</dd>`);
  if (t && !main && !g?.permitted?.length) rows.push(`<dt>Most planted <span class="typ">typical</span></dt><dd>${t.grapes.slice(0, 3).map(x => esc(x.name)).join(', ')}</dd>`);
  const said = rows.join('');
  if (cu && !/<dt>Colour/.test(said)) rows.push(`<dt>Colour <span class="typ">typical</span></dt><dd>${esc(CU_COLOUR[cu.colour] || cu.colour)}</dd>`);
  if (cu?.grape && !/<dt>(Main grapes|Most planted)/.test(said)) rows.push(`<dt>Main grape${/[,;]| and /.test(cu.grape) ? 's' : ''} <span class="typ">typical</span></dt><dd>${esc(cu.grape)}</dd>`);
  return `<h2>At a glance</h2><dl>${rows.join('')}</dl>${sm?.note ? `<h2>Sommelier's note</h2><p>${escN(sm.note.beginner)}</p>` : ''}`;
}
// Phase 4 (17 Dec 2026): Beginner pages never show a "not available" wall. What a page lacks is listed under Expert
// ("what is not shown, and why"); Beginner shows only what a checked source gives.
const BIVB_TEMP = { url: 'https://www.bourgogne-wines.com/tips-and-tastings/choosing-and-serving-wine/serving-wine/what-temperature/serving-temperature-revealing-aromas,3465,17603.html', title: 'Serving temperature, revealing aromas (general guide by wine type)', publisher: 'BIVB (Burgundy wine board), bourgogne-wines.com', accessed: '2026-12-17', tier: 'reliable' };
const BIVB_GLASS = { url: 'https://www.bourgogne-wines.com/tips-and-tastings/choosing-and-serving-wine/serving-wine/what-kind-of-glass/choosing-the-right-wine-glass-for-an-intense-tasting-experience,3464,17602.html', title: 'Choosing the right wine glass (general guide)', publisher: 'BIVB (Burgundy wine board), bourgogne-wines.com', accessed: '2026-12-17', tier: 'reliable' };
const SERVE = {
  sparkling: ['Sparkling', '6–8 °C, in a narrow glass such as a flute, which keeps the bubbles and aromas longer.'],
  white: ['White', '10–12 °C for lively, fruity whites, 12–14 °C for fuller ones, in a glass with a narrower bowl than a red-wine glass.'],
  red: ['Red', '16–17 °C, in a glass with a wide, rounded bowl that closes in at the top; above about 18 °C the alcohol starts to taste hot.'] };
/** Colours of one wine the official text describes: its colour field, else the words of its English name ("Red and rosé"). */
const colsOf = w => w.colour ? [w.colour] : ['red', 'white', 'rose'].filter(k => (k === 'rose' ? /ros[eé]/i : new RegExp(`\\b${k}\\b`, 'i')).test(w.name_en || ''));
const CU_COLOUR = { red: 'Red', white: 'White', sparkling: 'Sparkling (white or rosé)', rose: 'Rosé' };
const SWEET_KINDS = new Set(['fortified', 'dried-grape', 'late-harvest', 'noble-rot', 'sweet']);
/** Beginner extras, each only when a source gives it: the taste (official tasting text), a general serving guide by colour,
 *  a way into similar wines (the grape page lists every area whose rules name the grape) and the official story, folded. */
function beginnerMore(r, sd, cu, t, gn) {
  const out = [], st = r.styles, g = r.grapes;
  if (!cu?.taste && sd?.summary) out.push(`<h2>What it tastes like</h2><p>${esc(sd.summary)}</p>
    <p class="typ-label"><span class="typ">Official</span> Our plain-English summary of the tasting description in the area's official rule book.</p>${srcList([{ ...sd.source, tier: 'official' }])}`);
  if (!cu) {
    const w = sd?.wines || [];
    const still = w.filter(x => !SWEET_KINDS.has(x.kind));
    const kinds = new Set([...(w.length ? still : []).flatMap(x => (x.kind === 'sparkling' || x.kind === 'semi-sparkling') ? ['sparkling'] : colsOf(x)),
      ...(!w.length ? (st?.colours || []) : []),
      ...(!w.length && (st?.eu_categories || []).some(x => /sparkling/i.test(x)) ? ['sparkling'] : [])]);
    const rows = ['sparkling', 'white', 'red'].filter(k => kinds.has(k)).map(k => `<dt>${SERVE[k][0]}</dt><dd>${SERVE[k][1]}</dd>`);
    if (rows.length) out.push(`<h2>Serving it</h2><p class="typ-label"><span class="typ">General guide</span> By wine colour, not specific to this area. Fill the glass to about a third and hold it by the foot.</p>
      <dl>${rows.join('')}</dl>${srcList([BIVB_TEMP, BIVB_GLASS])}`);
  }
  if (!cu?.try?.length) {
    const main = (g?.principal?.length && g.principal.length <= 3) ? g.principal : null;
    const pick = main ? main.map(x => [x, g.spec_names?.[x] || gn[x]?.[0] || x.replace(/-/g, ' ')]) : t?.grapes?.[0]?.id ? [[t.grapes[0].id, t.grapes[0].name]] : [];
    if (pick.length) out.push(`<h2>If you like this</h2><p>See every area whose rules name ${main ? (main.length > 1 ? 'its main grapes' : 'its main grape') : 'the grape most planted here'}:
      ${pick.map(([id, n]) => `<a class="link" href="#/g/${esc(id)}">${esc(n)}</a>`).join(', ')}.</p>
      <p class="note">${main ? 'Main grape as named in the official rule book.' : '<span class="typ">Typical</span> Most planted grape, from official planting statistics.'} Areas are listed on the grape's page; no taste ranking is implied.</p>`);
  }
  const link = r.official_texts?.link;
  if (!cu?.area && !r.history && link) out.push(`<details class="fold"><summary>The place and its story (official text)</summary>${officialText(link)}</details>`);
  return out.join('');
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

function grapeBlock(r, gn = {}) {
  const g = r.grapes, st = r.styles;
  const why = r.gaps?.items?.find(x => x.what === 'Grape varieties')?.why;
  if (!g && !st) return `<h2>Grapes, styles and rules</h2>${why ? `<p class="note">${esc(why)}</p>` : NO_GRAPES}`;
  const gname = x => g.spec_names?.[x] || gn[x]?.[0] || x.replace(/-\d+$/, '').replace(/-/g, ' ');
  return `${g ? `<h2>${g.permitted?.length ? `Permitted grapes (${g.permitted.length})` : g.principal?.length ? 'Main grapes' : 'Grapes'}</h2>` : ''}
    ${!g?.permitted?.length && g?.principal?.length ? `<p>${g.principal.map(x => `<a class="link" href="#/g/${esc(x)}">${esc(gname(x))}</a>`).join(', ')}</p>` : ''}
    ${g?.permitted?.length ? `<p>${g.permitted.map(x => [x, g.spec_names?.[x] || gn[x]?.[0] || x.replace(/-\d+$/, '').replace(/-/g, ' '), gn[x]?.[0]])
      .sort((a, b) => a[1].localeCompare(b[1]))
      .map(([x, n, intl]) => `<a class="link" href="#/g/${esc(x)}">${esc(n)}</a>${intl && !sameName(intl, n) ? ` <span class="src">(${esc(intl)})</span>` : ''}${g.named_as?.[x] && !sameName(g.named_as[x], n) ? ` <span class="src">(named in the rules as ${esc(g.named_as[x])})</span>` : ''}`).join(', ')}</p>
      ${g.spec_names ? '<p class="note">Names as written in the product specification; the international variety name follows in brackets where it differs.</p>' : ''}` : ''}
    ${grapeRoles(g)}
    ${g?.proportion_rules?.lang === 'it' ? `<details class="expert-only"><summary>Grape rules, in the disciplinare's Italian (article 2)</summary><p class="note">${esc(g.proportion_rules.text)}</p></details>` : ''}
    ${g?.note && !g?.roles ? `<p class="note">${g.permitted?.length === 1 && /leaves its list of main grapes empty/.test(g.note)
      ? 'The only variety the product specification permits.' : escN(g.note)}</p>` : ''}
    ${keyRules(r)}
    ${srcList((g?.sources || []).concat(st?.sources || [], g?.roles_source ? [g.roles_source] : [], st?.rules?.yields_source ? [st.rules.yields_source] : [],
      st?.rules?.irrigation_source && st.rules.irrigation_source !== st?.rules?.yields_source ? [st.rules.irrigation_source] : []))}`;
}
const wineLabel = (en, fr) => en ? en.charAt(0).toUpperCase() + en.slice(1) : `“${fr}” (as written in the cahier)`;
// principal / complementary / accessory varieties per wine, from the cahier des charges (fr_cahier_rules.py; review E3)
function grapeRoles(g) {
  if (!g?.roles?.length) return '';
  const names = l => l.map(x => x.id ? `<a class="link" href="#/g/${esc(x.id)}">${esc(x.name)}</a>` : esc(x.name)).join(', ');
  const ROLE = [['principal', 'principal'], ['complementary', 'complementary'], ['accessory', 'accessory (minor share)'], ['other', 'permitted']];
  return `<h3>Grape roles</h3><ul class="list">${g.roles.map(x => `<li><b>${esc(wineLabel(x.wine_en, x.wine))}</b>: ${ROLE.filter(([k]) => x[k]?.length)
    .map(([k, lab]) => `${lab} ${names(x[k])}`).join('; ')}</li>`).join('')}</ul>
    ${g.roles_not_in_version?.length ? `<p class="note">Also permitted (role not read from this cahier): ${g.roles_not_in_version.map(id => `<a class="link" href="#/g/${esc(id)}">${esc(g.spec_names?.[id] || id.replace(/-\d+$/, '').replace(/-/g, ' '))}</a>`).join(', ')}.</p>` : ''}
    <p class="note">As the cahier des charges${g.roles_version ? ` homologated on ${esc(g.roles_version)}` : ''} lists them; later amendments may differ. Accessory varieties may only make up a minor share of the vineyard or blend.</p>
    ${g.proportion_rules && g.proportion_rules.lang !== 'it' ? `<p class="note expert-only">Proportion rules, in the cahier's French: ${esc(g.proportion_rules.text)}</p>` : ''}`;
}
function yieldRows(ru) {
  return `<dt>Yield</dt><dd>${ru.yields.map(y => `${esc(wineLabel(y.wine_en, y.wine))}: ${y.base_hl_ha} hl/ha${y.ceiling_hl_ha !== y.base_hl_ha ? `, ceiling ${y.ceiling_hl_ha}` : ' (no higher ceiling)'}`).join('; ')}
    <span class="src">Base yield (rendement) and ceiling (rendement butoir) from the cahier des charges${ru.yields_source?.note ? '. ' + escN(ru.yields_source.note) : ''}</span></dd>`;
}

function keyRules(r) {
  const st = r.styles, ru = st?.rules || {};
  const rows = `${st?.eu_categories?.length ? `<dt>EU categories</dt><dd>${st.eu_categories.map(esc).join(', ')}</dd>` : ''}
      ${ru.yields?.length ? yieldRows(ru) : ru.max_yield_hl_ha != null ? `<dt>Maximum yield</dt><dd>${ru.max_yield_hl_ha} hl/ha${ru.max_yield_kg_ha ? ` (${ru.max_yield_kg_ha} kg/ha)` : ''}${ru.note ? '' : ' <span class="src">highest limit in the specification; a colour or wine type may have a lower one</span>'}</dd>`
        : ru.max_yield_kg_ha != null ? `<dt>Maximum yield</dt><dd>${ru.max_yield_kg_ha.toLocaleString('en')} kg of grapes/ha</dd>` : ''}
      ${ru.min_planting_density_vines_ha != null ? `<dt>Minimum density</dt><dd>${ru.min_planting_density_vines_ha} vines/ha</dd>` : ''}
      ${ru.max_yield_by_variety?.length ? `<dt>Maximum yield</dt><dd>${ru.max_yield_by_variety.map(v => `${esc(v.variety)} ${v.kg_ha.toLocaleString('en')} kg/ha`).join('; ')}</dd>` : ''}
      ${ru.max_wine_l_per_t != null ? `<dt>Maximum wine</dt><dd>${ru.max_wine_l_per_t} litres per tonne of grapes</dd>` : ''}
      ${ru.max_wine_l_per_ha != null ? `<dt>Maximum wine</dt><dd>${ru.max_wine_l_per_ha.toLocaleString('en')} litres per hectare</dd>` : ''}
      ${st?.types?.some(t => t.sugar) ? `<dt>Sugar in the wine</dt><dd>${st.types.filter(t => t.sugar).map(t => `${esc(typeLabel(t))}: ${esc(t.sugar)}`).join('; ')}</dd>` : ''}
      ${typeof ru.min_alcohol === 'string' ? `<dt>Minimum alcohol</dt><dd>${esc(ru.min_alcohol)}</dd>` : ''}
      ${ru.method ? `<dt>Winemaking</dt><dd>${esc(ru.method)}</dd>` : ''}
      ${ru.irrigation ? `<dt>Irrigation</dt><dd>${esc(irrigationText(ru.irrigation, r.country))}</dd>` : ''}`;
  return rows.trim() ? `<h2>Key rules</h2><dl>${rows}</dl>` : '';
}

function contentBlocks(r, opt = {}) {
  const out = [];
  const off = opt.official !== false, somm = opt.somm !== false;
  const lite = !!opt.lite; // Beginner: no soil, climate or terrain tables (Expert has them)
  const so = lite ? null : r.soil, cl = lite ? null : r.climate, tp = lite ? null : r.topography, hi = r.history, hl = r.highlights, sm = lite ? null : r.sommelier, ru = lite ? null : r.styles?.rules; // Beginner: the story (history, highlights) only
  const ot = r.official_texts;
  if (off && ot?.wine) out.push(`<h2>The wine (official description)</h2>${officialText(ot.wine)}`);
  if (off && ot?.link) out.push(`<h2>Link to the place: history and land (official)</h2>${officialText(ot.link)}`);
  if (off && ot?.boundary) out.push(`<h2>Official boundary${r.classification?.register_id ? ` (${esc(r.classification.register_id)})` : ''}</h2>
    <details class="fold"><summary>Read the legal boundary description</summary>${officialText(ot.boundary)}</details>`);
  if (opt.only) return out.join('');
  if (somm && sm?.note) out.push(`<h2>Sommelier's note</h2><p class="beginner-only">${escN(sm.note.beginner)}</p><p class="expert-only">${escN(sm.note.expert)}</p>`);
  if (so?.main) out.push(`<h2>Soils and geology</h2><ul class="list">${[...so.main, ...(so.secondary || [])].map(u =>
      `<li><b>${esc(u.plain)}</b>${u.geological_age ? ` · ${esc(u.geological_age)}` : ''}${u.origin ? `<span class="expert-only">${esc(u.origin)}</span>` : ''}</li>`).join('')}</ul>
      ${so.drainage_note ? `<p class="note">${escN(so.drainage_note)}</p>` : ''}${srcList(so.sources)}`);
  if (cl?.official_reference) {
    const o = cl.official_reference;
    out.push(`<h2>Climate (official description)</h2><dl>
      ${o.type ? `<dt>Type</dt><dd>${esc(o.type)}</dd>` : ''}
      ${o.growing_season_mean_c != null ? `<dt>Growing-season mean</dt><dd>${o.growing_season_mean_c} °C</dd>` : ''}
      ${o.annual_mean_c != null ? `<dt>Annual mean</dt><dd>${o.annual_mean_c} °C</dd>` : ''}
      ${o.annual_mean_c_range ? `<dt>Annual mean</dt><dd>${o.annual_mean_c_range.join('–')} °C</dd>` : ''}
      ${o.rain_annual_mm != null ? `<dt>Rain</dt><dd>${o.rain_annual_mm} mm</dd>` : ''}
      ${o.rain_annual_mm_range ? `<dt>Rain</dt><dd>${o.rain_annual_mm_range.join('–')} mm (${escN(o.rain_note || '')})</dd>` : ''}
      ${o.gdd_by_site ? `<dt>Degree-days</dt><dd>${Object.entries(o.gdd_by_site).map(([k, v]) => `${esc(k)} ${v}`).join(', ')}</dd>` : ''}</dl>
      ${o.note ? `<p class="note">${escN(o.note)}</p>` : ''}${o.gdd_note ? `<p class="note">${escN(o.gdd_note)}</p>` : ''}
      ${cl.influences?.length ? `<p>Influences: ${cl.influences.map(esc).join('; ')}</p>` : ''}
      ${cl.review_note ? `<p class="flag expert-only">${escN(cl.review_note)}</p>` : ''}${srcList(cl.sources)}`);
  }
  if (tp && (tp.alt_min_m != null || tp.terracing || tp.units)) out.push(`<h2>Topography (official description)</h2>
      ${tp.alt_min_m != null ? `<p>Vineyards at ${tp.alt_min_m}–${tp.alt_max_m} m${tp.alt_mean_m ? `, average ${tp.alt_mean_m} m` : ''}.</p>` : ''}
      ${tp.aspect_note ? `<p>${escN(tp.aspect_note)}</p>` : ''}${tp.note ? `<p>${escN(tp.note)}</p>` : ''}
      ${tp.units ? `<p class="expert-only">Landscape units: ${tp.units.map(esc).join('; ')}</p>` : ''}
      ${tp.terracing ? `<ul class="list">${tp.terracing.map(x => `<li><b>${esc(x.name)}</b>: ${escN(x.note)}</li>`).join('')}</ul>` : ''}
      ${tp.named_areas ? `<p class="expert-only">Named areas: ${tp.named_areas.map(esc).join(', ')}. ${escN(tp.named_areas_note || '')}</p>` : ''}${srcList(tp.sources)}`);
  if (ru && (ru.must_weight || ru.ageing || ru.enrichment || ru.note)) out.push(`<h2>Rules in detail</h2>
      ${ru.must_weight ? `<dl>${ru.must_weight.map(m => `<dt>${esc(m.term)}</dt><dd>≥ ${m.value}${m.unit === 'Oechsle' || m.unit === 'KMW' || m.unit === 'Baume' ? '° ' : ' '}${esc(m.unit)}</dd>`).join('')}</dl>` : ''}
      ${ru.ageing ? `<dl>${ru.ageing.map(m => `<dt>${esc(m.term)}</dt><dd>${esc(m.rule)}</dd>`).join('')}</dl>` : ''}
      ${[['enrichment', 'Enrichment'], ['sweetening', 'Sweetening'], ['prohibited_for_praedikat', 'Not allowed for Prädikatswein'],
         ['blending', 'Blending'], ['min_alcohol_detail', 'Minimum alcohol'], ['harvest', 'Harvest'],
         ['varieties_note', 'Variety list changes'], ['single_vineyard', 'Single-vineyard wines'], ['vineyard_practice', 'Vineyard rules'], ['note', 'Note']].filter(([k]) => ru[k])
         .map(([k, lbl]) => `<p class="expert-only"><b>${lbl}:</b> ${esc(ru[k])}</p>`).join('')}`);
  if (sm?.label_terms?.length) out.push(`<h2>Label decoder</h2><dl>${sm.label_terms.map(t => `<dt lang="${esc(t.lang || '')}">${esc(t.term)}</dt><dd>${t.en && t.en.toLowerCase() !== t.term.toLowerCase() ? esc(t.en) + ': ' : ''}${esc(t.meaning)}</dd>`).join('')}</dl>`);
  if (sm?.tasting) {
    const t = sm.tasting, nose = [...(t.nose?.primary || []), ...(t.nose?.tertiary || [])];
    out.push(`<h2>Typical wine (official description)</h2>${nose.length ? `<p>${nose.map(esc).join('; ')}.</p>` : ''}${t.quality_readiness ? `<p>${esc(t.quality_readiness)}</p>` : ''}`);
  }
  if (sm?.service && (sm.service.windows?.length || sm.service.temp_c || sm.service.glass || sm.service.decant_minutes != null)) {
    const sv = sm.service, TIER = { entry: 'Entry level', village_regional: 'Village / regional', premier_grand_top: 'Premier, grand cru or top' };
    out.push(`<h2>Service (official specification)</h2><dl>${sv.temp_c ? `<dt>Serving temperature</dt><dd>${sv.temp_c[0]}–${sv.temp_c[1]} °C</dd>` : ''}
      ${sv.glass ? `<dt>Glass</dt><dd>${esc(sv.glass)}</dd>` : ''}${sv.decant_minutes != null ? `<dt>Decant</dt><dd>${sv.decant_minutes} min</dd>` : ''}
      ${(sv.windows || []).map(w => `<dt>Drinking window: ${esc(TIER[w.tier] || w.tier)}</dt><dd>${/^[\d\s–-]+$/.test(w.years) ? esc(w.years) + ' years' : esc(w.years)}</dd>`).join('')}</dl>`);
  }
  if (sm?.winemaking?.length) out.push(`<h2>Winemaking</h2><ul class="list">${sm.winemaking.map(w => `<li><b>${esc(w.method)}</b>: ${escN(w.note)}</li>`).join('')}</ul>`);
  if (sm) out.push(srcList(sm.sources));
  if (hi) out.push(`<h2>History</h2><p>${esc(hi.text)}</p>${hi.key_dates ? `<ul class="list">${hi.key_dates.map(k => `<li><b>${k.year}</b> ${esc(k.event)}</li>`).join('')}</ul>` : ''}
      ${hi.expert_note ? `<p class="note expert-only">${escN(hi.expert_note)}</p>` : ''}${srcList(hi.sources)}`);
  if (hl) out.push(`<h2>Highlights</h2><p>${(hl.styles || []).map(esc).join('; ')}</p>${hl.note ? `<p class="note">${escN(hl.note)}</p>` : ''}`);
  if (!out.length) return lite || (opt.official === false && (ot?.wine || ot?.link)) ? '' : `<h2>The wine and the place</h2>${NO_TEXT}`;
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
const SKIN_DOT = { red: 'var(--wine-red, #8e2b3a)', white: 'var(--wine-white, #d9c77a)', pink: 'var(--wine-pink, #d58a9a)' };
/** "Mostly red (78%); white 22%" from the planted colour split. */
function colourWords(cs) {
  const e = Object.entries(cs).filter(([, v]) => v >= 1);
  if (!e.length) return '';
  const [k0, v0] = e[0];
  const lead = v0 >= 60 ? `Mostly ${(SKIN[k0] || k0).toLowerCase()} grapes (${fmt(Math.round(v0))}%)` : `${SKIN[k0] || k0} grapes ${fmt(Math.round(v0))}%`;
  return esc([lead, ...e.slice(1).map(([k, v]) => `${(SKIN[k] || k).toLowerCase()} ${fmt(Math.round(v))}%`)].join('; '));
}
function typicalBlock(t) {
  if (!t) return '';
  const bar = `<div class="cbar" role="img" aria-label="${esc(Object.entries(t.colours).map(([k, v]) => `${SKIN[k] || k} grapes ${Math.round(v)} percent`).join(', '))}">${
    Object.entries(t.colours).map(([k, v]) => `<i style="width:${v}%;background:${SKIN_DOT[k] || '#999'}"></i>`).join('')}</div>`;
  const rows = t.grapes.map(x => `<li><span class="gname">${x.id ? `<a class="link" href="#/g/${esc(x.id)}">${esc(x.name)}</a>` : esc(x.name)}</span>
      <span class="gbar" aria-hidden="true"><i style="width:${Math.min(100, x.pct)}%"></i></span><span class="gpct">${x.pct < 10 ? x.pct.toFixed(1) : Math.round(x.pct)}%</span></li>`).join('');
  return `<h2>Typical grapes: what is planted</h2>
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
  return [...g].map(([k, xs]) => `${esc(k)}: ${xs.map(x => `<a href="${esc(x.url)}" target="_blank" rel="noopener">${esc(x.title.replace(/^“|”, pronunciation$/g, '').replace(/ \(.*\)$/, ''))}</a>`).join(', ')}`).join(' · ');
};
/** One row: the text, or "Not available" with the reason; every row names its source. */
function cuRow(label, v, extraSrc, ex = false) { // ex: Expert-only detail (Beginner keeps taste, serving, food, how to say it)
  if (!v) return '';
  if (ex && !v.na) return cuRow(label, v, extraSrc).replace(/<dt>/, '<dt class="expert-only">').replace(/<dd>/, '<dd class="expert-only">');
  if (v.na) return `<dt class="expert-only">${label}</dt><dd class="na expert-only">${esc(v.na)}${extraSrc ? `<span class="cu-src">Source: ${srcMini(extraSrc)}</span>` : ''}</dd>`;
  return `<dt>${label}</dt><dd>${esc(v.text)}${v.general ? ' <span class="typ">general guide</span>' : ''}<span class="cu-src">Source: ${srcMini(v.src)}</span></dd>`;
}
async function curatedBlock(cu, gn = {}) {
  if (!cu) return '';
  const rs = await regions(), by = new Map(rs.map(x => [x.id, x]));
  const say = cu.say.filter(x => !x.na).map(x => `<b>${esc(x.text)}</b> “${esc(x.easy)}” <span class="ipa">${esc(x.ipa)}</span><span class="cu-src">Source: ${srcMini(x.src)}</span>`).join('<br>');
  const all = [], seen = new Set();
  const walk = o => { if (Array.isArray(o)) o.forEach(walk); else if (o && typeof o === 'object') { if (o.url && o.publisher) { if (!seen.has(o.url)) { seen.add(o.url); all.push(o); } } else Object.values(o).forEach(walk); } };
  walk(cu);
  const tiers = cu.producers?.tiers || [];
  const legal = cu.kind === 'legal';
  // the grape page link, the same on every page (review: Santorini's suggestions had no Assyrtiko link)
  const gIds = (cu.grape || '').split(/[,;()]| and /).map(x => x.trim().toLowerCase()).filter(Boolean)
    .map(n => n === 'meunier' ? 'pinot-meunier' : Object.keys(gn).find(id => (gn[id]?.[0] || '').toLowerCase() === n)).filter(Boolean);
  return `<section class="curated"><h2>${legal ? 'What its rules say' : 'How it is usually enjoyed'}: ${esc(cu.wine)}</h2>
    ${legal ? `<p class="typ-label"><span class="typ">Official rules</span> Read from the area's own rule book; the serving guide is general.</p>`
      : `<p class="typ-label"><span class="typ">Typical, not a rule</span> What the region's wine bodies and other named sources say is usual. Producers and vintages vary; the law is in the official sections.</p>`}
    <dl class="cu">
      ${say ? `<dt>Say it</dt><dd>${say}</dd>` : ''}
      ${cuRow('Taste', cu.taste)}${cuRow('Style', cu.style, null, !legal)}${cuRow('Oak', cu.oak, null, true)}${cuRow('Grapes grown', cu.grapes, null, true)}${cuRow('Levels', cu.levels, null, true)}
      ${cuRow('The area', cu.area, null, true)}${cuRow('Old vines', cu.oldvines, null, true)}
      ${cuRow('Serve at', cu.temp)}${cuRow('Glass', cu.glass)}${cuRow('Decanting', cu.decant, null, true)}${cuRow('Keeps for', cu.age, cu.age_src, true)}
      ${cuRow('With food', cu.food)}
    </dl>
    ${cu.try?.length ? `<h3>If you like this, try</h3><ul class="list">${cu.try.map(t => `<li>${by.get(t.id) ? regionButton(by.get(t.id)) : esc(t.id)}<span class="src">${esc(t.why)}</span></li>`).join('')}</ul>
      <p class="note">Suggested only where the rules of both wines name the same grape or style.</p>` : ''}
    ${gIds.length ? `<p>See every area whose rules name ${gIds.map(id => `<a class="link" href="#/g/${esc(id)}">${esc(gn[id][0])}</a>`).join(', ')}.</p>` : ''}
    <div class="expert-only"><h3>Producers by tier</h3>
    ${tiers.length ? `<ul class="list tiers">${tiers.map(t => `<li><span class="typ">${esc(t.tier)}</span> <b>${esc(t.name)}</b><br><span class="src">${esc(t.why)} Source: ${srcMini(t.src)}</span></li>`).join('')}</ul>` : ''}
    ${cu.producers?.note ? `<p class="note">${esc(cu.producers.note)}</p>` : ''}
    </div><details class="fold"><summary>All sources for this guidance (${all.length})</summary>${srcList(all)}<p class="note">Checked ${esc(cu.checked)}. Summaries are in our own words; figures marked “our division” or “our weighting” are worked out from the published totals.</p></details>
  </section>`;
}

// ---- Wines and producers (13 Dec 2026, owner request): one small file per region, data/wines/<id>.json, fetched only
// when that region's page opens; data/web/wines.json lists which regions have one. Built by pipeline/src/build_wines.py.
let winesIndexP = null;
const winesIndex = () => (winesIndexP ||= getJSON('data/web/wines.json').catch(() => ({})));
async function wineData(id) {
  const ix = await winesIndex();
  return ix[id] ? getJSON(`data/wines/${id}.json`).catch(() => null) : null;
}
const KIND_WORD = { still: 'Still', sparkling: 'Sparkling', 'semi-sparkling': 'Semi-sparkling', fortified: 'Fortified', sweet: 'Sweet',
  'dried-grape': 'From dried grapes', 'late-harvest': 'Late harvest', 'noble-rot': 'Botrytis (noble rot)', flor: 'Aged under flor', oxidative: 'Oxidative ageing' };
function styleLine(x, gn) {
  const tags = [x.colour && (COLOUR_WORD[x.colour] || x.colour) + (x.colour_basis === 'grapes' ? ' (the rules name only white grapes)' : ''), ...(x.kinds || []).map(k => KIND_WORD[k] || k)].filter(Boolean);
  const grapes = x.grapes?.length ? x.grapes.map(gr => gr.id ? `<a class="link" href="#/g/${esc(gr.id)}">${esc(gr.name)}</a>` : esc(gr.name)).join(', ') : '';
  return `<li><b>${esc(x.name)}</b>${x.name_en ? ` <span class="src">(${esc(x.name_en)})</span>` : ''}${tags.length ? ` · ${tags.map(esc).join(', ')}` : ''}
    ${x.grapes_rule ? `<br><span class="wine-grapes">${esc(x.grapes_rule)}</span>` : grapes ? `<br><span class="wine-grapes">${grapes}</span>` : ''}
    ${plainNote(x.note) ? `<br><span class="src">${escN(x.note)}</span>` : ''}</li>`;
}
function producerCard(p) {
  const host = p.website ? (() => { try { return new URL(p.website).hostname.replace(/^www\./, ''); } catch { return null; } })() : null;
  const ph = p.photo;
  const pic = ph ? `<img src="${esc(ph.src)}" width="${ph.w || 120}" height="${ph.h || 90}" loading="lazy" decoding="async" referrerpolicy="no-referrer"
      alt="${esc(ph.alt || 'Photo of ' + p.name)}" onerror="this.closest('.prod-pic').hidden=true">` : '';
  return `<li class="producer">${ph ? `<figure class="prod-pic">${pic}<figcaption>${ph.author ? `${esc(ph.author)} · ` : ''}
        ${ph.licence_url ? `<a href="${esc(ph.licence_url)}" rel="license noopener" target="_blank">${esc(ph.licence)}</a>` : esc(ph.licence)} ·
        <a href="${esc(ph.source_url)}" target="_blank" rel="noopener">Wikimedia Commons</a></figcaption></figure>` : ''}
    <b>${esc(p.name)}</b>${host ? ` · <a class="prod-site" href="${esc(p.website)}" target="_blank" rel="noopener">${esc(host)}</a>` : ''}
    ${p.source ? `<br><span class="src">Listed by <a href="${esc(p.source.url)}" target="_blank" rel="noopener">${esc(p.source.publisher || p.source.title)}</a>${p.source.accessed ? `, checked ${esc(p.source.accessed)}` : ''}</span>` : ''}</li>`;
}
function winesBlock(w, gn, r, t) {
  if (!w) return `<h2>Wines and producers</h2><p class="note">Not available: ${t ? 'the rules for this area do not define wine styles, and the atlas has no official or reviewed source naming its producers. What is planted is shown under Typical grapes.' : 'the atlas has no official or reviewed source describing the wine styles and producers of this area.'}</p>`;
  const st = w.styles, pr = w.producers;
  const out = [];
  if (st?.list?.length) {
    out.push(`<h2>Wines of this appellation</h2><ul class="list wines">${st.list.map(x => styleLine(x, gn)).join('')}</ul>
      ${st.main_grapes?.length && !r?.grapes?.principal?.length ? `<p><b>${/leaves its list of main grapes empty/.test(r?.grapes?.note || '') ? 'Grapes named for these wines' : 'Main grapes'}:</b> ${st.main_grapes.map(gr => gr.id ? `<a class="link" href="#/g/${esc(gr.id)}">${esc(gr.name)}</a>` : esc(gr.name)).join(', ')}</p>` : ''}
      ${st.note ? `<p class="note">${escN(st.note)}</p>` : ''}${srcList(st.sources)}`);
  } else if (st?.note) out.push(`<h2>Wines of this appellation</h2><p class="note">${escN(st.note)}${t ? ' What is planted is shown under Typical grapes.' : ''}</p>${srcList(st.sources)}`);
  if (pr?.list?.length) {
    out.push(`<h2>Producers to know (${pr.list.length})</h2><ul class="list producers">${pr.list.map(producerCard).join('')}</ul>
      <p class="note">${escN(pr.selection_note || 'Our pick of well-known producers here; each one is named on the official source shown under it.')}</p>
      ${pr.note ? `<p class="note">${escN(pr.note)}</p>` : ''}`);
  } else if (pr?.note) out.push(`<h2>Producers to know</h2><p class="note">${escN(pr.note)}</p>`);
  return out.join('');
}

// French wine basins (bassins viticoles), annex of Décret n° 2008-1359; codes from data/derived/fr_basins.json
const FR_BASINS = {
  'alsace-est': 'Alsace Est', 'aquitaine': 'Aquitaine', 'bourgogne-beaujolais-savoie-jura': 'Bourgogne – Beaujolais – Savoie – Jura',
  'champagne': 'Champagne', 'charentes-cognac': 'Charentes – Cognac', 'corse': 'Corse', 'languedoc-roussillon': 'Languedoc-Roussillon',
  'sud-ouest': 'Sud-Ouest', 'val-de-loire-centre': 'Val de Loire – Centre', 'vallee-du-rhone-provence': 'Vallée du Rhône – Provence',
};

export async function regionSheet(id, meta) {
  const r0 = id.startsWith('fr-') ? 'FR' : '';
  const [r, rs, cs, gn, w, sd, vb, bk, t, cu] = await Promise.all([getJSON(`data/regions/${id}.json`), regions(), countries(), grapeNames(), wineData(id), sommData(id), vintageBlock(id).catch(() => ''), r0 === 'FR' ? banks() : null, typicalData(id), curatedData(id)]);
  const cb = await curatedBlock(cu, gn);
  const wb = winesBlock(w, gn, r, t), tb = typicalBlock(t);  // main grapes from the region record take precedence (shown in the glance block)
  const c = cs.find(x => x.iso === r.country);
  const cl = r.classification;
  const name = nname(r.name);
  const kids = rs.filter(x => x.parent === id), parent = r.parent ? rs.find(x => x.id === r.parent) : null;
  // geographic nesting of official areas (not a legal parent): the broader appellation this one lies in, and those inside it
  const me = rs.find(x => x.id === id), inside = me?.in ? rs.find(x => x.id === me.in) : null, inner = rs.filter(x => x.in === id);
  const loc = r.location || {};
  return `<h1>${esc(name)}</h1>
    <p class="sub">${r.name.translit && localAlt(r.name.local, r.country) ? esc(r.name.local) + " · " : r.name.en && !sameName(r.name.en, name) ? esc(r.name.en) + ' · ' : ''}${esc(levelLabel(cl, r.country))} · <a class="link" href="#/c/${esc(r.country)}">${esc(c?.name || r.country)}</a>
      ${r.name.alt?.length ? '<br>Also: ' + r.name.alt.map(esc).join(', ') : ''}</p>
    <div class="tags">${cl.register_id ? `<span class="tag expert-only">${esc(cl.register_id)}</span>` : ''}<span class="tag expert-only">${esc(statusLabel(cl.status))}</span>
      ${cl.eu_protection_date ? `<span class="tag expert-only">EU protection ${esc(cl.eu_protection_date)}</span>` : ''}
      ${bk?.areas[id]?.bank ? `<span class="tag bank">${esc(bk.zones[bk.areas[id].bank].name)}</span>` : ''}
      ${loc.boundary_source_tier === 'approx' && !loc.boundary_file ? '<span class="tag warn expert-only">approximate position: no official boundary</span>' : loc.boundary_source_tier ? `<span class="tag expert-only ${loc.boundary_source_tier === 'official' ? '' : 'warn'}">boundary: ${esc(loc.boundary_source_tier.replace('_', ' '))}</span>` : '<span class="tag warn expert-only">no official boundary</span>'}</div>
    ${r.political_note ? `<p class="note">${escN(r.political_note)}</p>` : ''}
    ${cl.status === 'unregulated' && cl.status_note ? `<p class="note">${escN(cl.status_note)}</p>` : ''}
    ${loc.boundary_note ? `<p class="note expert-only">${escN(loc.boundary_note)}</p>` : ''}
    ${loc.boundary_warning ? `<p class="flag expert-only">${esc(loc.boundary_warning)}</p>` : ''}
    ${parent ? `<p>Part of ${regionButton(parent)}</p>` : ''}
    <div class="expert-only">
    ${kids.length > 6 ? `<details class="fold"><summary>${kidsTitle(kids)} (${kids.length})</summary>${kidsNote(kids, r)}${kids.map(k => regionButton(k)).join('')}</details>`
      : kids.length ? `<h2>${kidsTitle(kids)}</h2>${kidsNote(kids, r)}${kids.map(k => regionButton(k)).join('')}` : ''}
    ${me?.bs?.length ? `<p>Wine basin: ${me.bs.map(b => esc(FR_BASINS[b] || b)).join(' and ')}</p><p class="note expert-only">Under the annex of Décret n° 2008-1359 (Journal officiel, 20 December 2008), placed from the départements and cantons the area covers.</p>` : ''}
    ${bankBlock(id, bk, rs)}
    ${inside ? `<p>Lies within the official area of ${regionButton(inside)}</p>` : ''}
    ${inner.length > 6 ? `<details class="fold"><summary>Appellations within this area (${inner.length})</summary>${inner.map(k => regionButton(k)).join('')}
      <p class="note">Found by comparing the officially delimited areas; each is a separate appellation, not a legal sub-region.</p></details>`
      : inner.length ? `<h2>Appellations within this area (${inner.length})</h2>${inner.map(k => regionButton(k)).join('')}
      <p class="note">Found by comparing the officially delimited areas; each is a separate appellation, not a legal sub-region.</p>` : ''}
    ${cl.climats?.length ? `<h2>Premier cru climats (${cl.climats.length})</h2><p>${cl.climats.map(x => x.region ? `<a class="link" href="#/r/${esc(x.region)}">${esc(x.name)}</a>` : esc(x.name)).join(', ')}</p>
      <p class="note">Linked names have their own page with INAO's parcel boundary; the others are named in INAO's register but have no separate boundary in the atlas.</p>${srcList(cl.climats_sources)}` : ''}
    ${cl.tier_note ? `<p class="note expert-only">${escN(cl.tier_note)}</p>${cl.national_tier_source ? `<div class="expert-only">${srcList([cl.national_tier_source])}</div>` : ''}` : ''}
    ${cl.label_term ? `<p class="note">${escN(cl.label_term.note)}</p><div class="expert-only">${srcList(cl.label_term.sources)}</div>` : ''}
    ${cl.name_check ? `<p class="note expert-only">${esc(cl.name_check)}</p>${srcList([cl.name_check_source])}` : ''}
    </div>
    <div class="beginner-only">
      ${glanceBlock(r, c, gn, t, cu, sd)}
      ${cb}
      ${beginnerMore(r, sd, cu, t, gn)}
      ${tb}
      ${contentBlocks(r, { official: false, somm: false, lite: true })}
      <p class="note">Producers, vintages, soil, climate and the legal texts are under Expert (top of this panel).</p>
    </div>
    <div class="expert-only">
      ${memberBlocks(id, meta)}
      ${cb}
      ${tb}
      ${wb}
      ${grapeBlock(r, gn)}
      ${sommBlock(sd, r, gn)}
      ${vb}
      ${contentBlocks(r)}
    </div>
    <div class="expert-only"><h2>Identity sources</h2>${srcList(r.identity_sources)}${meta ? srcList(meta.sources) : ''}</div>
    <details class="fold beginner-only"><summary>Sources for this page</summary>${srcList(r.identity_sources)}</details>
    ${cl.year_created?.value != null ? `<p class="note">Established: ${cl.year_created.value}.${cl.year_created?.note ? ' ' + escN(cl.year_created.note) : ''}</p>` : ''}
    ${gapsBlock(r.gaps)}`;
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
const titleCase = n => /[a-z]/.test(n) ? n : n.toLowerCase().replace(/(^|[\s\-'’(.])(\p{L})/gu, (m, a, b) => a + b.toUpperCase());

const SKIN_WORD = { blanc: 'white (blanc)', noir: 'black (noir)', rouge: 'red (rouge)', rose: 'pink (rose)', gris: 'grey (gris)' };
function grapePic(p, name, colour, search) {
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
      loading="lazy" decoding="async" referrerpolicy="no-referrer" onerror="this.closest('figure').hidden=true"
      alt="${esc(what)} of ${esc(name)} grapes">
    <figcaption>${p.via?.startsWith('JKI') ? 'Reference photo (JKI grapevine collection)' : p.via?.startsWith('Viala') ? 'Plate from Viala &amp; Vermorel, <i>Ampélographie</i>' : what}: ${esc(p.title)}${p.author ? ` · ${esc(p.author)}` : ''} · ${lic} ·
      <a href="${esc(p.source_url)}" target="_blank" rel="noopener">Wikimedia Commons</a></figcaption></figure>`;
}

// same rule as bucket() in pipeline/src/grape_images.py
const grapeBucket = id => (/^[a-z]/.test(id) ? id[0] : '_');

// Phase 5 (audit: "permitted vs planted labelled loudly; New World Syrah not omitted silently")
let plantedP = null;
// Typical guidance for a grape (taste, food, how to say it): data/web/grape_guides.json, built by build_grape_guides.py
let guidesP = null;
async function grapeGuide(id) {
  guidesP ||= getJSON('data/web/grape_guides.json').catch(() => ({ grapes: {} }));
  const g = (await guidesP).grapes?.[id]; if (!g) return '';
  const say = g.say ? `<b>${esc(g.say.text)}</b> “${esc(g.say.easy)}” <span class="ipa">${esc(g.say.ipa)}</span><span class="cu-src">Source: ${srcMini(g.say.src)}</span>` : '';
  return `<section class="curated"><h2>How it usually tastes</h2>
    <p class="typ-label"><span class="typ">Typical, not a rule</span> What wine bodies and other named sources say is usual. Place, producer and vintage change it.</p>
    <dl class="cu">${say ? `<dt>Say it</dt><dd>${say}</dd>` : ''}${cuRow('Taste', g.taste)}${cuRow('With food', g.food)}${cuRow('About the grape', g.about, null, true)}</dl></section>`;
}
async function plantedBlock(id) {
  const pl = (await (plantedP ||= getJSON('data/web/planted.json').catch(() => ({}))))[id];
  if (!pl?.length) return '';
  const rs = await regions(), by = new Map(rs.map(r => [r.id, r]));
  const rows = pl.filter(([rid]) => by.has(rid));
  const head = rows.slice(0, 12), rest = rows.slice(12);
  const li = ([rid, pct]) => `<li>${regionButton(by.get(rid))}<span class="src">${pct != null ? `${pct}% of the vineyard (official planting statistics)` : 'Named as the main grape by the region’s wine body'}</span></li>`;
  return `<h2>Where it is planted <span class="typ">typical</span> (${rows.length})</h2>
    <p class="typ-label"><span class="typ">Typical, not a rule</span> From official vineyard statistics (USDA NASS for California, INV for Argentina) and the regions with typical guidance. Other countries’ planting figures are not in the atlas.</p>
    <ul class="list">${head.map(li).join('')}</ul>${rest.length ? `<details class="fold"><summary>Show all ${rows.length}</summary><ul class="list">${rest.map(li).join('')}</ul></details>` : ''}`;
}
export async function grapeSheet(id) {
  const g = await getJSON(`data/grapes/${id}.json`);
  const o = g.origin;
  const syn = g.synonyms.filter(s => s.search !== false), conf = g.synonyms.filter(s => s.search === false);
  const pics = await getJSON(`data/web/grape_images/${grapeBucket(id)}.json`).catch(() => ({})); // one small file per first letter (audit 12)
  return `<h1>${esc(g.display_name)}</h1><p class="sub expert-only">VIVC prime name ${esc(titleCase(g.prime_name))} · VIVC ${g.vivc}</p>
    ${grapePic(pics[id], g.display_name, g.berry_colour, g.berry_colour_search)}
    <div class="tags expert-only"><span class="tag">${esc(g.berry_colour || 'berry colour not recorded in VIVC')}</span><span class="tag">${esc(g.species_class || 'species not recorded in VIVC')}</span>
      ${g.utilization ? `<span class="tag">${esc(g.utilization.toLowerCase())}</span>` : ''}</div>
    <h2>Origin</h2>
    <dl><dt>Country/area</dt><dd>${esc(o.country ? o.country.charAt(0) + o.country.slice(1).toLowerCase() : 'not recorded')}</dd>
      ${o.parents?.length ? `<dt class="expert-only">Parents (DNA)</dt><dd class="expert-only">${o.parents.map(x => esc(titleCase(x))).join(' × ')}</dd>` : ''}
      ${o.pedigree_as_given ? `<dt class="expert-only">Pedigree as given</dt><dd class="expert-only">${esc(o.pedigree_as_given)}</dd>` : ''}
      ${o.breeder ? `<dt class="expert-only">Breeder</dt><dd class="expert-only">${esc(o.breeder)}</dd>` : ''}${o.year_crossed ? `<dt class="expert-only">Crossed</dt><dd class="expert-only">${o.year_crossed}</dd>` : ''}</dl>
    <div class="expert-only"><h2>Synonyms (${syn.length})</h2>
    <p class="note">Other names, as listed by the Vitis International Variety Catalogue (VIVC).</p>
    <p>${syn.map(s => esc(titleCase(s.name))).join(', ')}</p></div>
    ${conf.length ? `<p class="flag expert-only">Excluded from search (name of a different variety in VIVC): ${conf.map(s => esc(titleCase(s.name))).join(', ')}</p>` : ''}
    <div class="expert-only">${await familyLink(id).catch(() => '')}</div>
    ${await grapeGuide(id)}
    ${await plantedBlock(id)}
    <div class="expert-only">
    <h2>Where the rules allow it <span class="typ">legal</span> (${g.regions.length} appellation${g.regions.length === 1 ? '' : 's'})</h2>
    <p class="flag">This list is about the law, not about where the grape is grown. It counts areas whose official rules name the grape. Many New World areas (US AVAs, Australian, New Zealand, Chilean and South African regions) set no grape rules, so they never appear here, however much they grow. “Where it is planted” above covers some of them.</p>
    ${g.regions.length ? `${await regionLinks(g.regions, o.country)}` : '<p class="note">No appellation in the atlas lists this variety among its permitted grapes.</p>'}
    <p class="note">From the permitted-variety lists of product specifications: EU PDOs (Candiago et al. 2022) and PGIs (main varieties in their eAmbrosia single documents), Georgia (National Wine Agency), Moldova (AGEPI) and Brazil (INPI Cadernos); premiers crus and other French named units take their appellation's list.</p>
    </div>
    ${srcList(g.identity_sources)}`;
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
  if (layers.vineyards && meta.files.vineyards) return `<div class="row">${VY_SWATCH}Vineyards (OpenStreetMap)</div><div class="row"><i style="background:#f2c862"></i>Appellation boundary</div>`;
  return '<div class="row"><i style="background:#f2c862"></i>Appellation boundary</div>';
}

/** Release shown in Settings; keep equal to VERSION in sw.js (tests/version.mjs checks it). */
export const APP_VERSION = 'ta-v10-69';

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
  <li>Climate: TerraClimate (Abatzoglou et al. 2018, CC0); CHELSA V2.1 (Karger et al. 2017, CC BY 4.0).</li>
  <li>Growing season in the window view: stage dates from the GFV and GSR grapevine models as given in Parker et al. 2020, “Adaptation to climate change by determining grapevine cultivar differences using temperature-based phenology models”, OENO One 54(4), doi 10.20870/oeno-one.2020.54.4.3861 (model values cited as facts, no text or figures reused), run on the TerraClimate normals above. The vines are an original 3D drawing.</li>
  <li>Vineyard parcels © OpenStreetMap contributors, ODbL 1.0.</li>
  <li>Appellations: European Commission eAmbrosia; EU PDO boundaries from Candiago et al. 2022 (Sci Data, CC0); IPONZ New Zealand GI register and boundary data.</li>
  <li>Statistics: OIV (International Organisation of Vine and Wine).</li>
  <li>Typical grapes: California Grape Acreage Report, USDA National Agricultural Statistics Service (public domain); vineyard area by variety, Instituto Nacional de Vitivinicultura, Argentina (CC BY 4.0); AVA county lists from the UC Davis Library AVA project (CC0).</li>
  <li>Signature grapes on country pages: Eurostat, Main vine varieties by age group (vit_t4), vineyard surveys 2015 and 2020 (CC BY 4.0).</li>
  <li>Pronunciations: Wiktionary (CC BY-SA 4.0), entries Bordeaux, Chablis, Champagne, Rioja, Chianti, Barolo, Nebbiolo, Mosel, Riesling, Hermitage, Sauvignon blanc, Tempranillo (with Wikipedia CC BY-SA 4.0), Marlborough, Mendoza, Napa, Shiraz and Santorini.</li>
  <li>Typical serving, food and producer guidance (sixteen regions): summarised in our own words, with a link on every line, from the regions' wine bodies (CIVB Bordeaux, Inter Rhône, Consejo Regulador DOCa Rioja, Consorzio Vino Chianti, Consorzio Vino Chianti Classico, Deutsches Weininstitut, Moselwein e.V., Wines of British Columbia, Comité Champagne, BIVB, Consorzio di Tutela Barolo Barbaresco Alba Langhe e Dogliani, New Zealand Winegrowers, Wine Marlborough, Wines of Argentina, Barossa Australia, Napa Valley Vintners, Wines of Greece, Wines of South Africa), Taste France (French Ministry of Agriculture and Food Sovereignty), Visit Napa Valley, Visit Tuscany (Tuscany Region) and Ardèche Hermitage Tourisme. Grape guides (Cabernet Sauvignon, Chardonnay, Pinot Noir, Riesling, Sauvignon Blanc, Tempranillo): from the CIVB (Bordeaux), the BIVB (Bourgogne), the Deutsches Weininstitut, Moselwein e.V., New Zealand Winegrowers, the Consejo Regulador DOCa Rioja and Visit Napa Valley; pronunciations from Wiktionary (CC BY-SA 4.0) and Wikipedia (CC BY-SA 4.0). Vale dos Vinhedos and Yantai show what their own official rules say (INPI, Brazil; the EU eAmbrosia register). Glossary tasting words are reworded from Wikipedia (CC BY-SA 4.0). The general serving guide by wine colour on other region pages is summarised from BIVB. No text is copied.</li>
  <li>Grapes: VIVC, Vitis International Variety Catalogue (JKI Geilweilerhof).</li>
  <li>Country borders: Natural Earth (public domain); Eurostat GISCO for checks. Names: Wikidata (CC0).</li>
  <li>National registers and boundaries: Chile, Decreto 464 and Biblioteca del Congreso Nacional (BCN) administrative limits; Argentina, INV and
  Instituto Geográfico Nacional (IGN) departments and BAHRA localities; Switzerland, Federal Office for Agriculture (BLW) AOC directory and
  swisstopo swissBOUNDARIES3D; Georgia, National Wine Agency product specifications; Moldova, AGEPI register of appellations and geographical indications; South Africa, Wine of Origin production areas (February 2026) as published by Wines of South Africa (WOSA);
  village locations from GeoNames (CC BY 4.0) and districts from Natural Earth; United Kingdom GI register for other origins.</li>
  <li>Grape pictures: Wikimedia Commons, each under the free licence named in its caption (public domain, CC0, CC BY or CC BY-SA);
  images found through Wikidata (CC0) and loaded from Wikimedia's servers when you open a grape. Some are reference photos from the JKI grapevine collection (VIVC); many are plates from Viala &amp; Vermorel, <i>Ampélographie</i> (1901–1910, public domain); a few are the Kreuzers' ampelographic drawings or USDA pomological watercolours (public domain).
  Every picture was checked by eye. Where no free picture of the variety itself exists, a drawing made for this app (CC0) shows
  a standard bunch in the berry colour VIVC gives, captioned as an illustration.</li>
  <li id="badge-credits">Country photos in the round badges: landmark photos from Wikimedia Commons, each under its own free licence, cropped for this app.</li>
  <li>Window view: sun position from the low-precision formulas of the Astronomical Almanac. Ambient sound is made in the browser,
  with no recordings.</li></ul>
  <p class="note">Boundaries marked "scholarly municipal" are reconstructed from municipality lists and can be larger than the legal area.
  Climate values describe 1–4 km grid cells, not individual slopes.</p>
  <p class="src" id="app-version">Version ${APP_VERSION}</p>`;
}
