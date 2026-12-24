// Wines and producers, without a browser: render every region page's HTML with the app's own regionSheet() and check the wines block.
// Run: node tests/wines_node.mjs
import { readFile } from 'node:fs/promises';
const root = new URL('..', import.meta.url).pathname;
globalThis.fetch = async u => { try { const b = await readFile(root + String(u).replace(/^\.?\//, ''), 'utf8'); return { ok: true, status: 200, json: async () => JSON.parse(b), text: async () => b }; }
  catch { return { ok: false, status: 404, json: async () => { throw new Error('404 ' + u); } }; } };
globalThis.matchMedia = () => ({ matches: false, addEventListener() {} });
globalThis.localStorage = { getItem: () => null, setItem() {} };
globalThis.location = { hash: '' };
import { register } from 'node:module';
// terrain.js imports three.js for the 3D view; the region sheet only needs two constants from it, so stub the package
register('data:text/javascript,' + encodeURIComponent(`export async function resolve(s, c, n) { return s === 'three' ? { url: 'data:text/javascript,export default {}', shortCircuit: true } : n(s, c); }`));
const { regionSheet } = await import('../app/panel.js');
const index = JSON.parse(await readFile(root + 'data/web/wines.json', 'utf8'));
const grapes = JSON.parse(await readFile(root + 'data/web/grapes.json', 'utf8'));
const bad = []; let caps = 0, s = 0, p = 0, ph = 0, links = 0;
const count = (h, re) => (h.match(re) || []).length;
for (const id of [...Object.keys(index), 'fr-cotes-du-jura', 'pt-tejo']) {
  let html;
  try { html = await regionSheet(id, {}); } catch (e) { bad.push(id + ': ' + e.message); continue; }
  // wine lists and producers are Expert-only (canonical templates); the Beginner view must not hold them
  const bi = html.indexOf('<div class="beginner-only">'), ei = html.indexOf('<div class="expert-only">', bi);
  if (bi < 0 || ei < 0) { bad.push(id + ': views missing'); continue; }
  if (/class="producer"|class="list wines"/.test(html.slice(bi, ei))) bad.push(id + ': wine list shown to Beginner');
  const exp = html.slice(ei);
  const got = { s: count(exp, /<li><b>/g) - 0, p: count(exp, /<li class="producer">/g) };
  const want = index[id];
  const ws = (exp.match(/<ul class="list wines">([\s\S]*?)<\/ul>/) || [, ''])[1];
  got.s = count(ws, /<li>/g);
  if (!want) { if (/Wines of this appellation|Producers to know/.test(html) || !/<h2>Wines and producers<\/h2><p class="note na">Not available:/.test(exp)) bad.push(id + ': no-data note missing or block shown without data'); continue; }
  // the caption of a producer list: where the names come from, which year, not a complete ranking; a magazine is never called official
  if (want.p) {
    const cap = (exp.match(/<p class="note list-from">([\s\S]*?)<\/p>/) || [, ''])[1]; caps++;
    if (!/not a (complete )?ranking|order of quality/i.test(cap)) bad.push(id + ': producer list without "not a ranking"');
    if (!/\b20\d\d\b|not noted|no year noted|carries no date/.test(cap)) bad.push(id + ': producer list without a year or "no year noted"');
    if (/well-known producers|undefined|null/.test(cap) || (cap.match(/ranking/g) || []).length > 1) bad.push(id + ': producer caption repeats itself or is not clean: ' + cap);
    if (/magazine/.test(cap) && /official source/.test(cap)) bad.push(id + ': a magazine called official');
  }
  if (got.s !== want.s || got.p !== want.p) bad.push(`${id}: ${got.s}/${want.s} styles, ${got.p}/${want.p} producers`);
  for (const m of exp.matchAll(/href="#\/g\/([^"]+)"/g)) { links++; if (!grapes[m[1]]) bad.push(`${id}: grape link to unknown ${m[1]}`); }
  if (/undefined|null<|\[object/.test(exp)) bad.push(id + ': stray undefined/null in HTML');
  s += got.s; p += got.p; ph += count(exp, /class="prod-pic"/g);
}
console.log(`${Object.keys(index).length} regions with data; ${s} styles, ${p} producers, ${caps} captions, ${ph} photos, ${links} grape links rendered`);
console.log(bad.length ? 'FAIL\n' + [...new Set(bad)].slice(0, 40).join('\n') : 'PASS every region page shows exactly what its wines file holds');
process.exit(bad.length ? 1 : 0);
