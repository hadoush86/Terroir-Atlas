// Sommelier layer, grape families and the wider compare view, without a browser: every page rendered with the app's own code.
// Run: node tests/somm_node.mjs
import { readFile } from 'node:fs/promises';
const root = new URL('..', import.meta.url).pathname;
globalThis.fetch = async u => { try { const b = await readFile(root + String(u).replace(/^\.?\//, ''), 'utf8'); return { ok: true, status: 200, json: async () => JSON.parse(b), text: async () => b }; }
  catch { return { ok: false, status: 404, json: async () => { throw new Error('404 ' + u); } }; } };
globalThis.matchMedia = () => ({ matches: false, addEventListener() {} });
let store = {};
globalThis.localStorage = { getItem: k => store[k] ?? null, setItem: (k, v) => { store[k] = v; } };
globalThis.location = { hash: '' };
import { register } from 'node:module';
register('data:text/javascript,' + encodeURIComponent(`export async function resolve(s, c, n) { return s === 'three' ? { url: 'data:text/javascript,export default {}', shortCircuit: true } : n(s, c); }`));
const { regionSheet, grapeSheet, regionLinks } = await import('../app/panel.js');
const S = await import('../app/somm.js');
const X = await import('../app/explore.js');
const ix = JSON.parse(await readFile(root + 'data/web/somm.json', 'utf8'));
const grapes = JSON.parse(await readFile(root + 'data/web/grapes.json', 'utf8'));
const fam = JSON.parse(await readFile(root + 'data/web/families.json', 'utf8'));
const bad = []; let n = 0, wines = 0, shares = 0, steps = 0, links = 0;
const count = (h, re) => (h.match(re) || []).length;
const stray = h => /undefined|null<|>null|\[object|NaN/.test(h);
for (const [id, flags] of Object.entries(ix.regions)) {
  const s = JSON.parse(await readFile(`${root}data/somm/${id}.json`, 'utf8'));
  let html;
  try { html = await regionSheet(id, {}); } catch (e) { bad.push(id + ': ' + e.message); continue; }
  // the page body holds the two views one after the other; the block belongs in Expert, under "Legal rules and ageing" (an h3 there)
  const bi = html.indexOf('<div class="beginner-only">'), ei = html.indexOf('<div class="expert-only">', bi), ex = html.slice(ei);
  if (bi < 0 || ei < 0) { bad.push(id + ': views missing'); continue; }
  const legal = (ex.match(/<h2>Legal rules and ageing<\/h2>([\s\S]*?)(?=<h2>|$)/) || [, ''])[1];
  const blk = (legal.match(/<h3>From the official specification<\/h3>([\s\S]*)$/) || [, ''])[1];
  if (!blk) { bad.push(id + ': block missing'); continue; }
  const gw = count(blk, /<dl class="taste">/g), gs = count(blk, /<ul class="bars">/g), gl = (blk.match(/<ol class="ladder">([\s\S]*?)<\/ol>/) || [, ''])[1];
  if (gw !== (s.wines?.length || 0)) bad.push(`${id}: ${gw}/${s.wines?.length || 0} wines`);
  if (gs !== (s.shares?.length || 0)) bad.push(`${id}: ${gs}/${s.shares?.length || 0} share lists`);
  if (count(gl, /<li>/g) !== (s.ladder?.length || 0)) bad.push(`${id}: ladder ${count(gl, /<li>/g)}/${s.ladder?.length || 0}`);
  if (flags.includes('t') !== !!s.wines?.length) bad.push(id + ': index flag t wrong');
  if (/From the official specification|Ageing and ripeness ladder|Grape shares/.test(html.slice(bi, ei))) bad.push(id + ': legal block shown to Beginner');
  if (s.summary && !legal.includes('Tasting, in the specification')) bad.push(id + ': tasting words missing');
  for (const m of blk.matchAll(/href="#\/g\/([^"]+)"/g)) { links++; if (!grapes[m[1]]) bad.push(`${id}: grape link to unknown ${m[1]}`); }
  if (stray(blk)) bad.push(id + ': stray undefined/null/NaN');
  n++; wines += gw; shares += gs; steps += count(gl, /<li>/g);
}
// regions without the layer show no block
for (const id of ['us-napa-valley', 'au-barossa-valley']) {
  try { const h = await regionSheet(id, {}); if (h.includes('From the official specification')) bad.push(id + ': block shown without data'); } catch (e) { /* id may not exist */ }
}
// families
const fl = await S.familiesSheet();
if (count(fl, /href="#\/fam\//g) !== fam.families.length) bad.push('families index count');
for (const f of fam.families) {
  const h = await S.familySheet(f.id, regionLinks);
  if (!h || count(h, />Grape page<\/a>/g) !== f.members.length) bad.push(`family ${f.id}: members`);
  if (stray(h)) bad.push(`family ${f.id}: stray`);
}
if (await S.familySheet('nope', regionLinks) !== null) bad.push('unknown family should be null');
const gh = await grapeSheet('malvasia-istriana');
if (!gh.includes('Family: Malvasia') || !gh.includes('href="#/fam/malvasia"')) bad.push('grape page family link');
if ((await grapeSheet('nebbiolo').catch(() => '')).includes('Family:')) bad.push('nebbiolo should have no family');
// vintages
const vin = JSON.parse(await readFile(root + 'data/web/vintages.json', 'utf8'));
for (const [id, e] of Object.entries(vin.regions)) {
  const h = await regionSheet(id, {});
  // vintages are Expert-only: every year once in Expert, none in Beginner
  const b = h.indexOf('<div class="beginner-only">'), e2 = h.indexOf('<div class="expert-only">', b);
  const yrs = t => count(t, /<dt>\d{4}<\/dt>/g);
  if (yrs(h.slice(e2)) !== e.years.length) bad.push(`${id}: vintages ${yrs(h.slice(e2))}/${e.years.length}`);
  if (yrs(h.slice(b, e2))) bad.push(`${id}: vintages shown to Beginner`);
}
// compare
for (const pair of [['it-barolo', 'fr-pauillac'], ['it-capri', 'es-rioja', 'de-mosel']]) {
  const h = await X.compareSheet(pair);
  for (const row of ['Min. density', 'Grape shares', 'Ageing and ripeness', 'Taste']) if (!h.includes(`<th scope="row">${row}</th>`)) bad.push(`compare ${pair}: no ${row}`);
  if (stray(h)) bad.push(`compare ${pair}: stray`);
}
console.log(`${n} region pages: ${wines} tasting entries, ${shares} share lists, ${steps} ladder steps, ${links} grape links; ${fam.families.length} family pages`);
console.log(bad.length ? 'FAIL\n' + [...new Set(bad)].slice(0, 40).join('\n') : 'PASS');
process.exit(bad.length ? 1 : 0);
