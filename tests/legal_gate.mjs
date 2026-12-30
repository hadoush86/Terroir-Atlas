// "Legal rules and ageing", without a browser: a page may say that no yield, alcohol or ageing rules are published only
// when nothing on that same page gives such a limit. French pages never say it: the rule book of every French name exists,
// so they show the sourced limits of their own guide, or say that the atlas does not hold them yet (owner approved 30 Dec 2026).
// A region file with `legal_limits` must show every line of them there, each with its official source.
// Run: node tests/legal_gate.mjs
import { readFile } from 'node:fs/promises';
const root = new URL('..', import.meta.url).pathname;
globalThis.fetch = async u => { try { const b = await readFile(root + String(u).replace(/^\.?\//, ''), 'utf8'); return { ok: true, status: 200, json: async () => JSON.parse(b), text: async () => b }; }
  catch { return { ok: false, status: 404, json: async () => { throw new Error('404 ' + u); } }; } };
globalThis.matchMedia = () => ({ matches: false, addEventListener() {} });
globalThis.localStorage = { getItem: () => null, setItem() {} };
globalThis.location = { hash: '' };
import { register } from 'node:module';
register('data:text/javascript,' + encodeURIComponent(`export async function resolve(s, c, n) { return s === 'three' ? { url: 'data:text/javascript,export default {}', shortCircuit: true } : n(s, c); }`));
const { regionSheet } = await import('../app/panel.js');

const NO_RULES = 'without published yield, alcohol or ageing rules';
const LIMIT = /\d\s*(?:hl|t|kg)\/ha|max(?:imum)? yields?|(?:minimum|maximum|at least|must not exceed)(?:[^.;]|\d\.\d){0,60}(?:alcohol|% ?vol)|at least [\d.,]+ ?% alcohol|(?:at least|more than|minimum of) \d+ months/i;
const plain = h => h.replace(/<span class="cu-src">[\s\S]*?<\/span>|<a [\s\S]*?<\/a>/g, ' ').replace(/<[^>]+>/g, ' ').replace(/&nbsp;/g, ' ').replace(/\s+/g, ' ');
const legalOf = h => (h.match(/<h2>Legal rules and ageing<\/h2>([\s\S]*?)(?=<h2>|$)/) || [, null])[1];

const regions = JSON.parse(await readFile(root + 'data/web/regions.json', 'utf8'));
const bad = []; let said = 0, shown = 0, notYet = 0, held = 0;
const seen = h => plain(h).replace(/&amp;/g, '&').trim();
for (const { id, c } of regions) {
  const html = await regionSheet(id, {}), ei = html.indexOf('<div class="expert-only">', html.indexOf('<div class="beginner-only">')), exp = html.slice(ei);
  const legal = legalOf(exp);
  if (ei < 0 || legal === null) { bad.push(id + ': no "Legal rules and ageing" section in Expert'); continue; }
  if (html.slice(0, ei).includes('Legal rules and ageing')) bad.push(id + ': legal rules shown to Beginner');
  const none = legal.includes(NO_RULES);
  const limits = JSON.parse(await readFile(`${root}data/regions/${id}.json`, 'utf8')).legal_limits;
  if (limits) {
    held++;
    if (!limits.rows?.length) bad.push(id + ': legal limits without a line');
    for (const x of limits.rows || []) {
      if (!seen(legal).includes(x.text)) bad.push(`${id}: the limit "${x.term}" is not shown`);
      if (!x.src?.length || x.src.some(k => k.tier !== 'official' || !/^https:\/\//.test(k.url))) bad.push(`${id}: the limit "${x.term}" has no official source`);
    }
    if ((legal.match(/<span class="cu-src">Source: \S/g) || []).length < (limits.rows || []).length) bad.push(id + ': limits shown without a source');
  }
  if (c === 'FR') {
    if (none) bad.push(id + ': a French page says that no rules are published');
    if (legal.includes('Levels and limits')) {
      shown++;
      if (!/<span class="cu-src">Source: \S/.test(legal)) bad.push(id + ': limits shown without a source');
      if (exp.includes('<dt>Levels</dt>')) bad.push(id + ': the limits stand on the page twice');
    } else if (legal.includes('does not hold the yield')) {
      notYet++;
      const m = plain(exp.replace(legal, ' ')).match(LIMIT);
      if (m) bad.push(`${id}: says that the atlas holds no limits, yet gives "${m[0]}"`);
    }
    continue;
  }
  if (!none) continue;
  said++;
  // the growing season, climate and keeping advice speak of months and yields without being rules
  const own = plain(exp.replace(/<h2>(?:Legal rules and ageing|Serving|Climate, topography and soil|Growing season|Sources)<\/h2>[\s\S]*?(?=<h2>|$)/g, ' '));
  const m = own.match(LIMIT);
  if (m) bad.push(`${id}: says that no rules are published, yet gives "${m[0]}"`);
}
console.log(`${regions.length} pages: ${shown} French pages show their guide's limits, ${notYet} say the atlas does not hold them yet; ${held} pages elsewhere show the limits held in their own file; ${said} say none are published`);
console.log(bad.length ? 'FAIL\n' + [...new Set(bad)].slice(0, 40).join('\n') : 'PASS no page denies rules that it gives itself');
process.exit(bad.length ? 1 : 0);
