// Publish checklist, run by tools/deploy_pages.sh before anything is pushed: no working notes, to-dos or placeholders
// may reach the public site. It reads every text the app can show: the string values in the published data files and
// the text inside the app's own code (comments are skipped, since visitors never see them).
// Usage: node tests/content_gate.mjs   (exit code 1 and a list of hits when something would be published)
import fs from 'fs';
import path from 'path';
import { fileURLToPath } from 'url';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
// phrases that only make sense to the people building the atlas; matched case-insensitively
const BANNED = [
  /\bTODO\b/, /\bFIXME\b/, /\bTBD\b/, /\bXXX\b/, /\blorem ipsum\b/i, /\bplaceholder\b/i, /rather than guess/i, /project owner/i, /not written yet/i,
  /still to add/i, /\bto be refreshed\b/i, /could not be fetched/i, /\bunvalidated\b/i,
  /lead wine authority/i, /missing or unusual/i, /our own choice/i, /written by hand/i, /filled in by hand/i,
  /terrain (?:has been |is )?baked/i, /\bbaked (?:climate|terrain|for)\b/i, /no 3D terrain baked/i,
  /\bnot (?:yet )?loaded yet\b/i, /\bloaded registers\b/i, /\bnot yet curated\b/i, /\baren't added\b/i,
  /more regions are being added/i, /\bfeature [A-Z]\.[A-Z0-9]+\b/, /\bpipeline\//, /\bAI\b/, /\bassistant\b/i,
];
// data files whose words are quoted verbatim from an official source may contain words like "baked" (tasting notes,
// e.g. "baked apple"); only these keys are read as the atlas's own words
const OWN_KEYS = /note|scope|why|what|summary_en|caption|label|status_note|tier_note|boundary_note|selection_note|method/i;
// locked owner decision: no prices or currency ranges anywhere in the app or curated guidance
const PRICE_KEY = /^(?:price|prices|price_tier|price_range|cost|budget|pr)$/i;
const PRICE_KEY_SUB = /price/i;
const PRICE_TEXT = /\b(?:prices?|priced|pricing|price\s+tier|price\s+range|per\s+bottle)\b/i;
const CURRENCY_RANGE = /[€£]\s*\d|\d\s*[€£]|\$\s*\d|\b(?:EUR|USD|GBP)\s*\d|\d\s*(?:EUR|USD|GBP)\b/i;

// data notes are shown through plainNote (app/util.js), which turns field names into words and drops file paths:
// check the words as a visitor reads them
let plainNote = t => t;
try { ({ plainNote } = await import(new URL('../app/util.js', import.meta.url))); } catch (e) { console.warn('plainNote not loaded:', e.message); }
const hits = [];
function walk(v, file, keyPath) {
  if (typeof v === 'string') {
    const key = keyPath.at(-1) || '';
    const isCuratedLike = file.startsWith(`data${path.sep}curated${path.sep}`) || file === `data${path.sep}web${path.sep}curated_facets.json` || file === `data${path.sep}web${path.sep}grape_guides.json`;
    if (isCuratedLike && key !== 'url' && (PRICE_TEXT.test(v) || CURRENCY_RANGE.test(v))) {
      hits.push(`${file} › ${keyPath.join('.')}: price/currency text not allowed in “${v.slice(0, 120)}”`);
    }
    if (!OWN_KEYS.test(key)) return;
    v = plainNote(v);
    for (const re of BANNED) if (re.test(v)) hits.push(`${file} › ${keyPath.join('.')}: ${re} in “${v.slice(0, 120)}”`);
  } else if (Array.isArray(v)) v.forEach(x => walk(x, file, keyPath));
  else if (v && typeof v === 'object') for (const [k, x] of Object.entries(v)) {
    if (PRICE_KEY.test(k) || PRICE_KEY_SUB.test(k)) hits.push(`${file} › ${[...keyPath, k].join('.')}: price field "${k}" is not allowed`);
    walk(x, file, [...keyPath, k]);
  }
}
function files(dir, ext) {
  const out = [];
  if (!fs.existsSync(dir)) return out;
  for (const e of fs.readdirSync(dir, { withFileTypes: true })) {
    const p = path.join(dir, e.name);
    if (e.isDirectory()) out.push(...files(p, ext)); else if (p.endsWith(ext)) out.push(p);
  }
  return out;
}

// 1. data the app shows (terrain tiles: only their meta.json)
const dataDirs = ['data/regions', 'data/wines', 'data/typical', 'data/somm', 'data/curated', 'data/grapes', 'data/web'].map(d => path.join(ROOT, d));
let nData = 0;
for (const d of dataDirs) for (const f of files(d, '.json')) {
  if (f.includes(`${path.sep}tiles${path.sep}`) && !f.endsWith('meta.json')) continue;
  nData++;
  try { walk(JSON.parse(fs.readFileSync(f, 'utf8')), path.relative(ROOT, f), []); } catch { /* not JSON text */ }
}
// 2. the app's own words: string and template text in app/*.js and index.html, comments removed
let nCode = 0;
for (const f of [...files(path.join(ROOT, 'app'), '.js'), path.join(ROOT, 'index.html')]) {
  nCode++;
  const src = fs.readFileSync(f, 'utf8')
    .replace(/\/\*[\s\S]*?\*\//g, '')
    .split('\n').map(l => l.replace(/(^|[^:'"`\\])\/\/.*$/, '$1')).join('\n')
    .replace(/<!--[\s\S]*?-->/g, '');
  const lines = src.split('\n');
  lines.forEach((l, i) => {
    for (const re of BANNED) {
      // what a visitor can read: not attribute names, object keys or values compared in code
      const vis = l.replace(/placeholder="/g, '').replace(/\b\w+(?=: ')/g, '').replace(/[!=]== '\w+'/g, '');
      if (re.test(vis) && /['"`>]/.test(vis)) hits.push(`${path.relative(ROOT, f)}:${i + 1}: ${re} in “${l.trim().slice(0, 140)}”`);
    }
    const vis = l.replace(/placeholder="/g, '').replace(/\b\w+(?=: ')/g, '').replace(/[!=]== '\w+'/g, '');
    const CODE_CURRENCY = /[€£]\s*\d|\d\s*[€£]|\$\s*(?:\d{2,}|\d+\s*[–.-]\s*\d+|\s+\d+)|\b(?:EUR|USD|GBP)\s*\d|\d\s*(?:EUR|USD|GBP)\b/i;
    if ((PRICE_TEXT.test(vis) || CODE_CURRENCY.test(vis)) && /['"`>]/.test(vis)) {
      hits.push(`${path.relative(ROOT, f)}:${i + 1}: price/currency text not allowed in “${l.trim().slice(0, 140)}”`);
    }
  });
}

if (hits.length) {
  console.error(`Content gate: ${hits.length} item(s) must not be published:\n` + hits.slice(0, 60).join('\n'));
  process.exit(1);
}
console.log(`Content gate: passed (${nData} data files including data/curated and ${nCode} app files checked for working notes, placeholders, and prices/currencies).`);
