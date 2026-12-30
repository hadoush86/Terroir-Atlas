// Areas saved for use with no signal (10.163). Everything a saved area needs is written down on the device: a list of its
// page files (kept in their own store, which app updates do not clear) and of its map pictures (kept with the other map
// pictures). What the button says is always checked against what is really there, never against a note that it was saved.
// Review of 24 Dec 2026: the page files used to be left to the service worker's release store, which every release
// empties, and on a first visit they were not stored at all, while the button went on saying "Saved for offline".
import { getJSON, tileBase } from './util.js';

export const SAVED = 'ta-saved-1', PICS = 'ta-tiles-1'; // the same names as in sw.js
const LIST = 'saved-area/'; // the written list of one area is stored under this address, which is never on the server
const abs = u => new URL(u, document.baseURI).href;
const VARY = { ignoreVary: true };

// areas saved on this device, as remembered since 10.45; before 10.163 this was all that was written down
export function flags() { try { return JSON.parse(localStorage.getItem('ta-offline') || '{}') || {}; } catch { return {}; } }
function setFlag(id, v) {
  const all = flags(); if (v) all[id] = v; else delete all[id];
  try { localStorage.setItem('ta-offline', JSON.stringify(all)); } catch { /* private browsing */ }
}

/** Every file the page of an area reads, for both levels, and the outlines its map draws. tests/offline_gate.mjs renders
 *  the pages and fails when one reads a file that is not on this list. */
export async function pageFiles(id) {
  const web = f => `data/web/${f}.json`;
  const shared = ['regions', 'countries', 'grapes', 'wines', 'somm', 'typical', 'curated', 'vintages', 'badges', 'banks', 'tile_sites', 'list_dates', 'climate', 'borders/cells'].map(web);
  if (id.startsWith('fr-')) shared.push(web('vitaceae'));
  const [regs, wines, somm, typical, curated, cells] = await Promise.all(['regions', 'wines', 'somm', 'typical', 'curated', 'borders/cells'].map(f => getJSON(web(f))));
  const r = regs.find(x => x.id === id);
  if (!r) throw new Error(`no area ${id}`);
  const own = [`data/regions/${id}.json`];
  if (wines[id]) own.push(`data/wines/${id}.json`);
  if (somm.regions?.[id]) own.push(`data/somm/${id}.json`);
  if (typical.includes(id)) own.push(`data/typical/${id}.json`);
  if (curated.includes(id)) own.push(`data/curated/${id}.json`);
  const photo = r.th || r.tile || r.sat;
  if (photo) own.push(`data/web/thumbs/${photo}.webp`);
  if (r.tile) own.push(`${await tileBase(r.tile)}meta.json`);
  const b = r.bbox || (r.xy ? [...r.xy, ...r.xy] : null);
  if (b) {
    const have = new Set(cells), sq = [];
    for (let x = Math.floor(b[0]); x <= Math.floor(b[2]); x++) for (let y = Math.floor(b[1]); y <= Math.floor(b[3]); y++) if (have.has(`${x}_${y}`)) sq.push(`${x}_${y}`);
    if (sq.length <= 40) own.push(...sq.map(k => web(`borders/cells/${k}`))); // the map itself draws no more than 40 squares
  }
  return [...shared, ...own];
}

// a file straight from the server: the header tells sw.js not to answer from its own store
async function fresh(f) {
  const r = await fetch(f, { cache: 'no-cache', headers: { 'X-Ta-Save': '1' } });
  if (!r.ok) throw new Error(`${f}: HTTP ${r.status}`);
  return r;
}
async function lists(c) {
  const out = new Map();
  for (const k of await c.keys()) if (new URL(k.url).pathname.includes('/' + LIST)) { const m = await (await c.match(k, VARY)).json(); out.set(m.id, m); }
  return out;
}
const readList = async (c, id) => (await c.match(abs(LIST + id), VARY))?.json() ?? null;
const writeList = (c, m) => c.put(abs(LIST + m.id), new Response(JSON.stringify(m), { headers: { 'content-type': 'application/json' } }));

/** Fetches the page files of one area and stores them, all or none: if one fails, what was there before stays. */
async function storePage(id, m, got = new Map()) {
  const files = await pageFiles(id), todo = files.filter(f => !got.has(f));
  await Promise.all(Array.from({ length: 6 }, async () => { while (todo.length) { const f = todo.shift(); got.set(f, await fresh(f)); } }));
  const c = await caches.open(SAVED);
  for (const f of files) await c.put(abs(f), got.get(f).clone());
  await writeList(c, { id, at: new Date().toISOString(), pics: null, ...m, files });
}

/** Saves an area: its page first, then its map pictures. `pictures` returns { urls, failed } (map.js saveArea).
 *  Returns the state afterwards; throws when the page's own files could not all be kept. */
export async function save(id, release, pictures) {
  const c = await caches.open(SAVED), old = await readList(c, id);
  try { await storePage(id, { v: release, pics: old?.pics ?? null }); }
  catch (e) { if (!old && !flags()[id]) await remove(id, async () => {}).catch(() => {}); throw e; } // nothing half-kept is left behind
  const { urls } = await pictures();
  await writeList(c, { ...await readList(c, id), pics: urls });
  setFlag(id, { d: new Date().toLocaleDateString(), n: urls.length });
  return state(id);
}

/** What is really on the device: { s: 'none' | 'part' | 'saved', text, missing, total, at }.
 *  text: the page's files are all there; missing: map pictures no longer there, null when no list of them was written. */
export async function state(id) {
  const c = await caches.open(SAVED), m = await readList(c, id);
  if (!m) return flags()[id] ? { s: 'part', text: false, missing: null, total: 0 } : { s: 'none' };
  const text = (await Promise.all(m.files.map(f => c.match(abs(f), VARY)))).every(Boolean);
  let missing = null;
  if (m.pics) { const p = await caches.open(PICS); missing = (await Promise.all(m.pics.map(u => p.match(u, VARY)))).filter(x => !x).length; }
  return { s: text && missing === 0 ? 'saved' : 'part', text, missing, total: m.pics?.length ?? 0, at: m.at };
}

/** Takes an area off the device. Files and pictures that another saved area uses stay. `guess(keep)` removes the pictures
 *  of an area saved before lists were written. */
export async function remove(id, guess) {
  const c = await caches.open(SAVED), all = await lists(c), m = all.get(id); all.delete(id);
  const files = new Set([...all.values()].flatMap(x => x.files)), pics = new Set([...all.values()].flatMap(x => x.pics || []));
  setFlag(id, null);
  await c.delete(abs(LIST + id), VARY);
  if (m) await Promise.all(m.files.filter(f => !files.has(f)).map(f => c.delete(abs(f), VARY)));
  if (m?.pics) { const p = await caches.open(PICS); await Promise.all(m.pics.filter(u => !pics.has(u)).map(u => p.delete(u, VARY))); }
  else await guess(pics).catch(() => {});
}

/** Is there anything saved here at all? */
export const any = async () => !!Object.keys(flags()).length || await caches.has(SAVED);

/** After a new release, once online: the page files of every saved area are fetched again, so a corrected text reaches the
 *  saved copy, and an area whose files an older release had cleared gets them back. An area that fails keeps its old copy
 *  and is tried again next time. Returns the ids brought up to date. */
export async function refresh(release) {
  const c = await caches.open(SAVED), all = await lists(c), got = new Map(), done = [];
  for (const id of new Set([...all.keys(), ...Object.keys(flags())])) {
    const m = all.get(id);
    if (m && m.v === release && (await state(id)).text) continue;
    try { await storePage(id, { ...m, v: release, at: m?.at ?? null }, got); done.push(id); } catch (e) { if (!navigator.onLine) break; }
  }
  return done;
}
