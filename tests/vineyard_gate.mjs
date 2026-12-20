// Comprehensive verification gate for ta-v10-78 3D vineyard growing-season rebuild:
//   1. Expert-only UI/CSS/DOM gating (Beginner has zero 3D study / Window / leaf / BBCH entries)
//   2. Pilot region phenology & Southern Hemisphere shift (Bordeaux, Mosel, Mendoza, Marlborough, Stellenbosch)
//   3. BBCH 00-97 skeleton (7 principal stages, monotonic order, tasks, sources)
//   4. Variety colour resolution (single coherent variety, never alternating 'both' blocks)
//   5. Headless Three.js 3D scene structural & seasonal-pose checks (grounding, 3D leaves, tendrils,
//      no boundary lines, zero berries at flowering/post-harvest, mosaic colour change at veraison,
//      active triangles < 80,000 for iPhone performance budget)
//   6. Negative price gate test (confirms price/currency rules catch synthetic forbidden inputs)
// Run: node tests/vineyard_gate.mjs
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { register } from 'node:module';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const THREE_URL = new URL('../vendor/three/three.app.min.js', import.meta.url).href;
register('data:text/javascript,' + encodeURIComponent(
  `export async function resolve(s, c, n) { return s === 'three' ? { url: ${JSON.stringify(THREE_URL)}, shortCircuit: true } : n(s, c); }`
));

const THREE = await import(THREE_URL);
const Season = await import('../app/season.js');
const Vines = await import('../app/vines.js');

const fail = [];
const ok = (cond, msg) => { if (!cond) fail.push(msg); };
const readJSON = rel => JSON.parse(fs.readFileSync(path.join(ROOT, rel), 'utf8'));

// ---------------------------------------------------------------- 1. Expert-only gating checks
const lookCss = fs.readFileSync(path.join(ROOT, 'app/look.css'), 'utf8');
const mainJs = fs.readFileSync(path.join(ROOT, 'app/main.js'), 'utf8');
const immJs = fs.readFileSync(path.join(ROOT, 'app/immersive.js'), 'utf8');
for (const sel of ['#app:not(.mode-expert) #btn-study', '#app:not(.mode-expert) #btn-window', '#app:not(.mode-expert) [data-open-study]', '#app:not(.mode-expert) .r-season', '#app:not(.mode-expert) #vine-ui']) {
  ok(lookCss.includes(sel), `CSS gating missing selector: ${sel}`);
}
ok(!/new THREE\.WebGLRenderer/.test(fs.readFileSync(path.join(ROOT, 'app/vines.js'), 'utf8')), 'app/vines.js must NOT create a second WebGLRenderer');
ok(!/canvas\.vines|Vines\.draw/.test(immJs), 'app/immersive.js must not overlay second floating vines canvas');
ok(immJs.includes("mode-expert"), 'app/immersive.js must guard enter() to mode-expert');
ok(mainJs.includes('gl-fallback') && mainJs.includes('retryWebGL') && mainJs.includes('webglcontextlost'), 'app/main.js must provide GPU context-loss fallback and retry');
ok(mainJs.includes('At Budbreak') && mainJs.includes('Today'), 'app/main.js must provide labelled consistent start (Budbreak / Today)');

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

// ---------------------------------------------------------------- 3. Pilot regions phenology + hemisphere shift + grape colour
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
  const m = cfg.model;
  ok(cfg.south === p.south, `${p.id}: expected south=${p.south}, got ${cfg.south}`);
  ok(cfg.varieties.colour === p.colour, `${p.id}: expected colour="${p.colour}", got "${cfg.varieties.colour}"`);
  ok(cfg.varieties.colour !== 'both', `${p.id}: must not default to alternating 'both' blocks`);

  // Monotonic milestone ordering
  ok(m.bud < m.leafDev && m.leafDev < m.inflo && m.inflo < m.floStart && m.floStart <= m.flo && m.flo <= m.floEnd, `${p.id}: spring/flowering milestones out of order`);
  ok(m.floEnd < m.fruitSet && m.fruitSet < m.ver && m.ver < m.ripe && m.ripe < m.harvest && m.harvest < m.fallEnd && m.fallEnd < m.pruneDay, `${p.id}: fruit/ripen/senesc milestones out of order`);

  // Stage invariants
  const atFlo = Season.vineStateAt(m, m.flo);
  ok(atFlo.hasFlowers === true && atFlo.hasBerries === false, `${p.id}: flowering must show flowers and NO berries`);
  const atSet = Season.vineStateAt(m, m.fruitSet);
  ok(atSet.hasBerries === true && atSet.verProgress === 0, `${p.id}: fruit set must show small green berries`);
  const atVer = Season.vineStateAt(m, m.ver);
  ok(atVer.hasBerries === true && atVer.verProgress >= 0.45 && atVer.verProgress <= 0.60, `${p.id}: veraison must show colour change in progress (got ${atVer.verProgress})`);
  const atPostHarv = Season.vineStateAt(m, m.harvest);
  ok(atPostHarv.hasBerries === false, `${p.id}: harvest must remove crop`);
  const atNov = Season.vineStateAt(m, 319); // mid-Nov NH / mid-May SH
  ok(atNov.hasBerries === false && atNov.leafFall >= 0.85, `${p.id}: late autumn must have no hanging crop and advanced leaf fall (got leafFall=${atNov.leafFall})`);
  const atDec = Season.vineStateAt(m, 349); // mid-Dec NH / mid-Jun SH
  ok(atDec.pruned === true && atDec.hasBerries === false && atDec.leafFall === 1, `${p.id}: winter month must be pruned dormant wood with no berries`);
  const atJan = Season.vineStateAt(m, 15); // mid-Jan NH / mid-Jul SH
  ok(atJan.pruned === true && atJan.hasBerries === false, `${p.id}: mid-winter must be pruned dormant wood`);

  // Bordeaux mid-October check: autumn colour, no hanging crop
  if (p.id === 'fr-bordeaux') {
    const atOct = Season.vineStateAt(m, 288);
    ok(atOct.hasBerries === false && atOct.autumn >= 0.70, `fr-bordeaux mid-Oct must show autumn colours and no crop (autumn=${atOct.autumn})`);
    ok(m.modelled === true, 'fr-bordeaux must use modelled GFV/GSR dates from TerraClimate');
  }
  if (p.id === 'ar-mendoza') {
    ok(Season.label(m.flo, m, { month: 'short' }) === 'Dec', `ar-mendoza flowering expected in Dec, got ${Season.label(m.flo, m)}`);
    ok(Season.label(m.ver, m, { month: 'short' }) === 'Feb', `ar-mendoza veraison expected in Feb, got ${Season.label(m.ver, m)}`);
  }
  if (p.id === 'za-stellenbosch') {
    ok(m.modelled === false, 'za-stellenbosch (no monthly tile) must be honestly flagged illustrative (modelled=false)');
  }
  // Beginner summary has no BBCH codes
  const begText = Season.beginnerSummaryHTML(cfg);
  ok(!/\bBBCH\b/i.test(begText) && !/data-open-study/.test(begText), `${p.id}: Beginner seasonal text leaked BBCH or 3D control`);
}

// ---------------------------------------------------------------- 4. Headless 3D Vineyard Scene verification
const leafGeo = Vines.buildGrapeLeaf3D();
const leafTris = leafGeo.index.count / 3;
leafGeo.computeBoundingBox();
const leafSpanY = leafGeo.boundingBox.max.y - leafGeo.boundingBox.min.y;
ok(leafTris > 30, `3D grape leaf must have >30 triangles (got ${leafTris})`);
ok(leafSpanY > 0.12, `3D grape leaf must be non-flat 3D sculpted geometry (Y-span=${leafSpanY.toFixed(3)})`);

const vine = Vines.createVineyardScene({ south: false, slopeDeg: 2.1, dark: false });
for (const name of ['soilStrip', 'horizonHills', 'posts', 'trunks', 'cordons', 'wires', 'shadows', 'depthRows']) {
  ok(!!vine.scene.getObjectByName(name), `3D vineyard scene missing required group/mesh: ${name}`);
}
for (const grounded of ['posts', 'trunks', 'depthRows']) {
  const box = new THREE.Box3().setFromObject(vine.scene.getObjectByName(grounded));
  ok(box.min.y < -0.05, `${grounded} must be planted below ground (minY=${box.min.y.toFixed(3)})`);
}
// Ensure NO appellation boundary line objects exist
let foundBorder = false;
vine.scene.traverse(o => { if (/border|outline|boundary/i.test(o.name || '')) foundBorder = true; });
ok(!foundBorder, '3D vineyard scene must not contain appellation boundary lines');

const bdxModel = Season.model(readJSON('data/web/tiles/fr-bordeaux/meta.json').members['fr-bordeaux'].climate.monthly_tmean_c, 44.91, 'FR');
const poseChecks = [
  ['winter', 15, s => s.activeShoots === 0 && s.activeLeaves === 0 && s.activeBerries === 0 && s.activeFlorets === 0],
  ['budbreak', bdxModel.bud, s => s.activeShoots > 0 && s.activeBerries === 0 && s.activeFlorets === 0],
  ['flowering', bdxModel.flo, s => s.activeFlorets > 0 && s.activeBerries === 0 && s.activeTendrils > 0],
  ['fruitset', bdxModel.fruitSet + 2, s => s.activeBerries > 0 && s.activeFlorets === 0],
  ['veraison', bdxModel.ver, s => s.activeBerries > 0 && s.activeLeaves > 200],
  ['ripe', bdxModel.ripe, s => s.activeBerries > 0],
  ['oct', 288, s => s.activeBerries === 0 && s.activeLeaves > 100],
  ['nov', 319, s => s.activeBerries === 0 && s.activeLeaves === 0 && s.activeFallen > 20],
  ['dec', 349, s => s.activeShoots === 0 && s.activeLeaves === 0 && s.activeBerries === 0],
];

for (const [label, day, pred] of poseChecks) {
  const st = vine.update(Season.vineStateAt(bdxModel, day), 'noir');
  ok(pred(st), `Pose check failed for ${label} (day ${day}): ${JSON.stringify(st)}`);
  let activeTris = 0;
  vine.scene.traverse(o => {
    if (!o.isMesh || !o.geometry) return;
    const gTris = o.geometry.index ? o.geometry.index.count / 3 : o.geometry.attributes.position.count / 3;
    if (o.isInstancedMesh) {
      const a = o.instanceMatrix.array;
      let vis = 0;
      for (let i = 0; i < o.count; i++) if (Math.abs(a[i * 16]) + Math.abs(a[i * 16 + 5]) + Math.abs(a[i * 16 + 10]) > 1e-6) vis++;
      activeTris += gTris * vis;
    } else activeTris += gTris;
  });
  ok(activeTris < 80000, `Performance budget exceeded at ${label}: ${Math.round(activeTris)} tris >= 80,000`);
}
// Check mosaic berry colors actually differ on veraison day
vine.update(Season.vineStateAt(bdxModel, bdxModel.ver), 'noir');
const bArr = vine.scene.getObjectByName('berries').instanceColor.array;
let seenGreen = 0, seenDark = 0;
for (let i = 0; i < bArr.length; i += 3) {
  if (bArr[i + 1] > bArr[i] + 0.05) seenGreen++;
  else if (bArr[i] < 0.45 && bArr[i + 1] < 0.35) seenDark++;
}
ok(seenGreen > 10 && seenDark > 10, `Veraison berries must show colour change in progress (green=${seenGreen}, dark=${seenDark})`);
vine.dispose();

// ---------------------------------------------------------------- 5. Negative price gate test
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
// Ensure real season/vines/immersive/main code contains ZERO price/currency hits
for (const rel of ['app/season.js', 'app/vines.js', 'app/immersive.js', 'app/panel.js', 'app/pages.js', 'app/guide.js']) {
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
console.log('Vineyard gate: passed (Expert-only gating, BBCH 00-97, 5 pilot regions, 3D grounded scene, leaf geometry, mosaic veraison, <80k tris, negative price test).');
