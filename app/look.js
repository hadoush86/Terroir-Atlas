/* Terroir Atlas v10.4 look: the Holo Atlas design language (title block, glass tool rail, round photos, tile settings,
 * stand view and unfold reveal). It sits beside main.js and follows the page from the outside: the route (location.hash),
 * the breadcrumbs main.js writes and the sheet. The styles are in look.css. */
import { storedId, getJSON, esc, reducedMotion, rname, localAlt, lvlName, ownPhoto, nearestArea } from './util.js';
import { localClock, timeZone } from './light.js';
import { themePref, setTheme } from './theme.js';

const $ = s => document.querySelector(s);
const root = document.documentElement, body = document.body, app = $('#app'), stage = $('#stage'), sheet = $('#sheet');

// ---------------------------------------------------------------- settings (kept on this device)
const K = 'ta-look', D = { rest: 0, wake: 0, clear: 0, clock: 1, stand: 'auto', iris: 1, text: 'system', saver: 'auto' };
const S = { ...D };
try { Object.assign(S, JSON.parse(localStorage.getItem(K) || '{}')); } catch (e) { /* defaults */ }
const save = () => { try { localStorage.setItem(K, JSON.stringify(S)); } catch (e) { /* private mode */ } };
// Text size of the reading panel. System follows the text size set on iPhone and iPad (Settings > Display & Brightness >
// Text Size, read through Safari's -apple-system-body font); elsewhere it is the normal size.
const TEXT = { system: null, default: 1, large: 1.15, larger: 1.3, largest: 1.5 };
function systemText() {
  const t = document.createElement('span'); t.style.cssText = 'font: -apple-system-body; position: absolute; visibility: hidden';
  if (!t.style.font || !matchMedia('(pointer: coarse)').matches) return 1; // not Safari on iPhone or iPad (the Mac's body size is smaller by design)
  document.body.appendChild(t); const px = parseFloat(getComputedStyle(t).fontSize); t.remove();
  return Number.isFinite(px) && px > 0 ? Math.min(1.6, Math.max(0.85, px / 17)) : 1;
}
function applyText() { root.style.setProperty('--ts', String(TEXT[S.text] ?? systemText())); }
addEventListener('focus', applyText); document.addEventListener('visibilitychange', () => { if (!document.hidden) applyText(); });
// Data saver: Auto follows the browser's own data-saver switch where it reports one
const saverOn = () => S.saver === 'on' || (S.saver === 'auto' && !!navigator.connection?.saveData);
export const dataSaver = saverOn;
function applySettings() {
  applyText();
  body.classList.toggle('saver', saverOn());
  body.classList.toggle('clear', !!S.clear);
  body.classList.toggle('no-clock', !S.clock);
  body.classList.toggle('no-reveal', !S.iris);
  wake(); idle();
  dispatchEvent(new CustomEvent('ta:look', { detail: { ...S } })); // the stand view re-reads its setting (immersive.js)
}

// ---------------------------------------------------------------- data
let REG = null, BY = null, CN = null, TILED = null, ALL = null, FACE = null, LAND = {};
async function data() {
  if (REG) return;
  const [regs, cs, land] = await Promise.all([getJSON('data/web/regions.json'), getJSON('data/web/countries.json'),
    getJSON('data/web/badges.json').catch(() => ({}))]);
  LAND = land?.countries || {};
  REG = regs; BY = new Map(regs.map(r => [r.id, r])); CN = new Map(cs.map(c => [c.iso, c]));
  TILED = new Map();
  for (const r of regs) if (r.tile) { if (!TILED.has(r.c)) TILED.set(r.c, []); TILED.get(r.c).push(r); }
  for (const l of TILED.values()) l.sort((a, b) => a.rk - b.rk); // largest areas first
  // every wine area of every country, 3D or not (v10.16: the strip lists all 46 countries, not only those with 3D)
  ALL = new Map();
  for (const r of regs) { if (!ALL.has(r.c)) ALL.set(r.c, []); ALL.get(r.c).push(r); }
  for (const l of ALL.values()) l.sort((a, b) => a.rk - b.rk);
  // each country's photo: the top-level area with the most areas in 3D inside it; without 3D, its largest satellite view
  FACE = new Map([...ALL].map(([iso, l]) => {
    const t = TILED.get(iso);
    return [iso, t ? t.slice(0, 40).reduce((m, r) => kidsTiled(r) > kidsTiled(m) ? r : m, t[0]).tile : l.find(r => r.sat)?.sat];
  }));
}
const nameOf = r => rname(r);
const thumb = t => t ? `data/web/thumbs/${t}.webp` : '';
// an area's round photo: its own (ownPhoto in util.js), else that of the nearest area it belongs to, else its country's, so the
// strip never falls back to a letter; borrowedNote (util.js) says so on the page
const photoArea = r => nearestArea(r, BY, ownPhoto);
const pic = r => { const a = photoArea(r); return a ? thumb(ownPhoto(a)) : cImg(r.c); };
// what a borrowed photo shows, in a few words ('' when the photo is the area's own)
const borrowed = r => { const a = photoArea(r); return a === r ? '' : a ? nameOf(a) : LAND[r.c]?.landmark || ''; };
// a country's badge: its landmark photo (data/web/badges.json, v10.12), else the satellite crop of its main area
const cImg = iso => LAND[iso] ? `data/web/badges/${LAND[iso].file}` : thumb(FACE.get(iso));
const cTitle = iso => LAND[iso] ? `${CN.get(iso)?.name || iso}: ${LAND[iso].landmark}` : '';
const fmt = n => Number(n).toLocaleString('en');
function centre(iso) {
  const l = (TILED.get(iso) || []).concat(REG.filter(r => r.c === iso && r.xy && !r.tile).slice(0, 20)).filter(r => r.xy);
  if (!l.length) return null;
  return [l.reduce((s, r) => s + r.xy[0], 0) / l.length, l.reduce((s, r) => s + r.xy[1], 0) / l.length];
}
const kidsTiled = r => (r.kids || []).filter(k => BY.get(k)?.tile).length;
const kidsN = r => (r.kids || []).filter(k => BY.has(k)).length;

// ---------------------------------------------------------------- where we are
function where() {
  const h = location.hash || '#/';
  const m = h.match(/^#\/(c|r|g)\/(.+)$/);
  if (m) return { kind: m[1], id: storedId(decodeURIComponent(m[2])) };
  if (h === '#/' || h === '#') return { kind: 'globe' };
  return { kind: 'page', id: h };
}

// ---------------------------------------------------------------- title block over the map
const hero = Object.assign(document.createElement('header'), { id: 'hero' });
hero.setAttribute('aria-hidden', 'true'); // the sheet carries the same title for assistive technology
stage.appendChild(hero);
let place = null; // { iso, lon, lat, name } for the clock
let heroKey = '';
function eyebrow(parts) {
  return `<p class="eb">${parts.map(([t, h]) => h ? `<a href="${h}" tabindex="-1">${esc(t)}</a>` : `<span>${esc(t)}</span>`).join('<span class="sep">·</span>')}</p>`;
}
function sheetTitle() {
  const h = $('#sheet-body h1'); if (!h) return '';
  const c = h.cloneNode(true); c.querySelectorAll('button').forEach(b => b.remove());
  return c.textContent.trim();
}
async function renderHero() {
  await data();
  let w = where();
  // a link to a country or area that does not exist shows the not-found page, never the last place's title
  if ((w.kind === 'c' && !CN.get(w.id)) || (w.kind === 'r' && !BY.get(w.id))) w = { kind: 'page', id: '#/404' };
  let html = '', key = '';
  place = null;
  if (w.kind === 'globe') {
    key = 'globe';
    html = eyebrow([['Terroir Atlas']]) + `<p class="ttl">The world of wine</p><p class="sub">${CN.size} countries, ${fmt(REG.length)} wine areas<span class="expert-only">, ${fmt([...TILED.values()].reduce((s, l) => s + l.length, 0))} in 3D</span></p>`;
  } else if (w.kind === 'c') {
    const c = CN.get(w.id);
    key = 'c' + w.id;
    const n = REG.filter(r => r.c === w.id).length, n3 = (TILED.get(w.id) || []).length;
    const xy = centre(w.id); if (xy) place = { iso: w.id, lon: xy[0], lat: xy[1], name: c.name };
    html = eyebrow([['Terroir Atlas', '#/'], ...(localAlt(c.local, w.id) && c.local !== c.name ? [[c.local]] : [])]) + `<p class="ttl">${esc(c.name)}</p>
      <p class="sub">${fmt(n)} wine area${n === 1 ? '' : 's'}${n3 ? `<span class="expert-only">, ${fmt(n3)} in 3D</span>` : ''}</p>${place ? '<p class="lt"></p>' : ''}`;
  } else if (w.kind === 'r') {
    const r = BY.get(w.id);
    const tplLvl = $('#sheet-body .sheet-tpl')?.dataset?.level;
    key = 'r' + w.id + (tplLvl ? ':' + tplLvl : '');
    const chain = []; for (let p = BY.get(r.parent); p && chain.length < 3; p = BY.get(p.parent)) chain.unshift([nameOf(p), `#/r/${p.id}`]);
    const c = CN.get(r.c);
    if (r.xy) place = { iso: r.c, lon: r.xy[0], lat: r.xy[1], name: nameOf(r) };
    const sub = [tplLvl || r.nt || lvlName(r.lvl, r.c), r.en && r.en !== nameOf(r) ? r.en : null, r.alt && r.alt !== nameOf(r) ? r.alt : null].filter(Boolean).slice(0, 2).join(' · ');
    html = eyebrow([[c?.name || r.c, `#/c/${r.c}`], ...chain]) + `<p class="ttl">${esc(nameOf(r))}</p>${sub ? `<p class="sub">${esc(sub)}</p>` : ''}${place ? '<p class="lt"></p>' : ''}`;
  } else {
    const t = sheetTitle() || document.title.replace(/ · Terroir Atlas$/, '');
    key = 'p' + w.id + t;
    const kind = w.kind === 'g' ? 'Grape' : w.id === '#/fav' ? 'Your list' : w.id === '#/f' ? 'Find' : w.id === '#/x' ? 'Side by side' : w.id === '#/help' ? 'Guide' : w.id === '#/404' ? 'Not found' : '';
    html = eyebrow([['Terroir Atlas', '#/'], ...(kind ? [[kind]] : [])]) + `<p class="ttl">${esc(t || 'Terroir Atlas')}</p>`;
  }
  if (key !== heroKey) {
    heroKey = key; hero.innerHTML = html;
    hero.classList.remove('swap'); void hero.offsetWidth; if (!reducedMotion()) hero.classList.add('swap');
  }
  tick(); measure();
  renderPlaces(w); railState(w);
}
function tick() {
  const lt = hero.querySelector('.lt');
  if (lt && place) {
    const k = localClock(place.iso, place.lon, place.lat);
    lt.innerHTML = `${k.exact ? 'Local time' : 'Sun time'} <b>${k.text}</b>`;
  }
  stand();
}
setInterval(tick, 15000);
function measure() {
  const b = hero.offsetTop + hero.offsetHeight + 14;
  root.style.setProperty('--hero-b', `${Math.round(b)}px`);
}
if (typeof ResizeObserver !== 'undefined') new ResizeObserver(() => { measure(); placeDock(); }).observe(hero);

$('#toolbar').classList.add('gl');
// ---------------------------------------------------------------- one glass tool rail
const rail = Object.assign(document.createElement('div'), { id: 'rail', className: 'gl' });
rail.setAttribute('role', 'toolbar'); rail.setAttribute('aria-label', 'Tools'); rail.setAttribute('aria-orientation', 'vertical');
stage.appendChild(rail);
const win = $('#btn-window');
if (win) { win.className = 'icon-btn'; win.setAttribute('title', 'Window view'); }
const about = $('#btn-about');
about.innerHTML = '<svg viewBox="0 0 24 24" width="21" height="21" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><path d="M4 7h9M17 7h3M4 17h3M11 17h9"/><circle cx="15" cy="7" r="2.2"/><circle cx="9" cy="17" r="2.2"/></svg>';
about.setAttribute('aria-label', 'Settings, guide and credits'); about.title = 'Settings';
$('#btn-fav').title = 'Favourites'; $('#btn-filter').title = 'Find and compare';
rail.append($('#btn-fav'), $('#btn-filter'));
if (win) rail.append(document.createElement('hr'), win);
rail.append(document.createElement('hr'), about);
rail.querySelectorAll('hr')[1].className = 'always';
function railState(w) {
  $('#btn-fav').toggleAttribute('aria-current', false); $('#btn-filter').toggleAttribute('aria-current', false);
  if (w.id === '#/fav') $('#btn-fav').setAttribute('aria-current', 'page');
  if (w.id === '#/f' || w.id === '#/x') $('#btn-filter').setAttribute('aria-current', 'page');
}

// ---------------------------------------------------------------- places as round photos
const dock = Object.assign(document.createElement('div'), { id: 'dock', hidden: true });
dock.innerHTML = '<nav id="places" class="gl" aria-label="Places"></nav><button type="button" id="places-next" class="pfold gl" aria-label="Scroll places right" hidden><svg viewBox="0 0 24 24" width="16" height="16" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M9 6l6 6-6 6"/></svg></button>';
stage.appendChild(dock);
const places = dock.firstChild, placesNext = dock.querySelector('#places-next');
placesNext.addEventListener('click', e => { e.stopPropagation(); places.scrollBy({ left: Math.max(204, Math.round(places.clientWidth * 0.65)), behavior: reducedMotion() ? 'auto' : 'smooth' }); });
let placesKey = '';
function item(o) {
  const src = o.src || thumb(o.img);
  const fb = o.fb && o.fb !== src ? ` data-fb="${esc(o.fb)}"` : '';
  // a landmark photo says which landmark it is in text too (it used to be in the hover tooltip only)
  const shows = o.shows ?? (o.title && o.title !== o.label ? o.title.split(': ').slice(1).join(': ') : ''), alt = shows ? `Photo: ${shows}` : '';
  const img = src ? `<img src="${src}"${fb} alt="${esc(alt)}" loading="eager" decoding="async">` : `<i class="ph" aria-hidden="true">${esc((o.label || '?').trim()[0] || '?')}</i>`;
  return `<a href="${o.href}"${o.cur ? ' aria-current="page"' : ''} class="${o.ov ? 'ov' : ''}" title="${esc(o.title || o.label)}">${img}<span>${esc(o.label)}</span>${o.n ? `<span class="sr-only">, ${o.n} area${o.n === 1 ? '' : 's'}</span>` : ''}</a>`;
}
const regItem = (r, cur) => item({ href: `#/r/${r.id}`, src: pic(r), fb: cImg(r.c), label: nameOf(r), cur, n: kidsN(r) || 0, ov: kidsN(r) > 0, shows: borrowed(r),
  title: `${nameOf(r)}, ${r.nt || lvlName(r.lvl, r.c)}${borrowed(r) ? ` (photo: ${borrowed(r)})` : ''}` });
function renderPlaces(w) {
  const key = w.kind === 'globe' ? 'g' : w.kind === 'c' ? 'c' + w.id : w.kind === 'r' ? 'r' + w.id : 'p';
  if (key === placesKey) return; placesKey = key;
  let html = '';
  if (w.kind === 'globe') {
    html = [...ALL.entries()].sort((a, b) => b[1].length - a[1].length)
      .map(([iso, l]) => item({ href: `#/c/${iso}`, src: cImg(iso), label: CN.get(iso)?.name || iso, title: cTitle(iso), n: l.length, ov: true })).join('');
  } else if (w.kind === 'c' || w.kind === 'r') {
    const r = w.kind === 'r' ? BY.get(w.id) : null, iso = r ? r.c : w.id, l = ALL.get(iso) || [];
    const top = l.filter(x => !x.parent || !BY.has(x.parent));
    html = item({ href: `#/c/${iso}`, src: cImg(iso), label: CN.get(iso)?.name || iso, title: cTitle(iso), cur: !r, ov: true, n: l.length });
    if (!r) html += (top.length ? '<i class="gap" aria-hidden="true"></i>' : '') + top.slice(0, 48).map(x => regItem(x)).join('');
    else {
      const par = BY.get(r.parent);
      if (par) html += '<i class="gap" aria-hidden="true"></i>' + regItem(par);
      html += (par ? '' : '<i class="gap" aria-hidden="true"></i>') + regItem(r, true);
      const kids = (r.kids || []).map(k => BY.get(k)).filter(Boolean).sort((a, b) => a.rk - b.rk);
      if (kids.length) html += `<div class="kids" role="group" aria-label="Inside ${esc(nameOf(r))}">${kids.slice(0, 30).map(k => regItem(k)).join('')}</div>`;
      const sibs = (par ? (par.kids || []).map(k => BY.get(k)) : top).filter(x => x && x.id !== r.id).sort((a, b) => a.rk - b.rk);
      if (sibs.length) html += '<i class="gap" aria-hidden="true"></i>' + sibs.slice(0, 30).map(x => regItem(x)).join('');
    }
  }
  places.innerHTML = html;
  dock.hidden = !html.trim();
  if (dock.hidden) root.style.setProperty('--dock-h', '0px');
  requestAnimationFrame(() => {
    const cur = places.querySelector('[aria-current="page"]');
    places.scrollLeft = cur ? cur.offsetLeft - (places.clientWidth - cur.offsetWidth) / 2 : 0;
    edges(); placeDock();
  });
}
places.addEventListener('error', e => {
  const im = e.target; if (im.tagName !== 'IMG') return;
  if (im.dataset.fb) { im.src = im.dataset.fb; delete im.dataset.fb; return; } // the country's photo before a letter
  const ph = document.createElement('i'); ph.className = 'ph'; ph.setAttribute('aria-hidden', 'true');
  ph.textContent = (im.parentElement.textContent.trim()[0] || '?'); im.replaceWith(ph);
}, true);
function edges() {
  const o = places.scrollWidth > places.clientWidth + 2;
  const hasL = o && places.scrollLeft > 4;
  const hasR = o && places.scrollLeft < places.scrollWidth - places.clientWidth - 4;
  places.classList.toggle('ovl', hasL);
  places.classList.toggle('ovr', hasR);
  if (placesNext) placesNext.hidden = !hasR;
}
places.addEventListener('scroll', edges, { passive: true });
// a mouse wheel scrolls the strip sideways
places.addEventListener('wheel', e => { if (Math.abs(e.deltaY) > Math.abs(e.deltaX)) { places.scrollLeft += e.deltaY; e.preventDefault(); } }, { passive: false });

// ---------------------------------------------------------------- fold: every floating panel folds to a small pill
// (v10.16, owner request after the iPhone Duo test: "each expanded can be clickable to go to minimum"). Tap a panel's fold
// control to shrink it, tap the pill to open it again. The choice is kept on this device; on short screens the layer
// chips and the map key start folded so the map has room.
const FK = 'ta-fold';
const short = () => innerHeight < 640 || innerWidth < 420;
let FOLD = {};
try { FOLD = JSON.parse(localStorage.getItem(FK) || '{}'); } catch (e) { /* defaults */ }
const isFolded = k => k in FOLD ? FOLD[k] : (short() && (k === 'tools' || k === 'key'));
const CHEV = '<svg viewBox="0 0 24 24" width="16" height="16" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M15 6l-6 6 6 6"/></svg>';
function foldSet(k, on, el, btn, label) {
  FOLD[k] = on; try { localStorage.setItem(FK, JSON.stringify(FOLD)); } catch (e) { /* private mode */ }
  applyFold(k, el, btn, label);
  followSheet(); measure();
}
function applyFold(k, el, btn, label) {
  const on = isFolded(k);
  el.classList.toggle('mini', on);
  btn.setAttribute('aria-expanded', String(!on));
  btn.setAttribute('aria-label', on ? `Show ${label}` : `Hide ${label}`);
}
let sideApply = null;
const FOLDS = []; // re-applied when the screen changes size (unfolding a Duo): untouched panels follow the default
addEventListener('resize', () => { for (const f of FOLDS) applyFold(...f); sideApply?.(); });
function foldBtn(k, el, label, html) {
  const b = document.createElement('button');
  b.type = 'button'; b.className = 'pfold'; b.dataset.fold = k;
  b.innerHTML = html || `${CHEV}<span>${esc(label)}</span>`;
  b.addEventListener('click', e => { e.stopPropagation(); foldSet(k, !isFolded(k), el, b, label); });
  applyFold(k, el, b, label); FOLDS.push([k, el, b, label]);
  return b;
}
// the photo strip: folded, one pill with the current place's photo
const dockBtn = foldBtn('places', dock, 'places', `${CHEV}<img alt=""><span>Places</span>`);
dock.insertBefore(dockBtn, places);
dockBtn.classList.add('gl');
function dockPill() {
  const cur = places.querySelector('[aria-current="page"] img') || places.querySelector('img');
  const im = dockBtn.querySelector('img');
  if (cur && im.getAttribute('src') !== cur.getAttribute('src')) im.src = cur.getAttribute('src');
  im.hidden = !cur;
  dockBtn.querySelector('span').textContent = places.querySelector('[aria-current="page"] span')?.textContent || 'Places';
}
new MutationObserver(dockPill).observe(places, { childList: true });
// the layer chips
const tb = $('#toolbar');
tb.insertBefore(foldBtn('tools', tb, 'layers', `${CHEV}<span>Layers</span>`), tb.firstChild);
// the map key: its content is rewritten on every layer change, so the control lives beside it
const lg = $('#legend');
const keyBtn = foldBtn('key', lg, 'map key', `${CHEV}<span>Key</span>`);
keyBtn.classList.add('key-fold');
new MutationObserver(() => { if (keyBtn.parentNode !== lg) lg.prepend(keyBtn); }).observe(lg, { childList: true });
lg.prepend(keyBtn);
// the title: tap it to keep only the name
hero.addEventListener('click', e => { if (e.target.closest('a')) return; foldSet('title', !isFolded('title'), hero, heroBtnStub, 'title'); });
const heroBtnStub = document.createElement('i'); applyFold('title', hero, heroBtnStub, 'title');
// the side panel (wide and unfolded screens): slides to a slim tab at the edge
const sideEl = document.createElement('i'); // stands in for the panel: the fold state is a class on <body>
const sideBtn = foldBtn('side', sideEl, 'details panel', `<svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M9 6l6 6-6 6"/></svg><span>Details</span>`);
sideBtn.id = 'side-fold'; sideBtn.classList.add('gl');
sideApply = () => body.classList.toggle('side-mini', isFolded('side'));
sideBtn.addEventListener('click', () => { sideApply(); dispatchEvent(new Event('resize')); });
sideApply();
sheet.appendChild(sideBtn);

/** On phones the photos float just above the bottom sheet, and step aside when the sheet is pulled up. */
function placeDock() {
  const st = stage.getBoundingClientRect(), sr = sheet.getBoundingClientRect();
  // folded counts only where the panel can fold (its handle shows on wide screens): the choice is remembered, and on a
  // narrow screen (a Duo closed after folding it open) the panel is the bottom sheet again, so the strip sits above it
  const folded = body.classList.contains('side-mini') && getComputedStyle($('#side-fold')).display !== 'none';
  const overlay = getComputedStyle(sheet).position === 'fixed' && !body.classList.contains('stand') && !folded;
  const b = overlay ? Math.max(12, Math.round(st.bottom - sr.top + 10)) : 12;
  root.style.setProperty('--dock-b', `${b}px`);
  const topClear = Math.max(hero.offsetTop + hero.offsetHeight, tb && !tb.hidden ? tb.offsetTop + tb.offsetHeight : 0);
  const tall = overlay && (sheet.classList.contains('expanded') || sr.top - st.top < topClear + dock.offsetHeight + 20);
  dock.classList.toggle('off', tall);
  root.style.setProperty('--dock-h', `${dock.hidden ? 0 : dock.offsetHeight}px`);
  edges();
  dispatchEvent(new Event('ta:dock'));
}
let follow = 0;
function followSheet() { // track the sheet while it animates between heights
  const t0 = performance.now(); cancelAnimationFrame(follow);
  const step = () => { placeDock(); if (performance.now() - t0 < 600) follow = requestAnimationFrame(step); };
  step();
}
new ResizeObserver(followSheet).observe(sheet);
new MutationObserver(followSheet).observe(sheet, { attributes: true, attributeFilter: ['class'] });
addEventListener('resize', () => { measure(); followSheet(); });

// ---------------------------------------------------------------- follow the page
let pend = 0;
const refresh = () => { cancelAnimationFrame(pend); pend = requestAnimationFrame(() => renderHero().catch(e => console.warn('look', e))); };
addEventListener('hashchange', refresh);
new MutationObserver(refresh).observe($('#crumbs'), { childList: true });
new MutationObserver(() => { const k = where().kind; if (k === 'page' || k === 'g' || k === 'r') refresh(); }).observe($('#sheet-body'), { childList: true });
// Settings > Data and licences: one credit line per country photo (author, licence, source page)
async function badgeCredits() {
  const li = document.getElementById('badge-credits'); if (!li || li.dataset.done) return;
  li.dataset.done = '1'; await data();
  const rows = Object.entries(LAND).sort((a, b) => (CN.get(a[0])?.name || a[0]).localeCompare(CN.get(b[0])?.name || b[0]));
  if (!rows.length) return;
  li.insertAdjacentHTML('beforeend', `<details><summary>Photo credits (${rows.length})</summary><ul class="list">${rows.map(([iso, b]) =>
    `<li>${esc(CN.get(iso)?.name || iso)}, ${esc(b.landmark)}: ${esc(b.author)}, ${b.licence_url ? `<a href="${esc(b.licence_url)}" target="_blank" rel="noopener">${esc(b.licence)}</a>` : esc(b.licence)},
    <a href="${esc(b.source)}" target="_blank" rel="noopener">Wikimedia Commons</a></li>`).join('')}</ul></details>`);
}
new MutationObserver(() => { badgeCredits().catch(() => {}); }).observe($('#about-body'), { childList: true });
document.fonts?.ready.then(() => { measure(); placeDock(); });
refresh();

// ---------------------------------------------------------------- the glass catches the light where the pointer is
let lp = 0;
addEventListener('pointermove', e => {
  if (lp) return;
  lp = requestAnimationFrame(() => {
    lp = 0;
    const x = e.clientX / innerWidth, y = e.clientY / innerHeight;
    root.style.setProperty('--lx', `${Math.round(x * 100)}%`); root.style.setProperty('--ly', `${Math.round(y * 100)}%`);
    root.style.setProperty('--la', `${Math.round(Math.atan2(y - .5, x - .5) * 180 / Math.PI + 90)}deg`);
  });
}, { passive: true });

// a touch lights the glass from the finger outwards and the control springs (Liquid Glass feel, v10.16)
addEventListener('pointerdown', e => {
  // small controls only: on the big panel or the photo strip the bloom showed as a white oval over the content
  const g = e.target.closest?.('.chip, .pfold, #q, #topbar .icon-btn, #rail .icon-btn, .gl'); if (!g) return;
  const r = g.getBoundingClientRect();
  if (r.width * r.height > 60000 || g.id === 'places') return;
  g.style.setProperty('--px', `${Math.round((e.clientX - r.left) / r.width * 100)}%`);
  g.style.setProperty('--py', `${Math.round((e.clientY - r.top) / r.height * 100)}%`);
  g.classList.add('lit');
  const off = () => { setTimeout(() => g.classList.remove('lit'), 140); removeEventListener('pointerup', off); removeEventListener('pointercancel', off); };
  addEventListener('pointerup', off); addEventListener('pointercancel', off);
  setTimeout(() => g.classList.remove('lit'), 1200); // never left lit if the release is lost (a scroll took it)
}, { passive: true });

// ---------------------------------------------------------------- hide controls when the map is left alone
let idleT = 0;
function idle() {
  clearTimeout(idleT); body.classList.remove('idle');
  if (!S.rest) return;
  idleT = setTimeout(() => { if (!document.querySelector('dialog[open]') && !body.classList.contains('immersive')) body.classList.add('idle'); }, 7000);
}
for (const ev of ['pointerdown', 'pointermove', 'keydown', 'wheel', 'touchstart']) addEventListener(ev, () => { if (S.rest) idle(); }, { passive: true });

// ---------------------------------------------------------------- keep the screen on
let lock = null;
async function wake() {
  const want = !!S.wake && document.visibilityState === 'visible';
  try {
    if (want && !lock && navigator.wakeLock) { lock = await navigator.wakeLock.request('screen'); lock.addEventListener('release', () => { lock = null; }); }
    else if (!want && lock) { await lock.release(); lock = null; }
  } catch (e) { lock = null; }
}
document.addEventListener('visibilitychange', wake);

// ---------------------------------------------------------------- stand view: a clock card on the flat half
const sc = Object.assign(document.createElement('section'), { id: 'standC' });
sc.setAttribute('aria-label', 'Local time');
body.appendChild(sc);
function stand() {
  if (!body.classList.contains('stand')) return;
  const p = place;
  const tz = p ? timeZone(p.iso, p.lon, p.lat) : undefined;
  const k = p ? localClock(p.iso, p.lon, p.lat) : { text: new Intl.DateTimeFormat('en-GB', { hour: '2-digit', minute: '2-digit' }).format(new Date()), exact: true };
  let day = '';
  try { day = new Intl.DateTimeFormat('en-GB', { weekday: 'long', day: 'numeric', month: 'long', ...(tz ? { timeZone: tz } : {}) }).format(new Date()); } catch (e) { /* zone */ }
  sc.innerHTML = `<p class="eb">${p ? (k.exact ? 'Local time' : 'Sun time') : 'Your time'}${p && CN.get(p.iso) ? ` · ${esc(CN.get(p.iso).name)}` : ''}</p>
    <div class="tm">${k.text}</div><p class="pl2">${esc(p ? p.name : 'Terroir Atlas')}</p><p class="dt">${esc(day)}</p>`;
}
new MutationObserver(() => { stand(); measure(); followSheet(); }).observe(body, { attributes: true, attributeFilter: ['class'] });

// ---------------------------------------------------------------- unfold reveal: the place opens as a round photo
const iris = Object.assign(document.createElement('div'), { id: 'iris' });
iris.setAttribute('aria-hidden', 'true');
body.appendChild(iris);
let irisT = 0;
new MutationObserver(() => {
  if (!stage.classList.contains('unfold') || !S.iris || reducedMotion() || !REG) return;
  const w = where();
  const r = w.kind === 'r' ? BY.get(w.id) : null, iso = r ? r.c : w.kind === 'c' ? w.id : null;
  const src = r ? pic(r) : iso ? cImg(iso) : ''; if (!src) return;
  iris.innerHTML = `<figure><img src="${src}" alt=""></figure><div class="it"><p class="eb">${esc(r ? [CN.get(r.c)?.name || '', borrowed(r) && `photo: ${borrowed(r)}`].filter(Boolean).join(' · ') : 'Terroir Atlas')}</p><h2>${esc(r ? nameOf(r) : CN.get(iso)?.name || '')}</h2></div>`;
  iris.classList.remove('on'); void iris.offsetWidth; iris.classList.add('on');
  clearTimeout(irisT); irisT = setTimeout(() => iris.classList.remove('on'), 2000);
}).observe(stage, { attributes: true, attributeFilter: ['class'] });

// ---------------------------------------------------------------- Settings: a sheet of tiles
const IC = {
  look: '<path d="M12 3a9 9 0 1 0 0 18z" fill="currentColor"/><circle cx="12" cy="12" r="9"/>',
  mode: '<path d="M4 6.5C6.5 5 9.5 5 12 6.5 14.5 5 17.5 5 20 6.5V18c-2.5-1.5-5.5-1.5-8 0-2.5-1.5-5.5-1.5-8 0z"/><path d="M12 6.5V18"/>',
  rest: '<path d="M2.5 12s3.5-6.5 9.5-6.5S21.5 12 21.5 12 18 18.5 12 18.5 2.5 12 2.5 12z"/><circle cx="12" cy="12" r="2.8"/><path d="M4 20 20 4"/>',
  wake: '<circle cx="12" cy="12" r="4"/><path d="M12 2.5v2.2M12 19.3v2.2M2.5 12h2.2M19.3 12h2.2M5.3 5.3l1.6 1.6M17.1 17.1l1.6 1.6M5.3 18.7l1.6-1.6M17.1 6.9l1.6-1.6"/>',
  clear: '<rect x="3.5" y="5" width="17" height="14" rx="4"/><path d="M7 15l4-6M11 16l5-7"/>',
  clock: '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3.2 2"/>',
  stand: '<path d="M5 3.5h14v9H5z"/><path d="M3 20.5 5 12.5h14l2 8z"/>',
  iris: '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="4.5"/><path d="M12 3v4.5M21 12h-4.5M12 21v-4.5M3 12h4.5"/>',
  text: '<path d="M3 18 8 6l5 12M4.8 14h6.4"/><path d="M14 18l3.5-8 3.5 8M15.2 15.5h4.6"/>',
  saver: '<path d="M12 3 4 6.5v5c0 4.6 3.4 8.4 8 9.5 4.6-1.1 8-4.9 8-9.5v-5z"/><path d="M12 8v5M9.5 10.5 12 13l2.5-2.5"/>',
};
const NOTE = {
  look: 'Appearance: System follows your device; Light and Dark stay as chosen.',
  mode: 'Learning mode: Beginner explains terms as you go; Expert shows the full detail.',
  rest: 'Hide controls: after a few seconds without a touch, the tools fade so the map fills the screen. Touch to bring them back.',
  wake: 'Keep screen on: the screen stays awake while the atlas is open.',
  clear: 'Clear glass: thinner glass, so more of the map shows through.',
  clock: 'Local time: the time where the region is, under its name.',
  stand: 'Stand view: half open like a small laptop, the map on the upright half, the time and details on the flat half. Auto needs the browser to report the fold (Chrome on Android does, Safari does not), so on iPhone choose On: it then uses any wide screen.',
  iris: 'Unfold reveal: when you open a foldable phone, the place opens as a round photo.',
  text: 'Text size: System follows the text size set on your iPhone or iPad. Large, Larger and Largest enlarge the reading panel on any device.',
  saver: 'Data saver: turns off raised relief, close-up aerial photos and extra-sharp drawing, so the map downloads less and uses less battery. Auto turns it on when your browser asks to save data.',
};
const mode = () => app.classList.contains('mode-expert') ? 'expert' : 'beginner';
function tile(k, label, val, pressed) {
  // a tile that steps through several values says its current value when read aloud (review: no selected state)
  return `<button class="tile" type="button" data-look="${k}"${pressed == null ? '' : ` aria-pressed="${pressed}"`} aria-label="${label}: ${String(val).replace(/"/g, '')}. Tap to change">
    <svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">${IC[k]}</svg>
    <b>${label}</b><small>${val}</small></button>`;
}
function tilesHTML() {
  const tp = themePref(), cap = s => s[0].toUpperCase() + s.slice(1);
  const onoff = v => v ? 'On' : 'Off';
  return `<div class="settiles">
    <p class="eb">Reading</p><div class="tiles">
      ${tile('look', 'Appearance', cap(tp), null)}${tile('mode', 'Learning mode', cap(mode()), null)}
      ${tile('text', 'Text size', cap(S.text), null)}${tile('saver', 'Data saver', cap(S.saver) + (S.saver === 'auto' ? (saverOn() ? ' (on)' : ' (off)') : ''), saverOn())}</div>
    <p class="eb">Screen</p><div class="tiles">
      ${tile('rest', 'Hide controls', onoff(S.rest), !!S.rest)}${tile('wake', 'Keep screen on', navigator.wakeLock ? onoff(S.wake) : 'Not on this device', !!S.wake)}
      ${tile('clear', 'Clear glass', onoff(S.clear), !!S.clear)}${tile('clock', 'Local time', onoff(S.clock), !!S.clock)}</div>
    ${(navigator.devicePosture?.type === 'folded' || (window.visualViewport?.segments?.length || 0) > 1 || (typeof window.getWindowSegments === 'function' && window.getWindowSegments().length > 1) || S.stand === 'on') ? `<p class="eb">Fold</p><div class="tiles">
      ${tile('stand', 'Stand view', cap(S.stand), S.stand !== 'off')}${tile('iris', 'Unfold reveal', onoff(S.iris), !!S.iris)}</div>` : ''}
    <p class="note" aria-live="polite"></p></div>`;
}
function injectTiles() {
  const ab = $('#about-body'); if (!ab || ab.querySelector('.settiles')) return;
  const h = ab.querySelector('#about-title'); if (!h) return;
  h.insertAdjacentHTML('beforebegin', '<p class="eb top">Terroir Atlas</p>');
  h.insertAdjacentHTML('afterend', tilesHTML());
}
new MutationObserver(injectTiles).observe($('#about-body'), { childList: true });
$('#about-body').addEventListener('click', e => {
  const b = e.target.closest('[data-look]'); if (!b) return;
  const k = b.dataset.look;
  if (k === 'look') { const o = ['system', 'light', 'dark']; setTheme(o[(o.indexOf(themePref()) + 1) % 3]); }
  else if (k === 'mode') document.querySelector(`#mode [data-mode="${mode() === 'expert' ? 'beginner' : 'expert'}"]`)?.click();
  else if (k === 'stand') S.stand = { auto: 'on', on: 'off', off: 'auto' }[S.stand] || 'auto';
  else if (k === 'text') { const o = Object.keys(TEXT); S.text = o[(o.indexOf(S.text) + 1) % o.length]; }
  else if (k === 'saver') S.saver = { auto: 'on', on: 'off', off: 'auto' }[S.saver] || 'auto';
  else S[k] = S[k] ? 0 : 1;
  save(); applySettings();
  const wrap = b.closest('.settiles'), fresh = document.createElement('div'); fresh.innerHTML = tilesHTML();
  wrap.replaceWith(fresh.firstElementChild);
  const nb = $(`#about-body [data-look="${k}"]`); nb?.focus();
  const note = $('#about-body .settiles .note'); if (note) note.textContent = NOTE[k];
  navigator.vibrate?.(8);
});

applySettings();

// ---------------------------------------------------------------- tooltips for icon-only buttons (review)
// A small label shows the button's name: on mouse hover, on keyboard focus, and on a long press with a finger.
// The name itself is already read aloud from aria-label; this is the visible equivalent.
{
  const tip = Object.assign(document.createElement('div'), { id: 'tip', role: 'tooltip', hidden: true });
  document.body.append(tip);
  const ICON = '#rail button, #btn-back, .fav-star, #map .maplibregl-ctrl-compass, #toolbar .pfold, #dock > .pfold, #side-fold';
  let cur = null, lp = 0;
  const show = el => {
    const t = el.getAttribute('aria-label') || el.getAttribute('title'); if (!t || el.textContent.trim()) return;
    cur = el; tip.textContent = t.replace(/, click to reset north$/, ': tap to turn north up'); tip.hidden = false;
    const r = el.getBoundingClientRect(), w = tip.offsetWidth, h = tip.offsetHeight;
    // beside the button, on the side away from the open panel; never over the panel itself (review)
    const pan = [...document.querySelectorAll('#sheet, #side')].filter(p => p.offsetParent && !p.contains(el)).map(p => p.getBoundingClientRect());
    const cx = r.left + r.width / 2 - w / 2, cy = r.top + r.height / 2 - h / 2;
    const cand = [[r.left - w - 10, cy], [r.right + 10, cy], [cx, r.bottom + 8], [cx, r.top - h - 8]];
    const fits = ([x, y]) => x >= 8 && y >= 8 && x + w <= innerWidth - 8 && y + h <= innerHeight - 8
      && !pan.some(q => x < q.right && x + w > q.left && y < q.bottom && y + h > q.top);
    const [x, y] = cand.find(fits) || cand[2];
    tip.style.left = `${Math.max(8, Math.min(innerWidth - w - 8, x))}px`; tip.style.top = `${Math.max(8, Math.min(innerHeight - h - 8, y))}px`;
    el.setAttribute('aria-describedby', 'tip');
  };
  const hide = () => { tip.hidden = true; cur?.removeAttribute('aria-describedby'); cur = null; clearTimeout(lp); };
  document.addEventListener('pointerover', e => { const el = e.target.closest?.(ICON); if (e.pointerType === 'mouse' && el && el !== cur) show(el); });
  document.addEventListener('pointerout', e => { if (cur && e.pointerType === 'mouse' && !cur.contains(e.relatedTarget)) hide(); });
  document.addEventListener('focusin', e => { const el = e.target.closest?.(ICON); if (el && el.matches(':focus-visible')) show(el); else hide(); });
  document.addEventListener('focusout', hide);
  document.addEventListener('pointerdown', e => { hide(); const el = e.target.closest?.(ICON);
    if (el && e.pointerType === 'touch') lp = setTimeout(() => show(el), 450); });
  document.addEventListener('pointerup', () => clearTimeout(lp));
  document.addEventListener('keydown', e => { if (e.key === 'Escape') hide(); });
  addEventListener('scroll', hide, true);
}
