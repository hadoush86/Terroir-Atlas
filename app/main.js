// Terroir Atlas: app controller. Routes: #/ (globe), #/c/<ISO>, #/r/<region-id>, #/g/<grape-id>.
import * as THREE from 'three';
import { OrbitControls } from '../vendor/three/OrbitControls.js';
import * as M from './map.js';
import * as Off from './offline.js';
import { TileLRU, slopeLift } from './terrain.js';
import { tileMeta } from './climate.js';
import * as Search from './search.js';
import { countrySheet, regionSheet, grapeSheet, grapeMapBox, corePointsBox, legendHTML, aboutHTML, APP_VERSION, regionLinks, syncTerrainNotes } from './panel.js';
import * as Somm from './somm.js';
import { plainId, storedId, getJSON, esc, makeUTM, reducedMotion, rname, localAlt, lvlName, norm, fmt, nearestArea, placed } from './util.js';
import { themePref, setTheme, onTheme, sceneBg } from './theme.js';
import { maybeTour, startTour, guideHTML, maybeCoachmark } from './guide.js';
import * as X from './explore.js';
import * as Fav from './favs.js';
import { cancelEntry } from './entry.js';
import * as FX from './fx.js';
import { isDark } from './theme.js';
import * as Win from './immersive.js';
import * as Styles from './styles.js';
import * as Pages from './pages.js';
import * as Nav from './nav.js';
import * as Season from './season.js';
import * as Vines from './vines.js';
import * as Cam from './vinecam.js';

const $ = s => document.querySelector(s);
const app = $('#app'), sheetBody = $('#sheet-body'), statusEl = $('#status');
let canvas = $('#gl');
// the layers a region opens with; every new region, every return from the 3D study and every close of the Window view
// starts from these again, so nothing chosen for one view carries into the next
const LAYERS0 = { soil: false, vineyards: true, slope: false, aspect: false, contours: false };
const COLOUR_LAYERS = ['soil', 'vineyards', 'slope', 'aspect']; // one colour layer at a time; contours go over any of them
function resetLayers() {
  Object.assign(state.layers, LAYERS0);
  document.querySelectorAll('[data-layer]').forEach(x => x.setAttribute('aria-pressed', String(!!state.layers[x.dataset.layer])));
  if (state.tile) { state.tile.compose(state.layers); updateLegend(); requestRender(); }
}
const state = { level: 'globe', country: null, region: null, study: false, studyKind: null, hasTile: false, layers: { ...LAYERS0 },
  tile: null, terrainScene: null, labels: [], dirty: true, anim: null, paused: false, contextLost: false, tool: null, prof: [],
  vine: null, vineCfg: null, vineDay: 0, vineColour: 'noir', vineView: 'rows', vineDrag: 'turn', vineMoved: false, vineFit: null, vinePlaying: false, vinePlayRaf: 0, vineStartLabel: 'At Budbreak' };
const isExpert = () => app.classList.contains('mode-expert');
// The map's "3D study" pill belongs to Expert: in Beginner it is taken out of the page, not only hidden (ta-v10-98).
const studyPill = document.getElementById('btn-study'), studyPlace = document.createComment('3D pill: Expert');
function placeStudyPill() { const [on, off] = isExpert() ? [studyPill, studyPlace] : [studyPlace, studyPill]; if (off.isConnected) off.replaceWith(on); }

// ---------------------------------------------------------------- renderer, camera, controls
let renderer, camera, controls, canvasRO = null;
const hasWebGL = (() => {
  try {
    const cv = document.createElement('canvas');
    const gl = cv.getContext('webgl2') || cv.getContext('webgl');
    if (!gl) return false;
    gl.getExtension('WEBGL_lose_context')?.loseContext();
    return true;
  } catch { return false; }
})();
const tiles = new TileLRU(3);
let maxPR = Math.min(devicePixelRatio || 1, 2), pr = maxPR;

function makeRenderer({ antialias = true } = {}) {
  if (!canvas) return;
  renderer = new THREE.WebGLRenderer({ canvas, antialias, powerPreference: 'default' });
  renderer.setPixelRatio(pr);
  renderer.outputColorSpace = THREE.SRGBColorSpace;
  resize();
}
function resize() {
  if (!canvas || !renderer || state.contextLost) return;
  const w = canvas.clientWidth, h = canvas.clientHeight;
  if (!w || !h) return;
  renderer.setSize(w, h, false);
  FX.setResolution(w, h);
  if (camera) { camera.aspect = w / h; frameVisible(); refitVine(); }
  state.dirty = true;
}
/** Shift the projection centre to the middle of the unobstructed viewport so the scene never sits under glass. */
function frameVisible() {
  if (!canvas || !camera) return null;
  const w = canvas.clientWidth, h = canvas.clientHeight; if (!w || !h) return null;
  const c = canvas.getBoundingClientRect();
  let top = 0, bottom = 0, side = 0;
  let dy;
  if (state.study && state.studyKind === 'vineyard') {
    const vt = document.querySelector('#vine-ui .v-top')?.getBoundingClientRect();
    const vd = document.querySelector('#vine-ui .v-dock')?.getBoundingClientRect();
    const vh = document.querySelector('#vine-ui .v-hint');
    const vhr = vh && !vh.hidden && vh.offsetHeight ? vh.getBoundingClientRect() : null;
    const vs = w <= 719 ? document.querySelector('#vine-ui .v-side')?.getBoundingClientRect() : null;
    top = vt ? Math.max(0, vt.bottom - c.top) : 0;
    const lowTop = Math.min(...[vd?.top, vhr?.top, vs?.height ? vs.top : null].filter(x => Number.isFinite(x)));
    bottom = Number.isFinite(lowTop) ? Math.max(0, c.bottom - lowTop) : 0;
    dy = Cam.centreShift(h, top, bottom);
  } else {
    const bar = document.getElementById('topbar').getBoundingClientRect();
    const sh = document.getElementById('sheet'), sr = sh.getBoundingClientRect();
    const overlay = getComputedStyle(sh).position === 'fixed';
    const isTerrain = state.study && state.studyKind === 'terrain';
    const tb = isTerrain ? document.getElementById('toolbar') : null;
    const tbr = tb && !tb.hidden && tb.offsetHeight ? tb.getBoundingClientRect() : null;
    const dk = isTerrain ? document.getElementById('dock') : null;
    const dkr = dk && !dk.hidden && !dk.classList.contains('off') && dk.offsetHeight ? dk.getBoundingClientRect() : null;
    top = Math.max(0, (tbr ? Math.max(bar.bottom, tbr.bottom) : bar.bottom) - c.top);
    bottom = overlay ? Math.max(0, c.bottom - sr.top) : (dkr ? Math.max(0, c.bottom - dkr.top) : 0);
    side = !overlay && sr.width > 0 && sr.left > c.left + w * 0.4 ? Math.max(0, c.right - sr.left) : 0;
    dy = THREE.MathUtils.clamp((bottom - top) / 2, -h * 0.24, h * 0.26);
  }
  const dx = Math.round(side / 2);
  if (Math.abs(dy) < 2 && !dx) camera.clearViewOffset(); else camera.setViewOffset(w, h, dx, Math.round(dy), w, h);
  camera.updateProjectionMatrix();
  state.dirty = true;
  return { w, h, top, bottom, side };
}
let loopRaf = 0;
function scheduleLoop() { if (!loopRaf && !state.paused && !state.contextLost) loopRaf = requestAnimationFrame(loop); }
const requestRender = () => { state.dirty = true; scheduleLoop(); };

camera = new THREE.PerspectiveCamera(40, 1, 0.001, 100);
// opening: start far out over the Atlantic and sweep in to Europe on the first globe view
let intro = !reducedMotion();
camera.position.set(0, 1, 3); // the 3D study places it when a block opens

function setupControls() {
  controls?.dispose();
  controls = new OrbitControls(camera, canvas);
  controls.enableDamping = !reducedMotion();
  controls.dampingFactor = 0.065;
  controls.addEventListener('change', () => { tuneGlobeSpeed(); requestRender(); });
  controls.addEventListener('start', () => { cancelAnim(); grab.stop(); if (vineOpen()) vineTouched(); });
  controls.addEventListener('end', () => { if (vineOpen() && vineFrom?.distanceTo(camera.position) < 1e-3) state.vineMoved = false; }); // a tap moves nothing
}

// ---------------------------------------------------------------- render loop (on demand, paused when hidden)
let frames = [], last = performance.now(), ctlAcc = 0, ctlLast = performance.now();
function loop(t) {
  loopRaf = 0;
  if (state.paused || state.contextLost || !renderer) return;
  let keepGoing = false;
  if (state.anim) { state.anim(t); state.dirty = true; keepGoing = true; }
  if (FX.tick(t)) { state.dirty = true; keepGoing = true; }
  if (grab.step(t)) { state.dirty = true; keepGoing = true; }
  if (vineOpen() && controls && vineMotion.busy) { vineMotion.step(Math.min(t - vineT, 50), camera.position, controls.target, reducedMotion()); state.dirty = true; keepGoing = true; }
  vineT = t;
  if (controls?.enableDamping && state.study) {
    ctlAcc = Math.min(ctlAcc + (t - ctlLast), 100); ctlLast = t;
    while (ctlAcc >= 16.67) { if (controls.update()) { state.dirty = true; keepGoing = true; } ctlAcc -= 16.67; }
  }
  const win = Win.on && state.level === 'region' && state.terrainScene;
  if (win && Win.frame(t)) { state.dirty = true; keepGoing = true; }
  if (!state.dirty) { last = t; if (keepGoing) scheduleLoop(); return; }
  state.dirty = false;
  const isVine = state.level === 'region' && state.study && state.studyKind === 'vineyard' && state.vine?.scene;
  const scene = isVine ? state.vine.scene : (state.level === 'region' && state.study && state.terrainScene);
  if (!scene) return;
  if (renderer.toneMapping !== THREE.ACESFilmicToneMapping) renderer.toneMapping = THREE.ACESFilmicToneMapping;
  if (isVine) renderer.toneMappingExposure = isDark() ? 0.96 : 1.0;
  if (isVine) holdVineCamera();
  renderer.render(scene, camera);
  if (!win && !isVine) placeLabels();
  const dt = t - last; last = t;
  if (dt < 200) { frames.push(dt); if (frames.length > 40) frames.shift(); }
  if (frames.length === 40) {
    const avg = frames.reduce((a, b) => a + b, 0) / 40;
    if (avg > 34 && pr > 1) { pr = Math.max(1, pr - 0.25); renderer.setPixelRatio(pr); resize(); frames = []; }
    else if (!isVine && avg < 12 && pr < maxPR) { pr = Math.min(maxPR, pr + 0.25); renderer.setPixelRatio(pr); resize(); frames = []; }
  }
  if (keepGoing || state.dirty || win) scheduleLoop();
}
document.addEventListener('visibilitychange', () => {
  state.paused = document.hidden;
  if (document.hidden) stopVinePlay();
  state.dirty = true;
});

function showGLFallback(msg) {
  let fb = document.getElementById('gl-fallback');
  if (!fb) {
    fb = document.createElement('div');
    fb.id = 'gl-fallback';
    fb.setAttribute('role', 'alert');
    fb.innerHTML = `<div class="glf-card glass"><h3>3D graphics interrupted</h3><p class="glf-msg"></p>
      <div class="btn-row"><button type="button" class="btn primary" id="glf-retry">Retry 3D view</button><button type="button" class="btn" id="glf-back">Back to region</button></div></div>`;
    document.getElementById('stage').appendChild(fb);
    fb.querySelector('#glf-retry').addEventListener('click', retryWebGL);
    fb.querySelector('#glf-back').addEventListener('click', () => { hideGLFallback(); exitStudy(); });
  }
  fb.querySelector('.glf-msg').textContent = msg || 'The device paused the 3D view to free graphics memory. Retry to restore it, or return to the region page.';
  fb.hidden = false;
}
function hideGLFallback() { const fb = document.getElementById('gl-fallback'); if (fb) fb.hidden = true; }

let studyEpoch = 0;

async function retryWebGL() {
  const ep = ++studyEpoch;
  const prevKind = state.studyKind || 'vineyard';
  const prevDay = state.vineDay;
  const prevCol = state.vineColour;
  hideGLFallback();
  try {
    disposeVine();
    dropTerrain();
    try { tiles.dropGPU(); } catch {}
    if (mapOK) { state.studyRested = true; M.rest(true); }
    await new Promise(r => setTimeout(r, 350));
    if (ep !== studyEpoch) return;
    state.contextLost = false;
    state.paused = document.hidden;
    try { controls?.dispose(); } catch {}
    controls = null;
    try { renderer?.dispose(); } catch {}
    renderer = null;
    if (canvas?.parentNode) {
      const fresh = canvas.cloneNode(false);
      canvas.replaceWith(fresh);
      canvas = fresh;
      canvasRO?.disconnect();
      canvasRO = new ResizeObserver(resize);
      canvasRO.observe(canvas);
      bindCanvasEvents(canvas);
    }
    pr = 1;
    makeRenderer({ antialias: false });
    setupControls();
    const newGl = renderer?.getContext?.();
    if (!newGl || newGl.isContextLost?.()) throw new Error('WebGL context remained lost after retry');
    if (state.level === 'region' && state.region && isExpert()) {
      state.study = false;
      const ok = await enterStudy(prevKind, { day: prevDay, colour: prevCol, retried: true });
      if (ep !== studyEpoch) return;
      if (!ok) throw new Error('3D study re-entry returned false');
      requestRender();
    } else {
      route();
    }
  } catch (err) {
    if (ep !== studyEpoch) return;
    console.warn('WebGL retry failed', err);
    state.contextLost = true;
    showGLFallback('Could not restart the 3D view on this device right now. Tap Back to region to return to the map.');
  }
}

function releaseGL() {
  state.disposingGL = true;
  try { controls?.dispose(); } catch {}
  controls = null;
  try { tiles.dropGPU(); } catch {}
  let gl = null;
  try { gl = renderer?.getContext?.(); } catch {}
  try { renderer?.dispose(); } catch {}
  try { gl?.getExtension?.('WEBGL_lose_context')?.loseContext(); } catch {}
  renderer = null;
  if (canvas?.parentNode) {
    const fresh = canvas.cloneNode(false);
    canvas.replaceWith(fresh);
    canvas = fresh;
    canvasRO?.disconnect();
    canvasRO = new ResizeObserver(resize);
    canvasRO.observe(canvas);
    bindCanvasEvents(canvas);
  }
  state.contextLost = false;
  state.disposingGL = false;
}

function bindContextEvents(cv) {
  cv.addEventListener('webglcontextlost', e => {
    e.preventDefault();
    if (cv !== canvas || state.disposingGL || !state.study) return;
    stopVinePlay();
    state.paused = true;
    state.contextLost = true;
    try { tiles.dropGPU(); } catch {}
    if (!state.autoRetried) {
      state.autoRetried = true;
      retryWebGL();
      return;
    }
    showGLFallback('Graphics context lost on this device. Tap Retry 3D view to restore the vineyard, or go Back to region.');
  });
  cv.addEventListener('webglcontextrestored', async () => {
    if (cv !== canvas || state.disposingGL) return;
    state.contextLost = false;
    state.paused = document.hidden;
    hideGLFallback();
    if (state.level === 'region' && state.study && isExpert()) {
      const kind = state.studyKind || 'vineyard', day = state.vineDay, col = state.vineColour;
      disposeVine();
      state.study = false;
      await enterStudy(kind, { day, colour: col });
    }
  });
}
canvasRO = new ResizeObserver(resize);
canvasRO.observe(canvas);
bindContextEvents(canvas);

// ---------------------------------------------------------------- camera flights
function cancelAnim() { state.anim = null; }
/** Camera flight. On the globe the path is a great circle with a zoom-out "hop" for long jumps (as map apps do),
 *  distance interpolated in log space so the approach decelerates evenly, and a duration that grows with the
 *  angle travelled and the zoom change instead of a fixed time. Elsewhere a plain eased move. */
const ease = k => k < .5 ? 16 * k ** 5 : 1 - Math.pow(-2 * k + 2, 5) / 2; // easeInOutQuint: soft start, soft landing
const easeS = k => k * k * (3 - 2 * k);
function fly(toPos, toTarget, ms, plain = false) {
  if (!controls) return Promise.resolve(); // no WebGL: nothing to move
  if (reducedMotion()) { camera.position.copy(toPos); controls.target.copy(toTarget); controls.update(); requestRender(); return Promise.resolve(); }
  const p0 = camera.position.clone(), t0 = controls.target.clone();
  const onGlobe = !plain && (state.level === 'globe' || state.level === 'country');
  const d0 = p0.length(), d1 = toPos.length();
  const ang = p0.angleTo(toPos); // radians on the globe
  const zoom = Math.abs(Math.log(d1 / d0));
  if (ms == null) ms = onGlobe ? THREE.MathUtils.clamp(900 + ang * 650 + zoom * 520, 900, 2800) : 1200;
  // altitude hop: only for long jumps that end close to the surface, never higher than the start's comfort zone
  const hop = onGlobe ? Math.max(0, Math.min(1.6, ang * 0.9) - Math.max(0, Math.min(d0, d1) - 1) * 0.6) : 0;
  const q0 = new THREE.Quaternion(), q1 = new THREE.Quaternion().setFromUnitVectors(p0.clone().normalize(), toPos.clone().normalize());
  const dir0 = p0.clone().normalize(), q = new THREE.Quaternion();
  const start = performance.now();
  return new Promise(res => {
    state.anim = (t) => {
      const k = Math.min(1, (t - start) / ms), e = ease(k);
      if (onGlobe) {
        // rotate mostly while high, zoom mostly at the start (out) and the end (in)
        const er = easeS(THREE.MathUtils.clamp((k - 0.08) / 0.84, 0, 1));
        q.slerpQuaternions(q0, q1, er);
        const d = Math.exp(THREE.MathUtils.lerp(Math.log(d0), Math.log(d1), e)) + hop * Math.sin(Math.PI * k) * Math.min(d0, d1) * 0.55;
        camera.position.copy(dir0).applyQuaternion(q).multiplyScalar(d);
      } else camera.position.lerpVectors(p0, toPos, e);
      controls.target.lerpVectors(t0, toTarget, e);
      controls.update();
      if (k >= 1) { state.anim = null; res(); }
    };
  });
}

/** Globe drag: the point you touch stays under your finger at every zoom (as in Maps), instead of a fixed
 *  degrees-per-pixel rate. Release glides on with a time-based decay (same feel at any frame rate). */
const grab = (() => {
  const ray = new THREE.Raycaster(), ndc = new THREE.Vector2(), sphere = new THREE.Sphere(new THREE.Vector3(), 1);
  let id = null, p0 = null, hist = [], vel = null, tPrev = 0;
  const on = () => state.level !== 'region';
  function surf(e) {
    const r = canvas.getBoundingClientRect();
    ndc.set(((e.clientX - r.left) / r.width) * 2 - 1, -((e.clientY - r.top) / r.height) * 2 + 1);
    ray.setFromCamera(ndc, camera);
    const hit = ray.ray.intersectSphere(sphere, new THREE.Vector3());
    if (hit) return hit.normalize();
    // off the globe: use the nearest point of the rim, so dragging past the edge still turns it
    const c = ray.ray.closestPointToPoint(new THREE.Vector3(), new THREE.Vector3());
    return c.lengthSq() ? c.normalize() : null;
  }
  function rotate(q) {
    camera.position.applyQuaternion(q);
    const lat = Math.asin(THREE.MathUtils.clamp(camera.position.y / camera.position.length(), -1, 1));
    if (Math.abs(lat) > 1.45) { camera.position.applyQuaternion(q.invert()); return; } // stay off the poles
    camera.lookAt(0, 0, 0); controls.update(); requestRender();
  }
  const pointers = new Set();
  canvas.addEventListener('pointerdown', e => {
    pointers.add(e.pointerId); vel = null;
    if (!on() || pointers.size > 1) { id = null; return; }
    cancelAnim(); id = e.pointerId; p0 = surf(e); hist = [];
  });
  canvas.addEventListener('pointermove', e => {
    if (e.pointerId !== id || !p0 || pointers.size > 1) return;
    const p1 = surf(e); if (!p1) return;
    // turning the camera by (p1 -> p0) brings the touched point back under the finger
    const q = new THREE.Quaternion().setFromUnitVectors(p1, p0);
    rotate(q);
    hist.push([performance.now(), q.clone()]); if (hist.length > 6) hist.shift();
    p0 = surf(e) || p0;
  });
  const up = e => {
    pointers.delete(e.pointerId);
    if (e.pointerId !== id) return; id = null;
    const now = performance.now(), recent = hist.filter(h => now - h[0] < 90);
    if (recent.length >= 2 && !reducedMotion()) {
      const dt = (recent.at(-1)[0] - recent[0][0]) || 16;
      const q = new THREE.Quaternion(); recent.forEach(h => q.premultiply(h[1]));
      const ax = new THREE.Vector3(q.x, q.y, q.z), s = ax.length();
      if (s > 1e-6) { const ang = 2 * Math.atan2(s, q.w); vel = { axis: ax.normalize(), w: Math.min(ang / dt, 0.006) }; tPrev = now; }
    }
  };
  canvas.addEventListener('pointerup', up); canvas.addEventListener('pointercancel', up);
  return {
    stop() { vel = null; },
    step(t) {
      if (!vel || !on()) { vel = null; return false; }
      const dt = Math.min(t - tPrev, 50); tPrev = t;
      vel.w *= Math.exp(-dt / 260); // glide time constant ~0.26 s
      if (vel.w < 0.00002) { vel = null; return false; }
      rotate(new THREE.Quaternion().setFromAxisAngle(vel.axis, vel.w * dt));
      return true;
    } };
})();

/** Drag sensitivity that follows altitude: near the surface one finger-width moves a few kilometres, not a continent. */
function tuneGlobeSpeed() {
  if (state.level === 'region' || !controls) return;
  const d = camera.position.length();
  controls.rotateSpeed = THREE.MathUtils.clamp((d - 1) * 0.32, 0.035, 0.42);
  controls.zoomSpeed = THREE.MathUtils.clamp(0.35 + (d - 1) * 0.15, 0.35, 0.7);
}

function globeLimits() {
  if (!controls) return;
  controls.enableRotate = false; // one-finger drag is handled by grab (point stays under the finger)
  controls.minDistance = 1.08; controls.maxDistance = 6; controls.enablePan = false;
  controls.zoomToCursor = false; controls.panSpeed = 1;
  tuneGlobeSpeed();
  controls.maxPolarAngle = Math.PI; controls.minPolarAngle = 0;
  camera.near = 0.001; camera.far = 100; camera.updateProjectionMatrix();
}

// ---------------------------------------------------------------- levels
/** Space the map keeps clear for the glass: the bar on top, the bottom sheet on phones, the side panel on wide screens. */
function mapPadding() {
  const c = $('#stage').getBoundingClientRect();
  const bar = document.getElementById('topbar').getBoundingClientRect();
  const sh = document.getElementById('sheet'), sr = sh.getBoundingClientRect();
  const folded = document.body.classList.contains('side-mini') && getComputedStyle(document.getElementById('side-fold') || sh).display !== 'none';
  const isSide = !folded && sr.width > 0 && sr.width < c.width * 0.65 && sr.left > c.left + c.width * 0.35;
  const isBottom = !folded && !isSide && sr.height > 0 && sr.top > c.top + c.height * 0.25 && sr.top < c.bottom;
  const side = isSide ? Math.max(0, c.right - sr.left) : 0;
  const bottom = isBottom ? Math.max(0, c.bottom - sr.top) : 0;
  const dock = document.getElementById('dock');
  const pl = dock && !dock.hidden ? document.getElementById('places')?.getBoundingClientRect() : null;
  const strip = pl && pl.height && pl.top > c.top + c.height * 0.45 ? Math.max(0, c.bottom - pl.top - bottom + 8) : 0;
  // the title block over the map: frame below it, so an area's name on the map never sits under the page title
  const hero = document.getElementById('hero')?.getBoundingClientRect();
  const top = Math.max(0, bar.bottom - c.top, hero && hero.height && hero.left < c.left + c.width / 2 ? hero.bottom - c.top - 8 : 0);
  const sc = v => Math.round(Math.min(v, c.height * 0.45));
  return { top: sc(top + 16), bottom: sc(bottom + strip + 16), left: 16 + Math.round(Math.min(56, c.width * 0.06)), right: Math.round(side + 16 + (innerWidth > 600 ? 56 : 0)) };
}
let mapOK = false;
async function initGlobe() {
  if (mapOK) return;
  statusEl.textContent = 'Loading map…';
  await M.init($('#map'), { dark: isDark(), center: intro ? [-48, 18] : [12, 38], zoom: intro ? 0.9 : 1.9, padding: mapPadding,
    onPick: hit => { location.hash = hit.kind === 'region' ? `#/r/${hit.id}` : `#/c/${hit.id}`; } });
  mapOK = true;
  statusEl.textContent = '';
  new ResizeObserver(() => M.resize()).observe($('#map'));
  // the credit button moves out of the way when the panel or the strip of places changes size
  const ro = new ResizeObserver(() => M.refreshCredit());
  for (const el of [$('#sheet'), $('#dock')]) if (el) ro.observe(el);
  syncSaver();
}

async function showGlobe() {
  endProfile();
  Win.setRegion(null); await exitStudy();
  state.level = 'globe'; state.country = null; state.region = null; dropTerrain();
  app.className = app.className.replace(/level-\w+/, 'level-globe');
  setMapFilter(null);
  M.select({});
  $('#toolbar').hidden = true; $('#legend').hidden = true; clearLabels();
  const cs = await getJSON('data/web/countries.json');
  const wine = cs; // countries without current wine production are left out at build time
  // counted from the region list, so the number is right without the globe too (it read 0 on devices without WebGL)
  const n3d = (await getJSON('data/web/regions.json')).filter(r => r.tile).length;
  setSheet(`<h1>Terroir Atlas</h1><p class="sub">Wine regions on real terrain: satellite imagery over Copernicus elevation.</p>
    <p class="beginner-only">Tap a country or a wine area on the map, or search for a region, village or grape (synonyms work, e.g. Cannonau or Kékfrankos).
    ${mapOK ? `Come closer and the names of the wine areas appear; tilt with two fingers to see the slopes. Expert mode adds borders and more detail, with soil, slope and aspect for ${n3d} regions.` : `${n3d} regions also have a terrain view under Expert, on devices that can show it.`}</p>
    <p><a class="rowbtn" href="#/help" style="text-decoration:none">New here? <b>How to use the atlas</b> ›</a></p>
    <p><a class="rowbtn" href="#/s" style="text-decoration:none">Browse by <b>wine style</b>: red, white, sparkling, sweet… ›</a></p>
    <p><a class="rowbtn" href="#/grapes" style="text-decoration:none">Browse <b>grapes</b>: varieties, colours and wine rules ›</a></p>
    ${Fav.list().length ? `<h2>Your favourites</h2>${Fav.rows(Fav.list().slice(0, 5))}${Fav.list().length > 5 ? `<a class="link" href="#/fav">All ${Fav.list().length} favourites ›</a>` : ''}` : ''}
    <h2>Countries (${wine.length})</h2>
    ${wine.sort((a, b) => a.name.localeCompare(b.name)).map(c => `<button class="rowbtn" data-go="#/c/${c.iso}">${esc(c.name)} ${localAlt(c.local, c.iso) ? `<span class="src">${esc(c.local)}</span>` : ""}</button>`).join('')}
`, 'Terroir Atlas');
  setPins(mapOK ? (await getJSON('data/web/countries.json')).map(c => ({ href: `#/c/${c.iso}`, label: c.name })) : []);
  crumbs([]);
  const first = intro; intro = false;
  await M.toWorld(first).catch(e => console.warn('Map world flight skipped', e));
}

/** The wine-growing part of a country (not its whole territory), trimmed to the mainland cluster. */
async function wineBox(iso) {
  const pts = (await getJSON('data/web/regions.json')).filter(r => r.c === iso && r.xy).map(r => r.xy);
  return corePointsBox(pts);
}

async function showCountry(iso) {
  const cname = (await getJSON('data/web/countries.json')).find(c => c.iso === iso)?.name;
  if (!cname) return notFound(`No wine country with the code “${iso}”`);
  Win.setRegion(null); await exitStudy();
  endProfile();
  state.level = 'country'; state.country = iso; state.region = null; dropTerrain();
  app.className = app.className.replace(/level-\w+/, 'level-country');
  $('#toolbar').hidden = true; $('#legend').hidden = true; clearLabels();
  const own = (await getJSON('data/web/regions.json')).filter(r => r.c === iso);
  setMapFilter(null);
  M.select({ country: iso, labelAll: own.length <= 25 ? own.map(r => r.id) : null });
  setSheet(await countrySheet(iso), cname, ['c', iso, cname]);
  if (state.country !== iso) return;
  // pins and crumbs belong to this country at once, not after the flight (Lebanon's pins stayed on France)
  const regs = (await getJSON('data/web/regions.json')).filter(r => r.c === iso && r.xy);
  setPins(regs.slice(0, 200).map(r => ({ id: r.id, label: `${rname(r)}, ${lvlName(r.lvl, r.c)}` })));
  crumbs([[cname, `#/c/${iso}`]]);
  const bb = await wineBox(iso);
  if (bb) await M.toCountry(bb).catch(e => console.warn('Map country flight skipped', e));
}

/** A link that leads nowhere (a mistyped or retired address): say so plainly and offer the way home and the search. */
function notFound(what) {
  endProfile(); leaveTerrain(); Win.setRegion(null); exitStudy();
  state.level = 'globe'; state.country = null; state.region = null; dropTerrain();
  app.className = app.className.replace(/level-\w+/, 'level-globe');
  setMapFilter(null);
  M.select({}); $('#toolbar').hidden = true; $('#legend').hidden = true; clearLabels(); setPins([]);
  setSheet(`<h1>Page not found</h1>
    <p>${esc(what || 'This address does not lead to a page in the atlas')}. The link may be mistyped, or the page may have moved.</p>
    <p><a class="rowbtn" href="#/" style="text-decoration:none"><b>Go to the world map</b> ›</a></p>
    <p><label for="q" class="rowbtn" style="cursor:pointer"><b>Search the atlas</b> ›</label></p>`, 'Page not found');
  sheet.classList.remove('expanded', 'collapsed');
  crumbs([['Not found', location.hash]]);
}
const KNOWN_PAGES = new Set(['#/', '#', '', '#/help', '#/fav', '#/fam', '#/f', '#/x']);
// Explore menu (Phase 5): always one tap away from the top bar
{
  const btn = $('#btn-menu'), menu = $('#navmenu');
  menu.innerHTML = Nav.NAV.map(([h, t]) => `<a href="${h}">${t}</a>`).join('')
    + '<span class="sep" aria-hidden="true"></span><a href="#/offline">Offline library</a><a href="#/glossary">Glossary</a><a href="#/coverage">Coverage</a><a href="#/sources">Sources</a>';
  const placeMenu = () => {
    const tb = $('#topbar').getBoundingClientRect(), br = btn.getBoundingClientRect();
    const mw = menu.offsetWidth || 200;
    const left = Math.max(8, Math.min(br.left - tb.left, tb.width - mw - 8));
    menu.style.left = left + 'px';
    menu.style.right = 'auto';
  };
  const close = () => { menu.hidden = true; btn.setAttribute('aria-expanded', 'false'); };
  btn.addEventListener('click', e => { e.stopPropagation(); menu.hidden = !menu.hidden; btn.setAttribute('aria-expanded', String(!menu.hidden)); if (!menu.hidden) { placeMenu(); menu.querySelector('a')?.focus(); } });
  addEventListener('resize', () => { if (!menu.hidden) placeMenu(); });
  menu.addEventListener('click', close);
  document.addEventListener('click', e => { if (!e.target.closest('#navmenu, #btn-menu')) close(); });
  document.addEventListener('keydown', e => { if (e.key === 'Escape' && !menu.hidden) { close(); btn.focus(); } });
  addEventListener('hashchange', () => { close(); for (const a of menu.querySelectorAll('a')) a.toggleAttribute('aria-current', a.getAttribute('href') === location.hash); });
}

async function countryName(iso) { return (await getJSON('data/web/countries.json')).find(c => c.iso === iso)?.name || iso; }
async function showRegion(id) {
  endProfile();
  Win.setRegion(null); await exitStudy();
  const regs = await getJSON('data/web/regions.json');
  const r = regs.find(x => x.id === id);
  if (!r) return notFound(`No wine area called “${id}”`);
  const cn = await countryName(r.c);
  state.region = id; state.country = r.c; dropTerrain();
  // one map for every area: framed, tilted over the real relief, its border lit, its sub-areas outlined
  state.level = 'region';
  app.className = app.className.replace(/level-\w+/, 'level-region');
  setMapFilter(null);
  M.select({ id, kids: r.kids, country: r.c });
  const tb = $('#toolbar'); tb.hidden = !mapOK; tb.classList.add('map'); tb.classList.remove('flat');
  $('#btn-up').textContent = `‹ ${cn}`; $('#btn-up').setAttribute('aria-label', `Back to ${cn}`);
  $('#btn-up').onclick = () => { location.hash = `#/c/${r.c}`; };
  // Expert-only 3D study (available on ALL regions) & Window view (requires terrain tile)
  resetLayers();
  state.hasTile = !!r.tile;
  const st = studyPill; st.hidden = !hasWebGL || !isExpert(); st.textContent = '3D study'; st.removeAttribute('aria-pressed');
  $('#btn-window').hidden = !r.tile || !hasWebGL || !isExpert();
  $('#legend').hidden = true; clearLabels();
  const meta = r.tile ? tileMeta(r.tile).catch(() => null) : Promise.resolve(null);
  // an area without a confirmed position opens on the nearest area it belongs to; only without any, on the country's wine areas
  const at = nearestArea(r, new Map(regs.map(x => [x.id, x])), placed);
  const flight = at ? M.toRegion(at) : wineBox(r.c).then(b => b && M.toCountry(b));
  const [offSt, body] = await Promise.all([offState(r), meta.then(m => regionSheet(id, m))]);
  const off = offSt ? offButtons(id, offSt) : '', offLine = offSt ? offNote(offSt) : '';
  const fv = fromVillage && fromVillage.id === id ? fromVillage : null; fromVillage = null;
  setSheet((fv ? `<p class="from-village"><b>${esc(fv.t)}</b> — ${fv.near ? 'a village next to' : 'a village in'} ${esc(rname(r))}</p>` : '')
    + compareBtn(id, off) + (off ? `<p class="note" id="offline-note" role="status"${offLine ? '' : ' hidden'}>${offLine}</p>` : '') + subRow()
    + body, rname(r), ['r', id, rname(r)]);
  if (state.region !== id) return;
  crumbs([[cn, `#/c/${r.c}`], [rname(r), `#/r/${id}`]]);
  setPins([...(at === r ? [{ id, label: `${rname(r)} (current region)` }] : at ? [{ id: at.id, label: rname(at) }] : []), ...r.kids.map(k => ({ id: k, label: rname(regs.find(x => x.id === k)) || k }))]);
  if (!isExpert()) maybeCoachmark('region', 'Switch to Expert at the top of this panel for wine law, climate numbers and terrain layers.');
  await flight.catch(e => console.warn('Map region flight skipped', e));
}

// ---------------------------------------------------------------- Expert 3D vineyard growing-season UI (#vine-ui)
const V_ICON = {
  play: '<path d="M8 5.5v13l10.5-6.5z" fill="currentColor"/>',
  pause: '<path d="M8 5.5v13M16 5.5v13" stroke="currentColor" stroke-width="2.6" stroke-linecap="round"/>',
  move: '<path d="M12 3v18M3 12h18M9 6l3-3 3 3M9 18l3 3 3-3M6 9l-3 3 3 3M18 9l3 3-3 3" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>',
  reset: '<path d="M4.5 12a7.5 7.5 0 1 0 2.4-5.5M4.5 4v4.5H9" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"/>',
};
const vSvg = k => `<svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true" fill="none">${V_ICON[k]}</svg>`;
let vUI = null;

function ensureVineUI() {
  if (vUI) return vUI;
  const root = document.createElement('div');
  root.id = 'vine-ui';
  root.className = 'expert-only';
  root.hidden = true;
  root.setAttribute('role', 'region');
  root.setAttribute('aria-label', '3D vineyard growing-season study');
  root.innerHTML = `
    <header class="v-top">
      <div class="v-left">
        <button type="button" class="chip v-back">‹ Back to region</button>
        <div class="v-meta">
          <b class="v-title"></b>
          <span class="v-sub"></span>
        </div>
        <button type="button" class="v-btn v-help" aria-label="How to move around" title="How to move around">?</button>
      </div>
      <div class="v-views" role="group" aria-label="Camera views">
        ${Cam.VIEWS.map((v, i) => `<button type="button" class="v-view" data-view="${v.id}" aria-pressed="false" title="${esc(v.title)} (key ${i + 1})">${esc(v.label)}</button>`).join('')}
      </div>
    </header>
    <div class="v-mid">
      <p class="v-hint" role="status" hidden><span></span><button type="button" class="v-hint-x" aria-label="Close this tip">×</button></p>
      <div class="v-side" role="group" aria-label="Zoom, move and reset">
        <button type="button" class="v-btn v-zoom-in" aria-label="Zoom in" title="Zoom in (+)">+</button>
        <button type="button" class="v-btn v-zoom-out" aria-label="Zoom out" title="Zoom out (−)">−</button>
        <button type="button" class="v-btn v-drag" aria-pressed="false" aria-label="Drag to move instead of turn" title="Drag to move instead of turn">${vSvg('move')}<span>Move</span></button>
        <button type="button" class="v-btn v-reset" aria-label="Reset this view" title="Reset this view (0)">${vSvg('reset')}<span>Reset</span></button>
      </div>
    </div>
    <section class="v-dock" aria-label="BBCH growing season controls">
      <div class="v-row">
        <button type="button" class="v-play" aria-label="Play the growing season">${vSvg('play')}</button>
        <div class="v-readout">
          <div class="v-date-line">
            <span class="v-date"></span>
            <span class="v-start-badge"></span>
            <span class="v-src-badge"></span>
          </div>
          <div class="v-stage-line">
            <b class="v-bbch"></b>
            <span class="v-substage"></span>
          </div>
        </div>
        <button type="button" class="chip v-more" aria-expanded="true" aria-label="Season details">Details</button>
        <div class="v-jumps">
          <button type="button" class="chip sm v-jump-bud">Budbreak</button>
          <button type="button" class="chip sm v-jump-today">Today</button>
          <button type="button" class="chip sm v-parcel" hidden></button>
          <button type="button" class="chip sm v-terrain" hidden>Terrain layers</button>
          <button type="button" class="chip sm v-info" aria-expanded="false">Method &amp; sources</button>
        </div>
      </div>
      <nav class="v-bbch-bar" aria-label="BBCH principal growth stages"></nav>
      <div class="v-track">
        <input type="range" class="v-range" min="0" max="364" step="1" aria-label="Day of the growing season">
        <div class="v-ticks" aria-hidden="false"></div>
        <div class="v-months" aria-hidden="true"></div>
      </div>
      <p class="v-tasks"></p>
      <div class="v-method" hidden></div>
    </section>`;
  document.getElementById('stage').appendChild(root);

  vUI = {
    root,
    title: root.querySelector('.v-title'),
    sub: root.querySelector('.v-sub'),
    parcel: root.querySelector('.v-parcel'),
    views: [...root.querySelectorAll('.v-view')],
    drag: root.querySelector('.v-drag'),
    hint: root.querySelector('.v-hint'),
    more: root.querySelector('.v-more'),
    top: root.querySelector('.v-top'),
    dock: root.querySelector('.v-dock'),
    side: root.querySelector('.v-side'),
    terrain: root.querySelector('.v-terrain'),
    play: root.querySelector('.v-play'),
    date: root.querySelector('.v-date'),
    startBadge: root.querySelector('.v-start-badge'),
    srcBadge: root.querySelector('.v-src-badge'),
    bbch: root.querySelector('.v-bbch'),
    substage: root.querySelector('.v-substage'),
    bbchBar: root.querySelector('.v-bbch-bar'),
    range: root.querySelector('.v-range'),
    ticks: root.querySelector('.v-ticks'),
    months: root.querySelector('.v-months'),
    tasks: root.querySelector('.v-tasks'),
    method: root.querySelector('.v-method'),
    infoBtn: root.querySelector('.v-info'),
  };
  const vRO = new ResizeObserver(() => {
    if (state.study && state.studyKind === 'vineyard') { frameVisible(); refitVine(); }
  });
  vRO.observe(vUI.top);
  vRO.observe(vUI.dock);
  vRO.observe(vUI.hint);
  vRO.observe(vUI.side);

  root.querySelector('.v-back').addEventListener('click', () => exitStudy());
  vUI.play.addEventListener('click', () => state.vinePlaying ? stopVinePlay() : startVinePlay());
  root.querySelector('.v-jump-bud').addEventListener('click', () => {
    if (!state.vineCfg) return;
    stopVinePlay();
    state.vineStartLabel = 'At Budbreak';
    setVineDay(state.vineCfg.model.bud);
  });
  root.querySelector('.v-jump-today').addEventListener('click', () => {
    if (!state.vineCfg) return;
    stopVinePlay();
    const td = Season.today(state.vineCfg.model);
    state.vineStartLabel = `Today · ${Season.label(td, state.vineCfg.model)}`;
    setVineDay(td);
  });
  vUI.infoBtn.addEventListener('click', () => {
    const open = vUI.method.hidden;
    vUI.method.hidden = !open;
    vUI.infoBtn.setAttribute('aria-expanded', String(open));
    frameVisible();
  });
  vUI.range.addEventListener('input', () => {
    stopVinePlay();
    state.vineStartLabel = 'Scrubbing';
    setVineDay(+vUI.range.value);
  });
  vUI.views.forEach(b => b.addEventListener('click', () => applyVineView(b.dataset.view, true)));
  root.querySelector('.v-zoom-in').addEventListener('click', () => nudgeVine({ zoom: -0.34 }));
  root.querySelector('.v-zoom-out').addEventListener('click', () => nudgeVine({ zoom: 0.34 }));
  root.querySelector('.v-reset').addEventListener('click', () => applyVineView(state.vineView, true));
  vUI.drag.addEventListener('click', () => { setVineDrag(state.vineDrag === 'move' ? 'turn' : 'move'); if (!vUI.hint.hidden) showVineHint(); });
  root.querySelector('.v-help').addEventListener('click', () => vUI.hint.hidden ? showVineHint() : hideVineHint());
  root.querySelector('.v-hint-x').addEventListener('click', hideVineHint);
  vUI.more.addEventListener('click', () => { state.vineFold = !vUI.root.classList.contains('folded'); foldVineDock(); });
  matchMedia(VINE_SMALL).addEventListener('change', foldVineDock);
  vUI.terrain.addEventListener('click', () => {
    if (isExpert() && state.hasTile) enterStudy('terrain');
  });
  vUI.parcel.addEventListener('click', () => {
    const v = state.vineCfg?.varieties;
    if (!v?.alt) return;
    state.vineColour = state.vineColour === v.colour ? v.alt.colour : v.colour;
    syncVineParcelBtn();
    setVineDay(state.vineDay);
  });
  addEventListener('keydown', e => {
    if (e.key === 'Escape' && state.study && state.studyKind === 'vineyard') {
      exitStudy();
    } else onVineKey(e);
  });
  return vUI;
}

function syncVineParcelBtn() {
  const v = state.vineCfg?.varieties;
  if (!vUI || !state.vineCfg) return;
  const onAlt = !!(v?.alt && state.vineColour === v.alt.colour);
  const hemi = state.vineCfg.model.south ? 'Southern Hemisphere' : 'Northern Hemisphere';
  const activeLbl = onAlt ? v.alt.label : v.label;
  vUI.sub.textContent = `${hemi} · ${activeLbl}${v.illustrative && !onAlt ? ' · illustrative' : ''}`;
  const mVar = vUI.method?.querySelector('.v-var-lbl');
  if (mVar) mVar.textContent = activeLbl;
  if (!v?.alt) { vUI.parcel.hidden = true; return; }
  vUI.parcel.hidden = false;
  vUI.parcel.setAttribute('aria-pressed', String(onAlt));
  vUI.parcel.textContent = onAlt ? `Show ${v.colour === 'noir' ? 'red' : 'white'} parcel` : `Show ${v.alt.colour === 'noir' ? 'red' : 'white'} parcel`;
}

// Camera of the 3D vineyard: four preset views, one gentle set of controls, and limits that keep the visitor among the
// vines and above ground. The arithmetic is in vinecam.js; this part joins it to the page.
const VINE_SMALL = '(max-width: 719px), (max-height: 500px)';
const vineMotion = Cam.createMotion(), vineLast = { r: 5 };
let vineT = 0, vineHintTimer = 0, vineFrom = null;
const vineOpen = () => !!(state.study && state.studyKind === 'vineyard' && state.vine);
const vinePhone = () => matchMedia('(pointer: coarse)').matches;

/** What a preset view needs to know: the picture size, the slope, and the space the panels leave free. */
function vineFrame() {
  const c = canvas.getBoundingClientRect(), w = canvas.clientWidth || innerWidth || 1024, h = canvas.clientHeight || innerHeight || 768;
  const t = vUI?.top.getBoundingClientRect(), d = vUI?.dock.getBoundingClientRect();
  const hr = vUI?.hint && !vUI.hint.hidden && vUI.hint.getBoundingClientRect?.();
  const sr = w <= 719 && vUI?.side?.getBoundingClientRect?.();
  const tops = [d?.height ? d.top : null, hr?.height ? hr.top : null, sr?.height ? sr.top : null].filter(x => Number.isFinite(x));
  return { w, h, top: t?.height ? Math.max(0, t.bottom - c.top) : 0, bottom: tops.length ? Math.max(0, c.bottom - Math.min(...tops)) : 0,
    slopeDeg: state.vineCfg?.slopeDeg || 0, groundY: state.vine?.groundY || (() => 0) };
}

/** Show a preset view. Pressing the view that is already on, or Reset, brings it back to its starting place. */
function applyVineView(id, animate = false) {
  if (!state.vine || !controls) return;
  const view = Cam.viewOf(id), f = vineFrame(), pose = Cam.vineCameraPose(view.id, f);
  state.vineView = view.id; state.vineMoved = false; state.vineFit = f;
  state.vine.setSolo?.(view.id === 'close');
  vineMotion.clear(); cancelAnim();
  vUI?.views.forEach(b => b.setAttribute('aria-pressed', String(b.dataset.view === view.id)));
  setVineDrag(view.drag);
  camera.near = 0.08; camera.far = 240;
  controls.enableRotate = true; controls.enablePan = true; controls.zoomToCursor = false;
  controls.minDistance = Cam.LIMITS.minDistance; controls.maxDistance = Cam.maxDistanceFor(f);
  controls.minPolarAngle = Cam.LIMITS.minPhi; controls.maxPolarAngle = Cam.LIMITS.maxPhi;
  controls.rotateSpeed = 0.7; controls.zoomSpeed = 1; controls.panSpeed = 1;
  const p0 = camera.position.clone(), t0 = controls.target.clone();
  controls.enableDamping = false; controls.update(); controls.enableDamping = !reducedMotion(); // drop any glide left over…
  camera.position.copy(p0); controls.target.copy(t0); // …without travelling it
  const fov0 = camera.fov, set = (fov) => { camera.fov = fov; frameVisible(); };
  if (!animate || reducedMotion()) {
    camera.position.copy(pose.toPos); controls.target.copy(pose.toTgt); vineLast.r = pose.toPos.distanceTo(pose.toTgt);
    set(pose.fov); controls.update(); requestRender();
    return;
  }
  const path = Cam.vineFlight(p0, t0, pose.toPos, pose.toTgt), start = performance.now();
  state.anim = t => {
    const k = THREE.MathUtils.clamp((t - start) / 900, 0, 1), e = easeS(k);
    path(e, camera.position, controls.target);
    vineLast.r = camera.position.distanceTo(controls.target);
    camera.fov = THREE.MathUtils.lerp(fov0, pose.fov, e); camera.updateProjectionMatrix();
    if (k >= 1) { state.anim = null; set(pose.fov); }
  };
  requestRender();
}

/** The screen turned, or a panel changed height: a view nobody has moved yet is fitted again to the new free space. */
function refitVine() {
  if (!vineOpen() || !controls || !state.vineFit) return;
  const f = vineFrame(), o = state.vineFit;
  if (f.w === o.w && f.h === o.h && Math.abs(f.top - o.top) < 14 && Math.abs(f.bottom - o.bottom) < 14) return;
  if (!state.vineMoved) applyVineView(state.vineView, !!state.anim);
  else { state.vineFit = f; controls.maxDistance = Cam.maxDistanceFor(f); }
}

/** Just before each picture: stay on the parcel, above the soil and out of the leaves. */
function holdVineCamera() {
  if (!controls) return;
  const p = camera.position, tg = controls.target, r = p.distanceTo(tg);
  Cam.keepInBounds(p, tg, state.vine.groundY, controls.maxDistance, state.anim ? null : vineLast);
  if (state.vineView === 'close' && !state.anim) {
    state.vine.setSolo?.(r < 5.0 && Math.hypot(tg.x, tg.z) < 2.0);
  }
  // from above and from afar a drag slides over the ground; close to the vines it also goes up and down
  controls.screenSpacePanning = r < 8 && Math.acos(THREE.MathUtils.clamp((p.y - tg.y) / Math.max(r, 1e-6), -1, 1)) > 0.96;
  camera.lookAt(tg);
  if (state.vine.scene.fog) Cam.setHaze(state.vine.scene.fog, r);
}

/** What one finger or the left mouse button does; two fingers or the right button always do the other as well. */
function setVineDrag(mode) {
  state.vineDrag = mode;
  const move = mode === 'move';
  if (controls) {
    controls.touches = { ONE: move ? THREE.TOUCH.PAN : THREE.TOUCH.ROTATE, TWO: move ? THREE.TOUCH.DOLLY_ROTATE : THREE.TOUCH.DOLLY_PAN };
    controls.mouseButtons = { LEFT: move ? THREE.MOUSE.PAN : THREE.MOUSE.ROTATE, MIDDLE: THREE.MOUSE.DOLLY, RIGHT: move ? THREE.MOUSE.ROTATE : THREE.MOUSE.PAN };
  }
  vUI?.drag.setAttribute('aria-pressed', String(move));
}

/** The visitor has taken over: stop any flight or soft step, and let the tip go once it has been read. */
function vineTouched() {
  cancelAnim(); vineMotion.clear();
  vineFrom = state.vineMoved ? null : camera.position.clone(); state.vineMoved = true;
  letVineHintGo();
}
function letVineHintGo() {
  if (vUI && !vUI.hint.hidden && !vineHintTimer) vineHintTimer = setTimeout(hideVineHint, 2500);
}
function nudgeVine(step) {
  if (!vineOpen() || !controls) return;
  cancelAnim(); state.vineMoved = true; letVineHintGo();
  vineMotion.add(step); requestRender();
}

function showVineHint() {
  clearTimeout(vineHintTimer); vineHintTimer = 0;
  const move = state.vineDrag === 'move';
  vUI.hint.firstElementChild.textContent = vinePhone()
    ? (move ? 'One finger moves, two fingers turn and zoom. Move switches back to turning.' : 'One finger turns, two fingers move and zoom. Reset brings the view back.')
    : `Drag to ${move ? 'move, right-drag to turn' : 'turn, right-drag to move'}, scroll to zoom. Keys: arrows turn, Shift and arrows move, + and − zoom, 1 to 4 views, 0 reset.`;
  vUI.hint.hidden = false;
  if (vineOpen()) { frameVisible(); refitVine(); }
}
function hideVineHint() {
  clearTimeout(vineHintTimer); vineHintTimer = 0;
  if (vUI) vUI.hint.hidden = true;
  try { localStorage.setItem('ta-vine-tip', '1'); } catch {}
  if (vineOpen()) { frameVisible(); refitVine(); }
}

/** On a small screen the season panel opens folded (date, stage and slider), so the vines keep most of the picture. */
function foldVineDock() {
  if (!vUI) return;
  const folded = state.vineFold ?? matchMedia(VINE_SMALL).matches;
  vUI.root.classList.toggle('folded', folded);
  vUI.more.setAttribute('aria-expanded', String(!folded));
  vUI.more.textContent = folded ? 'Details' : 'Less';
  if (vineOpen()) { frameVisible(); refitVine(); }
}

/** Keys work wherever the focus is, except on the season slider and in text fields. */
function onVineKey(e) {
  if (!vineOpen() || e.ctrlKey || e.metaKey || e.altKey || e.target.closest?.('input, select, textarea, dialog')) return;
  const k = e.key, s = e.shiftKey, turn = 0.2, go = 0.13;
  const step = { ArrowLeft: s ? { x: -go } : { theta: -turn }, ArrowRight: s ? { x: go } : { theta: turn },
    ArrowUp: s ? { z: go } : { phi: -turn * 0.7 }, ArrowDown: s ? { z: -go } : { phi: turn * 0.7 },
    '+': { zoom: -0.25 }, '=': { zoom: -0.25 }, '-': { zoom: 0.25 }, _: { zoom: 0.25 } }[k];
  if (step) nudgeVine(step);
  else if (k === '0' || k === 'Home') applyVineView(state.vineView, true);
  else if (Cam.VIEWS[+k - 1]) applyVineView(Cam.VIEWS[+k - 1].id, true);
  else return;
  e.preventDefault();
}
// the wheel is taken before OrbitControls, which would jump by a fixed amount per notch
document.getElementById('stage').addEventListener('wheel', e => {
  if (!vineOpen() || e.target !== canvas) return;
  e.preventDefault(); e.stopPropagation();
  nudgeVine({ zoom: Cam.wheelStep(e) });
}, { capture: true, passive: false });

const GL_LABEL = canvas?.getAttribute('aria-label') || '';
function labelCanvas(vineyard) {
  if (!canvas) return;
  canvas.setAttribute('aria-label', vineyard
    ? '3D vineyard. Arrow keys turn, Shift and arrow keys move, plus and minus zoom, 1 to 4 choose a view, 0 resets it.' : GL_LABEL);
  const active = !!state.study;
  canvas.tabIndex = active ? 0 : -1;
  if (active) canvas.removeAttribute('aria-hidden'); else canvas.setAttribute('aria-hidden', 'true');
}

function populateVineUI(cfg) {
  const ui = ensureVineUI();
  const m = cfg.model;
  ui.title.textContent = cfg.name;
  const hemi = m.south ? 'Southern Hemisphere' : 'Northern Hemisphere';
  ui.sub.textContent = `${hemi} · ${cfg.varieties.label}${cfg.varieties.illustrative ? ' · illustrative' : ''}`;
  ui.terrain.hidden = !state.hasTile;

  // 7-stage BBCH bar (00-09 through 91-97)
  ui.bbchBar.innerHTML = Season.BBCH_STAGES.map((st, idx) =>
    `<button type="button" class="v-bbch-btn" data-bbch-idx="${idx}" title="${esc(st.name)}"><b>${esc(st.range)}</b><span>${esc(st.short)}</span></button>`
  ).join('');
  ui.bbchBar.querySelectorAll('.v-bbch-btn').forEach(btn => {
    btn.addEventListener('click', () => {
      stopVinePlay();
      const idx = +btn.dataset.bbchIdx;
      state.vineStartLabel = `BBCH ${Season.BBCH_STAGES[idx].range}`;
      setVineDay(Season.stageDay(m, idx));
    });
  });

  // Labelled stage landmarks on slider (no golden/yellow dots)
  const marks = [
    ['Budbreak', m.bud, m.budModelled],
    ['Flowering', m.flo, m.floModelled],
    ['Véraison', m.ver, m.verModelled],
    ['Harvest', m.harvest, m.harvestModelled],
  ];
  let prevD = -999, altTier = false;
  ui.ticks.innerHTML = marks.map(([lbl, d, isMod]) => {
    altTier = (d - prevD < 56) ? !altTier : false;
    prevD = d;
    return `<button type="button" class="v-tick${altTier ? ' lo' : ''}" style="left:${Math.min(93, Math.max(7, (d / 364) * 100))}%" data-jump-day="${d}" title="${esc(lbl)}: ${esc(Season.label(d, m))} (${isMod ? 'modelled' : 'illustrative'})"><i></i><span>${esc(lbl)}</span></button>`;
  }).join('');
  ui.ticks.querySelectorAll('.v-tick').forEach(b => {
    b.addEventListener('click', () => {
      stopVinePlay();
      state.vineStartLabel = b.textContent.trim();
      setVineDay(+b.dataset.jumpDay);
    });
  });

  // 3-letter hemisphere-ordered month axis (6 even labels so mobile never crowds)
  const monthIdx = [0, 2, 4, 6, 8, 10];
  ui.months.innerHTML = monthIdx.map(i => `<span>${esc(Season.label(Math.round(i * 30.4 + 10), m, { month: 'short' }))}</span>`).join('');

  // Method & sources drawer
  const fmtDate = (s, isMod) => `<b>${esc(Season.label(s, m, { day: 'numeric', month: 'long' }))}</b> (${isMod ? 'modelled' : 'illustrative'})`;
  ui.method.hidden = true;
  ui.infoBtn.setAttribute('aria-expanded', 'false');
  ui.method.innerHTML = `
    <p>${m.modelled
      ? `Climate-modelled milestones${cfg.koppen ? ` (Köppen ${esc(cfg.koppen)})` : ''}: flowering ${fmtDate(m.flo, m.floModelled)}, véraison ${fmtDate(m.ver, m.verModelled)}, 200 g/L sugar ripeness ${fmtDate(m.ripe, m.ripeModelled)}. Budbreak ${fmtDate(m.bud, false)}, harvest ${fmtDate(m.harvest, false)}, autumn colour, leaf fall and winter pruning are illustrative.`
      : `${esc(m.why || 'Monthly climate data are unavailable for this area.')} All dates follow an illustrative ${esc(hemi)} temperate rhythm.`}${m.south ? ' Southern Hemisphere uses a six-month shift (1 September GFV / 1 October GSR start days, atlas assumption).' : ''}</p>
    <p>Row variety: <b class="v-var-lbl">${esc(cfg.varieties.label)}</b> — ${esc(cfg.varieties.basis)}. ${esc(cfg.rowDisclaimer)}</p>
    ${cfg.notes.length ? `<p>${cfg.notes.map(esc).join(' · ')}</p>` : ''}
    <p class="src">Model: GFV / GSR thresholds for ${esc(Season.REF.grape)} (${Season.REF.flo} / ${Season.REF.ver} / ${Season.REF.sug} °C·days), <a href="${esc(Season.SRC_PARKER.url)}" target="_blank" rel="noopener">Parker et al. (2020)</a> on <a href="${esc(cfg.srcClimate.url)}" target="_blank" rel="noopener">TerraClimate 1991–2020</a>. Growth stages: <a href="${esc(Season.SRC_BBCH.url)}" target="_blank" rel="noopener">BBCH 00–97 (Lorenz et al. 1995 / Meier 2018)</a>. Tasks: <a href="${esc(Season.SRC_TASKS.url)}" target="_blank" rel="noopener">Comité Champagne</a>.</p>`;
  syncVineParcelBtn();
}

function setVineDay(s) {
  if (!state.vineCfg || !state.vine) return;
  const m = state.vineCfg.model;
  state.vineDay = ((Math.round(s) % 365) + 365) % 365;
  const vs = Season.vineStateAt(m, state.vineDay);
  state.vine.update(vs, state.vineColour);
  if (vUI) {
    vUI.range.value = state.vineDay;
    vUI.date.textContent = Season.label(state.vineDay, m, { day: 'numeric', month: 'long' });
    vUI.startBadge.textContent = state.vineStartLabel;
    const isMod = !!vs.bbch.modelled;
    vUI.srcBadge.textContent = isMod ? 'Modelled' : 'Illustrative';
    vUI.srcBadge.classList.toggle('is-mod', isMod);
    vUI.bbch.textContent = `BBCH ${vs.bbch.code} · ${vs.bbch.stage.name}`;
    vUI.substage.textContent = vs.bbch.sub;
    vUI.tasks.innerHTML = `<b>Tasks:</b> ${esc(vs.bbch.stage.tasks)}`;
    vUI.bbchBar.querySelectorAll('.v-bbch-btn').forEach(btn => {
      const active = +btn.dataset.bbchIdx === vs.bbch.index;
      btn.setAttribute('aria-current', active ? 'step' : 'false');
      btn.classList.toggle('on', active);
    });
  }
  requestRender();
}

function startVinePlay() {
  if (!state.vineCfg || state.vinePlaying || state.contextLost) return;
  state.vinePlaying = true;
  state.vineStartLabel = 'Playing';
  if (vUI) { vUI.play.innerHTML = vSvg('pause'); vUI.play.setAttribute('aria-label', 'Pause'); }
  let lastT = performance.now(), acc = state.vineDay;
  const tick = now => {
    if (!state.vinePlaying || !state.study || state.studyKind !== 'vineyard') return;
    const dt = Math.min(0.1, (now - lastT) / 1000);
    lastT = now;
    acc = (acc + dt * 6.5) % 365;
    if (Math.round(acc) % 365 !== state.vineDay) setVineDay(acc); // about 6 redraws a second, not 60
    state.vinePlayRaf = requestAnimationFrame(tick);
  };
  state.vinePlayRaf = requestAnimationFrame(tick);
}

function stopVinePlay() {
  const wasPlaying = state.vinePlaying;
  state.vinePlaying = false;
  cancelAnimationFrame(state.vinePlayRaf);
  if (wasPlaying && state.vineStartLabel === 'Playing') {
    state.vineStartLabel = 'Paused';
    if (vUI) vUI.startBadge.textContent = 'Paused';
  }
  if (vUI) { vUI.play.innerHTML = vSvg('play'); vUI.play.setAttribute('aria-label', 'Play the growing season'); }
}

function disposeVine() {
  stopVinePlay();
  if (state.vine) {
    try { state.vine.dispose(); } catch {}
    state.vine = null;
  }
}

/** Enter Expert 3D study: defaults to the reusable human-scale vineyard row ('vineyard').
 *  Regions with a DEM tile also offer secondary 'terrain' layers view. */
async function enterStudy(kind = 'vineyard', opts = {}) {
  if (!isExpert() || !state.region) return false;
  const ep = opts.retried ? studyEpoch : ++studyEpoch;
  hideGLFallback();
  if (!hasWebGL) {
    showGLFallback('3D graphics are currently unavailable on this device. Tap Back to region to return to the map.');
    return false;
  }
  const glNow = renderer?.getContext?.();
  if (!state.study && !state.mapView) state.mapView = M.saveView();
  if (mapOK) { state.studyRested = true; M.rest(true); } // release MapLibre WebGL context before allocating 3D study context (single active GL context)
  const studyPR = Math.min(maxPR, 1.25);
  if (!renderer || glNow?.isContextLost?.()) {
    try {
      state.contextLost = false;
      state.paused = document.hidden;
      pr = studyPR;
      makeRenderer({ antialias: false });
      setupControls();
    } catch (e) {
      console.warn('Lazy WebGL renderer init failed', e);
      showGLFallback('3D graphics are currently unavailable. Tap Retry 3D view or go Back to region.');
      return false;
    }
  }
  if (!renderer || state.contextLost) {
    showGLFallback('3D graphics are currently unavailable. Tap Retry 3D view or go Back to region.');
    return false;
  }
  const id = state.region;
  const regs = await getJSON('data/web/regions.json');
  if (ep !== studyEpoch) return false;
  const r = regs.find(x => x.id === id);
  if (!r) return false;

  if (kind === 'vineyard') {
    endProfile(); Win.setRegion(null); clearLabels();
    statusEl.textContent = 'Loading 3D vineyard…';
    let reg, gn, cu = null, typ = null, meta = null;
    try {
      const [cuIx, typIx] = await Promise.all([
        getJSON('data/web/curated.json').then(a => new Set(a)).catch(() => new Set()),
        getJSON('data/web/typical.json').then(a => new Set(a)).catch(() => new Set()),
      ]);
      [reg, gn, cu, typ, meta] = await Promise.all([
        getJSON(`data/regions/${id}.json`),
        getJSON('data/web/grapes.json').catch(() => ({})),
        cuIx.has(id) ? getJSON(`data/curated/${id}.json`).catch(() => null) : Promise.resolve(null),
        typIx.has(id) ? getJSON(`data/typical/${id}.json`).catch(() => null) : Promise.resolve(null),
        r.tile ? tileMeta(r.tile).catch(() => null) : Promise.resolve(null),
      ]);
    } catch (e) {
      console.error('Vineyard metadata failed', id, e);
      showError('Could not load region details for 3D study. Check your connection and try again.');
      return false;
    }
    statusEl.textContent = '';
    if (ep !== studyEpoch || state.region !== id || !isExpert()) return false;
    state.hasTile = !!(r.tile && !meta?.flat);
    const cfg = Season.buildRegionSeason({ id, r: reg, me: r, meta, gn, cu, typ });
    state.vineCfg = cfg;
    state.vineColour = opts.colour || cfg.varieties.colour;
    disposeVine();
    try { tiles.dropGPU(); } catch {}
    if (renderer && pr > studyPR) { pr = studyPR; renderer.setPixelRatio(pr); resize(); }
    try {
      state.vine = Vines.createVineyardScene({ south: cfg.south, slopeDeg: cfg.slopeDeg, dark: isDark() });
    } catch (e) {
      console.error('Vineyard 3D scene failed', e);
      showGLFallback('Could not create the 3D vineyard view on this device.');
      return false;
    }
    state.study = true; state.studyKind = 'vineyard';
    if (!opts.retried) state.autoRetried = false;
    app.classList.add('study');
    document.body.classList.add('vine-study');
    const ui = ensureVineUI();
    populateVineUI(cfg);
    ui.root.hidden = false;
    const startDay = typeof opts.day === 'number' ? opts.day : cfg.model.bud;
    state.vineStartLabel = typeof opts.day === 'number' ? 'Restored' : 'At Budbreak';
    stopVinePlay();
    setVineDay(startDay);
    foldVineDock(); labelCanvas(true);
    applyVineView(state.vineView, false);
    let seen = false; try { seen = !!localStorage.getItem('ta-vine-tip'); } catch {}
    if (seen) vUI.hint.hidden = true; else showVineHint();
    requestAnimationFrame(() => { frameVisible(); refitVine(); });
    requestRender();
    return true;
  }

  // Secondary terrain layers view (only for regions with non-flat DEM tile)
  if (!r.tile) return false;
  disposeVine();
  if (renderer) renderer.setPixelRatio(pr);
  vineMotion.clear(); cancelAnim();
  document.body.classList.remove('vine-study');
  if (vUI) vUI.root.hidden = true;
  statusEl.textContent = 'Loading terrain layers…';
  let tile;
  try { tile = await tiles.get(r.tile); } catch (e) { console.error('Terrain failed', r.tile, e); statusEl.textContent = ''; await exitStudy(); showError('The terrain layers did not load. Check your connection and try again.'); return false; }
  statusEl.textContent = '';
  if (ep !== studyEpoch || state.region !== id || !isExpert()) return false;
  state.tile = tile; state.study = true; state.studyKind = 'terrain';
  labelCanvas(false);
  app.classList.add('study');
  const tb = $('#toolbar'); tb.hidden = false; tb.classList.remove('map'); tb.classList.toggle('flat', !!tile.flat);
  if (tb.classList.contains('mini')) { tb.classList.remove('mini'); tb.querySelector('.pfold')?.setAttribute('aria-expanded', 'true'); }
  let vt = $('#btn-vine-tab');
  if (!vt) {
    vt = document.createElement('button');
    vt.id = 'btn-vine-tab'; vt.type = 'button'; vt.className = 'chip';
    vt.textContent = 'Vineyard season';
    vt.addEventListener('click', () => enterStudy('vineyard'));
    tb.insertBefore(vt, studyPill.nextSibling);
  }
  vt.hidden = false;
  studyPill.removeAttribute('aria-pressed'); studyPill.textContent = '‹ Back to map';
  $('#exag').textContent = `Vertical ×${tile.meta.exaggeration}`;
  $('#exag').setAttribute('aria-label', `Vertical exaggeration ${tile.meta.exaggeration} times`);
  const fade = !reducedMotion();
  if (fade) canvas.classList.add('fade');
  try {
    await buildTerrainScene(tile, r, regs);
  } catch (e) {
    console.error('Terrain scene failed', e);
    showGLFallback('Could not build the 3D terrain block on this device.');
    return false;
  }
  if (ep !== studyEpoch) return false;
  if (fade) requestAnimationFrame(() => canvas.classList.remove('fade'));
  updateLegend();
  X.setProfileRes(tile.meta.grid.res_m, tile.meta.dem?.product);
  requestAnimationFrame(() => frameVisible());
  requestRender();
  return true;
}

async function exitStudy() {
  studyEpoch++;
  hideGLFallback();
  const wasStudy = state.study || document.body.classList.contains('vine-study') || app.classList.contains('study');
  stopVinePlay();
  disposeVine();
  vineMotion.clear(); state.vineFit = null;
  if (vUI) vUI.root.hidden = true;
  if (wasStudy) {
    try { endProfile(); } catch {}
    try { Win.setRegion(null); } catch {}
    dropTerrain(); clearLabels();
    releaseGL();
    const vt = $('#btn-vine-tab'); if (vt) vt.hidden = true;
    const tb = $('#toolbar'); tb.classList.add('map'); tb.classList.remove('flat');
    const st = studyPill;
    if (st) { st.removeAttribute('aria-pressed'); st.textContent = '3D study'; st.hidden = !hasWebGL || !isExpert() || state.level !== 'region'; }
    Object.assign(state.layers, LAYERS0);
    document.querySelectorAll('[data-layer]').forEach(x => x.setAttribute('aria-pressed', String(!!state.layers[x.dataset.layer])));
    $('#legend').hidden = true;
    if (camera) camera.clearViewOffset();
  }
  state.study = false; state.studyKind = null; state.vineCfg = null;
  labelCanvas(false);
  // Unhide #map BEFORE restoring full sharpness and calling ensureAlive() so MapLibre resizes and repaints a visible canvas
  app.classList.remove('study');
  document.body.classList.remove('vine-study');
  if (wasStudy || state.studyRested) {
    state.studyRested = false;
    M.rest(false);
    const mv = state.mapView; state.mapView = null;
    await M.ensureAlive(mv).catch(() => {});
  }
}
studyPill.addEventListener('click', () => { state.study ? exitStudy() : enterStudy('vineyard'); });

async function memberGeom(id) {
  const reg = await getJSON(`data/regions/${id}.json`);
  return reg.location?.boundary_file ? (await getJSON('data/' + reg.location.boundary_file)).features[0].geometry : null;
}

async function buildTerrainScene(tile, r, regs, keepView = false) {
  FX.reset();
  const scene = new THREE.Scene();
  const south = (r.xy?.[1] ?? 1) >= 0;
  const pal = FX.palette(isDark()), sd = FX.sunDir(south);
  scene.background = new THREE.Color(pal.horizon);
  const hemi = new THREE.HemisphereLight(pal.sky, pal.gnd, pal.hemiI); scene.add(hemi);
  // low warm sun from the equator side and the west; its shadows are baked into the terrain (fx.js)
  const sun = new THREE.DirectionalLight(pal.sun, pal.sunI);
  sun.position.copy(sd); scene.add(sun);
  renderer.toneMappingExposure = pal.exp;
  tile.derive();
  const geom = await memberGeom(r.id);
  if (geom) tile.setMember(geom);
  tile.compose(state.layers);
  const lowEnd = Math.min(screen.width, screen.height) < 500 && devicePixelRatio > 2;
  const mesh = tile.mesh || tile.buildMesh(lowEnd ? 384 : 512);
  if (!mesh.material.userData.u) {
    if (!tile.shadowTex) tile.shadowTex = FX.bakeShadow(tile, sd);
    FX.patchTerrain(mesh.material, tile.shadowTex, tile.meta.exaggeration, tile.meta.z_range_m);
  }
  mesh.material.userData.u.uContour.value = state.layers.contours ? 1 : 0;
  mesh.material.userData.u.uLift.value = slopeLift(state.layers);
  const span = Math.max(tile.W, tile.H) * tile.meta.grid.res_m;
  const st = FX.stage(scene, tile, mesh, pal, span);
  st.sky.material.uniforms.uSun.value.copy(sd);
  // the terrain block: surface, diorama walls and borders rise together
  const land = new THREE.Group(); land.add(mesh, st.grp); scene.add(land);
  state.land = land;
  const lines = new THREE.Group(); land.add(lines);
  if (geom) lines.add(FX.border(tile, geom, 'main'));
  // outlines: children of the selected appellation (white) and the other appellations sharing this tile (thin, light)
  const members = Object.keys(tile.meta.members || {}).filter(m => m !== r.id && !r.kids.includes(m));
  const addLine = (g, kind) => { const b = FX.border(tile, g, kind); lines.add(b); if (state.rising) FX.fadeIn(b, 450, 0); requestRender(); };
  for (const m of members) {
    memberGeom(m).then(g => { if (g && state.tile === tile) addLine(g, 'other'); }).catch(() => {});
  }
  for (const kid of r.kids) {
    getJSON(`data/regions/${kid}.json`).then(k => k.location?.boundary_file && getJSON('data/' + k.location.boundary_file))
      .then(fc => { if (fc && state.tile === tile) addLine(fc.features[0].geometry, 'kid'); }).catch(() => {});
  }
  if (!reducedMotion() && !keepView) {
    state.rising = true;
    FX.rise(land, 1300, () => { state.rising = false; });
    FX.fadeIn(lines, 500, 1000);
  }
  // labels: region + children at their centroids
  const utm = makeUTM(tile.meta.crs);
  state.labels = [[r, false], ...r.kids.map(k => [regs.find(x => x.id === k), true])].filter(([x]) => x?.xy)
    .map(([x, sub]) => ({ text: rname(x), sub, pos: tile.toScene(...utm(...x.xy), 30), el: null }));
  renderLabels();
  state.terrainScene = scene;
  // camera: oblique view from the equator side
  const zc = ((tile.meta.z_range_m[0] + tile.meta.z_range_m[1]) / 2) * tile.meta.exaggeration;
  if (!keepView) camera.fov = 40; // the vineyard views use their own lens and drag settings: none of them stay on here
  controls.touches = { ONE: THREE.TOUCH.ROTATE, TWO: THREE.TOUCH.DOLLY_PAN };
  controls.mouseButtons = { LEFT: THREE.MOUSE.ROTATE, MIDDLE: THREE.MOUSE.DOLLY, RIGHT: THREE.MOUSE.PAN };
  controls.minPolarAngle = 0;
  camera.near = span / 2000; camera.far = span * 12; camera.updateProjectionMatrix();
  controls.enableRotate = true; grab.stop();
  controls.minDistance = span * 0.03; controls.maxDistance = span * 2.2; controls.enablePan = true;
  controls.maxPolarAngle = Math.PI * 0.47; controls.screenSpacePanning = false;
  // calmer hand-feel on the terrain: slower orbit and pinch, zoom towards the finger or pointer
  controls.rotateSpeed = 0.42; controls.zoomSpeed = 0.6; controls.panSpeed = 0.7; controls.zoomToCursor = true;
  // fit the whole tile in view inside the unobstructed viewport area (clear of toolbar, dock and side panel)
  const vis = frameVisible();
  const visW = vis ? Math.max(240, vis.w - vis.side) : (canvas.clientWidth || 1024);
  const visH = vis ? Math.max(220, vis.h - vis.top - vis.bottom) : (canvas.clientHeight || 768);
  const wRatio = vis ? visW / vis.w : 1, hRatio = vis ? visH / vis.h : 1;
  const vfov = THREE.MathUtils.degToRad(camera.fov), hfov = 2 * Math.atan(Math.tan(vfov / 2) * camera.aspect);
  const wE = tile.W * tile.meta.grid.res_m, hN = tile.H * tile.meta.grid.res_m;
  const dist = Math.max((hN * 0.78) / (2 * Math.tan(vfov / 2) * hRatio), (wE * 1.04) / (2 * Math.tan(hfov / 2) * wRatio));
  const elev = THREE.MathUtils.degToRad(52), az = THREE.MathUtils.degToRad(-14);
  camera.position.set(dist * Math.cos(elev) * Math.sin(az), zc + dist * Math.sin(elev), (south ? 1 : -1) * dist * Math.cos(elev) * Math.cos(az));
  controls.target.set(0, zc, 0); controls.maxDistance = Math.max(controls.maxDistance, dist * 1.6); controls.update();
  requestRender();
  // arrival: settle gently from a higher, wider view into the oblique one
  if (!reducedMotion() && !keepView) {
    const end = camera.position.clone(), tgt = controls.target.clone();
    camera.position.sub(tgt).multiplyScalar(1.3).add(tgt); camera.position.y += dist * 0.25; controls.update();
    fly(end, tgt, 1500, true);
  }
  // the window view (immersive.js) works on this scene
  Win.setRegion(tile.flat ? null : { scene, tile, mesh, st, hemi, sun, pal, sd, span, zc, r, fitDist: dist, land, country: await countryName(r.c) });
}

// ---------------------------------------------------------------- labels and accessible pins
function clearLabels() { state.labels = []; $('#labels').innerHTML = ''; }
function renderLabels() {
  const box = $('#labels'); box.innerHTML = '';
  for (const l of state.labels) { l.el = document.createElement('div'); l.el.className = 'lbl' + (l.sub ? ' sub' : ''); l.el.textContent = l.text; box.appendChild(l.el); }
}
function placeLabels() {
  if (state.level !== 'region') return;
  const W = canvas.clientWidth, H = canvas.clientHeight, v = new THREE.Vector3();
  for (const l of state.labels) {
    v.copy(l.pos).project(camera);
    const vis = v.z < 1 && Math.abs(v.x) < 1.1 && Math.abs(v.y) < 1.1;
    l.el.style.display = vis ? '' : 'none';
    if (vis) { l.el.style.left = `${(v.x + 1) / 2 * W}px`; l.el.style.top = `${(1 - v.y) / 2 * H}px`; }
  }
}
function setPins(list) {
  const ul = $('#pins');
  ul.innerHTML = list.map(p => `<li><a href="${esc(p.href || '#/r/' + p.id)}" aria-label="Map pin: ${esc(p.label)}">${esc(p.label)}</a></li>`).join('');
  ul.hidden = !list.length;
}

// ---------------------------------------------------------------- layers
function updateLegend() {
  if (!state.tile) return;
  $('#legend').innerHTML = legendHTML(state.layers, state.tile.meta, state.region);
  $('#legend').hidden = false;
}
$('#toolbar').addEventListener('click', e => {
  if (e.target.closest('#btn-sub')) { setSub(!M.subBorders()); return; }
  const t = e.target.closest('[data-tool]');
  if (t && state.tile) { state.tool === 'profile' ? endProfile() : startProfile(); return; }
  const b = e.target.closest('[data-layer]'); if (!b || !state.tile) return;
  const k = b.dataset.layer, on = !state.layers[k];
  if (k === 'contours') {
    state.layers.contours = on; b.setAttribute('aria-pressed', String(on));
    const u = state.tile.mesh?.material.userData.u; if (u) u.uContour.value = on ? 1 : 0;
    updateLegend(); requestRender(); return;
  }
  if (on) for (const o of COLOUR_LAYERS) if (o !== k) state.layers[o] = false;
  state.layers[k] = on;
  document.querySelectorAll('[data-layer]').forEach(x => x.setAttribute('aria-pressed', String(!!state.layers[x.dataset.layer])));
  statusEl.textContent = 'Updating…';
  requestAnimationFrame(() => { state.tile.compose(state.layers); statusEl.textContent = ''; updateLegend(); requestRender(); });
});

// ---------------------------------------------------------------- picking on the globe
let down = null;
function onCanvasPointerDown(e) { down = [e.clientX, e.clientY, performance.now()]; }
function onCanvasPointerUp(e) {
  if (!down) return;
  const moved = Math.hypot(e.clientX - down[0], e.clientY - down[1]);
  if (moved > 8 || performance.now() - down[2] > 600) return;
  const rect = canvas.getBoundingClientRect();
  const ndc = new THREE.Vector2(((e.clientX - rect.left) / rect.width) * 2 - 1, -((e.clientY - rect.top) / rect.height) * 2 + 1);
  if (state.study && state.studyKind === 'terrain' && state.tool === 'profile') profilePick(ndc);
  else if (state.study && state.studyKind === 'terrain') pointReadout(ndc);
}

/** Slope, facing and soil at a tapped point, in words under the key: the coloured layers do not rely on colour alone
 *  (review). Slope and facing come from the terrain heights; the soil from the soil picture's colour at that point. */
function pointReadout(ndc) {
  const tile = state.tile, L = state.layers; if (!tile?.mesh || !(L.slope || L.soil || L.aspect)) return;
  const ray = new THREE.Raycaster(); ray.setFromCamera(ndc, camera);
  const hit = ray.intersectObject(tile.mesh)[0]; if (!hit) return;
  const res = tile.meta.grid.res_m, gx = (hit.point.x + tile.W * res / 2) / res, gy = (hit.point.z + tile.H * res / 2) / res;
  const dzx = (tile.height(gx + 1, gy) - tile.height(gx - 1, gy)) / (2 * res), dzy = (tile.height(gx, gy + 1) - tile.height(gx, gy - 1)) / (2 * res);
  const slope = Math.atan(Math.hypot(dzx, dzy)) * 180 / Math.PI;
  const dirs = ['north', 'north-east', 'east', 'south-east', 'south', 'south-west', 'west', 'north-west'];
  const face = slope < 2 ? 'flat' : `faces ${dirs[Math.round(((Math.atan2(-dzx, dzy) * 180 / Math.PI + 360) % 360) / 45) % 8]}`;
  const out = [`${Math.round(tile.height(gx, gy))} m`, `slope ${slope.toFixed(slope < 10 ? 1 : 0)}°`, face];
  if (L.soil && tile.soilImg && tile.meta.soil?.legend) {
    const c = pointReadout.c ||= document.createElement('canvas'); c.width = c.height = 1;
    const g = c.getContext('2d', { willReadFrequently: true });
    const im = tile.soilImg, sx = gx / tile.W * im.width, sy = gy / tile.H * im.height;
    g.clearRect(0, 0, 1, 1); g.drawImage(im, sx, sy, 1, 1, 0, 0, 1, 1);
    const [r, gg, b, a] = g.getImageData(0, 0, 1, 1).data;
    if (a > 10) {
      const hex = h => [1, 3, 5].map(i => parseInt(h.slice(i, i + 2), 16));
      const best = tile.meta.soil.legend.map(l => { const [R, G, B] = hex(l.color); return [l.class, (R - r) ** 2 + (G - gg) ** 2 + (B - b) ** 2]; }).sort((x, y) => x[1] - y[1])[0];
      if (best && best[1] < 900) out.push(`soil ${best[0]}`);
    }
  }
  let o = $('#legend .pt'); if (!o) { $('#legend').insertAdjacentHTML('beforeend', '<div class="row pt" role="status"></div>'); o = $('#legend .pt'); }
  o.textContent = `Tapped point: ${out.join(', ')}`;
}

// keyboard on the map (audit item 11): arrows rotate, + and - zoom
function onCanvasKeyDown(e) {
  if (!controls || !state.study || vineOpen()) return; // the vineyard has its own keys (onVineKey)
  const k = e.key, off = camera.position.clone().sub(controls.target);
  const sph = new THREE.Spherical().setFromVector3(off);
  const step = state.level === 'region' ? 0.12 : 0.08 * Math.max(0.15, off.length() - 0.95);
  if (k === 'ArrowLeft') sph.theta -= step * 2; else if (k === 'ArrowRight') sph.theta += step * 2;
  else if (k === 'ArrowUp') sph.phi = Math.max(0.15, sph.phi - step * 2); else if (k === 'ArrowDown') sph.phi = Math.min(Math.PI - 0.15, sph.phi + step * 2);
  else if (k === '+' || k === '=' || k === '-' || k === '_') {
    const f = k === '+' || k === '=' ? 0.85 : 1 / 0.85;
    sph.radius = THREE.MathUtils.clamp(sph.radius * f, controls.minDistance, controls.maxDistance);
  } else return;
  e.preventDefault(); cancelAnim();
  camera.position.copy(controls.target).add(off.setFromSpherical(sph));
  controls.update(); tuneGlobeSpeed?.(); requestRender();
}

function bindCanvasEvents(cv) {
  bindContextEvents(cv);
  cv.addEventListener('pointerdown', onCanvasPointerDown);
  cv.addEventListener('pointerup', onCanvasPointerUp);
  cv.addEventListener('keydown', onCanvasKeyDown);
}
canvas.addEventListener('pointerdown', onCanvasPointerDown);
canvas.addEventListener('pointerup', onCanvasPointerUp);
canvas.addEventListener('keydown', onCanvasKeyDown);

// ---------------------------------------------------------------- data saver (Settings): the map and the 3D view
function syncSaver() {
  const on = document.body.classList.contains('saver');
  if (mapOK) M.setSaver(on);
  maxPR = on ? 1 : Math.min(devicePixelRatio || 1, 2);
  if (pr > maxPR && renderer) { pr = maxPR; renderer.setPixelRatio(pr); requestRender(); }
}
addEventListener('ta:look', syncSaver);

// ---------------------------------------------------------------- offline: say so, and what still works
const netPill = document.createElement('div');
netPill.id = 'netpill'; netPill.setAttribute('role', 'status'); netPill.hidden = true; document.body.appendChild(netPill);
let netTimer = 0;
function showNet() {
  clearTimeout(netTimer);
  if (!navigator.onLine) { netPill.textContent = 'Offline · Saved and recently opened places work'; netPill.hidden = false; }
  else if (!netPill.hidden) { netPill.textContent = 'Back online'; netTimer = setTimeout(() => { netPill.hidden = true; }, 2500); }
}
addEventListener('online', showNet); addEventListener('offline', showNet); if (!navigator.onLine) showNet();

// ---------------------------------------------------------------- save an area for offline use (cellars, poor Wi-Fi)
// app/offline.js keeps the files and says what is really on the device; here are the buttons and their words
const offlineOK = 'serviceWorker' in navigator && 'caches' in window;
const areaBox = r => r.bbox || [r.xy[0] - 0.08, r.xy[1] - 0.06, r.xy[0] + 0.08, r.xy[1] + 0.06];
const OFF_LABEL = { none: 'Save for offline', part: 'Finish saving for offline', saved: '✓ Saved for offline' };
const savedOn = at => at ? new Date(at).toLocaleDateString(undefined, { day: 'numeric', month: 'long', year: 'numeric' }) : '';
function offButtons(id, st) {
  const done = st.s === 'saved';
  return `<button class="chip sm${done ? ' on' : ''}" type="button" data-save-offline="${esc(id)}"${done && st.at ? ` aria-label="Saved for offline on ${esc(savedOn(st.at))}. Tap to save again"` : ''}>${OFF_LABEL[st.s]}</button>${
    st.s === 'none' ? '' : `<button class="chip sm" type="button" data-unsave-offline="${esc(id)}">Remove offline copy</button>`}`;
}
function offNote(st) {
  if (st.s !== 'part') return '';
  if (!st.text) return 'This saved copy is not complete: the page’s text is not on this device. Connect, then finish saving.';
  if (st.missing == null) return 'This page’s text is kept on this device. Finish saving to check its map pictures too.';
  return `This saved copy is not complete: ${st.missing} of ${st.total} map pictures are not on this device. Connect, then finish saving.`;
}
async function offState(r) {
  if (!offlineOK || !(r.bbox || r.xy)) return null;
  return Off.state(r.id).catch(() => ({ s: 'none' }));
}
/** The buttons and the line under them, as the device stands now; `say` replaces the line. */
async function paintOffline(id, say) {
  const st = await Off.state(id).catch(() => ({ s: 'none' })), b = sheetBody.querySelector(`[data-save-offline="${CSS.escape(id)}"]`);
  if (!b) return;
  // a button that was pressed is switched off while it works, which drops the focus: give it back
  const act = document.activeElement, had = act?.matches?.('[data-save-offline], [data-unsave-offline]') || (say != null && (!act || act === document.body));
  sheetBody.querySelector(`[data-unsave-offline="${CSS.escape(id)}"]`)?.remove();
  b.insertAdjacentHTML('beforebegin', offButtons(id, st)); b.remove();
  if (had) sheetBody.querySelector(`[data-save-offline="${CSS.escape(id)}"]`)?.focus({ preventScroll: true });
  const n = $('#offline-note'), t = say ?? offNote(st);
  if (n) { n.hidden = !t; n.textContent = t; }
}
sheetBody.addEventListener('click', async e => {
  const u = e.target.closest('[data-unsave-offline]');
  if (u) { // remove a saved area: its page files and map pictures leave the device, the button goes back to Save
    const id = u.dataset.unsaveOffline; u.disabled = true;
    const r = (await getJSON('data/web/regions.json')).find(x => x.id === id);
    await Off.remove(id, keep => M.unsaveArea(areaBox(r), keep)).catch(() => {});
    return paintOffline(id, 'Removed from this device.');
  }
  const b = e.target.closest('[data-save-offline]'); if (!b || b.disabled) return;
  const id = b.dataset.saveOffline, note = $('#offline-note'); note.hidden = false;
  if (!navigator.onLine) { note.textContent = 'You are offline now. Connect, then save.'; return; }
  const un = sheetBody.querySelector(`[data-unsave-offline="${CSS.escape(id)}"]`); if (un) un.disabled = true;
  b.disabled = true; b.textContent = 'Saving…'; note.textContent = 'Saving this page and its map pictures.';
  try {
    const r = (await getJSON('data/web/regions.json')).find(x => x.id === id);
    const st = await Off.save(id, APP_VERSION, () => M.saveArea(areaBox(r), (d, t) => { b.textContent = `Saving… ${Math.round(d / t * 100)}%`; }));
    await paintOffline(id, st.s === 'saved' ? (st.total ? `This page and its map pictures (${st.total} files) are kept on this device for use with no signal. App updates do not remove them.`
      : 'This page is kept on this device for use with no signal, without its map.')
      : `Not complete yet: ${st.text ? `${st.missing} of ${st.total} map pictures` : 'parts of the page'} could not be saved. Tap “Finish saving for offline” to try again.`);
  } catch (err) {
    console.error('Save for offline failed', id, err);
    await paintOffline(id, 'Could not save now: not every part of the page arrived. Try again with a better connection.');
  }
});
/** After an update, saved areas get the new text (and get back what an older release had cleared). */
async function refreshSaved() {
  if (!offlineOK || !navigator.onLine || !await Off.any().catch(() => false)) return;
  const v = await fetch('version.json', { cache: 'no-store' }).then(r => r.ok ? r.json() : null).catch(() => null);
  if (v?.version !== APP_VERSION) return; // a newer release is on its way: it does this itself
  const done = await Off.refresh(APP_VERSION).catch(() => []);
  if (done.includes(state.region) && !sheetBody.querySelector('[data-save-offline]:disabled')) paintOffline(state.region);
}

// ---------------------------------------------------------------- sheet, mode, crumbs, about
// while a page's data loads, grey lines stand where it will be (only if it takes longer than a moment)
const SKELETON = '<div class="skel" aria-hidden="true"><i class="h"></i><i class="w40"></i><i></i><i class="w80"></i><i></i><i class="w70"></i><i></i><i class="w40"></i></div><p class="sr-only" role="status">Loading</p>';
let sheetSeq = 0;
function skeletonSoon(seq) {
  const at = sheetSeq;
  setTimeout(() => { if (seq === routeSeq && sheetSeq === at) { sheetBody.innerHTML = SKELETON; sheetBody.setAttribute('aria-busy', 'true'); } }, 220);
}
function setSheet(html, title, fav) {
  sheetSeq++; sheetBody.removeAttribute('aria-busy');
  sheetBody.innerHTML = html;
  sheetBody.classList.remove('enter'); void sheetBody.offsetWidth; sheetBody.classList.add('enter'); // content eases in
  // star in the page title: [kind, id, name]
  if (fav) {
    const h = sheetBody.querySelector('h1');
    if (h) {
      h.classList.add('with-star');
      const shareBtn = `<button class="share-btn" type="button" data-share-link aria-label="Share or copy link to ${esc(fav[2] || title || 'this page')}" title="Share or copy link"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 12v7a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2v-7"/><polyline points="16 6 12 2 8 6"/><line x1="12" y1="2" x2="12" y2="15"/></svg></button>`;
      h.insertAdjacentHTML('beforeend', `<span class="h1-acts">${shareBtn}${Fav.starButton(...fav)}</span>`);
    }
  }
  sheetBody.scrollTop = 0;
  document.title = title && title !== 'Terroir Atlas' ? `${title} · Terroir Atlas` : 'Terroir Atlas';
}
sheetBody.addEventListener('click', e => {
  const st = e.target.closest('[data-fav]');
  if (st) {
    e.stopPropagation();
    const added = Fav.toggle(st.dataset.fav, st.dataset.favId, st.dataset.favName);
    sheetBody.querySelectorAll(`[data-fav="${st.dataset.fav}"][data-fav-id="${CSS.escape(st.dataset.favId)}"]`).forEach(Fav.paintStar);
    st.classList.remove('pop'); void st.offsetWidth; st.classList.add('pop');
    navigator.vibrate?.(added ? 12 : 6);
    statusEl.textContent = added ? 'Added to favourites' : 'Removed from favourites';
    setTimeout(() => { if (statusEl.textContent.endsWith('favourites')) statusEl.textContent = ''; }, 1800);
    if (location.hash === '#/fav' && !added) setSheet(Fav.favSheet(), 'Favourites');
    return;
  }
  const sh = e.target.closest('[data-share-link]');
  if (sh) {
    e.stopPropagation();
    const url = location.href, ttl = document.title;
    const done = msg => { sh.classList.add('copied'); statusEl.textContent = msg; setTimeout(() => { sh.classList.remove('copied'); if (statusEl.textContent === msg) statusEl.textContent = ''; }, 1800); };
    if (navigator.share && matchMedia('(pointer: coarse)').matches) navigator.share({ title: ttl, url }).catch(() => {});
    else if (navigator.clipboard?.writeText) navigator.clipboard.writeText(url).then(() => done('Link copied')).catch(() => done('Copy the address bar to share'));
    else done('Copy the address bar to share');
    return;
  }
  const b = e.target.closest('[data-go]'); if (b) location.hash = b.dataset.go;
});
const syncFavBadge = () => { const n = Fav.list().length; $('#fav-badge').hidden = !n; $('#fav-badge').textContent = n || ''; };
const syncMarks = () => M.setMarks({ favs: Fav.list().filter(f => f.k === 'r').map(f => f.id), cmp: X.compareList() });
Fav.onChange(syncFavBadge); syncFavBadge(); Fav.onChange(syncMarks); syncMarks();
$('#btn-fav').addEventListener('click', () => { location.hash = location.hash === '#/fav' ? '#/' : '#/fav'; });
const sheet = $('#sheet');
new ResizeObserver(() => frameVisible()).observe(sheet);
sheet.addEventListener('transitionend', frameVisible);
function setDetent(d) {
  sheet.classList.toggle('collapsed', d === 'peek');
  sheet.classList.toggle('expanded', d === 'full');
  sheet.dataset.detent = d;
  $('#sheet-handle').setAttribute('aria-expanded', String(d === 'full'));
  frameVisible();
  M.syncPad?.();
}
$('#sheet-handle').addEventListener('click', () => {
  // tap cycles peek -> mid -> full -> mid
  const d = sheet.classList.contains('collapsed') ? 'mid' : sheet.classList.contains('expanded') ? 'mid' : 'full';
  setDetent(d);
});
let sy = null;
$('#sheet-handle').addEventListener('touchstart', e => { sy = e.touches[0].clientY; }, { passive: true });
$('#sheet-handle').addEventListener('touchend', e => {
  if (sy == null) return; const dy = e.changedTouches[0].clientY - sy; sy = null;
  if (dy < -30) setDetent(sheet.classList.contains('collapsed') ? 'mid' : 'full');
  else if (dy > 30) setDetent(sheet.classList.contains('expanded') ? 'mid' : 'peek');
});
$('#mode').addEventListener('click', e => {
  const b = e.target.closest('[data-mode]'); if (!b) return;
  setMode(b.dataset.mode);
});
function setMode(m) {
  const expert = m === 'expert';
  app.classList.toggle('mode-expert', expert);
  placeStudyPill(); syncTerrainNotes();
  if (!expert) {
    if (M.subBorders?.()) setSub(false);
    if (Win.on) Win.exit(true);
    if (state.study) exitStudy();
  }
  if (state.level === 'region') {
    const st = studyPill; if (st) st.hidden = !hasWebGL || !expert;
    const wb = $('#btn-window'); if (wb) wb.hidden = !state.hasTile || !hasWebGL || !expert;
  }
  document.querySelectorAll('#mode [data-mode]').forEach(x => x.setAttribute('aria-checked', String(x.dataset.mode === m)));
  if (sheetBody) sheetBody.scrollTop = 0;
  if (sheet) sheet.scrollTop = 0;
  try { localStorage.setItem('ta-mode', m); } catch {}
}
setMode((() => { try { return localStorage.getItem('ta-mode') || 'beginner'; } catch { return 'beginner'; } })());

function crumbs(list) {
  $('#crumbs').innerHTML = [['World', '#/'], ...list].map(([t, h]) => `<a href="${esc(h)}">${esc(t)}</a>`).join(' › ');
  $('#btn-back').hidden = list.length === 0;
}
// each history entry is stamped with how deep into this visit it is, so Back only goes back inside the app
function stampHistory() {
  const st = history.state;
  if (st && typeof st.taDepth === 'number') { navDepth = st.taDepth; return; }
  navDepth = navStamped ? navDepth + 1 : 0; navStamped = true;
  try { history.replaceState({ ...(st || {}), taDepth: navDepth }, ''); } catch {}
}
let navDepth = 0, navStamped = false;
$('#btn-back').addEventListener('click', () => {
  if (navDepth > 0) { history.back(); return; }
  if (state.level === 'region' || state.region) location.hash = state.country ? `#/c/${state.country}` : '#/';
  else location.hash = '#/';
});
// a link inside Settings (Glossary, Coverage…) opens its page: the dialog closes so the page shows
$('#about').addEventListener('click', e => { const a = e.target.closest('a[href^="#"]'); if (a) $('#about').close(); });
$('#btn-about').addEventListener('click', () => { $('#about-body').innerHTML = aboutHTML(themePref()); $('#about').showModal(); });
// settings: appearance and help
document.addEventListener('click', e => {
  const t = e.target.closest('[data-theme-pref]');
  if (t) {
    setTheme(t.dataset.themePref);
    t.parentElement.querySelectorAll('[data-theme-pref]').forEach(b => b.setAttribute('aria-checked', String(b === t)));
    return;
  }
  const g = e.target.closest('[data-guide]');
  if (g) {
    if ($('#about').open) $('#about').close();
    if (g.dataset.guide === 'tour') { e.preventDefault(); startTour(); }
  }
});
onTheme(() => {
  M.setTheme(isDark());
  if (state.level === 'region' && state.study && state.studyKind === 'vineyard' && state.vineCfg) {
    const c = camera.position.clone(), tg = controls.target.clone(), d = state.vineDay, col = state.vineColour;
    disposeVine();
    state.vine = Vines.createVineyardScene({ south: state.vineCfg.south, slopeDeg: state.vineCfg.slopeDeg, dark: isDark() });
    state.vine.setSolo?.(state.vineView === 'close' && !state.vineMoved);
    state.vine.update(Season.vineStateAt(state.vineCfg.model, d), col);
    camera.position.copy(c); controls.target.copy(tg); controls.update(); requestRender();
    return;
  }
  const open = () => state.level === 'region' && state.studyKind === 'terrain' && state.terrainScene && state.tile && state.region;
  if (open()) {
    const c = camera.position.clone(), tg = controls.target.clone(), id = state.region, tile = state.tile;
    getJSON('data/web/regions.json').then(async regs => { const r = regs.find(x => x.id === id);
      if (!r || !open() || state.region !== id || state.tile !== tile) return;
      await buildTerrainScene(tile, r, regs, true);
      if (!open() || state.region !== id) return;
      camera.position.copy(c); controls.target.copy(tg); controls.update(); requestRender(); }).catch(() => {});
  }
  requestRender();
});

// ---------------------------------------------------------------- search UI
const q = $('#q'), results = $('#results');
let sel = -1, current = [];
q.addEventListener('focus', () => { Search.load(); if (q.value.trim().length > 1) runSearch(); else clearSearch(); });
addEventListener('hashchange', () => { if (document.activeElement !== q) clearSearch(); });
let qTimer = 0;
q.addEventListener('input', () => { clearTimeout(qTimer); if (q.value.trim().length < 2) { current = []; results.innerHTML = ''; results.hidden = true; q.setAttribute('aria-expanded', 'false'); return; } qTimer = setTimeout(runSearch, 120); });
let shownFor = null; // the text the list on screen answers
async function runSearch() {
  await Search.load();
  const asked = q.value, res = Search.query(asked);
  // shown at once: the grapes that follow an exact place name need a file of their own, and while that loaded the list for
  // the half-typed name stayed on screen ("Dolcetto d'A" lists Alba first, Dolcetto d'Asti lists Asti first)
  showResults(asked, res);
  const full = await Search.withRelated(res);
  if (full === res || q.value !== asked || sel >= 0 || results.hidden) return; // typed on, moved into the list, or closed it meanwhile
  showResults(asked, full);
}
function showResults(asked, res) {
  current = res; shownFor = asked;
  sel = -1;
  const KIND = { country: 'Country', region: 'Wine area', grape: 'Grape', style: 'Wine style', page: 'Page', village: 'Village', term: 'Glossary' };
  results.innerHTML = current.map((r, i) => `<li role="option" id="opt-${i}" aria-selected="false" data-i="${i}">
      <span class="k">${KIND[r.k] || r.k}${r.why ? ` · <span class="why">${esc(r.why)}</span>` : ''}</span><span class="t">${esc(r.t)}</span><span class="s">${esc(r.s)}</span></li>`).join('')
    || (q.value.trim().length > 1 ? `<li role="option" aria-disabled="true"><span class="s">No match for “${esc(q.value.trim())}”. Check the spelling, or try a region, village or grape (e.g. Barolo, Champagne, Shiraz, Pinot Grigio).</span></li>` : '');
  results.hidden = !results.innerHTML; q.setAttribute('aria-expanded', String(!results.hidden));
}
function clearSearch() {
  clearTimeout(qTimer); qTimer = 0;
  q.value = ''; current = []; sel = -1; results.innerHTML = ''; results.hidden = true;
  q.setAttribute('aria-expanded', 'false'); q.removeAttribute('aria-activedescendant');
}
let fromVillage = null; // a village chosen in search: its name is shown on the area page it opens
function choose(i) {
  const r = current[i]; if (!r) return;
  fromVillage = r.k === 'village' ? { id: r.id, t: r.t, near: /next to/.test(r.via || '') } : null;
  clearTimeout(qTimer);
  results.hidden = true; q.setAttribute('aria-expanded', 'false'); q.blur();
  q.value = ''; current = []; results.innerHTML = ''; q.removeAttribute('aria-activedescendant');
  location.hash = r.k === 'country' ? `#/c/${r.id}` : r.k === 'region' || r.k === 'village' ? `#/r/${r.id}` : r.k === 'style' ? `#/s/${r.id}` : r.k === 'page' || r.k === 'term' ? r.id : `#/g/${r.id}`;
}
results.addEventListener('click', e => { const li = e.target.closest('[data-i]'); if (li) choose(+li.dataset.i); });
q.addEventListener('keydown', e => {
  if (e.key === 'ArrowDown' || e.key === 'ArrowUp') {
    e.preventDefault();
    if (!current.length) return;
    sel = Math.max(0, Math.min(current.length - 1, sel + (e.key === 'ArrowDown' ? 1 : -1)));
    results.querySelectorAll('li').forEach((li, i) => li.setAttribute('aria-selected', String(i === sel)));
    q.setAttribute('aria-activedescendant', `opt-${sel}`);
  } else if (e.key === 'Enter') {
    // Enter opens the highlighted result, or the top one: always for the text as typed now, never a stale list
    e.preventDefault(); const pick = sel;
    clearTimeout(qTimer); qTimer = 0;
    if (pick >= 0 && shownFor === q.value) choose(pick); else runSearch().then(() => choose(0));
  }
  else if (e.key === 'Escape') { results.hidden = true; q.setAttribute('aria-expanded', 'false'); }
});
document.addEventListener('click', e => { if (!e.target.closest('#search')) { results.hidden = true; q.setAttribute('aria-expanded', 'false'); } });


// ---------------------------------------------------------------- elevation profile (tap two points on the terrain)
const profEl = $('#profile'), profBody = $('#profile-body');
let profGroup = null, profFoldedLegend = false;
/** The profile card sits just under the map's toolbar, however many rows the toolbar wraps to (clear of the legend
 *  in the bottom corner and of the side panel or bottom sheet). */
function placeProfile() {
  if (profEl.hidden) return;
  profEl.style.bottom = 'auto';
  const tb = $('#toolbar')?.getBoundingClientRect(), par = profEl.offsetParent?.getBoundingClientRect();
  const topPx = tb && par && tb.height ? Math.round(tb.bottom - par.top + 8) : 112;
  profEl.style.top = `${topPx}px`;
  if (par) {
    const sh = $('#sheet'), sr = sh?.getBoundingClientRect();
    const overlay = sh && getComputedStyle(sh).position === 'fixed';
    const dk = $('#dock'), dkr = dk && !dk.hidden && !dk.classList.contains('off') && dk.offsetHeight ? dk.getBoundingClientRect() : null;
    const lg = $('#legend');
    let lgr = lg && !lg.hidden && lg.offsetHeight ? lg.getBoundingClientRect() : null;
    if (lgr && !lg.classList.contains('mini') && lgr.top - par.top <= topPx + 148) {
      lg.classList.add('mini');
      lg.querySelector('.key-fold')?.setAttribute('aria-expanded', 'false');
      profFoldedLegend = true;
      lgr = lg.getBoundingClientRect();
    }
    let limit = overlay && sr ? sr.top - par.top - 8 : dkr ? dkr.top - par.top - 8 : par.height - 12;
    if (lgr && lgr.top - par.top > topPx + 88) limit = Math.min(limit, lgr.top - par.top - 8);
    profEl.style.maxHeight = `${Math.max(120, Math.round(limit - topPx))}px`;
    profEl.style.overflow = 'auto';
  }
}
addEventListener('resize', placeProfile);
function startProfile() {
  state.tool = 'profile'; state.prof = [];
  document.querySelector('[data-tool="profile"]').setAttribute('aria-pressed', 'true');
  profEl.hidden = false; profBody.innerHTML = '<p>Tap two points on the terrain to draw an elevation profile.</p>';
  placeProfile();
}
function endProfile() {
  state.tool = null; state.prof = [];
  document.querySelector('[data-tool="profile"]')?.setAttribute('aria-pressed', 'false');
  profEl.hidden = true;
  if (profFoldedLegend) {
    profFoldedLegend = false;
    const lg = $('#legend');
    if (lg && !lg.hidden) { lg.classList.remove('mini'); lg.querySelector('.key-fold')?.setAttribute('aria-expanded', 'true'); }
  }
  if (profGroup) { profGroup.parent?.remove(profGroup); profGroup.traverse(o => { o.geometry?.dispose(); o.material?.dispose(); }); profGroup = null; requestRender(); }
}
$('#profile-close').addEventListener('click', endProfile);
function profilePick(ndc) {
  const tile = state.tile; if (!tile?.mesh || !state.terrainScene) return;
  const ray = new THREE.Raycaster(); ray.setFromCamera(ndc, camera);
  const hit = ray.intersectObject(tile.mesh)[0]; if (!hit) return;
  const res = tile.meta.grid.res_m;
  const g = [(hit.point.x + tile.W * res / 2) / res, (hit.point.z + tile.H * res / 2) / res];
  if (state.prof.length === 2) state.prof = [];
  state.prof.push(g);
  if (!profGroup) { profGroup = new THREE.Group(); state.terrainScene.add(profGroup); }
  while (profGroup.children.length) { const o = profGroup.children.pop(); o.geometry.dispose(); o.material.dispose(); }
  const ex = tile.meta.exaggeration, toS = ([gx, gy], lift = 4) => new THREE.Vector3(gx * res - tile.W * res / 2, (tile.height(gx, gy) + lift) * ex, gy * res - tile.H * res / 2);
  const span = Math.max(tile.W, tile.H) * res;
  for (const p of state.prof) {
    const m = new THREE.Mesh(new THREE.SphereGeometry(span / 260, 12, 8), new THREE.MeshBasicMaterial({ color: 0xd95b7a }));
    m.position.copy(toS(p, 10)); profGroup.add(m);
  }
  if (state.prof.length === 1) { profBody.innerHTML = '<p>Now tap the second point.</p>'; requestRender(); return; }
  const pts = X.sampleProfile(tile, state.prof[0], state.prof[1]);
  const n = pts.length - 1, line = [];
  for (let i = 0; i <= n; i++) { const t = i / n; line.push(toS([state.prof[0][0] + (state.prof[1][0] - state.prof[0][0]) * t, state.prof[0][1] + (state.prof[1][1] - state.prof[0][1]) * t], 6)); }
  profGroup.add(new THREE.Line(new THREE.BufferGeometry().setFromPoints(line), new THREE.LineBasicMaterial({ color: 0x9b2c4b })));
  profBody.innerHTML = X.profileSVG(pts);
  placeProfile();
  requestRender();
}

// ---------------------------------------------------------------- filter and compare
/** Expert: the border switch, also in the panel where it is easy to find (review: the map button alone was missed). */
function subRow() {
  const on = !!M.subBorders?.();
  return `<div class="expert-only sub-row"><span>Map borders</span><span class="sub-acts"><button class="chip sm" type="button" data-subtoggle aria-pressed="${on}">${on ? '✓ Borders shown' : 'Show borders'}</button></span></div>
    <p class="expert-only sub-key" ${on ? '' : 'hidden'}><span><i class="lg-o"></i>Legal map</span><span><i class="lg-m"></i>From listed villages</span><span><i class="lg-a"></i>Estimated</span></p>`;
}
function setSub(on) {
  M.setSubBorders(on); $('#btn-sub')?.setAttribute('aria-pressed', String(on));
  for (const k of document.querySelectorAll('.sub-key')) k.hidden = !on;
  for (const b of document.querySelectorAll('[data-subtoggle]')) { b.setAttribute('aria-pressed', String(on)); b.textContent = on ? '✓ Borders shown' : 'Show borders'; }
}
function compareBtn(id, extra = '') {
  const on = X.compareList().includes(id);
  return `<div class="cmp-bar"><button class="chip sm" data-compare="${esc(id)}" aria-pressed="${on}">${on ? '✓ In compare' : '+ Compare'}</button>
    ${extra}${X.compareList().length >= 2 ? '<a class="link" href="#/x">Open compare</a>' : ''}</div>`;
}
// a find box over a long list (France has 1,356 areas): hides the rows that do not contain what is typed
sheetBody.addEventListener('input', e => {
  const f = e.target.closest('[data-find]'); if (!f) return;
  let list = sheetBody.querySelector(f.dataset.find); if (!list) return;
  const n = norm(f.value.trim()); let shown = 0;
  const all = f.dataset.findAll && sheetBody.querySelector(f.dataset.findAll);
  if (all) { all.hidden = !n; list.hidden = !!n; if (n) list = all; else { sheetBody.querySelector('[data-find-count]').hidden = true; return; } }
  for (const b of list.children) { const hit = !n || norm(b.textContent).includes(n); b.hidden = !hit; if (hit) shown++; }
  const out = sheetBody.querySelector('[data-find-count]');
  if (out) { out.hidden = !n; out.textContent = shown ? `${fmt(shown)} region${shown === 1 ? '' : 's'} match “${f.value.trim()}”.` : `No region matches “${f.value.trim()}”.`; }
});
// CSP-clean delegated handlers (zero inline onerror/onsubmit attributes)
document.addEventListener('error', e => {
  const img = e.target; if (!img?.dataset?.err) return;
  const k = img.dataset.err;
  if (k === 'hide-prod') { const b = img.closest('.prod-card,.prod-img'); if (b) b.style.display = 'none'; else img.style.display = 'none'; }
  else if (k === 'hide-fig') { const f = img.closest('figure'); if (f) f.style.display = 'none'; else img.style.display = 'none'; }
  else if (k === 'no-pic') { img.parentElement?.classList.add('nopic'); img.remove(); }
}, true);
document.addEventListener('submit', e => { if (e.target?.matches?.('[data-no-submit]')) e.preventDefault(); });

sheetBody.addEventListener('click', async e => {
  if (e.target.closest('[data-open-study]')) { if (isExpert()) enterStudy('vineyard'); return; }
  const sm = e.target.closest('[data-switch-mode]');
  if (sm) { setMode(sm.dataset.switchMode); sheetBody.scrollTo?.({ top: 0, behavior: reducedMotion() ? 'auto' : 'smooth' }); return; }
  const jp = e.target.closest('[data-jump]');
  if (jp) {
    const key = jp.dataset.jump.toLowerCase();
    if (key === 'at a glance') {
      sheetBody.scrollTo({ top: 0, behavior: reducedMotion() ? 'auto' : 'smooth' });
      return;
    }
    const visible = el => el && el.offsetParent !== null;
    const tgt = [...sheetBody.querySelectorAll('.expert-only h2')].find(h => visible(h) && h.textContent.trim().toLowerCase().startsWith(key))
      || [...sheetBody.querySelectorAll('h2')].find(h => visible(h) && h.textContent.trim().toLowerCase().startsWith(key));
    if (tgt) {
      const barH = sheetBody.querySelector('.sec-jump')?.getBoundingClientRect().height || 0;
      const top = tgt.getBoundingClientRect().top - sheetBody.getBoundingClientRect().top + sheetBody.scrollTop - barH - 12;
      sheetBody.scrollTo({ top: Math.max(0, top), behavior: reducedMotion() ? 'auto' : 'smooth' });
    }
    return;
  }
  const cp = e.target.closest('[data-cmp-pair]');
  if (cp) {
    for (const id of cp.dataset.cmpPair.split(',')) { if (!X.compareList().includes(id)) X.toggleCompare(id); }
    syncMarks(); route(); return;
  }
  const ro = e.target.closest('[data-remove-offline]');
  if (ro) {
    const id = ro.dataset.removeOffline;
    ro.disabled = true; ro.textContent = 'Removing…';
    try {
      const regs = await getJSON('data/web/regions.json');
      const r = regs.find(x => x.id === id);
      await Off.remove(id, r ? areaBox(r) : null);
    } catch {}
    route(); return;
  }
  const c = e.target.closest('[data-compare]');
  if (c) { X.toggleCompare(c.dataset.compare); syncMarks(); const keep = [...c.parentElement.querySelectorAll('[data-save-offline], [data-unsave-offline]')].map(b => b.outerHTML).join('');
    c.parentElement.outerHTML = compareBtn(c.dataset.compare, keep); return; }
  if (e.target.closest('[data-subtoggle]')) { setSub(!M.subBorders()); return; }
  const u = e.target.closest('[data-uncompare]');
  if (u) { X.toggleCompare(u.dataset.uncompare); syncMarks(); route(); }
});
/** The matching areas with no matching area around them (drawn from afar instead of every nested outline). */
let parentOf = null;
async function setMapFilter(list) {
  if (!list) return M.setFilter(null);
  const ids = new Set(list);
  parentOf ??= new Map((await getJSON('data/web/regions.json')).map(r => [r.id, r.parent]));
  M.setFilter(ids, topMost(ids));
}
function topMost(ids) {
  const par = parentOf;
  return [...ids].filter(id => { for (let p = par.get(id), n = 0; p && n < 8; p = par.get(p), n++) if (ids.has(p)) return false; return true; });
}
let filterSeq = 0;
async function renderFilter(opt = {}) {
  const seq = ++filterSeq; // only the newest update may touch the page: an older one finishing late put a stale value back
  const { facets, grapes } = await X.loadFacets();
  if (seq !== filterSeq) return;
  const n = X.activeCount();
  filterIds = n ? X.match(facets).ids : null;
  await setMapFilter(filterIds); if (seq !== filterSeq) return;
  if (!opt.keepView) X.fviewReset();
  if (location.hash === '#/f' && n && !opt.keepView) frameIds(filterIds);
  $('#f-badge').hidden = !n; $('#f-badge').textContent = n || '';
  if (location.hash !== '#/f') return;
  // while filtering, only the counts and results change and the form stays in place: rebuilding the whole page under
  // the pointer let a mouse click land on whatever was drawn there next (Safari: a country chosen with the mouse
  // opened Compare, or did nothing). The controls take their values from the fresh page (Clear all resets them).
  const live = sheetBody.querySelector('#filters');
  if (live) {
    const t = document.createElement('div'); t.innerHTML = await X.filterSheet();
    if (seq !== filterSeq || location.hash !== '#/f' || !sheetBody.contains(live)) return;
    for (const id of ['#f-count', '#f-results']) { const a = sheetBody.querySelector(id), b = t.querySelector(id); if (a && b) a.replaceWith(b); }
    // the lists keep what the user chose: only Clear all redraws them
    if (opt.reset) for (const b of t.querySelectorAll('#filters .pick')) live.querySelector(`.pick[data-key="${b.dataset.key}"]`)?.replaceWith(b);
    for (const b of t.querySelectorAll('#filters input')) {
      const a = live.querySelector('#' + CSS.escape(b.id)); if (!a || (!opt.reset && a === document.activeElement)) continue;
      const v = b.getAttribute('value') ?? '';
      if (a.value !== v) a.value = v;
    }
    for (const id of ['#o-gdd', '#o-alt']) { const a = live.querySelector(id), b = t.querySelector(id); if (a && b) a.textContent = b.textContent; }
    return;
  }
  const y = 0;
  setSheet(`${X.compareList().length ? `<p><a class="link" href="#/x">Compare: ${X.compareList().length} region${X.compareList().length === 1 ? '' : 's'} chosen</a></p>` : ''}<p><a class="link" href="#/s">Wine styles: red, sparkling, sweet, fortified and more</a></p><p><a class="link" href="#/fam">Grape families: Muscat, Malvasia, Pinot and more</a></p>` + await X.filterSheet(), 'Filter');
  sheetBody.scrollTop = y;
  X.bindFilter(sheetBody, grapes, renderFilter, facets);
}
$('#btn-filter').addEventListener('click', () => { location.hash = location.hash === '#/f' ? '#/' : '#/f'; });

/** The open region's 3D scene is no longer shown: drop the references so no handler works on it. */
function dropTerrain() { state.terrainScene = null; state.tile = null; state.land = null; }

/** Back from a 3D terrain to the globe without a flight (filter, compare and grape pages). */
function leaveTerrain() {
  Win.setRegion(null);
  // forget the region: a region still loading stops (it checks state.region), and nothing later mistakes the old
  // tile and scene for an open one (the theme switch did, and the globe disappeared)
  // a flight still running (the arrival settle on the terrain, or the flight in while a region loads) would carry
  // on moving the camera after we reset it, leaving the globe far out of view
  if (state.level === 'region' || state.region) cancelAnim();
  exitStudy();
  state.region = null; state.country = null; dropTerrain();
  if (state.level !== 'globe') {
    // clear any prior country or region selection, forced labels, and tools so nothing leaks onto the next page
    state.level = 'globe'; app.className = app.className.replace(/level-\w+/, 'level-globe');
    $('#toolbar').hidden = true; $('#legend').hidden = true; clearLabels();
    M.select({});
  }
}

// ---------------------------------------------------------------- pages that list areas move the map to them
let filterIds = null; // what the filter page last matched, kept while other pages show their own areas
/** Frame a set of areas: the map shows where they are and names only them. Spread over the world: the globe. */
async function frameIds(ids) {
  if (ids && !Array.isArray(ids)) ids = [...ids]; // the filter gives a Set: it has no length, so the map never moved (review)
  setMapFilter(ids && ids.length ? ids : null);
  if (!ids || !ids.length) return M.toWorld();
  const regs = await getJSON('data/web/regions.json'), want = new Set(ids);
  let b = null;
  for (const r of regs) {
    if (!want.has(r.id)) continue;
    const x = r.bbox || (r.xy && [r.xy[0], r.xy[1], r.xy[0], r.xy[1]]); if (!x) continue;
    b = b ? [Math.min(b[0], x[0]), Math.min(b[1], x[1]), Math.max(b[2], x[2]), Math.max(b[3], x[3])] : [...x];
  }
  if (!b || b[2] - b[0] > 100 || b[3] - b[1] > 60) return M.toWorld();
  return M.toCountry(b);
}
/** A page opened from the tool rail shows its panel, even when the panel was folded to a tab before. */
function showPanel() {
  if (document.body.classList.contains('side-mini')) $('#side-fold')?.click();
}

// ---------------------------------------------------------------- router
let routeSeq = 0;
async function route() {
  const h = location.hash || '#/', seq = ++routeSeq;
  stampHistory(); clearStatus(); cancelEntry();
  if (state.study) await exitStudy();
  clearSearch(); setPins([]); // nothing from the last page (a typed query, its pins) is carried to the next
  if (h !== '#/' && h !== '#') intro = false;
  const [, kind, id] = h.match(/^#\/(c|r|g)\/(.+)$/) || [];
  if (kind) skeletonSoon(seq);
  try {
    if (Nav.NAV_PAGES.has(h)) {
      endProfile(); leaveTerrain();
      const [title, html] = await Nav.navSheet(h);
      if (seq !== routeSeq) return;
      setSheet(html, title); crumbs([[title, h]]); showPanel(); setMapFilter(null); M.toWorld();
      sheet.classList.remove('expanded', 'collapsed');
      return;
    }
    if (h === '#/help') {
      endProfile(); leaveTerrain();
      setSheet(guideHTML(), 'How to use'); crumbs([['Guide', h]]); showPanel(); setMapFilter(null); M.toWorld();
      sheet.classList.remove('expanded', 'collapsed'); // phones: pages open at half height (audit item 13)
      return;
    }
    if (h === '#/fav') {
      endProfile(); leaveTerrain();
      setSheet(Fav.favSheet(), 'Favourites'); crumbs([['Favourites', h]]); showPanel();
      frameIds(Fav.list().filter(f => f.k === 'r').map(f => f.id));
      sheet.classList.remove('expanded', 'collapsed'); // phones: pages open at half height (audit item 13)
      return;
    }
    if (h === '#/fam' || h.startsWith('#/fam/')) {
      endProfile(); leaveTerrain();
      const fid = h === '#/fam' ? null : decodeURIComponent(h.slice(6));
      const html = fid ? await Somm.familySheet(fid, regionLinks) : await Somm.familiesSheet();
      if (seq !== routeSeq) return;
      if (!html) { location.replace('#/fam'); return; }
      const fname = fid ? (html.match(/<h1[^>]*>([^<]*)<\/h1>/) || [, fid])[1].replace(/&amp;/g, '&') : 'Grape families';
      setSheet(html, fname); showPanel(); setMapFilter(null); M.toWorld();
      sheet.classList.remove('expanded', 'collapsed'); // phones: pages open at half height (audit item 13)
      crumbs(fid ? [['Grape families', '#/fam'], [fname, h]] : [['Grape families', h]]);
      return;
    }
    if (h.startsWith('#/glossary?')) {
      const term = h.slice(11);
      endProfile(); leaveTerrain();
      setSheet(Pages.glossarySheet(), 'Glossary'); crumbs([['Glossary', '#/glossary']]); showPanel(); setMapFilter(null); M.toWorld();
      sheet.classList.remove('expanded', 'collapsed');
      const dt = document.getElementById('g-' + term);
      if (dt) { // scroll inside the panel's own scroll area so the term sits below the Beginner/Expert switch, not under it
        dt.classList.add('hit');
        requestAnimationFrame(() => { const sc = document.getElementById('sheet-body') || dt.closest('#sheet');
          if (sc) sc.scrollTop += dt.getBoundingClientRect().top - sc.getBoundingClientRect().top - 12; else dt.scrollIntoView({ block: 'start' }); });
      }
      return;
    }
    if (Pages.PAGES.has(h)) {
      endProfile(); leaveTerrain();
      const [, title] = Pages.PAGE_SEARCH.find(p => p[0] === h);
      const html = h === '#/glossary' ? Pages.glossarySheet() : h === '#/coverage' ? await Pages.coverageSheet()
        : h === '#/changes' ? Pages.changesSheet()
        : h === '#/offline' ? await Pages.offlineSheet(Off.flags(), await getJSON('data/web/regions.json').catch(() => []))
        : Pages.sourcesSheet();
      if (seq !== routeSeq) return;
      setSheet(html, title); crumbs([[title, h]]); showPanel(); setMapFilter(null); M.toWorld();
      sheet.classList.remove('expanded', 'collapsed');
      return;
    }
    if (h === '#/s' || h.startsWith('#/s/')) {
      endProfile(); leaveTerrain();
      const sid = h === '#/s' ? null : decodeURIComponent(h.slice(4));
      const html = sid ? await Styles.styleSheet(sid, regionLinks) : await Styles.stylesSheet();
      if (seq !== routeSeq) return;
      if (!html) { notFound(); return; }
      const sname = sid ? (html.match(/<h1[^>]*>([^<]*)<\/h1>/) || [, sid])[1].replace(/&amp;/g, '&') : 'Wine styles';
      setSheet(html, sname); showPanel();
      sheet.classList.remove('expanded', 'collapsed'); // phones: pages open at half height (audit item 13)
      crumbs(sid ? [['Wine styles', '#/s'], [sname, h]] : [['Wine styles', h]]);
      frameIds(sid ? await Styles.styleIds(sid) : null);
      return;
    }
    if (h === '#/f' || h === '#/x') {
      endProfile();
      leaveTerrain();
      if (h === '#/f') { crumbs([['Filter', h]]); await renderFilter(); if (!filterIds) M.toWorld(); }
      else { setSheet(await X.compareSheet(X.compareList()), 'Compare'); crumbs([['Compare', h]]); frameIds(X.compareList()); }
      showPanel();
      sheet.classList.remove('expanded', 'collapsed'); // phones: pages open at half height (audit item 13)
      return;
    }
    if (kind === 'c') await showCountry(decodeURIComponent(id));
    else if (kind === 'r') {
      const rid = storedId(decodeURIComponent(id)), plain = plainId(rid);
      if (plain !== rid && decodeURIComponent(id) !== plain) history.replaceState(history.state, '', `#/r/${plain}`);
      await showRegion(rid);
    }
    else if (kind === 'g') {
      endProfile(); leaveTerrain();
      const g = decodeURIComponent(id);
      let gh;
      try { gh = await grapeSheet(g); } catch (err) {
        if (!/HTTP 404/.test(err?.message || '')) throw err;
        // a link to a grape id that does not exist (e.g. #/g/riesling): go to the grape it plainly means, or say so
        // and offer the nearest names, instead of blaming the connection (device test, 15 Dec)
        await Search.load().catch(() => {});
        if (seq !== routeSeq) return;
        const hits = Search.query(g.replace(/[-_]+/g, ' '), 30).filter(x => x.k === 'grape').slice(0, 6);
        if (hits[0] && hits[0].score >= 80 && !(hits[1] && hits[1].score >= hits[0].score - 2)) { location.replace(`#/g/${hits[0].id}`); return; }
        setSheet(`<h1>No grape page called “${esc(g)}”</h1>
          <p>${hits.length ? 'These grapes have a similar name:' : 'Try the search box above, which also knows synonyms.'}</p>
          ${hits.length ? `<ul class="list">${hits.map(x => `<li><a class="link" href="#/g/${encodeURIComponent(x.id)}">${esc(x.t)}</a> <span class="note">${esc(x.s || '')}</span></li>`).join('')}</ul>` : ''}`, 'Grape not found');
        sheet.classList.remove('expanded', 'collapsed');
        crumbs([['Grapes', '#/f'], ['Not found', h]]);
        return;
      }
      if (seq !== routeSeq) return;
      // the display name, not the slug, in the tab title, favourites and crumb (audit item 8)
      const gname = (gh.match(/<h1[^>]*>([^<]*)<\/h1>/) || [, g])[1].replace(/&amp;/g, '&');
      setSheet(gh, gname, ['g', g, gname]);
      sheet.classList.remove('expanded', 'collapsed'); // phones: pages open at half height (audit item 13)
      crumbs([['Grapes', '#/f'], [gname, h]]);
      const [gObj, cs, rs, pl] = await Promise.all([
        getJSON(`data/grapes/${g}.json`).catch(() => null),
        getJSON('data/web/countries.json').catch(() => []),
        getJSON('data/web/regions.json').catch(() => []),
        getJSON('data/web/planted.json').catch(() => ({})),
      ]);
      if (seq !== routeSeq) return;
      const grapeRegions = [...new Set([
        ...(gObj?.regions || []),
        ...((pl?.[g] || []).map(x => (typeof x === 'string' ? x : x?.id)).filter(Boolean)),
      ])];
      setMapFilter(grapeRegions.length ? grapeRegions : null);
      const target = grapeMapBox(gObj, cs, rs, pl);
      if (target?.bbox) {
        M.select({ country: target.iso });
        await M.toCountry(target.bbox).catch(e => console.warn('Map grape flight skipped', e));
      } else {
        M.select({});
        await M.toWorld().catch(e => console.warn('Map grape world skipped', e));
      }
    } else if (KNOWN_PAGES.has(h)) await showGlobe();
    else notFound();
  } catch (e) {
    console.error('Route failed', h, e);
    if (seq === routeSeq) showError('Sorry, this page did not load. Check your connection and try again.');
  }
}
function clearStatus() { statusEl.classList.remove('err'); statusEl.textContent = ''; }
/** A plain message with a Retry button (details go to the console, not the screen). */
function showError(msg) {
  statusEl.classList.add('err');
  statusEl.innerHTML = `<span>${esc(msg)}</span> <button type="button" class="chip sm" id="btn-retry">Retry</button>`;
  statusEl.querySelector('#btn-retry').addEventListener('click', () => { clearStatus(); route(); });
}
window.addEventListener('hashchange', route);
// keyboard on the map: MapLibre moves, zooms and turns with the arrows and + / -; Enter opens what is in the centre
$('#map').addEventListener('keydown', e => {
  if (e.key !== 'Enter') return;
  const hit = M.pickCentre(); if (!hit) return;
  e.preventDefault(); location.hash = hit.kind === 'region' ? `#/r/${hit.id}` : `#/c/${hit.id}`;
});

// ---------------------------------------------------------------- boot
(async () => {
  // the welcome tour opens with the page, before the globe's data has loaded, so it never appears a moment later
  // under a first tap (device test, 15 Dec); its steps do not need the globe
  try { maybeTour(); } catch (e) { console.warn('Tour', e); }
  try {
    await initGlobe();
  } catch (e) {
    console.warn('Map unavailable', e);
    if (!mapOK) { renderer = null; controls = null; }
    app.classList.add('no-gl'); // 2D fallback: flat world map behind the sheet
    statusEl.textContent = 'This device cannot show the map. Country and region pages still work.';
    setTimeout(() => { if (!statusEl.classList.contains('err')) statusEl.textContent = ''; }, 6000);
  }
  if (hasWebGL) Win.init({ renderer: () => renderer, camera, controls: () => controls, canvas, fly: (p, t, ms) => fly(p, t, ms, true),
    onChange: () => { frameVisible(); requestRender(); },
    onEnter: () => { if (state.tile) { state.tile.compose({ natural: true }); requestRender(); } },
    onExit: () => resetLayers(),
    onOpenVineyard: () => { if (isExpert()) enterStudy('vineyard'); },
    onUnfold: () => { if (state.level === 'region' && state.land && !reducedMotion()) { FX.rise(state.land, 1100); requestRender(); } } });
  $('#btn-window').addEventListener('click', async () => {
    if (!isExpert()) return;
    if ((state.study && state.studyKind === 'terrain') || await enterStudy('terrain')) Win.enter();
  });
  scheduleLoop();
  await route();
  window.__ta = { state, camera, Win, map: M.get };
  if ('serviceWorker' in navigator && location.protocol !== 'file:') {
    // A new release never waits for a second refresh. sw.js gives a new visit the new code at once; a page that was
    // already open reloads by itself only in its first seconds, before the reader has done anything. Later it shows a
    // “New version” bar with a Reload button, so a page is never pulled away while someone reads it.
    const hadController = !!navigator.serviceWorker.controller;
    let reloading = false, touched = false;
    for (const ev of ['pointerdown', 'keydown', 'wheel']) addEventListener(ev, () => { touched = true; }, { once: true, passive: true, capture: true });
    const latest = () => fetch('version.json', { cache: 'no-store' }).then(r => r.ok ? r.json() : null).then(v => v?.version || null).catch(() => null);
    const reload = async clear => {
      if (reloading) return;
      reloading = true;
      if (clear) try {
        await Promise.all((await caches.keys()).filter(k => k !== Off.PICS && k !== Off.SAVED).map(k => caches.delete(k))); // map pictures and saved areas stay
        await Promise.all((await navigator.serviceWorker.getRegistrations()).map(r => r.unregister()));
      } catch (e) { /* reload anyway */ }
      location.reload();
    };
    const offer = (v, clear) => {
      if (reloading) return;
      if (!touched && performance.now() < 30000 && sessionStorage.getItem('ta-fresh') !== v) { sessionStorage.setItem('ta-fresh', v); reload(clear); return; }
      let bar = $('#update-bar');
      if (!bar) {
        bar = Object.assign(document.createElement('div'), { id: 'update-bar' });
        bar.setAttribute('role', 'status'); document.body.append(bar);
      }
      bar.innerHTML = '<span>A new version is ready.</span> <button type="button" class="chip sm" data-reload>Reload</button> <button type="button" class="chip sm" data-later>Later</button>';
      bar.querySelector('[data-reload]').onclick = () => reload(clear);
      bar.querySelector('[data-later]').onclick = () => bar.remove();
    };
    navigator.serviceWorker.addEventListener('controllerchange', async () => {
      if (!hadController || reloading) return;
      const v = await latest();
      if (v && v !== APP_VERSION) offer(v, false); // already on the new release: nothing to do
    });
    navigator.serviceWorker.register('sw.js', { updateViaCache: 'none' }).then(reg => {
      // version.json is always read from the network. When it names a newer release, ask for the new service worker;
      // if it has not taken over 15 s later, offer a reload that first clears the stored copies.
      let pending = null;
      const check = () => latest().then(v => {
        if (!v || v === APP_VERSION || pending === v) return;
        pending = v; reg.update().catch(() => {});
        setTimeout(() => { if (!$('#update-bar')) offer(v, true); }, 15000);
      });
      check(); setInterval(() => { reg.update().catch(() => {}); check(); }, 30 * 60 * 1000);
      setTimeout(refreshSaved, 8000); addEventListener('online', () => setTimeout(refreshSaved, 4000));
      document.addEventListener('visibilitychange', () => { if (document.visibilityState === 'visible') { reg.update().catch(() => {}); check(); } });
    }).catch(() => {});
  }
})();

// Radio groups (Beginner/Expert, appearance): arrow keys move and select, as the ARIA radio-group pattern expects;
// only the selected option is in the Tab order.
function rovingRadios() {
  for (const g of document.querySelectorAll('[role="radiogroup"]'))
    for (const b of g.querySelectorAll('[role="radio"]')) b.tabIndex = b.getAttribute('aria-checked') === 'true' ? 0 : -1;
}
document.addEventListener('keydown', e => {
  const b = e.target.closest?.('[role="radio"]'); if (!b) return;
  const step = { ArrowRight: 1, ArrowDown: 1, ArrowLeft: -1, ArrowUp: -1 }[e.key]; if (!step) return;
  const all = [...b.closest('[role="radiogroup"]').querySelectorAll('[role="radio"]')];
  const next = all[(all.indexOf(b) + step + all.length) % all.length];
  e.preventDefault(); next.click(); next.focus(); rovingRadios();
});
new MutationObserver(rovingRadios).observe(document.body, { subtree: true, attributes: true, attributeFilter: ['aria-checked'], childList: true });
rovingRadios();
