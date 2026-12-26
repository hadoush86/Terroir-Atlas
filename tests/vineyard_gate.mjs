// Comprehensive verification gate for ta-v10-79 3D vineyard growing-season rebuild & send-back fixes:
//   1. Expert-only UI/CSS/DOM gating & Beginner-safe terrain labels
//   2. BBCH 00-97 skeleton (7 principal stages, monotonic order, Harvest at BBCH 89, tasks, sources)
//   3. Pilot region phenology, SH shift, 365-day badge/substage consistency, parcel names, Mosel slope
//   4. Headless Three.js 3D scene checks: outward bark normals, zero floating collars/caps,
//      raycast soil grounding on flat (2.1°) & steep Mosel (12.8°) slopes, denser non-black leaves,
//      smooth 8-sided spherical berries, mosaic véraison, <80k active tris, 25-cycle dispose loop
//   5. Viewport non-occlusion projection checks (822x900, 390x844 portrait, 844x390 landscape)
//   6. GPU context-loss recovery & map-canvas preservation checks + negative price gate test
// Run: node tests/vineyard_gate.mjs
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';
import { register } from 'node:module';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const THREE_URL = new URL('../vendor/three/three.app.min.js', import.meta.url).href;
register('data:text/javascript,' + encodeURIComponent(
  `export async function resolve(s, c, n) { return s === 'three' ? { url: ${JSON.stringify(THREE_URL)}, shortCircuit: true } : n(s, c); }`
));

const THREE = await import(THREE_URL);
const Season = await import('../app/season.js');
const Climate = await import('../app/climate.js');
const OVER = JSON.parse(fs.readFileSync(path.join(ROOT, 'data/web/climate.json'), 'utf8'));
const Vines = await import('../app/vines.js');

const fail = [];
const ok = (cond, msg) => { if (!cond) fail.push(msg); };
const readJSON = rel => JSON.parse(fs.readFileSync(path.join(ROOT, rel), 'utf8'));

// ---------------------------------------------------------------- 1. Expert-only gating, GPU recovery & Beginner labels
const lookCss = fs.readFileSync(path.join(ROOT, 'app/look.css'), 'utf8');
const lookJs = fs.readFileSync(path.join(ROOT, 'app/look.js'), 'utf8');
const mainJs = fs.readFileSync(path.join(ROOT, 'app/main.js'), 'utf8');
const mapJs = fs.readFileSync(path.join(ROOT, 'app/map.js'), 'utf8');
const panelJs = fs.readFileSync(path.join(ROOT, 'app/panel.js'), 'utf8');
const immJs = fs.readFileSync(path.join(ROOT, 'app/immersive.js'), 'utf8');
const vinesJs = fs.readFileSync(path.join(ROOT, 'app/vines.js'), 'utf8');

for (const sel of ['#app:not(.mode-expert) #btn-study', '#app:not(.mode-expert) #btn-window', '#app:not(.mode-expert) [data-open-study]', '#app:not(.mode-expert) .r-season', '#app:not(.mode-expert) #vine-ui']) {
  ok(lookCss.includes(sel), `CSS gating missing selector: ${sel}`);
}
ok(!/new THREE\.WebGLRenderer/.test(vinesJs), 'app/vines.js must NOT create a second WebGLRenderer');
ok(!/canvas\.vines|Vines\.draw/.test(immJs), 'app/immersive.js must not overlay second floating vines canvas');
ok(immJs.includes('mode-expert'), 'app/immersive.js must guard enter() to mode-expert');
ok(mainJs.includes('gl-fallback') && mainJs.includes('retryWebGL') && mainJs.includes('webglcontextlost'), 'app/main.js must provide GPU context-loss fallback and retry');
ok(mainJs.includes('At Budbreak') && mainJs.includes('Today'), 'app/main.js must provide labelled consistent start (Budbreak / Today)');

// GPU stability invariants: #map stays sized (visibility:hidden, not display:none), retry clears contextLost before makeRenderer, exitStudy calls M.ensureAlive
const vineMapDisplayNone = /body\.vine-study[^{}]*#map[^{}]*\{[^}]*display:\s*none/i.test(lookCss);
ok(!vineMapDisplayNone, 'look.css must NOT hide #map with display:none under body.vine-study (breaks MapLibre resize/return)');
ok(/body\.vine-study\s+#map\s*\{[^}]*visibility:\s*hidden/i.test(lookCss), 'look.css must use visibility:hidden on body.vine-study #map');
ok(mapJs.includes('export async function ensureAlive'), 'app/map.js must export ensureAlive()');
ok(mapJs.includes('if (!c || !c.clientWidth || !c.clientHeight) return;'), 'app/map.js resize() must guard zero-size containers');
const retryBody = mainJs.slice(mainJs.indexOf('async function retryWebGL()'), mainJs.indexOf('function bindContextEvents'));
ok(retryBody.indexOf('state.contextLost = false') > -1 && retryBody.indexOf('state.contextLost = false') < retryBody.indexOf('makeRenderer('), 'retryWebGL() must clear state.contextLost BEFORE makeRenderer()');
ok(retryBody.includes('antialias: false') && retryBody.includes('pr = 1'), 'retryWebGL() must fall back to pr=1 and antialias:false');
ok(mainJs.includes('M.ensureAlive('), 'exitStudy() must call M.ensureAlive()');
// ta-v10-156: the hidden map gives back its graphics memory while the vineyard is open, and is sharp again before it shows
const restOff = mainJs.indexOf('M.rest(false)');
ok(mainJs.includes('M.rest(true)') && restOff > -1 && restOff < mainJs.indexOf('await M.ensureAlive(', restOff) && mainJs.lastIndexOf('releaseGL()', restOff) > mainJs.indexOf('async function exitStudy()'), 'map must rest while the vineyard is open and be restored in exitStudy() after releaseGL() and before ensureAlive()');
ok(/pixelRatio: sharpness\(\)/.test(mapJs) && /setPixelRatio\?\.\(sharpness\(\)\)/.test(mapJs), 'map.js must take every pixel ratio from sharpness()');
ok(mainJs.includes('tiles.dropGPU()'), 'enterStudy(vineyard) must drop cached DEM GPU textures before creating vineyard scene');

// Small UI logic invariants in main.js
const syncBody = mainJs.slice(mainJs.indexOf('function syncVineParcelBtn()'), mainJs.indexOf('// Camera of the 3D vineyard'));
ok(syncBody.includes('vUI.sub.textContent =') && syncBody.includes('v.alt.label'), 'syncVineParcelBtn() must update header sub-label with active parcel variety');
ok(mainJs.includes('const isMod = !!vs.bbch.modelled;'), 'setVineDay() must use authoritative vs.bbch.modelled');
const playMatch = mainJs.match(/acc = \(acc \+ dt \* ([\d.]+)\) % 365/);
ok(playMatch && +playMatch[1] < 9, `Play speed must be calm (<9 days/s), got ${playMatch?.[1]}`);
const stopBody = mainJs.slice(mainJs.indexOf('function stopVinePlay()'), mainJs.indexOf('function disposeVine()'));
ok(stopBody.includes("'Paused'") && stopBody.includes("startBadge.textContent = 'Paused'"), "stopVinePlay() must change 'Playing' badge to 'Paused'");

// Beginner '3D terrain' label cleanup
ok(panelJs.includes('r.tile ? `<span class="t3d">${terrainNote()}</span>`') && /terrainNote = \(\) => [^\n]*contains\('mode-expert'\) \? ' · 3D terrain' : ''/.test(panelJs) && !panelJs.includes('terrain data</span>'), 'panel.js regionButton must name 3D terrain in Expert only, and nothing in its place in Beginner');
ok(mainJs.includes('placeStudyPill(); syncTerrainNotes();'), 'main.js setMode() must add or remove the 3D terrain notes when the mode changes');
// Beginner reads no 3D or BBCH wording on the first page, in the tour, the guide, the settings notes or the credits (ta-v10-154)
{
  const asBeginner = html => { let s = html; for (;;) { const m = /<([a-z][a-z0-9]*)\b[^>]*\bclass="[^"]*\bexpert-only\b[^"]*"[^>]*>/i.exec(s); if (!m) return s;
    const tags = new RegExp(`</?${m[1]}\\b[^>]*>`, 'gi'); tags.lastIndex = m.index; let depth = 0, end = s.length, t;
    while ((t = tags.exec(s))) { depth += t[0][1] === '/' ? -1 : 1; if (!depth) { end = tags.lastIndex; break; } }
    s = s.slice(0, m.index) + s.slice(end); } };
  const cut = (s, a, b) => { const i = s.indexOf(a), j = s.indexOf(b, i); ok(i >= 0 && j > i, `Beginner wording check found no "${a}"`); return s.slice(i, j); };
  const guideJs = fs.readFileSync(path.join(ROOT, 'app/guide.js'), 'utf8').replace(/^\s*\/\/.*$/gm, '');
  for (const [where, html] of [['first page', cut(mainJs, 'setSheet(`<h1>Terroir Atlas</h1>', 'Browse by <b>wine style')], ['tour', cut(guideJs, "ill: 'globe'", 'let dlg')], ['guide', guideJs.slice(guideJs.indexOf('export function guideHTML'))],
    ['settings notes', cut(lookJs, "stand: 'Stand view", 'const mode = ()')], ['credits', cut(panelJs, '<h2>Data and licences</h2>', '<li>Vineyard parcels')]])
    { const hit = /.{0,60}(?:\b3-?D\b|BBCH).{0,40}/.exec(asBeginner(html)); ok(!hit, `Beginner must not read 3D wording in the ${where}: ${hit?.[0]}`); }
}
const globeStart = lookJs.indexOf("key = 'globe'");
ok(!/in 3D/.test(lookJs.slice(globeStart, lookJs.indexOf('} else if', globeStart)).replace(/<span class="expert-only">[\s\S]*?<\/span>/g, '')), 'look.js globe hero must wrap in-3D count in .expert-only');
ok(!/,\s*\$\{fmt\(n3\)\}\s+in 3D/.test(lookJs.replace(/<span class="expert-only">[^<]*<\/span>/g, '')), 'look.js country hero must wrap in-3D count in .expert-only');

// No circular golden/yellow dots on slider ticks
const tickCss = lookCss.slice(lookCss.indexOf('#vine-ui .v-tick'));
ok(!/border-radius:\s*50%.*#(?:f6d58a|f2c862|e4c483)/i.test(tickCss), 'Slider ticks must not use golden/yellow circular dots');

// ---------------------------------------------------------------- 2. BBCH 00-97 skeleton & sources
ok(Season.BBCH_STAGES.length === 7, `Expected 7 principal BBCH stages, got ${Season.BBCH_STAGES.length}`);
const expectedNames = ['Bud development', 'Leaf development', 'Inflorescence emergence', 'Flowering', 'Fruit development', 'Ripening', 'Senescence'];
expectedNames.forEach((name, i) => {
  ok(Season.BBCH_STAGES[i]?.name === name, `BBCH stage ${i} expected "${name}", got "${Season.BBCH_STAGES[i]?.name}"`);
  ok((Season.BBCH_STAGES[i]?.tasks || '').length > 20, `BBCH stage ${i} missing tasks description`);
});
ok(Season.BBCH_STAGES[0].range.startsWith('00'), 'BBCH must start at 00');
ok(Season.BBCH_STAGES[6].range.endsWith('97'), 'BBCH must end at 97');
ok(Season.SRC_BBCH.url.startsWith('https://') && Season.SRC_PARKER.url.startsWith('https://') && Season.SRC_TASKS.url.startsWith('https://'), 'Season sources must carry valid https URLs');

// ---------------------------------------------------------------- 3. Pilot regions phenology, hemisphere, badge consistency, parcel names & slope
const webRegions = new Map(readJSON('data/web/regions.json').map(r => [r.id, r]));
const gn = readJSON('data/web/grapes.json');
// Mendoza monthly means verified directly from Terroir-Atlas-Tiles ar-mendoza/meta.json (TerraClimate 1991-2020)
const MENDOZA_TM = [20.3, 19.1, 16.9, 12.3, 8.3, 4.8, 3.8, 5.9, 8.5, 11.9, 15.5, 18.7];

const pilots = [
  { id: 'fr-bordeaux', south: false, colour: 'noir', tm: null },
  { id: 'de-mosel', south: false, colour: 'blanc', tm: null },
  { id: 'ar-mendoza', south: true, colour: 'noir', tm: MENDOZA_TM },
  { id: 'nz-marlborough', south: true, colour: 'blanc', tm: null },
  { id: 'za-stellenbosch', south: true, colour: 'noir', tm: null },
];
const cfgs = {};
const metaCache = new Map();

// Areas drawn as a whole mountain district average in peaks without vines; their worked out dates put flowering in late
// January and the harvest in winter (seen on Luján de Cuyo and Valle de Uco, ta-v10-180). Such dates must never be shown.
{
  const LUJAN_TM = [11.0, 10.3, 8.6, 4.1, -0.8, -4.8, -5.7, -4.0, -2.1, 1.0, 4.6, 8.6]; // Terroir-Atlas-Tiles-2 ar-lujan-de-cuyo
  const at = (id, xy, c, climate) => Season.buildRegionSeason({ id, r: { country: c }, me: { xy, c }, meta: { members: { [id]: { climate } } }, gn: {}, cu: null, typ: null });
  const cold = at('ar-lujan-de-cuyo', [-69.7, -33], 'AR', { monthly_tmean_c: LUJAN_TM }), warm = at('ar-mendoza', [-68.5, -33], 'AR', { monthly_tmean_c: MENDOZA_TM });
  ok(cold.model.modelled === false && /only general months are shown/.test(Season.beginnerSummaryHTML(cold)) && /only general months are shown/.test(Season.expertSummaryHTML(cold)), 'a too cold average must fall back to general months and say why');
  ok(!/January, flower|harvested in (?:May|June)/.test(Season.beginnerSummaryHTML(cold)) && /March–April/.test(Season.beginnerSummaryHTML(cold)), 'a too cold average must show the general southern months');
  ok(warm.model.modelled === true && !/only general months/.test(Season.beginnerSummaryHTML(warm)), 'a believable average must keep its worked out dates');
  let shown = 0;
  for (const r of webRegions.values()) {
    const f = r.tile && path.join(ROOT, `data/web/tiles/${r.tile}/meta.json`);
    if (!f || !fs.existsSync(f)) continue;
    const old = (metaCache.get(f) || metaCache.set(f, JSON.parse(fs.readFileSync(f, 'utf8'))).get(f)).members?.[r.id]?.climate;
    if (!old) continue;
    const cl = Climate.vineyardClimate(r.id, OVER) || old;
    const m = at(r.id, r.xy, r.c, cl).model;
    if (cl === old && !m.modelled && old.monthly_tmean_c) ok(false, `${r.id}: the average over the whole area is too cold for vines; add it to pipeline/content/climate_vineyards.json`);
    if (!m.modelled) continue;
    shown++;
    ok(m.ripeModelled && m.ripe < m.harvest && m.harvest <= 314, `${r.id}: worked out season is not believable (ripe ${Season.label(m.ripe, m)}, harvest ${Season.label(m.harvest, m)})`);
  }
  console.log(`  ${shown} areas show worked out season dates, all believable`);

  // Climate over the vineyards only (ta-v10-182): the old averages of these areas must not come back anywhere
  const src = JSON.parse(fs.readFileSync(path.join(ROOT, 'pipeline/content/climate_vineyards.json'), 'utf8')), facets = JSON.parse(fs.readFileSync(path.join(ROOT, 'data/web/facets.json'), 'utf8'));
  const named = [...Object.keys(OVER.areas), ...Object.keys(OVER.off)];
  ok(named.length === 81 && new Set(named).size === 81 && named.every(i => webRegions.has(i)), `81 areas must be corrected or left off, found ${named.length}`);
  ok(Climate.vineyardClimate('fr-bordeaux', OVER) === null, 'an area that is not on the list must keep its own climate');
  for (const [id, a] of Object.entries(src.areas)) {
    const c = Climate.vineyardClimate(id, OVER), f = facets[id];
    ok(c && c.gst_c === a.gst_c && c.gdd_winkler === a.gdd_winkler && c.huglin === a.huglin && c.monthly_tmean_c.length === 12 && c.gst_c > 11 && c.gst_c < 24, `${id}: climate over the vineyards is wrong or missing`);
    ok(a.altitude_m[0] <= a.altitude_m[1] && a.altitude_m[1] <= a.altitude_m[2] && (a.parcels >= 5 || a.ha >= 100), `${id}: too few vineyards or impossible altitudes`);
    ok(c.rain_annual_mm === undefined && c.rain_na && f.rain === undefined, `${id}: rain is not confirmed and must stay off`);
    ok((f.gdd === undefined || f.gdd === a.gdd_winkler) && (f.gst === undefined || f.gst === a.gst_c) && (f.hi === undefined || f.hi === a.huglin) && (f.kop === undefined || f.kop === a.koppen), `${id}: the Filter shows another figure than the page`);
  }
  ok(Object.values(src.areas).filter(a => a.koppen).every(a => { const c = Math.min(...a.monthly_tmean_c); return /^B/.test(a.koppen) || (/^C/.test(a.koppen) && c - 2 > 0); }), 'a climate type is given although its winter is too close to the limit');
  for (const [id, a] of Object.entries(src.left_off)) {
    const c = Climate.vineyardClimate(id, OVER), f = facets[id], s = at(id, webRegions.get(id).xy, webRegions.get(id).c, c);
    ok(c.na && c.gdd_winkler === undefined && a.parcels < 5 && a.ha < 100 && ['gdd', 'hi', 'gst', 'rain', 'kop'].every(k => f[k] === undefined), `${id}: its climate must stay off`);
    ok(!s.model.modelled && Season.expertSummaryHTML(s).includes('left off'), `${id}: the season must say why only general months are shown`);
  }
  // ta-v10-185: where a wine body gives another rain figure than the climate maps, the page shows the wine body's first and names it
  for (const [id, r] of Object.entries(src.official_rain)) {
    const o = Climate.officialRain(id, OVER);
    ok(o && o.text.startsWith(r.text) && o.text.includes(r.publisher) && o.source.url === r.url && facets[id].rain === undefined, `${id}: the official rain figure is not shown, or the Filter still uses the other one`);
    const guide = JSON.stringify(readJSON(`data/regions/${id}.json`));
    for (const n of r.text.match(/\d+/g)) ok(guide.includes(n), `${id}: the rain figure ${n} is not in the text of the page`);
  }
  ok(!Climate.vineyardClimate('ar-cafayate', OVER).cross_check && Climate.vineyardClimate('ar-cafayate', OVER).rain_official, 'ar-cafayate: the rain averages over the mountains came back');
  // ta-v10-183: the season months of these areas rest on three open sources, and both modes must name all three
  const NEED = ['https://doi.org/10.5281/zenodo.23961197', 'https://chelsa-climate.org/', 'https://www.openstreetmap.org/copyright'];
  let credited = 0;
  for (const id of Object.keys(OVER.areas)) {
    const s = at(id, webRegions.get(id).xy, webRegions.get(id).c, Climate.vineyardClimate(id, OVER));
    if (!s.model.modelled) continue;
    credited++;
    for (const [mode, list] of [['Beginner', s.begSources], ['Expert', s.sources]]) ok(NEED.every(u => list.some(x => x.url === u)), `${id}: ${mode} leaves out a source of the season months`);
  }
  ok(credited > 0, 'no area with worked-out season months was checked for its sources');
  console.log(`  season sources named in both modes: ${credited} areas`);
  console.log(`  climate over the vineyards: ${Object.keys(OVER.areas).length} areas, ${Object.keys(OVER.off).length} left off`);
}

{
  // ta-v10-183: names written as the area writes them (Shiraz, Semillon, Cinsault) must find their grape, and the row takes the first one named
  const LEAD = { 'au-heathcote': 'Syrah', 'au-great-southern': 'Syrah', 'au-barossa-valley': 'Syrah', 'za-swartland': 'Syrah', 'au-hunter-valley': 'Sémillon', 'za-franschhoek-valley-franschhoek': 'Sémillon' };
  for (const [id, want] of Object.entries(LEAD)) {
    const row = Season.resolveGrapeColour({ reg: readJSON(`data/regions/${id}.json`), cu: readJSON(`data/curated/${id}.json`), typ: null, gn });
    ok(row.varietyName === want, `${id}: the vineyard row shows ${row.varietyName}, expected ${want}`);
  }
  for (const [n, id] of [['Shiraz', 'syrah'], ['Semillon', 'semillon'], ['Cinsault', 'cinsaut'], ['Meunier', 'pinot-meunier']])
    ok(Season.grapeKey(n) === Season.grapeKey(gn[id][0]), `${n} does not find its grape page`);
}

for (const p of pilots) {
  const me = webRegions.get(p.id);
  const reg = readJSON(`data/regions/${p.id}.json`);
  const cu = fs.existsSync(path.join(ROOT, `data/curated/${p.id}.json`)) ? readJSON(`data/curated/${p.id}.json`) : null;
  const typ = fs.existsSync(path.join(ROOT, `data/typical/${p.id}.json`)) ? readJSON(`data/typical/${p.id}.json`) : null;
  let meta = null;
  if (me?.tile && fs.existsSync(path.join(ROOT, `data/web/tiles/${me.tile}/meta.json`))) {
    meta = readJSON(`data/web/tiles/${me.tile}/meta.json`);
  } else if (p.tm) {
    meta = { members: { [p.id]: { climate: { monthly_tmean_c: p.tm, koppen: 'Cfb' } } } };
  }
  const cfg = Season.buildRegionSeason({ id: p.id, r: reg, me, meta, gn, cu, typ });
  cfgs[p.id] = cfg;
  const m = cfg.model;
  ok(cfg.south === p.south, `${p.id}: expected south=${p.south}, got ${cfg.south}`);
  ok(cfg.varieties.colour === p.colour, `${p.id}: expected colour="${p.colour}", got "${cfg.varieties.colour}"`);
  ok(cfg.varieties.colour !== 'both', `${p.id}: must not default to alternating 'both' blocks`);

  // Monotonic milestone ordering
  ok(m.bud < m.leafDev && m.leafDev < m.inflo && m.inflo < m.floStart && m.floStart <= m.flo && m.flo <= m.floEnd, `${p.id}: spring/flowering milestones out of order`);
  ok(m.floEnd < m.fruitSet && m.fruitSet < m.ver && m.ver < m.ripe && m.ripe < m.harvest && m.harvest < m.fallEnd && m.fallEnd < m.pruneDay, `${p.id}: fruit/ripen/senesc milestones out of order`);

  // 365-day badge vs substage consistency check
  for (let d = 0; d < 365; d++) {
    const b = Season.bbchAt(m, d);
    if (b.modelled) {
      ok(!/illustrative/i.test(b.sub), `${p.id} day ${d} (${Season.label(d, m)}): modelled=true contradicts illustrative sub "${b.sub}"`);
    }
    if (/climate model/i.test(b.sub)) {
      ok(b.modelled === true, `${p.id} day ${d} (${Season.label(d, m)}): climate model sub must set modelled=true`);
    }
  }

  // Stage invariants including Harvest marker on BBCH 89 with ripe crop & harvest+1 on BBCH 91 with crop removed
  const atFlo = Season.vineStateAt(m, m.flo);
  ok(atFlo.hasFlowers === true && atFlo.hasBerries === false, `${p.id}: flowering must show flowers and NO berries`);
  const atSet = Season.vineStateAt(m, m.fruitSet);
  ok(atSet.hasBerries === true && atSet.verProgress === 0, `${p.id}: fruit set must show small green berries`);
  const atVer = Season.vineStateAt(m, m.ver);
  ok(atVer.hasBerries === true && atVer.verProgress >= 0.45 && atVer.verProgress <= 0.60, `${p.id}: veraison must show colour change in progress (got ${atVer.verProgress})`);
  const atHarv = Season.vineStateAt(m, m.harvest);
  ok(atHarv.bbch.code === '89' && atHarv.hasBerries === true && atHarv.berrySize >= 0.99, `${p.id}: harvest day must land on BBCH 89 with ripe crop (got ${atHarv.bbch.code}, hasBerries=${atHarv.hasBerries})`);
  const atPostHarv = Season.vineStateAt(m, m.harvest + 1);
  ok(atPostHarv.bbch.code === '91' && atPostHarv.hasBerries === false, `${p.id}: harvest+1 must transition to BBCH 91 with crop removed (got ${atPostHarv.bbch.code}, hasBerries=${atPostHarv.hasBerries})`);
  const atNov = Season.vineStateAt(m, 319);
  ok(atNov.hasBerries === false && atNov.leafFall >= 0.85, `${p.id}: late autumn must have no hanging crop and advanced leaf fall (got leafFall=${atNov.leafFall})`);
  const atDec = Season.vineStateAt(m, 349);
  ok(atDec.pruned === true && atDec.hasBerries === false && atDec.leafFall === 1, `${p.id}: winter month must be pruned dormant wood with no berries`);
  const atJan = Season.vineStateAt(m, 15);
  ok(atJan.pruned === true && atJan.hasBerries === false, `${p.id}: mid-winter must be pruned dormant wood`);

  if (p.id === 'fr-bordeaux') {
    const atOct = Season.vineStateAt(m, 288);
    ok(atOct.hasBerries === false && atOct.autumn >= 0.70, `fr-bordeaux mid-Oct must show autumn colours and no crop (autumn=${atOct.autumn})`);
    ok(m.modelled === true, 'fr-bordeaux must use modelled GFV/GSR dates from TerraClimate');
    ok(/Sauvignon Blanc/i.test(cfg.varieties.alt?.label || '') && /white parcel/i.test(cfg.varieties.alt?.label || ''), `fr-bordeaux alt parcel label expected Sauvignon Blanc white parcel, got "${cfg.varieties.alt?.label}"`);
  }
  if (p.id === 'de-mosel') {
    ok(/Pinot Noir/i.test(cfg.varieties.alt?.label || '') && /red parcel/i.test(cfg.varieties.alt?.label || ''), `de-mosel alt parcel label expected Pinot Noir red parcel, got "${cfg.varieties.alt?.label}"`);
    ok(cfg.slopeDeg >= 12.0, `de-mosel slopeDeg expected >= 12.0°, got ${cfg.slopeDeg}`);
  }
  if (p.id === 'ar-mendoza') {
    ok(Season.label(m.flo, m, { month: 'short' }) === 'Dec', `ar-mendoza flowering expected in Dec, got ${Season.label(m.flo, m)}`);
    ok(Season.label(m.ver, m, { month: 'short' }) === 'Feb', `ar-mendoza veraison expected in Feb, got ${Season.label(m.ver, m)}`);
    // Explicitly check Mendoza 16 Mar (ripe modelled), 17 Mar (picking window illustrative), 24 Mar (harvest illustrative)
    const mar16 = Season.bbchAt(m, 258); // 1 Jul + 258 = 16 Mar (non-leap 2025)
    const mar17 = Season.bbchAt(m, 259);
    const mar24 = Season.bbchAt(m, 266);
    ok(mar17.modelled === false && !/climate model/i.test(mar17.sub), `ar-mendoza 17 Mar must be illustrative (got modelled=${mar17.modelled}, sub="${mar17.sub}")`);
    ok(mar24.code === '89' && mar24.modelled === false, `ar-mendoza 24 Mar harvest must be BBCH 89 illustrative (got ${mar24.code}, modelled=${mar24.modelled})`);
    ok(!(mar16.modelled && /illustrative/i.test(mar16.sub)), `ar-mendoza 16 Mar badge/text mismatch: modelled=${mar16.modelled}, sub="${mar16.sub}"`);
  }
  if (p.id === 'za-stellenbosch') {
    ok(m.modelled === false, 'za-stellenbosch (no monthly tile) must be honestly flagged illustrative (modelled=false)');
  }
  const begText = Season.beginnerSummaryHTML(cfg);
  ok(!/\bBBCH\b/i.test(begText) && !/data-open-study/.test(begText), `${p.id}: Beginner seasonal text leaked BBCH or 3D control`);
}

// Verify Mosel slope is dramatically steeper than Bordeaux
const moselDrop = Vines.groundY(0, -8.8, cfgs['de-mosel'].slopeDeg) - Vines.groundY(0, 4.0, cfgs['de-mosel'].slopeDeg);
const bdxDrop = Vines.groundY(0, -8.8, cfgs['fr-bordeaux'].slopeDeg) - Vines.groundY(0, 4.0, cfgs['fr-bordeaux'].slopeDeg);
ok(moselDrop > 2.2, `Mosel terrain drop expected > 2.2 m, got ${moselDrop.toFixed(2)} m`);
ok(bdxDrop < 0.65, `Bordeaux terrain drop expected < 0.65 m, got ${bdxDrop.toFixed(2)} m`);

// ---------------------------------------------------------------- 4. Headless 3D Vineyard Scene verification
const leafGeo = Vines.buildGrapeLeaf3D();
const leafTris = leafGeo.index.count / 3;
leafGeo.computeBoundingBox();
const leafSpanY = leafGeo.boundingBox.max.y - leafGeo.boundingBox.min.y;
ok(leafTris >= 22, `3D grape leaf must have >=22 triangles (got ${leafTris})`);
ok(leafSpanY > 0.12, `3D grape leaf must be non-flat 3D sculpted geometry (Y-span=${leafSpanY.toFixed(3)})`);

// Check grounding, outward normals & no floating collar/cap on BOTH flat Bordeaux (2.1°) and steep Mosel (12.8°)
for (const [label, slope, south] of [['bordeaux-flat', cfgs['fr-bordeaux'].slopeDeg, false], ['mosel-steep', cfgs['de-mosel'].slopeDeg, false]]) {
  const vine = Vines.createVineyardScene({ south, slopeDeg: slope, dark: false });
  vine.scene.updateMatrixWorld(true);
  for (const name of ['soilStrip', 'horizonHills', 'posts', 'trunks', 'cordons', 'wires', 'shadows', 'depthRows', 'soilMounds']) {
    ok(!!vine.scene.getObjectByName(name), `${label}: 3D vineyard scene missing required group/mesh: ${name}`);
  }
  // Zero floating collar icosahedrons and zero appellation boundary lines
  let foundBadMesh = '';
  vine.scene.traverse(o => {
    if (/border|outline|boundary/i.test(o.name || '')) foundBadMesh = `boundary:${o.name}`;
    if (o.isMesh && o.geometry?.type === 'IcosahedronGeometry') foundBadMesh = `floatingCollar:${o.geometry.type}`;
  });
  ok(!foundBadMesh, `${label}: forbidden mesh found (${foundBadMesh})`);

  // Outward wood normals check on merged hero trunks
  const heroTrunks = vine.scene.getObjectByName('heroTrunks');
  const tp = heroTrunks.geometry.attributes.position;
  const tn = heroTrunks.geometry.attributes.normal;
  let dotSum = 0, dotN = 0;
  for (let v = 0; v < Vines.VINES; v++) {
    const vx = (v - (Vines.VINES - 1) / 2) * Vines.SPACING;
    const gy = vine.groundY(vx, 0);
    let minY = 1e9;
    for (let i = 0; i < tp.count; i++) {
      const px = tp.getX(i), py = tp.getY(i), pz = tp.getZ(i);
      if (Math.abs(px - vx) < 0.25 && Math.abs(pz) < 0.25) {
        if (py < minY) minY = py;
        if (py > gy + 0.20 && py < gy + 0.65) {
          const rx = px - vx, rz = pz;
          const rl = Math.hypot(rx, rz);
          if (rl > 0.01) { dotSum += (rx * tn.getX(i) + rz * tn.getZ(i)) / rl; dotN++; }
        }
      }
    }
    ok(minY < gy - 0.15, `${label}: trunk ${v} must extend >=15 cm below ground (minY=${minY.toFixed(3)}, gy=${gy.toFixed(3)})`);
  }
  const avgDot = dotSum / Math.max(1, dotN);
  ok(avgDot > 0.85, `${label}: hero trunk normals must face outward (+1), got ${avgDot.toFixed(3)}`);

  // Raycast downward onto soilStrip at every hero post & depth post
  const soil = vine.scene.getObjectByName('soilStrip');
  const ray = new THREE.Raycaster();
  const down = new THREE.Vector3(0, -1, 0);
  const posts = vine.scene.getObjectByName('posts');
  posts.children.forEach((p, idx) => {
    p.geometry.computeBoundingBox();
    const bb = p.geometry.boundingBox.clone().applyMatrix4(p.matrixWorld);
    const cx = (bb.min.x + bb.max.x) / 2, cz = (bb.min.z + bb.max.z) / 2;
    ray.set(new THREE.Vector3(cx, 25, cz), down);
    const hit = ray.intersectObject(soil)[0];
    ok(hit && bb.min.y < hit.point.y - 0.15, `${label}: hero post ${idx} not planted >=15cm below soilStrip (minY=${bb.min.y.toFixed(3)}, hit=${hit?.point.y.toFixed(3)})`);
  });
  const dPost = vine.scene.getObjectByName('depthRows').children.find(c => c.isInstancedMesh);
  const m4 = new THREE.Matrix4(), pos = new THREE.Vector3(), q = new THREE.Quaternion(), sc = new THREE.Vector3();
  for (let i = 0; i < dPost.count; i++) {
    dPost.getMatrixAt(i, m4); m4.decompose(pos, q, sc);
    const bottomY = pos.y - sc.y * 0.5;
    ray.set(new THREE.Vector3(pos.x, 30, pos.z), down);
    const hit = ray.intersectObject(soil)[0];
    if (hit) ok(bottomY < hit.point.y - 0.15, `${label}: depth post ${i} not planted >=15cm below soilStrip (bottom=${bottomY.toFixed(3)}, hit=${hit.point.y.toFixed(3)})`);
  }
  vine.dispose();
}

// Seasonal pose, dense non-black leaves, smooth spherical berries, mosaic véraison & <80k active tris budget
const vine = Vines.createVineyardScene({ south: false, slopeDeg: cfgs['fr-bordeaux'].slopeDeg, dark: false });
const bdxModel = cfgs['fr-bordeaux'].model;
const berryGeo = vine.scene.getObjectByName('berries').geometry;
const berryTris = berryGeo.index ? berryGeo.index.count / 3 : berryGeo.attributes.position.count / 3;
ok(berryTris >= 40, `Berries must be smooth spheres (>=40 tris, got ${berryTris})`);
const leafMesh = vine.scene.getObjectByName('leaves');
ok(leafMesh.material.emissiveIntensity >= 0.25, `Leaf material must carry chlorophyll emissive bounce >=0.25 (got ${leafMesh.material.emissiveIntensity})`);

const poseChecks = [
  ['winter', 15, s => s.activeShoots === 0 && s.activeLeaves === 0 && s.activeBerries === 0 && s.activeFlorets === 0],
  ['budbreak', bdxModel.bud, s => s.activeShoots > 0 && s.activeBerries === 0 && s.activeFlorets === 0],
  ['flowering', bdxModel.flo, s => s.activeFlorets > 0 && s.activeBerries === 0 && s.activeTendrils > 0],
  ['fruitset', bdxModel.fruitSet + 2, s => s.activeBerries > 0 && s.activeFlorets === 0],
  ['veraison', bdxModel.ver, s => s.activeBerries > 0 && s.activeLeaves >= 950],
  ['ripe', bdxModel.ripe, s => s.activeBerries > 0],
  ['harvest', bdxModel.harvest, s => s.activeBerries > 0],
  ['postharvest', bdxModel.harvest + 1, s => s.activeBerries === 0],
  ['oct', 288, s => s.activeBerries === 0 && s.activeLeaves > 200],
  ['nov', 319, s => s.activeBerries === 0 && s.activeLeaves === 0 && s.activeFallen > 20],
  ['dec', 349, s => s.activeShoots === 0 && s.activeLeaves === 0 && s.activeBerries === 0],
];

for (const [label, day, pred] of poseChecks) {
  const st = vine.update(Season.vineStateAt(bdxModel, day), 'noir');
  ok(pred(st), `Pose check failed for ${label} (day ${day}): ${JSON.stringify(st)}`);
  let activeTris = 0;
  vine.scene.traverse(o => {
    if (!o.isMesh || !o.geometry || /^rowVine-/.test(o.name)) return; // the rows behind have their own budget in 5c
    const gTris = o.geometry.index ? o.geometry.index.count / 3 : o.geometry.attributes.position.count / 3;
    if (o.isInstancedMesh) {
      const a = o.instanceMatrix.array;
      let vis = 0;
      for (let i = 0; i < o.count; i++) if (Math.abs(a[i * 16]) + Math.abs(a[i * 16 + 5]) + Math.abs(a[i * 16 + 10]) > 1e-6) vis++;
      activeTris += gTris * vis;
    } else activeTris += gTris;
  });
  ok(activeTris < 80000, `Front row and scene budget exceeded at ${label}: ${Math.round(activeTris)} tris >= 80,000`);
}

// Check non-black leaves & mosaic berry colors at veraison
vine.update(Season.vineStateAt(bdxModel, bdxModel.ver), 'noir');
const lMatArr = leafMesh.instanceMatrix.array;
const lColArr = leafMesh.instanceColor.array;
let minLeafLinLum = 1, minLeafSrgbLum = 1;
const toSrgb = c => c <= 0.0031308 ? c * 12.92 : 1.055 * Math.pow(c, 1 / 2.4) - 0.055;
for (let i = 0; i < leafMesh.count; i++) {
  if (Math.abs(lMatArr[i * 16]) + Math.abs(lMatArr[i * 16 + 5]) + Math.abs(lMatArr[i * 16 + 10]) <= 1e-6) continue;
  const r = lColArr[i * 3], g = lColArr[i * 3 + 1], b = lColArr[i * 3 + 2];
  const linLum = 0.2126 * r + 0.7152 * g + 0.0722 * b;
  const srgbLum = 0.2126 * toSrgb(r) + 0.7152 * toSrgb(g) + 0.0722 * toSrgb(b);
  if (linLum < minLeafLinLum) minLeafLinLum = linLum;
  if (srgbLum < minLeafSrgbLum) minLeafSrgbLum = srgbLum;
}
ok(minLeafLinLum > 0.12 && minLeafSrgbLum > 0.35, `Active leaves must not be black silhouettes (linLum=${minLeafLinLum.toFixed(3)}, srgbLum=${minLeafSrgbLum.toFixed(3)})`);

const bArr = vine.scene.getObjectByName('berries').instanceColor.array;
let seenGreen = 0, seenDark = 0;
for (let i = 0; i < bArr.length; i += 3) {
  if (bArr[i + 1] > bArr[i] + 0.05) seenGreen++;
  else if (bArr[i] < 0.45 && bArr[i + 1] < 0.35) seenDark++;
}
ok(seenGreen > 10 && seenDark > 10, `Veraison berries must show colour change in progress (green=${seenGreen}, dark=${seenDark})`);
vine.dispose();

// ---------------------------------------------------------------- 5. Viewport non-occlusion projection math & Mosel slope legibility
// The camera arithmetic is the visitor's own code (app/vinecam.js), not a copy of it.
const Cam = await import(pathToFileURL(path.join(ROOT, 'app/vinecam.js')).href);
const ground = slope => (x, z) => Vines.groundY(x, z, slope);
const makeCam = (w, h, top, bottom, slopeDeg = 0, view = 'rows') => {
  const { fov, toPos, toTgt } = Cam.vineCameraPose(view, { w, h, slopeDeg, groundY: ground(slopeDeg), top, bottom });
  const cam = new THREE.PerspectiveCamera(fov, w / h, 0.08, 240);
  cam.position.copy(toPos);
  cam.lookAt(toTgt);
  cam.updateMatrixWorld(true);
  cam.setViewOffset(w, h, 0, Math.round(Cam.centreShift(h, top, bottom)), w, h);
  cam.updateProjectionMatrix();
  return cam;
};
// panel heights as look.css sets them: folded on phones, open on tablets and computers; the last phone row has the notch
// and home bar of an installed app
const VIEWPORTS = [
  ['320x568', 320, 568, 100, 102],
  ['375x667', 375, 667, 100, 102],
  ['390x844', 390, 844, 100, 102],
  ['393x852 installed', 393, 852, 159, 136],
  ['375x667 open', 375, 667, 100, 262],
  ['540x900', 540, 900, 100, 102],
  ['822x900', 822, 900, 102, 263],
  ['667x375', 667, 375, 48, 60],
  ['844x390', 844, 390, 48, 60],
  ['1024x768', 1024, 768, 52, 213],
  ['1280x720', 1280, 720, 52, 191],
  ['1920x1080', 1920, 1080, 52, 191],
];
ok(Cam.VIEWS.map(v => v.label).join() === 'Aerial,Rows,Hillside,Close vine', 'The four preset views must be Aerial, Rows, Hillside, Close vine');
const slopes = [['bordeaux', cfgs['fr-bordeaux'].slopeDeg], ['mosel', cfgs['de-mosel'].slopeDeg], ['flat', 0], ['steepest', 28]];
for (const [vp, w, h, top, bottom] of VIEWPORTS) {
  for (const [regLbl, slope] of slopes) {
    const gy = ground(slope), o = { w, h, slopeDeg: slope, groundY: gy, top, bottom }, maxD = Cam.maxDistanceFor(o);
    const seen = (cam, x, y, z, lbl, view, sidesToo = true) => {
      const n = new THREE.Vector3(x, y, z).project(cam), sy = ((1 - n.y) / 2) * h;
      if (!sidesToo && Math.abs(n.x) > 1) return;
      ok(n.z < 1 && Math.abs(n.x) <= 1 && sy > top + 4 && sy < h - bottom - 4, `${vp} ${regLbl} ${view}: ${lbl} hidden (x=${n.x.toFixed(2)}, sy=${sy.toFixed(1)}, clear=[${top + 4}, ${h - bottom - 4}])`);
    };
    {
      const cam = makeCam(w, h, top, bottom, slope);
      for (const [lbl, px, up] of [['trunk-base-left', -1.2, 0], ['soil-contact', 0, 0], ['trunk-base-right', 1.2, 0], ['fruiting-zone', 0, 0.86]]) seen(cam, px, gy(px, 0) + up, 0, lbl, 'rows', false);
    }
    const near = makeCam(w, h, top, bottom, slope, 'close');
    for (const dx of [-0.55, -0.15, 0, 0.15, 0.55]) seen(near, Cam.CLOSE_X + dx, gy(Cam.CLOSE_X, 0) + 0.86, 0, 'close vine cordon/bunches', 'close');
    const cMid = new THREE.Vector3(Cam.CLOSE_X, gy(Cam.CLOSE_X, 0) + 0.88, 0).project(near);
    ok(Math.abs(cMid.x) < 0.05, `${vp} ${regLbl} close: vine must be horizontally centred (ndc.x=${cMid.x.toFixed(3)})`);
    for (const px of [-1.8, 1.8]) {
      const pp = new THREE.Vector3(px, gy(px, 0) + 0.88, 0).project(near);
      ok(Math.abs(pp.x) > 1.0, `${vp} ${regLbl} close: trellis post at x=${px} must stay outside isolated Close vine frame (ndc.x=${pp.x.toFixed(2)})`);
    }
    for (const view of ['aerial', 'hillside']) {
      const cam = makeCam(w, h, top, bottom, slope, view);
      for (const z of [0, -5, -10]) seen(cam, 0, gy(0, z) + 1, z, `row at ${z} m`, view);
    }
    for (const { id } of Cam.VIEWS) {
      const p = Cam.vineCameraPose(id, o), a = p.toPos.clone(), t = p.toTgt.clone();
      Cam.keepInBounds(a, t, gy, maxD, { r: a.distanceTo(t) });
      ok(a.distanceTo(p.toPos) < 1e-6 && t.distanceTo(p.toTgt) < 1e-6, `${vp} ${regLbl} ${id}: the limits must leave a preset view where it is`);
    }
  }
}
// The view from above really is from above, and the hillside view is a true low side slope profile
{
  const sphOf = (v, slope) => { const p = Cam.vineCameraPose(v, { w: 1280, h: 720, slopeDeg: slope, groundY: ground(slope), top: 52, bottom: 191 }); const s = new THREE.Spherical().setFromVector3(p.toPos.clone().sub(p.toTgt)); return { phi: THREE.MathUtils.radToDeg(s.phi), theta: THREE.MathUtils.radToDeg(s.theta) }; };
  const hMosel = sphOf('hillside', 13);
  ok(sphOf('aerial', 0).phi < 12 && hMosel.phi > 85 && hMosel.phi < 93 && Math.abs(Math.abs(hMosel.theta) - 90) < 1 && sphOf('rows', 0).phi > 80, `View angles: aerial from above, hillside true level side profile (phi=${hMosel.phi.toFixed(1)}, theta=${hMosel.theta.toFixed(1)}), rows at eye level`);
  ok(Cam.CLOSE_X === 0, 'Close vine must target the isolated centre vine (x=0, 1.8 m clear of posts)');
  // ta-v10-190: Close vine solo isolation renders only the single centre vine (v=3) with zero neighbours/back rows/posts
  {
    const sv = Vines.createVineyardScene({ south: false, slopeDeg: cfgs['de-mosel'].slopeDeg, dark: false });
    sv.update(Season.vineStateAt(cfgs['de-mosel'].model, cfgs['de-mosel'].model.ripe), 'blanc');
    sv.setSolo(true);
    const nearCam = makeCam(1280, 720, 52, 191, cfgs['de-mosel'].slopeDeg, 'close');
    sv.scene.updateMatrixWorld(true); nearCam.updateMatrixWorld(true); sv.scene.onBeforeRender(null, sv.scene, nearCam);
    const visVines = [];
    sv.scene.traverseVisible(o => { if (/^rowVine-/.test(o.name) && o.count > 0) visVines.push([o.name, o.count]); });
    ok(visVines.length === 1 && visVines[0][0] === 'rowVine-near-3' && visVines[0][1] === 1, `Close vine solo must draw only 1 isolated centre vine, got ${JSON.stringify(visVines)}`);
    ok(!sv.scene.getObjectByName('heroTrunks').visible && !sv.scene.getObjectByName('posts').visible && !sv.scene.getObjectByName('terraces').visible, 'Close vine solo must hide neighbour trunks, posts, and terraces');
    sv.setSolo(false);
    sv.dispose();
  }
  // ta-v10-191: WebGL & map stability — rest hidden map BEFORE makeRenderer(), keep MapLibre terrain intact during rest(), unhide #map before ensureAlive(), guard detached canvas & region map flights
  const enterBody = mainJs.slice(mainJs.indexOf('async function enterStudy('), mainJs.indexOf('async function exitStudy()'));
  const exitBody = mainJs.slice(mainJs.indexOf('async function exitStudy()'), mainJs.indexOf('async function memberGeom('));
  const restBody = mapJs.slice(mapJs.indexOf('export function rest('), mapJs.indexOf('let photosOn'));
  ok(enterBody.indexOf('M.rest(true)') > -1 && enterBody.indexOf('M.rest(true)') < enterBody.indexOf('makeRenderer('), 'enterStudy() must rest MapLibre BEFORE makeRenderer()');
  ok(mainJs.includes('if (cv !== canvas || state.disposingGL || !state.study) return;'), 'bindContextEvents() must ignore stale contextlost events from detached canvases');
  ok(restBody.includes('map.remove?.()') && !restBody.includes('setPixelRatio') && !restBody.includes('setTerrain('), 'map.js rest() must release MapLibre WebGL context via map.remove() instead of buggy dynamic setPixelRatio()');
  ok(exitBody.indexOf("app.classList.remove('study')") > -1 && exitBody.indexOf("app.classList.remove('study')") < exitBody.indexOf('await M.ensureAlive('), 'exitStudy() must unhide #map BEFORE calling M.ensureAlive()');
  ok(mainJs.includes('await flight.catch('), 'showRegion() must catch map flight errors so a map hiccup never fails a region page load');
}

// ---------------------------------------------------------------- 5c. Every row is real vines: leaves and bunches at every distance, inside the drawing budget
{
  const LEAF = [24, 14, 8], names = ['near', 'mid', 'far'], WHOLE = Math.round(1e3 * (Vines.VINES + Vines.DEPTH_ROWS * 20)) / 1e3;
  let worstTris = 0, worstCalls = 0;
  for (const [lbl, id] of [['bordeaux', 'fr-bordeaux'], ['mosel', 'de-mosel']]) {
    const { slopeDeg, model } = cfgs[id], v = Vines.createVineyardScene({ south: false, slopeDeg, dark: false }), gy = ground(slopeDeg);
    ok(!v.scene.getObjectByName('depthCanopy'), `${lbl}: rounded lumps are back in the rows behind`);
    const drawn = cam => { // what one picture costs, as the renderer counts it
      v.scene.updateMatrixWorld(true); cam.updateMatrixWorld(true); v.scene.onBeforeRender(null, v.scene, cam);
      let tris = 0, calls = 0; const rows = [];
      v.scene.traverseVisible(o => { if (!o.geometry) return; calls++; if (!o.isMesh) return; const g = o.geometry, n = Math.min(g.drawRange.count, (g.index || g.attributes.position).count) / 3; tris += n * (o.isInstancedMesh ? o.count : 1); if (/^rowVine-/.test(o.name)) rows.push(o); });
      worstTris = Math.max(worstTris, tris); worstCalls = Math.max(worstCalls, calls);
      ok(tris <= 320000 && calls <= 45, `${lbl}: one picture costs ${Math.round(tris)} triangles in ${calls} draw calls (limit 320,000 in 45)`);
      return rows;
    };
    const parts = (o, u) => { const { index, attributes, drawRange } = o.geometry; let n = 0; for (let i = 0; i < drawRange.count; i += 3) if (Math.abs(attributes.uv.getX(index.getX(i)) - u) < 0.01) n++; return n; };
    for (const [season, day, leaves, fruit] of [['winter', 15, false, false], ['flowering', model.flo, true, false], ['summer', model.ver + 20, true, true], ['ripe', model.ripe, true, true]]) {
      const st = v.update(Season.vineStateAt(model, day), 'noir'), leafMeshNow = v.scene.getObjectByName('leaves');
      const seenLevels = new Set();
      const check = (rows, where) => { for (const o of rows) {
        const [, lv, vi] = o.name.split('-'), d = names.indexOf(lv), [i0, i1] = leafMeshNow.userData.vineRange[vi], nl = parts(o, 0.125) / LEAF[d], nb = parts(o, 0.375); seenLevels.add(lv);
        ok(nl === i1 - i0 && (leaves ? nl > 90 : nl === 0), `${lbl} ${season} ${where}: ${o.name} shows ${nl} leaves, its front-row vine ${i1 - i0}`);
        ok(fruit ? nb >= 6 * 10 * 8 : nb === 0, `${lbl} ${season} ${where}: ${o.name} has ${nb} grape faces`);
        for (const k of ['position', 'normal', 'color']) { const a = o.geometry.attributes[k].array; let bad = 0; for (let i = 0; i < a.length; i++) if (!Number.isFinite(a[i]) || Math.abs(a[i]) > 3) bad++; ok(!bad, `${o.name}: ${bad} broken ${k} values`); }
      } };
      for (const [vp, w, h, top, bottom] of VIEWPORTS) for (const { id: view } of Cam.VIEWS) check(drawn(makeCam(w, h, top, bottom, slopeDeg, view)), `${vp} ${view}`);
      const high = drawn(makeCam(1280, 720, 52, 191, slopeDeg, 'aerial'));
      ok(high.reduce((n, o) => n + o.count, 0) === WHOLE, `${lbl} ${season}: from the air ${high.reduce((n, o) => n + o.count, 0)} vines are drawn, not ${WHOLE}`);
      // between the views: all round the block, low and high, close and far
      for (let a = 0; a < 12; a++) for (const [r, y] of [[2, 1.4], [5, 1.6], [9, 3], [16, 7], [30, 20]]) {
        const p = new THREE.Vector3(Math.sin(a * Math.PI / 6) * r, 0, -4 + Math.cos(a * Math.PI / 6) * r), t = new THREE.Vector3(0, gy(0, -4) + 1, -4); p.y = gy(p.x, p.z) + y;
        Cam.keepInBounds(p, t, gy, 60);
        const cam = new THREE.PerspectiveCamera(44, 1280 / 720, 0.08, 240); cam.position.copy(p); cam.lookAt(t); check(drawn(cam), `angle ${a * 30}, ${r} m`);
      }
      ok(seenLevels.size === 3, `${lbl} ${season}: only ${[...seenLevels]} were checked`);
      ok(st.activeLeaves === leafMeshNow.count, `${lbl} ${season}: front-row leaf count changed while looking around`);
    }
    v.dispose();
  }
  console.log(`   every row in leaf and fruit; dearest picture ${Math.round(worstTris)} triangles in ${worstCalls} draw calls`);
}

// ---------------------------------------------------------------- 5b. Moving around: main.js itself, with the real OrbitControls and a stand-in page
{
  const { OrbitControls } = await import(pathToFileURL(path.join(ROOT, 'vendor/three/OrbitControls.js')).href);
  const src = mainJs.slice(mainJs.indexOf('// Camera of the 3D vineyard'), mainJs.indexOf('function populateVineUI(cfg)'));
  const el = () => { const at = {}, cls = new Set(); return { at, hidden: false, textContent: '', dataset: {}, firstElementChild: { textContent: '' }, setAttribute: (k, v) => { at[k] = v; }, getAttribute: k => at[k],
    classList: { toggle: (c, on) => (on ? cls.add(c) : cls.delete(c)), contains: c => cls.has(c) } }; };
  const run = (slope, w, h, top, bottom, reduced) => {
    const L = {}, on = (k, f) => { (L[k] ||= []).push(f); }, fire = (k, e) => [...(L[k] || [])].forEach(f => f(e));
    const canvas = { ...el(), style: {}, clientWidth: w, clientHeight: h, addEventListener: on, removeEventListener: (k, f) => { L[k] = (L[k] || []).filter(x => x !== f); }, setPointerCapture() {}, releasePointerCapture() {},
      getBoundingClientRect: () => ({ top: 0, left: 0, bottom: h, right: w, width: w, height: h }), getRootNode: () => ({ addEventListener() {}, removeEventListener() {} }), ownerDocument: { addEventListener() {}, removeEventListener() {} } };
    const camera = new THREE.PerspectiveCamera(40, w / h, 0.001, 100); camera.position.set(0, 1, 3);
    const controls = new OrbitControls(camera, canvas); controls.enableDamping = !reduced; controls.dampingFactor = 0.065;
    const state = { study: true, studyKind: 'vineyard', vineView: 'rows', vineDrag: 'turn', vineMoved: false, vineFit: null, anim: null, vineCfg: { slopeDeg: slope }, vine: { groundY: ground(slope), scene: { fog: { near: 18, far: 122 } } } };
    const vUI = { root: el(), top: { getBoundingClientRect: () => ({ bottom: top, top: 0, height: top }) }, dock: { getBoundingClientRect: () => ({ top: h - bottom, bottom: h, height: bottom }) }, views: Cam.VIEWS.map(v => { const b = el(); b.dataset.view = v.id; return b; }), drag: el(), hint: el(), more: el() };
    vUI.hint.hidden = true;
    let now = 0; const stage = {};
    const api = new Function('THREE', 'Cam', 'state', 'canvas', 'camera', 'controls', 'vUI', 'reducedMotion', 'cancelAnim', 'frameVisible', 'requestRender', 'easeS', 'matchMedia', 'document', 'localStorage', 'performance', 'innerWidth', 'innerHeight', 'setTimeout', 'clearTimeout',
      `${src}\nreturn { applyVineView, holdVineCamera, nudgeVine, setVineDrag, vineTouched, refitVine, onVineKey, showVineHint, hideVineHint, foldVineDock, vineMotion };`)(
      THREE, Cam, state, canvas, camera, controls, vUI, () => reduced, () => { state.anim = null; }, () => camera.updateProjectionMatrix(), () => {}, k => k * k * (3 - 2 * k),
      q => ({ matches: /max-width/.test(q) ? w <= 719 || h <= 500 : w <= 719, addEventListener() {} }), { getElementById: () => ({ addEventListener: (k, f) => { stage[k] = f; } }) }, { setItem() {} }, { now: () => now }, w, h, () => 1, () => {});
    controls.addEventListener('start', api.vineTouched);
    const gy = ground(slope); let jump = 0, lowest = 9, prev = null, prevT = null;
    const frames = n => { for (let i = 0; i < n; i++) { now += 16.67; if (state.anim) state.anim(now); if (api.vineMotion.busy) api.vineMotion.step(16.67, camera.position, controls.target, reduced); if (controls.enableDamping) controls.update(); api.holdVineCamera();
      lowest = Math.min(lowest, camera.position.y - Cam.floorAt(camera.position.x, camera.position.z, gy)); const d = camera.position.distanceTo(controls.target);
      if (prev) jump = Math.max(jump, prev.distanceTo(camera.position) / Math.max(d, 1)); prev = camera.position.clone(); prevT = controls.target.clone(); } };
    const ptr = (type, id, x, y, o = {}) => fire(type, { pointerId: id, pointerType: 'touch', pageX: x, pageY: y, clientX: x, clientY: y, button: 0, preventDefault() {}, ...o });
    const drag = (dx, dy, o = {}) => { ptr('pointerdown', 1, w / 2, h / 2, o); for (let i = 1; i <= 12; i++) { ptr('pointermove', 1, w / 2 + (dx * i) / 12, h / 2 + (dy * i) / 12, o); frames(1); } ptr('pointerup', 1, w / 2 + dx, h / 2 + dy, o); frames(60); };
    const pinch = f => { const r0 = 60; ptr('pointerdown', 1, w / 2 - r0, h / 2); ptr('pointerdown', 2, w / 2 + r0, h / 2); for (let i = 1; i <= 12; i++) { const r = r0 * (1 + ((f - 1) * i) / 12); ptr('pointermove', 1, w / 2 - r, h / 2); ptr('pointermove', 2, w / 2 + r, h / 2); frames(1); } ptr('pointerup', 1, 0, 0); ptr('pointerup', 2, 0, 0); frames(60); };
    return { api, state, camera, controls, vUI, frames, drag, pinch, stage, canvas, key: (key, o = {}) => api.onVineKey({ key, target: {}, preventDefault() {}, ...o }), get jump() { return jump; }, clearJump() { jump = 0; prev = null; }, get lowest() { return lowest; }, dist: () => camera.position.distanceTo(controls.target) };
  };
  for (const [lbl, slope, w, h, top, bottom] of [['phone Mosel', cfgs['de-mosel'].slopeDeg, 390, 844, 100, 102], ['desktop Bordeaux', cfgs['fr-bordeaux'].slopeDeg, 1280, 720, 52, 191]]) {
    for (const reduced of [false, true]) {
      const t = run(slope, w, h, top, bottom, reduced), tag = `${lbl}${reduced ? ' reduced motion' : ''}`;
      const at = id => { const p = Cam.vineCameraPose(id, { w, h, slopeDeg: slope, groundY: ground(slope), top, bottom }); return t.camera.position.distanceTo(p.toPos) < 1e-3 && t.controls.target.distanceTo(p.toTgt) < 1e-3 && Math.abs(t.camera.fov - p.fov) < 1e-6; };
      t.api.applyVineView('rows', false); t.frames(2); ok(at('rows'), `${tag}: opens in Rows`);
      for (const a of Cam.VIEWS) for (const b of Cam.VIEWS) {
        t.api.applyVineView(a.id, true); t.frames(reduced ? 1 : 70); t.clearJump(); t.api.applyVineView(b.id, true); t.frames(reduced ? 1 : 70);
        ok(at(b.id) && !t.state.anim, `${tag}: ${a.id} to ${b.id} must arrive exactly`);
        if (!reduced) ok(t.jump < 0.16, `${tag}: ${a.id} to ${b.id} jumps ${t.jump.toFixed(2)} of its distance in one frame`);
        ok(t.vUI.views.filter(v => v.at['aria-pressed'] === 'true').length === 1 && t.vUI.views.find(v => v.at['aria-pressed'] === 'true').dataset.view === b.id, `${tag}: exactly the chosen view must read as pressed`);
      }
      // drags, pinches, buttons and keys in every view: they answer, stay in bounds, and Reset undoes them
      for (const v of Cam.VIEWS) {
        const back = () => { t.api.applyVineView(v.id, true); t.frames(reduced ? 1 : 70); ok(at(v.id), `${tag} ${v.id}: reset must come back exactly`); };
        back();
        const p0 = t.camera.position.clone(), g0 = t.controls.target.clone(); t.drag(w * 0.25, 0);
        ok((v.drag === 'move') === (g0.distanceTo(t.controls.target) > 0.05), `${tag} ${v.id}: one finger must ${v.drag}`); ok(p0.distanceTo(t.camera.position) > 0.05, `${tag} ${v.id}: a drag must answer`); back();
        const d0 = t.dist(); t.pinch(1.8); ok(t.dist() < d0 * 0.8, `${tag} ${v.id}: spreading two fingers must zoom in (${d0.toFixed(2)} to ${t.dist().toFixed(2)})`); back();
        t.pinch(0.6); ok(t.dist() > d0 * 1.1, `${tag} ${v.id}: pinching must zoom out`); back();
        t.api.nudgeVine({ zoom: -0.34 }); t.frames(reduced ? 1 : 60); ok(Math.abs(t.dist() / d0 - Math.exp(-0.34)) < 0.02, `${tag} ${v.id}: the + button must zoom one step (${(t.dist() / d0).toFixed(3)})`);
        t.key('ArrowLeft'); t.key('ArrowUp'); t.frames(40); t.key('ArrowRight', { shiftKey: true }); t.frames(40); t.key('0'); t.frames(reduced ? 1 : 70); ok(at(v.id), `${tag} ${v.id}: key 0 must reset`);
        t.stage.wheel({ target: t.canvas, deltaY: -300, deltaMode: 0, preventDefault() {}, stopPropagation() {} }); t.frames(60); ok(t.dist() < d0 * 0.9, `${tag} ${v.id}: scrolling must zoom`);
        for (const [dx, dy] of [[0, 600], [0, -900], [700, 300], [-1500, -200]]) { t.drag(dx, dy); t.api.setVineDrag(t.state.vineDrag === 'move' ? 'turn' : 'move'); }
        for (let i = 0; i < 14; i++) { t.api.nudgeVine({ zoom: -0.34 }); t.frames(6); } t.frames(60);
        for (let i = 0; i < 30; i++) { t.api.nudgeVine({ zoom: 0.34 }); t.frames(6); } t.frames(60);
        const g = t.controls.target; ok(Math.abs(g.x) <= Cam.BLOCK.half + 1e-6 && g.z <= 2.2 + 1e-6 && g.z >= Cam.BLOCK.back - 0.81 && t.dist() <= t.controls.maxDistance + 1e-6, `${tag} ${v.id}: the visitor must stay on the parcel`);
        back();
      }
      ok(t.lowest > -0.02, `${tag}: the camera must never go under the soil or into the leaves (${t.lowest.toFixed(2)} m)`);
      // folding and turning the phone refit an untouched view only
      t.api.foldVineDock(); ok(t.vUI.root.classList.contains('folded') === (w <= 719), `${tag}: the season panel starts folded on phones only`);
      t.key('2'); t.frames(reduced ? 1 : 70); t.canvas.clientWidth = h; t.canvas.clientHeight = w; t.api.refitVine(); t.frames(reduced ? 1 : 70);
      ok(!t.state.vineMoved && t.state.vineFit.w === h, `${tag}: turning the screen must fit the view again`);
      t.api.showVineHint(); ok(!t.vUI.hint.hidden && /turn/.test(t.vUI.hint.firstElementChild.textContent) && (w > 719) === /Keys/.test(t.vUI.hint.firstElementChild.textContent), `${tag}: the tip must fit the device`);
    }
  }
}
// Reachable controls, no blur over the moving picture, Expert only, stored for offline
const vineCss = lookCss.slice(lookCss.indexOf('/* ta-v10-151'), lookCss.indexOf('#gl-fallback { position'));
for (const c of ['v-zoom-in', 'v-zoom-out', 'v-drag', 'v-reset', 'v-help', 'v-view', 'v-more']) ok(mainJs.includes(c), `main.js must offer .${c}`);
ok(/\.v-btn \{[^}]*width: 48px; height: 48px/.test(vineCss) && /\.v-view \{[^}]*min-height: 44px/.test(vineCss) && /\.v-play \{[^}]*width: 44px; height: 44px/.test(vineCss) && /\.v-back \{[^}]*min-height: 44px/.test(vineCss), 'Vineyard buttons must be at least 44 px');
ok(!/(?<!-webkit-)backdrop-filter:\s*blur/.test(vineCss), 'Vineyard panels must not blur the moving picture');
ok(!/#(?:f6d58a|f2c862|e4c483)|228, 196, 131/i.test(vineCss), 'Vineyard panels must not use golden or yellow marks');
ok([...vineCss.matchAll(/font: \d+ ([\d.]+)px|font-size: ([\d.]+)px/g)].every(m => +(m[1] || m[2]) >= 11), 'Vineyard text must be at least 11 px');
ok(fs.readFileSync(path.join(ROOT, 'sw.js'), 'utf8').includes("'app/vinecam.js'"), 'sw.js must store app/vinecam.js for offline use');
ok(/className = 'expert-only'/.test(mainJs.slice(mainJs.indexOf('function ensureVineUI()'))) && /async function enterStudy\([^\n]*\n\s*if \(!isExpert\(\)/.test(mainJs), 'The 3D vineyard must stay Expert only');
// P0 (ta-v10-187): keep #vine-ui flex over .expert-only block, unclipped Close vine pill, terrain framing, and Beginner no-3D fallback
ok(/#app\.mode-expert\s+#vine-ui\.expert-only\s*\{\s*display:\s*flex/.test(vineCss), 'look.css must keep #vine-ui display:flex over #app.mode-expert .expert-only { display:block }');
ok(/#vine-ui \.v-view \{[^}]*flex:\s*1 0 auto/.test(vineCss), 'look.css #vine-ui .v-view must not squeeze Close vine with flex: 1 1 0');
const appCss = fs.readFileSync(path.join(ROOT, 'app/app.css'), 'utf8');
const noGlLine = appCss.match(/#app\.no-gl #stage::after\s*\{[^}]*\}/)?.[0] || '';
ok(noGlLine && !/\b3-?D\b/i.test(noGlLine), 'app.css no-gl fallback banner must not show 3D wording in Beginner');
const indexHtml = fs.readFileSync(path.join(ROOT, 'index.html'), 'utf8');
ok(/<canvas id="gl"[^>]*tabindex="-1"[^>]*aria-hidden="true"/.test(indexHtml), 'index.html #gl must start hidden from Beginner keyboard/a11y focus');
ok(mainJs.slice(mainJs.indexOf('async function buildTerrainScene('), mainJs.indexOf('// ---- labels')).includes('frameVisible()'), 'buildTerrainScene() must call frameVisible() to clear vineyard offset and frame terrain');
ok((mainJs.match(/createVineyardScene\(/g) || []).length === 2 && !/createVineyardScene/.test(immJs), 'One reusable vineyard scene, opened from main.js only (first opening and theme change)');
// Mosel default view slope legibility & dry-stone slate terraces
const moselSlope = cfgs['de-mosel'].slopeDeg;
const moselVineCheck = Vines.createVineyardScene({ south: false, slopeDeg: moselSlope, dark: false });
const terracesGrp = moselVineCheck.scene.getObjectByName('terraces');
ok(!!terracesGrp && terracesGrp.children.length > 0 && !!moselVineCheck.scene.getObjectByName('slateTerraceWalls'), 'Mosel steep slope scene must include dry-stone slate terrace walls');
moselVineCheck.dispose();
const moselCam = makeCam(1024, 768, 52, 213, moselSlope);
const pRowL = new THREE.Vector3(-2.4, Vines.groundY(-2.4, 0, moselSlope), 0).project(moselCam);
const pRowR = new THREE.Vector3(2.4, Vines.groundY(2.4, 0, moselSlope), 0).project(moselCam);
const pNear = new THREE.Vector3(0, Vines.groundY(0, 0, moselSlope), 0).project(moselCam);
const pFar = new THREE.Vector3(0, Vines.groundY(0, -6.6, moselSlope), -6.6).project(moselCam);
const rowRisePx = ((pRowR.y - pRowL.y) / 2) * 768;
const depthRisePx = ((pFar.y - pNear.y) / 2) * 768;
ok(rowRisePx >= 40 && depthRisePx >= 40, `Mosel default view slope must be clearly legible (rowRise=${rowRisePx.toFixed(1)}px, depthRise=${depthRisePx.toFixed(1)}px)`);
// Empty Places strip, mask removal, eager loading, narrow dark contrast override & GPU recovery guards
ok(lookCss.includes('#dock[hidden], #places:empty { display: none !important; }'), 'look.css must hide #dock[hidden] and #places:empty');
ok(!/#places[^{]*\{[^}]*(?:-webkit-)?mask\s*:/i.test(lookCss), 'look.css must not apply CSS mask to #places (prevents black empty strip)');
ok(lookJs.includes("id: 'dock', hidden: true") && lookJs.includes('!html.trim()'), 'look.js must start dock hidden and guard empty Places HTML');
ok(lookJs.includes('loading="eager"'), 'look.js must load Places strip images eagerly');
ok(lookJs.includes('topClear'), 'look.js placeDock() must guard toolbar overlap using topClear');
const paneBaseIdx = lookCss.indexOf('#sheet { --pane: rgba(20, 18, 23, .9); }');
const paneNarrowIdx = lookCss.indexOf('#sheet { --pane: rgba(14, 13, 18, .96);');
ok(paneBaseIdx > -1 && paneNarrowIdx > paneBaseIdx, 'look.css narrow dark #sheet --pane override must appear after line 497 base rule');
const mainSrc = fs.readFileSync(path.join(ROOT, 'app/main.js'), 'utf8');
const mapSrc = fs.readFileSync(path.join(ROOT, 'app/map.js'), 'utf8');
ok(mainSrc.includes('function releaseGL()') && mainSrc.includes('state.disposingGL'), 'main.js must implement releaseGL() with disposingGL guard');
ok(mainSrc.includes('async function exitStudy()') && mainSrc.includes('await M.ensureAlive('), 'main.js exitStudy() must be async and await M.ensureAlive before unhiding map');
ok(/addEventListener\('webglcontextlost',\s*e\s*=>\s*\{\s*e\.preventDefault\(\)/.test(mapSrc), 'map.js must call e.preventDefault() on webglcontextlost');
ok(mapSrc.includes('reviveP') && /ensureAlive/.test(mapSrc), 'map.js must serialize ensureAlive() with reviveP');

// ---------------------------------------------------------------- 6. 25-cycle create/update/dispose stress test
const cycleIds = ['fr-bordeaux', 'de-mosel', 'ar-mendoza'];
let instDisposed = 0;
for (let c = 0; c < 25; c++) {
  const cfg = cfgs[cycleIds[c % 3]];
  const sc = Vines.createVineyardScene({ south: cfg.south, slopeDeg: cfg.slopeDeg, dark: c % 2 === 1 });
  const days = [15, cfg.model.bud, cfg.model.flo, cfg.model.ver, cfg.model.harvest, 319];
  for (const d of days) sc.update(Season.vineStateAt(cfg.model, d), c % 3 === 1 ? 'blanc' : 'noir');
  sc.scene.traverse(o => {
    if (o.isInstancedMesh) {
      const orig = o.dispose.bind(o);
      o.dispose = () => { instDisposed++; orig(); };
    }
  });
  sc.dispose();
}
ok(instDisposed >= 25 * 8, `25-cycle dispose must call InstancedMesh.dispose() (got ${instDisposed})`);

// ---------------------------------------------------------------- 7. Negative price gate test
const PRICE_KEY = /^(?:price|prices|price_tier|price_range|cost|budget|pr)$/i;
const PRICE_KEY_SUB = /price/i;
const PRICE_TEXT = /\b(?:prices?|priced|pricing|price\s+tier|price\s+range|per\s+bottle)\b/i;
const CODE_CURRENCY = /[€£]\s*\d|\d\s*[€£]|\$\s*(?:\d{2,}|\d+\s*[–.-]\s*\d+|\s+\d+)|\b(?:EUR|USD|GBP)\s*\d|\d\s*(?:EUR|USD|GBP)\b/i;
const BAD_STRINGS = ['$24', '€18–25', '£15', 'USD 30', 'priced at', 'per bottle', 'mid price range'];
for (const bad of BAD_STRINGS) {
  ok(PRICE_TEXT.test(bad) || CODE_CURRENCY.test(bad), `Negative price test FAILED to catch forbidden text: "${bad}"`);
}
for (const badKey of ['price', 'price_tier', 'bottle_price', 'cost', 'budget']) {
  ok(PRICE_KEY.test(badKey) || PRICE_KEY_SUB.test(badKey), `Negative price test FAILED to catch forbidden key: "${badKey}"`);
}
for (const rel of ['app/season.js', 'app/vines.js', 'app/immersive.js', 'app/panel.js', 'app/pages.js', 'app/guide.js', 'app/map.js', 'app/explore.js']) {
  const src = fs.readFileSync(path.join(ROOT, rel), 'utf8').replace(/\/\*[\s\S]*?\*\//g, '').replace(/(^|[^:'"`\\])\/\/.*$/gm, '$1');
  src.split('\n').forEach((line, idx) => {
    if (/['"`>]/.test(line) && (PRICE_TEXT.test(line) || CODE_CURRENCY.test(line))) {
      fail.push(`Real price hit in ${rel}:${idx + 1}: ${line.trim().slice(0, 120)}`);
    }
  });
}

if (fail.length) {
  console.error(`Vineyard gate FAILED (${fail.length}):\n` + fail.join('\n'));
  process.exit(1);
}
console.log('Vineyard gate: passed (ta-v10-81: grounding/normals/raycast, Mosel slate terraces & slope, dense non-black leaves, smooth 8-sided berries, front row <80k tris, 375–1280px framing, Places mask/eager, narrow dark contrast, 25-cycle dispose, lazy GL + GPU recovery, harvest/badge/parcel/pause logic, Beginner labels, negative price test; ta-v10-151: four views on 12 screens and 4 slopes, touch/mouse/wheel/keys on real OrbitControls, limits, reset, reduced motion, fold, 44 px buttons).');
