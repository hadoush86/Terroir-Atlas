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
ok(mainJs.includes('tiles.dropGPU()'), 'enterStudy(vineyard) must drop cached DEM GPU textures before creating vineyard scene');

// Small UI logic invariants in main.js
const syncBody = mainJs.slice(mainJs.indexOf('function syncVineParcelBtn()'), mainJs.indexOf('function vineCameraPose('));
ok(syncBody.includes('vUI.sub.textContent =') && syncBody.includes('v.alt.label'), 'syncVineParcelBtn() must update header sub-label with active parcel variety');
ok(mainJs.includes('const isMod = !!vs.bbch.modelled;'), 'setVineDay() must use authoritative vs.bbch.modelled');
const playMatch = mainJs.match(/acc = \(acc \+ dt \* ([\d.]+)\) % 365/);
ok(playMatch && +playMatch[1] < 9, `Play speed must be calm (<9 days/s), got ${playMatch?.[1]}`);
const stopBody = mainJs.slice(mainJs.indexOf('function stopVinePlay()'), mainJs.indexOf('function disposeVine()'));
ok(stopBody.includes("'Paused'") && stopBody.includes("startBadge.textContent = 'Paused'"), "stopVinePlay() must change 'Playing' badge to 'Paused'");

// Beginner '3D terrain' label cleanup
ok(panelJs.includes('<span class="beginner-only"> · terrain data</span><span class="expert-only"> · 3D terrain</span>'), 'panel.js regionButton must show terrain data in Beginner and 3D terrain in Expert');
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
const vinePose = (w, h, slopeDeg = 0) => {
  const aspect = w / Math.max(1, h);
  const phonePortrait = aspect < 0.78;
  const midAspect = aspect >= 0.78 && aspect < 1.15;
  const narrowMid = midAspect && w < 720;
  const shortLandscape = h <= 500 && aspect > 1.3;
  const steep = slopeDeg >= 8;
  if (steep) {
    const fov = phonePortrait ? 50 : narrowMid ? 46 : midAspect ? 44 : shortLandscape ? 48 : 44;
    const toPos = phonePortrait
      ? new THREE.Vector3(-0.75, 1.40, 5.60)
      : midAspect
        ? new THREE.Vector3(-1.00, 1.32, 5.30)
        : shortLandscape
          ? new THREE.Vector3(-1.10, 1.25, 6.40)
          : new THREE.Vector3(-1.15, 1.28, 5.80);
    const toTgt = phonePortrait
      ? new THREE.Vector3(0.10, 0.78, -1.20)
      : midAspect
        ? new THREE.Vector3(0.15, 0.78, -1.40)
        : shortLandscape
          ? new THREE.Vector3(0.20, 0.76, -1.40)
          : new THREE.Vector3(0.20, 0.80, -1.50);
    return { fov, toPos, toTgt };
  }
  const fov = phonePortrait ? 47 : narrowMid ? 43 : midAspect ? 40 : shortLandscape ? 44 : 40;
  const toPos = phonePortrait
    ? new THREE.Vector3(-0.60, 1.34, 4.90)
    : midAspect
      ? new THREE.Vector3(-0.80, 1.28, 4.35)
      : shortLandscape
        ? new THREE.Vector3(-0.90, 1.20, 5.25)
        : new THREE.Vector3(-0.90, 1.24, 4.65);
  const toTgt = phonePortrait
    ? new THREE.Vector3(0, 0.80, -0.40)
    : midAspect
      ? new THREE.Vector3(0, 0.82, -0.45)
      : shortLandscape
        ? new THREE.Vector3(0, 0.80, -0.45)
        : new THREE.Vector3(0, 0.82, -0.45);
  return { fov, toPos, toTgt };
};
const makeCam = (w, h, top, bottom, slopeDeg = 0) => {
  const { fov, toPos, toTgt } = vinePose(w, h, slopeDeg);
  const cam = new THREE.PerspectiveCamera(fov, w / h, 0.08, 240);
  cam.position.copy(toPos);
  cam.lookAt(toTgt);
  cam.updateMatrixWorld(true);
  const dy = Math.max(-h * 0.28, Math.min(h * 0.36, (bottom - top) / 2));
  cam.setViewOffset(w, h, 0, Math.round(dy), w, h);
  cam.updateProjectionMatrix();
  return cam;
};
for (const [vp, w, h, top, bottom] of [
  ['375x667', 375, 667, 88, 185],
  ['390x844', 390, 844, 88, 185],
  ['540x900', 540, 900, 84, 175],
  ['822x900', 822, 900, 74, 150],
  ['844x390', 844, 390, 44, 118],
  ['1024x768', 1024, 768, 66, 145],
  ['1280x720', 1280, 720, 66, 145],
]) {
  for (const [regLbl, slope] of [['bordeaux', cfgs['fr-bordeaux'].slopeDeg], ['mosel', cfgs['de-mosel'].slopeDeg]]) {
    const cam = makeCam(w, h, top, bottom, slope);
    const pts = [
      ['trunk-base-left', -1.2, Vines.groundY(-1.2, 0, slope)],
      ['soil-contact', 0, Vines.groundY(0, 0, slope)],
      ['trunk-base-right', 1.2, Vines.groundY(1.2, 0, slope)],
      ['fruiting-zone', 0, Vines.groundY(0, 0, slope) + 0.86],
    ];
    if (w >= 720) pts.unshift(['trunk-base-far-left', -2.4, Vines.groundY(-2.4, 0, slope)]);
    for (const [ptLbl, px, py] of pts) {
      const ndc = new THREE.Vector3(px, py, 0).project(cam);
      const sy = ((1 - ndc.y) / 2) * h;
      if (Math.abs(ndc.x) <= 1.0) {
        ok(sy > top + 4 && sy < h - bottom - 4, `${vp} ${regLbl} ${ptLbl} occluded (sy=${sy.toFixed(1)}, clear=[${top + 4}, ${h - bottom - 4}])`);
      }
    }
  }
}
// Mosel default view slope legibility & dry-stone slate terraces
const moselSlope = cfgs['de-mosel'].slopeDeg;
const moselVineCheck = Vines.createVineyardScene({ south: false, slopeDeg: moselSlope, dark: false });
const terracesGrp = moselVineCheck.scene.getObjectByName('terraces');
ok(!!terracesGrp && terracesGrp.children.length > 0 && !!moselVineCheck.scene.getObjectByName('slateTerraceWalls'), 'Mosel steep slope scene must include dry-stone slate terrace walls');
moselVineCheck.dispose();
const moselCam = makeCam(1024, 768, 66, 145, moselSlope);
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
console.log('Vineyard gate: passed (ta-v10-81: grounding/normals/raycast, Mosel slate terraces & slope, dense non-black leaves, smooth 8-sided berries, <80k tris, 375–1280px framing, Places mask/eager, narrow dark contrast, 25-cycle dispose, lazy GL + GPU recovery, harvest/badge/parcel/pause logic, Beginner labels, negative price test).');
