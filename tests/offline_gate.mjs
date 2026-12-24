// Areas saved for offline: no browser, no network. Run: node tests/offline_gate.mjs
// 1. Every page is rendered with the app's own code; each file it reads must be on the list that app/offline.js saves.
// 2. The real sw.js and app/offline.js run against a small stand-in for the browser's stores: a save, a release, no signal,
//    a corrected text, a failed file, lost pictures, an area that an older release had cleared, removal.
// 3. Copies broken on purpose must be caught by part 2, or the check itself is no use.
import { readFile, readdir } from 'node:fs/promises';
import { existsSync } from 'node:fs';
import { register } from 'node:module';
import vm from 'node:vm';
const root = new URL('..', import.meta.url).pathname, HOME = 'https://site.test/app/';
register('data:text/javascript,' + encodeURIComponent(`
export async function resolve(s, c, n) { return s === 'three' ? { url: 'data:text/javascript,export default {}', shortCircuit: true } : n(s, c); }
export async function load(u, c, n) { const r = await n(u, c); if (!u.endsWith('/app/util.js')) return r;
  const src = String(r.source), out = src.replace(/(export (?:async )?function getJSON\\((\\w+)[^{]*\\{)/, '$1 globalThis.__read?.($2);');
  if (out === src) throw new Error('getJSON not found in util.js'); return { ...r, source: out }; }`));
const bad = [];
const disk = {}; const file = async p => disk[p] ??= await readFile(root + p, 'utf8').catch(() => null);
globalThis.document = { baseURI: HOME, addEventListener() {} };
globalThis.matchMedia = () => ({ matches: false, addEventListener() {} });
const memo = {}; globalThis.localStorage = { getItem: k => memo[k] ?? null, setItem: (k, v) => { memo[k] = v; } };
globalThis.location = { hash: '', origin: 'https://site.test', hostname: 'site.test' };
const nodeFetch = async u => { const p = String(u).replace(HOME, '').replace(/^\.?\//, ''), b = await file(p);
  return b == null ? { ok: false, status: 404, json: async () => { throw new Error('404 ' + p); } } : { ok: true, status: 200, json: async () => JSON.parse(b), text: async () => b }; };
globalThis.fetch = nodeFetch;

// ---- 1. the list against the pages
const { regionSheet } = await import('../app/panel.js'); const { pageFiles } = await import('../app/offline.js');
const regs = JSON.parse(await file('data/web/regions.json')), sites = JSON.parse(await file('data/web/tile_sites.json')), away = new Set([...(sites.remote || []), ...(sites.third || [])]);
let read = 0, most = 0; const seen = new Map(), missing = new Map();
for (const r of regs) {
  const got = new Set(); globalThis.__read = u => got.add(String(u).replace(/^\.?\//, ''));
  try { await regionSheet(r.id, {}); } catch (e) { bad.push(`${r.id}: page not rendered: ${e.message}`); continue; }
  globalThis.__read = null;
  const list = new Set(await pageFiles(r.id)); most = Math.max(most, list.size); read += got.size;
  for (const f of got) if (!list.has(f) && existsSync(root + f)) { missing.set(f, (missing.get(f) || 0) + 1); if (missing.get(f) === 1) bad.push(`${r.id}: the page reads ${f}, which a save does not keep`); }
  for (const f of list) { if (!seen.has(f)) seen.set(f, /^https?:/.test(f) || existsSync(root + f) || (f.endsWith('/meta.json') && away.has(f.split('/').at(-2)))); if (!seen.get(f)) bad.push(`${r.id}: a save asks for ${f}, which does not exist`); }
}

// ---- 2. the stores
const swSrc = await file('sw.js'), offSrc = await file('app/offline.js');
class Store {
  m = new Map(); url = q => new URL(typeof q === 'string' ? q : q.url, HOME).href;
  async keys() { return [...this.m.keys()].map(url => ({ url })); }
  async match(q) { return this.m.get(this.url(q))?.clone(); }
  async put(q, r) { this.m.set(this.url(q), r.clone()); }
  async delete(q) { return this.m.delete(this.url(q)); }
  async add(q) { await this.put(q, new Response('shell')); }
}
const ID = 'fr-pauillac', NEAR = 'fr-margaux', OWN = `data/regions/${ID}.json`;
const PIX = n => Array.from({ length: n }, (_, i) => `https://pix.test/${i}.jpg`);
async function world(sw, off) {
  const W = { online: true, edit: {}, deny: () => false, calls: 0, ls: {} };
  const all = new Map(), open = async n => { if (!all.has(n)) all.set(n, new Store()); return all.get(n); };
  const caches = W.caches = { open, keys: async () => [...all.keys()], delete: async n => all.delete(n), has: async n => all.has(n),
    match: async q => { for (const s of all.values()) { const r = await s.match(q); if (r) return r; } } };
  W.net = async u => { W.calls++; const url = String(u.url || u), p = url.replace(HOME, '');
    if (!W.online || W.deny(url)) throw new TypeError('no network');
    if (url.startsWith('https://pix.test/')) return new Response('pixels');
    if (W.edit[p]) return new Response(W.edit[p]);
    const b = p.endsWith('.webp') ? (existsSync(root + p) ? 'photo' : null) : p.includes('meta.json') ? '{}' : await file(p);
    return b == null ? new Response('', { status: 404 }) : new Response(b); };
  W.release = async v => { const on = {}; const self = { addEventListener: (k, f) => { on[k] = f; }, location: new URL(HOME + 'sw.js'), registration: { scope: HOME }, clients: { claim: async () => {} }, skipWaiting: async () => {} };
    W.trim = vm.runInNewContext(sw.replace(/const VERSION = '[^']+'/, `const VERSION = '${v}'`).replace('TILE_MAX = 6000', 'TILE_MAX = 25') + '\n;trim', { self, caches, fetch: W.net, URL, Response, Request: class { constructor(u, o) { this.url = new URL(u, HOME).href; Object.assign(this, o); } }, Headers, Promise, Map, Set, Date, console, setTimeout, location: self.location, clients: self.clients });
    for (const k of ['install', 'activate']) { const w = []; on[k]?.({ waitUntil: p => w.push(p) }); await Promise.all(w); }
    W.on = on; };
  // a request of the page: through the service worker when it answers, else straight out
  W.fetch = async (u, o = {}) => { const req = { url: new URL(u, HOME).href, method: 'GET', headers: new Headers(o.headers), mode: 'cors', destination: '', clone() { return this; } }, w = []; let ans = null;
    W.on?.fetch({ request: req, respondWith: p => { ans = p; }, waitUntil: p => w.push(p) });
    const r = await (ans || W.net(req)); await Promise.allSettled(w); for (let i = 0; i < 6; i++) await new Promise(f => setImmediate(f)); return r; };
  W.text = async p => { try { const r = await W.fetch(p); return r?.ok ? await r.text() : null; } catch { return null; } };
  const ctx = { caches, fetch: W.fetch, localStorage: { getItem: k => W.ls[k] ?? null, setItem: (k, v) => { W.ls[k] = v; } }, navigator: { get onLine() { return W.online; } }, document: { baseURI: HOME }, URL, Response, Map, Set, Date, JSON, Promise,
    getJSON: async p => JSON.parse(await file(p)), tileBase: async t => `data/web/tiles/${t}/` };
  const body = off.replace(/^import .*$/m, '').replace(/^export /gm, '');
  W.off = vm.runInNewContext(`(() => { ${body}\nreturn { save, state, remove, refresh, pageFiles, SAVED, PICS }; })()`, ctx);
  W.pics = async (n, lost = 0) => { const s = await open('ta-tiles-1'), urls = PIX(n); for (const u of urls.slice(lost)) await s.put(u, new Response('pixels')); return { urls, failed: lost }; };
  await W.release('r1');
  return W;
}
async function scenarios(sw, off) {
  const out = [], ok = (c, t) => { if (!c) out.push(t); };
  try {
    let W = await world(sw, off), st = await W.off.save(ID, 'r1', () => W.pics(20));
    ok(st.s === 'saved', 'a full save is not shown as saved');
    const files = await W.off.pageFiles(ID), base = await W.text(OWN);
    await W.release('r2'); W.online = false;
    for (const f of files.filter(f => !f.startsWith('http'))) ok(await W.text(f) != null, `after a release and with no signal ${f} is gone`);
    ok((await W.off.state(ID)).s === 'saved', 'a saved area is not shown as saved after a release');
    // corrected text: at the next refresh, and also just by opening the page
    W.online = true; W.edit[OWN] = '{"new":1}'; ok((await W.off.refresh('r2')).includes(ID), 'a saved area is not refreshed after a release');
    W.online = false; ok(await W.text(OWN) === '{"new":1}', 'corrected text does not reach a saved area');
    W.online = true; W.calls = 0; await W.off.refresh('r2'); ok(W.calls === 0, 'a saved area is fetched again although nothing was released');
    W.edit[OWN] = '{"new":2}'; await W.text(OWN); await W.release('r3'); W.online = false; ok(await W.text(OWN) === '{"new":2}', 'text read online does not reach the saved copy');
    // this release's text wins over the older saved one
    W.online = true; W.edit[OWN] = '{"new":3}'; await (await W.caches.open('r3')).put(HOME + OWN, new Response('{"new":3}')); W.online = false; ok(await W.text(OWN) === '{"new":3}', 'an older saved text is shown over a newer one');
    // a refresh that fails keeps the old copy whole
    W.online = true; W.deny = u => u.includes('/data/wines/'); await W.off.refresh('r4'); W.deny = () => false; await W.release('r4'); W.online = false; ok(await W.text(OWN) === '{"new":2}', 'a failed refresh damaged the saved copy');
    // pictures: some lost, some never fetched
    await (await W.caches.open('ta-tiles-1')).delete(PIX(1)[0]); st = await W.off.state(ID); ok(st.s === 'part' && st.missing === 1, 'a lost picture is not noticed');
    W.online = true; W = await world(sw, off); st = await W.off.save(ID, 'r1', () => W.pics(20, 5)); ok(st.s === 'part' && st.missing === 5, 'a save with missing pictures is shown as saved');
    // a page file fails: an error, and nothing that looks saved
    W = await world(sw, off); W.deny = u => u.includes('/data/wines/'); let err = null; await W.off.save(ID, 'r1', () => W.pics(20)).catch(e => { err = e; });
    ok(err && (await W.off.state(ID)).s === 'none', 'a failed save is shown as saved'); ok(!Object.keys(JSON.parse(W.ls['ta-offline'] || '{}')).length, 'a failed save is remembered as saved');
    // saved before 10.163 and cleared by a release: true state, then the text comes back
    W = await world(sw, off); W.ls['ta-offline'] = JSON.stringify({ [ID]: { d: 'x', n: 48 } }); st = await W.off.state(ID); ok(st.s === 'part' && !st.text, 'an area cleared by an older release is shown as saved');
    await W.off.refresh('r1'); st = await W.off.state(ID); ok(st.s === 'part' && st.text, 'an area cleared by an older release does not get its text back');
    await (await W.caches.open(W.off.SAVED)).delete(OWN); ok(!(await W.off.state(ID)).text, 'a page file that is gone is not noticed');
    // making room: the oldest pictures go first, but never those of a saved area
    W = await world(sw, off); await W.off.save(ID, 'r1', () => W.pics(20)); const pics = await W.caches.open(W.off.PICS); for (let i = 0; i < 20; i++) await pics.put(`https://pix.test/seen${i}.jpg`, new Response('x'));
    await W.trim(); ok((await pics.keys()).length === 25 && (await W.off.state(ID)).s === 'saved', 'making room for new pictures drops those of a saved area');
    // two areas: removing one leaves the other whole, removing both leaves nothing
    W = await world(sw, off); await W.off.save(ID, 'r1', () => W.pics(20)); await W.off.save(NEAR, 'r1', () => W.pics(12)); await W.off.remove(ID, async () => {});
    ok((await W.off.state(NEAR)).s === 'saved' && (await W.off.state(ID)).s === 'none', 'removing one area harms another');
    await W.off.remove(NEAR, async () => {}); ok(!(await (await W.caches.open(W.off.SAVED)).keys()).length && !(await (await W.caches.open(W.off.PICS)).keys()).length, 'removing an area leaves files behind');
    ok(base != null, 'test page not found');
  } catch (e) { out.push('stopped: ' + (e.stack || e).toString().split('\n').slice(0, 3).join(' | ')); }
  return out;
}
for (const f of (await readdir(root + 'app')).filter(f => f.endsWith('.js'))) if (!swSrc.includes(`'app/${f}'`)) bad.push(`app/${f} is not among the files that sw.js stores with a release`);
bad.push(...await scenarios(swSrc, offSrc));
const swap = (s, a, b) => { if (!s.includes(a)) throw new Error('broken copy: text not found: ' + a); return s.replace(a, b); };
const BROKEN = {
  'a release clears saved areas': [swap(swSrc, ' && k !== SAVED', ''), offSrc],
  'the oldest store answers first': [swap(swSrc, 'const stored = req => ', 'const stored = req => caches.match(req) || '), offSrc],
  'saved copy not looked at': [swap(swSrc, "hit || caches.open(SAVED).then(c => c.match(req, { ignoreVary: true }))", 'hit'), offSrc],
  'reading online leaves the saved copy old': [swap(swSrc, 'if (now) await s.put(req.url, now);', ''), offSrc],
  'making room drops saved pictures': [swap(swSrc, '!keep.has(k.url)', 'true'), offSrc],
  'pictures not counted': [swSrc, swap(offSrc, "text && missing === 0", 'text')],
  'text not looked at': [swSrc, swap(offSrc, '.every(Boolean)', '.some(() => true)')],
  'the note alone counts as saved': [swSrc, swap(offSrc, "{ s: 'part', text: false, missing: null, total: 0 }", "{ s: 'saved' }")],
  'failed files are let through': [swSrc, swap(offSrc, "if (!r.ok) throw new Error(`${f}: HTTP ${r.status}`);", '').replace("got.set(f, await fresh(f));", "got.set(f, await fresh(f).catch(() => new Response('')));")],
  'no refresh after a release': [swSrc, swap(offSrc, 'm && m.v === release &&', 'm &&')],
  'removing takes shared files too': [swSrc, swap(offSrc, '!files.has(f)', 'true')],
};
let caught = 0; for (const [k, [a, b]] of Object.entries(BROKEN)) { const found = await scenarios(a, b); if (found.length && !found.some(f => f.startsWith('stopped'))) caught++; else bad.push(`broken copy not caught: ${k}${found.length ? ' (' + found[0] + ')' : ''}`); }
console.log(`offline: ${regs.length} pages rendered, ${read} files read, at most ${most} kept for one area; ${caught} of ${Object.keys(BROKEN).length} broken copies caught; ${bad.length} problems`);
for (const b of bad.slice(0, 20)) console.log(' -', b);
process.exit(bad.length ? 1 : 0);
