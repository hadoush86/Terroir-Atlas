// Terroir Atlas: the window view of a region (v10, Dec 2026).
// A region opens like a window onto its landscape: the camera comes down close to the ground and looks across the
// vineyards to a hazy horizon; the app's bars step aside for a slim glass rail and a serif caption. The light follows
// the sun over the region right now (dawn, day, golden hour, dusk, a starry night), the view drifts very slowly while
// you leave it alone, and soft ambient sound (made in the browser) can be turned on. The screen stays on while it is open.
// Also here: the foldable-phone layout (map above the fold, details below, when the browser reports the fold) and the
// unfold opening (the map opens from the fold line when the screen grows from phone size to unfolded size).
import * as THREE from 'three';
import * as FX from './fx.js';
import * as Light from './light.js';
import * as Amb from './ambient.js';
import * as Season from './season.js';
import * as Vines from './vines.js';
import { getJSON } from './util.js';
import { reducedMotion, rname } from './util.js';

const PI = Math.PI, clamp = (x, a, b) => Math.min(b, Math.max(a, x)), V3 = THREE.Vector3;
const KEY = 'ta-window';
const S = Object.assign({ sound: false, live: true, season: false }, (() => { try { return JSON.parse(localStorage.getItem(KEY)) || {}; } catch (e) { return {}; } })());
const save = () => { try { localStorage.setItem(KEY, JSON.stringify(S)); } catch (e) { /* private mode */ } };

let R, cam, controls, opts, ctx = null;
export let on = false;
let saveView = null, liveSun = null, lastLight = -1e9, bakedDir = null, wake = null, lastTouch = 0;
const RR = () => R();

export function init(o) { R = o.renderer; cam = o.camera; controls = o.controls; opts = o; buildUI(); setTimeout(foldWatch, 0); }

// ---------------------------------------------------------------- live light: the sun over the region now
function applyLight(force) {
  if (!ctx) return;
  const now = performance.now(); if (!force && now - lastLight < 60000) return; lastLight = now;
  const [lon, lat] = ctx.r.xy, sp = Light.solar(lon, lat, new Date()), p = Light.todPalette(sp.alt), day = sp.alt > -0.035;
  // the sky's glow sits where the sun really is; the light on the land comes from its direction but never from lower
  // than 17°, so a low winter sun still models the slopes; after sunset a soft cool light from the other side of the sky
  const dir = day ? Light.sunVector(Math.max(sp.alt, 0.3), sp.az) : Light.sunVector(0.6, sp.az + PI);
  liveSun = { alt: sp.alt, moment: Light.moment(sp.alt) };
  setPalette(p, dir);
  if (day) ctx.st.sky.material.uniforms.uSun.value.copy(Light.sunVector(Math.max(sp.alt, 0.01), sp.az));
  Amb.setSun(sp.alt * 180 / PI);
  // cast shadows from the real sun (long in the morning and evening, never from below 6°); rebaked when it has moved ~4°
  const sd = day ? Light.sunVector(clamp(sp.alt, 0.105, 1.5), sp.az) : dir.clone();
  if (!bakedDir || bakedDir.angleTo(sd) > 0.07) {
    const u = ctx.mesh.material.userData.u, tex = FX.bakeShadow(ctx.tile, sd);
    if (u.uShadow.value !== ctx.tile.shadowTex) u.uShadow.value.dispose();
    u.uShadow.value = tex; bakedDir = sd;
  }
  fog(); caption();
}
function setPalette(p, dir) {
  const { hemi, sun, st } = ctx;
  // at eye level much of the land faces away from the sun, so the sky's fill light is lifted a little while the view is open
  hemi.color.setHex(p.sky); hemi.groundColor.setHex(p.gnd); hemi.intensity = p.hemiI * (on ? 1.6 : 1);
  sun.color.setHex(p.sun); sun.intensity = p.sunI; sun.position.copy(dir);
  RR().toneMappingExposure = p.exp * (on ? 1.3 : 1);
  const u = st.sky.material.uniforms;
  u.uZ.value.setHex(p.zenith); u.uH.value.setHex(p.horizon); u.uG.value.setHex(p.glow); u.uF.value.setHex(p.floor); u.uSun.value.copy(dir); u.uStars.value = p.stars || 0;
  ctx.horizon = p.horizon; ctx.floorNow = p.floor;
}
function restoreLight() {
  if (!ctx) return;
  setPalette(ctx.pal, ctx.sd); ctx.st.floor.material.color.setHex(ctx.pal.floor);
  const u = ctx.mesh.material.userData.u;
  if (u.uShadow.value !== ctx.tile.shadowTex) { u.uShadow.value.dispose(); u.uShadow.value = ctx.tile.shadowTex; }
  bakedDir = null; liveSun = null; lastLight = -1e9;
}
/** Haze: in the window view it closes in, so the edge of the terrain block dissolves into the horizon. */
function fog() {
  if (!ctx) return;
  const { scene, span, st } = ctx, h = ctx.horizon ?? ctx.pal.horizon;
  scene.background = new THREE.Color(h);
  scene.fog = on ? new THREE.Fog(h, span * 0.3, span * 1.05) : new THREE.Fog(ctx.pal.horizon, span * 1.3, span * 5.2);
  // in the window view the floor plane is hidden and the sky dome carries on below the horizon in the horizon colour,
  // so there is no seam where the floor meets the sky
  st.floor.visible = !on; st.shadow.visible = !on;
  st.sky.material.uniforms.uF.value.setHex(on ? h : (ctx.floorNow ?? ctx.pal.floor));
}

// ---------------------------------------------------------------- the eye-level view
function groundAt(x, z) {
  const t = ctx.tile, [x0, y0, x1, y1] = t.meta.bounds_utm, res = t.meta.grid.res_m;
  const gx = clamp((x + (x1 - x0) / 2) / res, 0, t.W - 1), gy = clamp((z + (y1 - y0) / 2) / res, 0, t.H - 1);
  return t.height(gx, gy) * t.meta.exaggeration;
}
/** From the side the camera is on now, low over the land, looking across it; above any ridge in between. */
function windowPose() {
  const { span, zc } = ctx, c = controls(), az = Math.atan2(cam.position.x - c.target.x, cam.position.z - c.target.z);
  // camera low (about 5° above the middle of the region), looking out almost level so the horizon sits a third of the
  // way down the screen with sky above it, the way you would see a landscape from a window
  const tgt = new V3(0, zc, 0), dist = span * 0.44, el = 5 * PI / 180;
  const pos = new V3(Math.sin(az) * Math.cos(el), Math.sin(el), Math.cos(az) * Math.cos(el)).multiplyScalar(dist).add(tgt);
  for (let it = 0; it < 4; it++) {
    let need = groundAt(pos.x, pos.z) + span * 0.035 - pos.y;
    for (let i = 1; i < 10; i++) { const k = i / 10, x = pos.x + (tgt.x - pos.x) * k, z = pos.z + (tgt.z - pos.z) * k, y = pos.y + (tgt.y - pos.y) * k;
      need = Math.max(need, (groundAt(x, z) + span * 0.01 - y) / (1 - k)); }
    if (need <= 0) break; pos.y += need;
  }
  tgt.y = pos.y - Math.hypot(pos.x - tgt.x, pos.z - tgt.z) * Math.tan((cam.aspect > 1 ? 10 : 6) * PI / 180); // wide screens look a little lower
  return { pos, tgt };
}

// ---------------------------------------------------------------- open / close
export function enter() {
  if (!ctx || on) return;
  const c = controls();
  saveView = { pos: cam.position.clone(), tgt: c.target.clone(), minP: c.minPolarAngle, maxP: c.maxPolarAngle, pan: c.enablePan, minD: c.minDistance, maxD: c.maxDistance };
  on = true; lastTouch = performance.now();
  opts.onEnter?.();
  document.body.classList.add('immersive'); ui.root.hidden = false;
  S.live ? applyLight(true) : fog();
  Object.assign(c, { minPolarAngle: 0, maxPolarAngle: PI * 0.49, minDistance: 0, maxDistance: Infinity, enablePan: false });
  const p = windowPose(), span = ctx.span;
  opts.fly(p.pos, p.tgt, reducedMotion() ? 1 : 1700).then(() => {
    if (on) Object.assign(c, { minPolarAngle: PI * 0.36, maxPolarAngle: PI * 0.485, minDistance: span * 0.3, maxDistance: span * 0.8 });
  });
  wakeOn(); if (S.sound) Amb.start();
  if (S.season) seasonOn(true);
  caption(); poke(); syncUI(); opts.onChange?.();
  ui.root.querySelector('.r-exit').focus({ preventScroll: true, focusVisible: false });
}
export function exit(quiet) {
  if (!on) return;
  on = false;
  document.body.classList.remove('immersive', 'immersive-idle');
  ui.root.hidden = true;
  const c = controls(); c.autoRotate = false;
  Amb.stop(); wakeOff(); restoreLight(); fog(); seasonOn(false);
  if (saveView && ctx) {
    Object.assign(c, { minPolarAngle: saveView.minP, maxPolarAngle: saveView.maxP, enablePan: saveView.pan, minDistance: saveView.minD, maxDistance: saveView.maxD });
    if (!quiet) opts.fly(saveView.pos, saveView.tgt, reducedMotion() ? 1 : 1000);
  }
  saveView = null; opts.onExit?.(); opts.onChange?.();
}
/** main.js: a region opened, or closed (null). */
export function setRegion(c) {
  if (on) exit(true);
  ctx = c; smFor = null; bakedDir = null; liveSun = null; lastLight = -1e9;
}

/** Per frame while the region is open. True while the view should keep drawing (slow drift, light changes). */
export function frame(now) {
  if (!on || !ctx) return false;
  if (S.live) applyLight(false);
  // a very slow drift round the region while it is left alone (one turn in about 8 minutes); stops at a touch
  const c = controls(), still = now - lastTouch > 6000 && !reducedMotion();
  c.autoRotate = still; c.autoRotateSpeed = 0.12;
  if (!ui.root.querySelector('.set')?.matches(':hover') && now - lastTouch > 4500) document.body.classList.add('immersive-idle');
  return still;
}

// ---------------------------------------------------------------- keep the screen on
async function wakeOn() { if (!navigator.wakeLock || wake) return; try { wake = await navigator.wakeLock.request('screen'); wake.addEventListener('release', () => { wake = null; }); } catch (e) { wake = null; } }
function wakeOff() { try { wake?.release(); } catch (e) { /* gone */ } wake = null; }
document.addEventListener('visibilitychange', () => { if (on && document.visibilityState === 'visible') wakeOn(); });

// ---------------------------------------------------------------- interface: glass rail and caption
const ui = {};
const ICON = {
  close: '<path d="M6 6l12 12M18 6L6 18"/>',
  sound: '<path d="M4 9.5h3.5L12 5.5v13l-4.5-4H4z"/><path d="M15.5 9a4 4 0 010 6M18 6.5a7.5 7.5 0 010 11"/>',
  mute: '<path d="M4 9.5h3.5L12 5.5v13l-4.5-4H4z"/><path d="M16 9.5l5 5M21 9.5l-5 5"/>',
  leaf: '<path d="M5 19c0-8 5-13 14-14-1 9-6 14-14 14z"/><path d="M5 19l8-8"/>',
  play: '<path d="M8 5.5v13l10.5-6.5z" fill="currentColor"/>',
  pause: '<path d="M8 5.5v13M16 5.5v13" stroke-width="3"/>',
  sun: '<circle cx="12" cy="12" r="4"/><path d="M12 2.5v2.5M12 19v2.5M2.5 12H5M19 12h2.5M5.3 5.3l1.8 1.8M16.9 16.9l1.8 1.8M5.3 18.7l1.8-1.8M16.9 7.1l1.8-1.8"/>',
};
const svg = k => `<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">${ICON[k]}</svg>`;
function buildUI() {
  const root = ui.root = document.createElement('div'); root.id = 'immersive'; root.hidden = true;
  root.innerHTML = `
  <nav class="rail glass" aria-label="Window view">
    <button class="r-exit" aria-label="Close the window view">${svg('close')}</button>
    <button class="r-sound" aria-pressed="false" aria-label="Ambient sound">${svg('mute')}</button>
    <button class="r-light" aria-pressed="true" aria-label="Light of the region's own time of day">${svg('sun')}</button>
    <button class="r-season" aria-pressed="false" aria-label="Watch the vines through the year">${svg('leaf')}</button>
  </nav>
  <section class="season glass" hidden aria-label="The growing season">
    <div class="s-top"><button class="s-play" aria-label="Play the year">${svg('play')}</button>
      <div class="s-txt"><p class="s-date"></p><p class="s-stage"></p></div>
      <button class="s-info" aria-expanded="false" aria-label="How the dates are worked out">i</button></div>
    <div class="s-track"><input type="range" min="0" max="364" step="1" aria-label="Day of the year"><div class="s-marks"></div><div class="s-months"></div></div>
    <div class="s-note" hidden></div>
  </section>
  <p class="toast" role="status" aria-live="polite"></p>
  <div class="cap"><p class="eb"></p><h2></h2><p class="tm"></p></div>`;
  document.getElementById('stage').appendChild(root);
  ui.season = root.querySelector('.season'); ui.seasonBtn = root.querySelector('.r-season');
  ui.range = root.querySelector('.season input'); ui.play = root.querySelector('.s-play');
  ui.seasonBtn.onclick = () => { S.season = !S.season; save(); seasonOn(S.season); syncUI(); };
  ui.range.oninput = () => { stopPlay(); seasonDay(+ui.range.value); };
  ui.play.onclick = () => playing ? stopPlay() : startPlay();
  root.querySelector('.s-info').onclick = e => { const n = root.querySelector('.s-note'); n.hidden = !n.hidden; e.currentTarget.setAttribute('aria-expanded', !n.hidden); };
  ui.sound = root.querySelector('.r-sound'); ui.light = root.querySelector('.r-light'); ui.cap = root.querySelector('.cap'); ui.toast = root.querySelector('.toast');
  root.querySelector('.r-exit').onclick = () => exit();
  ui.sound.onclick = () => { S.sound = !S.sound; save(); S.sound ? Amb.start() : Amb.stop(); syncUI(); say(S.sound ? 'Ambient sound on' : 'Ambient sound off'); };
  ui.light.onclick = () => { S.live = !S.live; save(); S.live ? applyLight(true) : (restoreLight(), fog(), caption()); syncUI();
    say(S.live ? 'Light of the region’s own time of day' : 'Classic golden-hour light'); };
  for (const ev of ['pointerdown', 'keydown', 'wheel']) addEventListener(ev, () => { if (on) poke(); }, { capture: true, passive: true });
  addEventListener('keydown', e => { if (on && e.key === 'Escape') exit(); });
}
let toastT = 0;
function say(t) { ui.toast.textContent = t; ui.toast.classList.add('on'); clearTimeout(toastT); toastT = setTimeout(() => ui.toast.classList.remove('on'), 1800); }
function syncUI() {
  ui.sound.setAttribute('aria-pressed', S.sound); ui.sound.innerHTML = svg(S.sound ? 'sound' : 'mute');
  ui.light.setAttribute('aria-pressed', S.live);
  ui.seasonBtn.setAttribute('aria-pressed', S.season);
}

// ---------------------------------------------------------------- the growing season: vines in the foreground
let sm = null, sDay = 0, playing = false, playRaf = 0, berry = 'blanc', smFor = null;
async function seasonModel() {
  if (smFor === ctx) return sm;
  smFor = ctx; sm = null;
  const cl = ctx.tile?.meta?.members?.[ctx.r.id]?.climate;
  sm = Season.model(cl?.monthly_tmean_c, ctx.r.xy[1]);
  if (sm) sm.koppen = cl.koppen || '';
  berry = 'blanc';
  try { // berry colour: from the area's main (else permitted) grapes; dark and pale varieties both: alternate vines
    const [reg, gn] = await Promise.all([getJSON(`data/regions/${ctx.r.id}.json`), getJSON('data/web/grapes.json')]);
    const g = reg.grapes || {}, list = g.principal?.length ? g.principal : g.permitted || [];
    const col = list.map(x => gn[x]?.[1]).filter(Boolean), cs = reg.styles?.colours || [];
    const dark = col.some(c => c === 'noir' || c === 'rouge') || cs.includes('red'), pale = col.some(c => c === 'blanc' || c === 'gris') || cs.includes('white');
    berry = dark && pale ? 'both' : dark ? 'noir' : 'blanc';
    const whose = g.principal?.length ? 'main grapes' : list.length ? 'permitted grapes' : 'wines';
    if (sm) sm.colours = dark && pale ? `dark and pale grapes on alternate vines, as the area’s ${whose} include both` : dark ? `dark grapes, as the area’s ${whose} are dark` : pale ? `pale grapes, as the area’s ${whose} are pale` : '';
  } catch (e) { /* stays pale */ }
  return sm;
}
async function seasonOn(v) {
  ui.season.hidden = !v; document.body.classList.toggle('season-on', v);
  if (!v) { stopPlay(); Vines.show(false); return; }
  const m = await seasonModel();
  if (!m) { ui.season.querySelector('.s-date').textContent = 'Season not available'; ui.season.querySelector('.s-stage').textContent = 'No monthly temperatures for this area.'; Vines.show(false); return; }
  seasonMarks(m); Vines.show(true);
  // open on today; unless motion is reduced, the year then plays from the end of winter
  seasonDay(reducedMotion() ? Season.today(m) : Math.max(0, (m.start || 0) - 20));
  if (!reducedMotion()) startPlay();
}
function seasonMarks(m) {
  const marks = ui.season.querySelector('.s-marks'), months = ui.season.querySelector('.s-months');
  const tick = (s, cls, t) => s == null ? '' : `<span class="${cls}" style="left:${(s / 364) * 100}%" title="${t}"></span>`;
  marks.innerHTML = tick(m.flo, 'flo', 'Flowering') + tick(m.ver, 'ver', 'Véraison') + tick(m.ripe, 'ripe', 'Sugar ripeness') + `<span class="now" style="left:${Season.today(m) / 364 * 100}%" title="Today"></span>`;
  months.innerHTML = Array.from({ length: 12 }, (_, i) => `<span>${Season.label(i * 30.4 + 2, m, { month: 'narrow' })}</span>`).join('');
  const d = s => s == null ? '<b>not reached</b> in an average year' : `<b>${Season.label(s, m, { day: 'numeric', month: 'long' })}</b>`;
  ui.season.querySelector('.s-note').innerHTML = `
    <p>Modelled dates for an average year (${esc(m.koppen ? 'climate ' + m.koppen + ', ' : '')}temperatures 1991–2020): flowering ${d(m.flo)}, véraison (the grapes change colour) ${d(m.ver)}, sugar ripeness at 200 g/L ${d(m.ripe)}.</p>
    <p>Timed with the published heat sums for ${Season.REF.grape}, the variety whose three stages are given in the open source: the GFV model (daily mean above 0 °C from 1 March; flowering ${Season.REF.flo}, véraison ${Season.REF.ver} °C·days) and the GSR model (from 1 April; 200 g/L at ${Season.REF.sug}). Parker et al. 2020, OENO One 54(4), citing Parker et al. 2013 and 2020.${m.south ? ' The published start days are for the Northern Hemisphere; here they are counted from 1 September and 1 October, the atlas’s own six-month shift.' : ''}</p>
    <p>Real dates move with each year’s weather, the variety and the site. Bud break, shoot growth, autumn colour and leaf fall are drawn for illustration, not modelled, and harvest depends on the wine. The vines are a 3D drawing${m.colours ? `, with ${esc(m.colours)}` : ''}.</p>`;
}
const esc = t => String(t).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
function stageText(m, s, st) {
  const at = (x, t) => x != null && Math.abs(s - x) <= 6 ? `${t} · modelled ${Season.label(x, m)}` : null;
  return at(m.flo, 'Flowering') || at(m.ver, 'Véraison: the grapes change colour') || at(m.ripe, 'Sugar ripeness, 200 g/L') ||
    (st.pruned || st.L === 0 ? 'Winter rest' : st.fall > 0.6 ? 'Leaf fall' : st.autumn > 0.2 ? 'Autumn colour' :
      m.ripe != null && s > m.ripe ? 'Ripe grapes' : m.ver != null && s > m.ver ? 'Ripening' : m.flo != null && s > m.flo ? 'Berries forming' :
        st.L < 0.12 ? 'Bud break' : 'Shoots and leaves growing');
}
function seasonDay(s) {
  if (!sm || !ctx) return;
  sDay = ((Math.round(s) % 365) + 365) % 365; ui.range.value = sDay;
  const st = Vines.stateAt?.(sm, sDay) ?? null;
  ui.season.querySelector('.s-date').textContent = Season.label(sDay, sm, { day: 'numeric', month: 'long' });
  ui.season.querySelector('.s-stage').textContent = stageText(sm, sDay, st);
  Vines.draw(ui.root, st, berry, { sun: ctx.sun, hemi: ctx.hemi, horizon: ctx.horizon ?? ctx.pal.horizon });
}
function startPlay() {
  if (!sm) return; playing = true; ui.play.innerHTML = svg('pause'); ui.play.setAttribute('aria-label', 'Pause');
  // the year in about 23 seconds
  let last = performance.now(), acc = sDay;
  const tick = now => { if (!playing) return; const dt = Math.min(0.1, (now - last) / 1000); last = now; acc = (acc + dt * 16) % 365; seasonDay(acc); playRaf = requestAnimationFrame(tick); };
  playRaf = requestAnimationFrame(tick);
}
function stopPlay() { playing = false; cancelAnimationFrame(playRaf); ui.play && (ui.play.innerHTML = svg('play'), ui.play.setAttribute('aria-label', 'Play the year')); }
function caption() {
  if (!ctx || !ui.cap) return;
  const [lon, lat] = ctx.r.xy, clock = Light.localClock(ctx.r.c, lon, lat);
  ui.cap.querySelector('.eb').textContent = `Terroir Atlas · ${ctx.country || ''}`;
  ui.cap.querySelector('h2').textContent = rname(ctx.r) || '';
  ui.cap.querySelector('.tm').textContent = `${clock.text} ${clock.exact ? 'local time' : 'sun time'}${S.live && liveSun ? ' · ' + liveSun.moment : ''}`;
}
setInterval(() => { if (on) caption(); }, 30000);
function poke() { lastTouch = performance.now(); document.body.classList.remove('immersive-idle'); if (on) controls().autoRotate = false; }

// ---------------------------------------------------------------- foldable phones
function realSegs() {
  try { const v = window.viewport; if (v?.segments?.length > 1) return [...v.segments].map(r => ({ x: r.x, y: r.y, w: r.width, h: r.height })); } catch (e) { /* none */ }
  try { if (window.getWindowSegments) { const s = window.getWindowSegments(); if (s?.length > 1) return s.map(r => ({ x: r.left, y: r.top, w: r.width, h: r.height })); } } catch (e) { /* none */ }
  return null;
}
/** Stand view: half-open like a small laptop (hinge across the screen), the map above the fold and details below it. */
let lastMin = Math.min(innerWidth, innerHeight), lastW = innerWidth, lastH = innerHeight;
const coarse = () => matchMedia('(pointer: coarse)').matches;
/** Safari reports no fold, so an unfold is read from the size alone: on a touch screen the short side and the area grow
 *  and the width changes a lot. Turning the phone keeps the short side, and the keyboard changes only the height. */
function unfolded(w, h) {
  const m = Math.min(w, h);
  if (lastMin < 560 && m >= 560) return true;
  return coarse() && m >= lastMin * 1.15 && w * h >= lastW * lastH * 1.05 && Math.abs(w - lastW) >= lastW * .25;
}
function foldWatch() {
  const s = realSegs()?.slice(0, 2).sort((a, b) => a.y - b.y);
  // Settings > Stand view (look.js): Auto follows the fold, On also uses it on any wide screen, Off never
  let pref = 'auto'; try { pref = JSON.parse(localStorage.getItem('ta-look') || '{}').stand || 'auto'; } catch (e) { /* default */ }
  const fold = !on && !!s && Math.abs(s[0].y - s[1].y) > Math.abs(s[0].x - s[1].x);
  // Safari tells the page nothing about the hinge, so On is the way to get it there: any wide screen at least 440 px tall
  const flat = !on && !fold && pref === 'on' && innerWidth > innerHeight && innerHeight >= 440;
  const stand = pref !== 'off' && (fold || flat);
  document.body.classList.toggle('stand', stand);
  if (stand) document.documentElement.style.setProperty('--hinge', `${fold ? Math.round((s[0].y + s[0].h + s[1].y) / 2) : Math.round(innerHeight * .52)}px`);
  // unfold: the screen grows from phone size to unfolded size, and the map opens from the fold line
  const m = Math.min(innerWidth, innerHeight);
  if (unfolded(innerWidth, innerHeight) && !reducedMotion()) {
    const st = document.getElementById('stage');
    st.classList.remove('unfold'); void st.offsetWidth; st.classList.add('unfold');
    setTimeout(() => st.classList.remove('unfold'), 1200);
    opts?.onUnfold?.();
  }
  lastMin = m; lastW = innerWidth; lastH = innerHeight;
}
addEventListener('resize', () => setTimeout(foldWatch, 60));
addEventListener('ta:look', () => foldWatch());
try { navigator.devicePosture?.addEventListener('change', foldWatch); } catch (e) { /* none */ }
