// Publish & consistency checklist, run by tools/deploy_pages.sh before anything is pushed:
//   1. No working notes, placeholders, or prices/currencies in data or app code
//   2. Curated regions & grape guides: every claim cited, max 3 Beginner grapes
//   3. Canonical templates: valid data-page-kind, no empty h2/h3, exact canonical heading order in Beginner & Expert
//   4. Beginner mode: max 3 grapes, no legal permitted-grape walls, no "Not available" walls
//   5. Exact search ranking ("Sauvignon" / "Sauvignon Blanc" -> sauvignon-blanc #1, etc.)
//   6. Grape map origin centering across all covered grapes (never IL; origin or main planting)
// Usage: node tests/content_gate.mjs   (exit code 1 and a list of hits when a gate rule fails)
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { register } from 'node:module';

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
// notes of the builders in the page texts themselves (30 Dec 2026: 52 pages said things like "not yet imported into the repo").
// Checked in every text of the page data, whatever its key; web addresses are left out.
const NOTES = [/\brepo\b/i, /\brepo-wide\b/i, /\bnot yet imported\b/i, /\billegible in text\b/i, /\bnumeral illegible\b/i, /\bunverified in\b/i,
  /\bnot (?:fully )?loaded (?:in|from|yet)\b/i, /\bdo not transfer\b/i, /\bchildren mapped\b/i,
  // the milder ones (30 Dec 2026, 94 pages): "do not merge", "9/9 mapped", "not proven absent in 2026-12-28 searches", "(fr-blaye)"
  /\bdo not (?:merge|nest|dedupe)\b/i, /\bdo not confuse with [^.;)]*\bDGC\b/i, /\b(\d+)\/\1 (?:mapped|(?:identity )?match)\b/i, /\bmapped here\b/i,
  /\bnot proven absent\b/i, /\bnot verified in cahier\b/i, /\bpending region\b/i, /\((?:at|au|be|bg|ch|cl|cy|cz|de|es|fr|gb|gr|hr|hu|it|lu|md|nz|pt|ro|rs|si|sk|us|za)-(?=[a-z-]*[a-z]{3})[a-z-]+\)/];
const OWN_KEYS = /note|scope|why|what|summary_en|caption|label|status_note|tier_note|boundary_note|selection_note|method/i;
// locked owner decision: no prices or currency ranges anywhere in the app or curated guidance
const PRICE_KEY = /^(?:price|prices|price_tier|price_range|cost|budget|pr)$/i;
const PRICE_KEY_SUB = /price/i;
const PRICE_TEXT = /\b(?:price(?!\s+Canyon\b)s?|priced|pricing|price\s+tier|price\s+range|per\s+bottle)\b/i;
const CURRENCY_RANGE = /[€£]\s*\d|\d\s*[€£]|\$\s*\d|\b(?:EUR|USD|GBP)\s*\d|\d\s*(?:EUR|USD|GBP)\b/i;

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
    if (key !== 'url') for (const re of NOTES) if (re.test(v)) hits.push(`${file} › ${keyPath.join('.')}: builder's note ${re} in “${v.slice(Math.max(0, v.search(re) - 50), v.search(re) + 70)}”`);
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

// 1. Data files scan (notes + prices)
const dataDirs = ['data/regions', 'data/wines', 'data/typical', 'data/somm', 'data/curated', 'data/grapes', 'data/web'].map(d => path.join(ROOT, d));
let nData = 0;
for (const d of dataDirs) for (const f of files(d, '.json')) {
  if (f.includes(`${path.sep}tiles${path.sep}`) && !f.endsWith('meta.json')) continue;
  nData++;
  try { walk(JSON.parse(fs.readFileSync(f, 'utf8')), path.relative(ROOT, f), []); } catch { /* not JSON text */ }
}

// 2. App code scan (working notes + prices)
let nCode = 0;
for (const f of [...files(path.join(ROOT, 'app'), '.js'), path.join(ROOT, 'index.html')]) {
  nCode++;
  const src = fs.readFileSync(f, 'utf8')
    .replace(/\/\*[\s\S]*?\*\//g, '')
    .split('\n').map(l => l.replace(/(^|[^:'"`\\])\/\/.*$/, '$1')).join('\n')
    .replace(/<!--[\s\S]*?-->/g, '');
  src.split('\n').forEach((l, i) => {
    const vis = l.replace(/placeholder="/g, '').replace(/\b\w+(?=: ')/g, '').replace(/[!=]== '\w+'/g, '');
    for (const re of BANNED) {
      if (re.test(vis) && /['"`>]/.test(vis)) hits.push(`${path.relative(ROOT, f)}:${i + 1}: ${re} in “${l.trim().slice(0, 140)}”`);
    }
    const CODE_CURRENCY = /[€£]\s*\d|\d\s*[€£]|\$\s*(?:\d{2,}|\d+\s*[–.-]\s*\d+|\s+\d+)|\b(?:EUR|USD|GBP)\s*\d|\d\s*(?:EUR|USD|GBP)\b/i;
    if ((PRICE_TEXT.test(vis) || CODE_CURRENCY.test(vis)) && /['"`>]/.test(vis)) {
      hits.push(`${path.relative(ROOT, f)}:${i + 1}: price/currency text not allowed in “${l.trim().slice(0, 140)}”`);
    }
  });
}

// 3. Curated claims & grape guide source + <=3 grape checks
const validSrcList = s => Array.isArray(s) && s.length > 0 && s.every(x => x && /^https?:\/\//.test(x.url || '') && String(x.publisher || '').trim().length > 0);
const countGrapeList = s => String(s || '').replace(/\([^)]*\)/g, '').split(/,|;|\band\b/i).map(x => x.trim()).filter(Boolean).length;
const BAD_PRODUCER_NAME = /\b(?:bodega del valle|castillo dorado|domaine du soleil|ch[aâ]teau example|sample winery|test winery|placeholder winery|fictional winery|lorem)\b/i;
const validProdUrl = u => /^https?:\/\/(?!example\.com\b|localhost\b)/i.test(String(u || ''));

for (const f of files(path.join(ROOT, 'data/curated'), '.json')) {
  const rel = path.relative(ROOT, f);
  const cu = JSON.parse(fs.readFileSync(f, 'utf8'));
  if (cu.grape && countGrapeList(cu.grape) > 3) {
    hits.push(`${rel}: Beginner grape string has >3 grapes: “${cu.grape}”`);
  }
  for (const k of ['taste', 'style', 'oak', 'grapes', 'levels', 'area', 'oldvines', 'temp', 'glass', 'decant', 'age', 'food']) {
    const v = cu[k];
    if (!v) continue;
    if (v.na != null && !String(v.na).trim()) hits.push(`${rel}.${k}: empty na reason`);
    if (v.text && !validSrcList(v.src)) hits.push(`${rel}.${k}: curated text without valid src`);
  }
  for (const [i, s] of (cu.say || []).entries()) {
    if (!s.na && !validSrcList(s.src)) hits.push(`${rel}.say[${i}]: pronunciation without valid src`);
  }
  for (const [i, t] of (cu.producers?.tiers || []).entries()) {
    const nm = String(t.name || '').trim();
    if (!nm) hits.push(`${rel}.producers.tiers[${i}]: empty producer name`);
    if (BAD_PRODUCER_NAME.test(nm)) hits.push(`${rel}.producers.tiers[${i}]: placeholder/invented producer “${nm}”`);
    if (!validSrcList(t.src)) hits.push(`${rel}.producers.tiers[${i}]: producer tier without valid src`);
  }
}

const winesIdx = JSON.parse(fs.readFileSync(path.join(ROOT, 'data/web/wines.json'), 'utf8'));
for (const f of files(path.join(ROOT, 'data/wines'), '.json')) {
  const rel = path.relative(ROOT, f);
  const wd = JSON.parse(fs.readFileSync(f, 'utf8'));
  const rid = wd.id || path.basename(f, '.json');
  const pLen = wd.producers?.list?.length || 0;
  if (pLen > 0 && (!winesIdx[rid] || winesIdx[rid].p !== pLen)) {
    hits.push(`${rel}: producer list (${pLen}) missing or out of sync in data/web/wines.json`);
  }
  for (const [i, p] of (wd.producers?.list || []).entries()) {
    const nm = String(p?.name || '').trim();
    if (!nm) hits.push(`${rel}.producers.list[${i}]: empty producer name`);
    if (BAD_PRODUCER_NAME.test(nm)) hits.push(`${rel}.producers.list[${i}]: placeholder/invented producer “${nm}”`);
    if (!validProdUrl(p?.source?.url) || !String(p?.source?.publisher || p?.source?.title || '').trim()) {
      hits.push(`${rel}.producers.list[${i}]: producer “${nm}” missing valid source URL/publisher`);
    }
  }
}

const guideDoc = JSON.parse(fs.readFileSync(path.join(ROOT, 'data/web/grape_guides.json'), 'utf8'));
for (const [gid, gg] of Object.entries(guideDoc.grapes || {})) {
  for (const k of ['say', 'taste', 'serving', 'food', 'history', 'about']) {
    if (gg[k] && !validSrcList(gg[k].src)) hits.push(`data/web/grape_guides.json › ${gid}.${k}: missing valid src`);
  }
  for (const [i, tr] of (gg.try || []).entries()) {
    if (!validSrcList(tr.src)) hits.push(`data/web/grape_guides.json › ${gid}.try[${i}]: missing valid src`);
  }
}

// 4. Canonical template rendering gate (Node import of panel.js + search.js)
globalThis.fetch = async u => {
  const rel = String(u).replace(/^\.?\//, '');
  const p = path.join(ROOT, rel);
  if (!fs.existsSync(p)) return { ok: false, status: 404, json: async () => { throw new Error('404 ' + rel); }, text: async () => { throw new Error('404 ' + rel); } };
  const b = fs.readFileSync(p, 'utf8');
  return { ok: true, status: 200, json: async () => JSON.parse(b), text: async () => b };
};
globalThis.matchMedia = () => ({ matches: false, addEventListener() {} });
globalThis.localStorage = { getItem: () => null, setItem() {} };
globalThis.location = { hash: '' };
register('data:text/javascript,' + encodeURIComponent(`export async function resolve(s, c, n) { return s === 'three' ? { url: 'data:text/javascript,export default {}', shortCircuit: true } : n(s, c); }`));

const Panel = await import('../app/panel.js');
const Search = await import('../app/search.js');

/** Remove every element whose class attribute contains `cls` (balanced tags). */
function stripClass(html, cls) {
  let out = html;
  const re = new RegExp(`<([a-z][a-z0-9]*)\\b[^>]*\\bclass="[^"]*\\b${cls}\\b[^"]*"[^>]*>`, 'i');
  while (true) {
    const m = re.exec(out);
    if (!m) break;
    const tag = m[1], openRe = new RegExp(`<${tag}\\b[^>]*>`, 'gi'), closeRe = new RegExp(`</${tag}>`, 'gi');
    const tokRe = new RegExp(`</?${tag}\\b[^>]*>`, 'gi');
    tokRe.lastIndex = m.index;
    let depth = 0, end = out.length;
    while (true) {
      const t = tokRe.exec(out);
      if (!t) break;
      if (t[0].startsWith('</')) depth--;
      else if (!t[0].endsWith('/>')) depth++;
      if (depth === 0) { end = tokRe.lastIndex; break; }
    }
    void openRe; void closeRe;
    out = out.slice(0, m.index) + out.slice(end);
  }
  return out;
}

const stripTags = s => s.replace(/<[^>]+>/g, '').replace(/&amp;/g, '&').replace(/&nbsp;/g, ' ').replace(/\s+/g, ' ').trim();
const normH2 = raw => stripTags(raw.replace(/<span\b[^>]*class="typ"[^>]*>[\s\S]*?<\/span>/gi, '')).replace(/\s*\(\d+[^)]*\)\s*$/, '').trim();

const GARBLE_RE = /TECHNICAL FUNCH|TECHNICAL EXPEDIENT|Rantium Wine|Cretas del Lloar|Minimum total diversity|Volsatile|dyed wines|important cape|contintionality|\bbeehives\b|wines of liquor|techtonic|Fairy and|Fairy ponies|tartanic|\bantocian(?!os\b|inas\b|ilor\b|i\b|ici\b|ico\b|ica\b)\w*|Needle wines|growing of soils|Olorous and Fold|\bInta del País\b|Ink Mistella|Mem and Mem|“\s*”/i;
const GARBLE_CS_RE = /\bDoTejo\b|BlancosWhite|TintosRed|PalominoListan|Alvarinho En Potugal/;
const checkGarble = txt => {
  const clean = txt.replace(/https?:\/\/\S+/g, '').replace(/#\/[rcg]\/[a-z0-9-]+/g, '');
  return clean.match(GARBLE_RE) || clean.match(GARBLE_CS_RE);
};

function checkRendered(label, html, expectedKind) {
  const kind = html.match(/data-page-kind="([^"]+)"/)?.[1];
  if (kind !== expectedKind) hits.push(`${label}: data-page-kind="${kind}" expected "${expectedKind}"`);
  if (/undefined|NaN|\[object Object\]/.test(html)) hits.push(`${label}: stray undefined/NaN/[object Object]`);
  if (PRICE_TEXT.test(html) || CURRENCY_RANGE.test(html.replace(/https?:\/\/\S+/g, ''))) {
    hits.push(`${label}: price or currency text in rendered HTML`);
  }
  const gMatch = checkGarble(html);
  if (gMatch) hits.push(`${label}: garbled MT/concatenated text in rendered HTML: "${gMatch[0]}"`);
  const tpl = Panel.CANONICAL_TEMPLATES[expectedKind];
  if (!tpl) { hits.push(`${label}: no canonical template for "${expectedKind}"`); return; }

  for (const [mode, clsToStrip] of [['beginner', 'expert-only'], ['expert', 'beginner-only']]) {
    const view = stripClass(html, clsToStrip);
    const allowed = tpl[mode];
    const h2s = [];
    for (const m of view.matchAll(/<h2\b[^>]*>([\s\S]*?)<\/h2>/gi)) {
      const title = normH2(m[1]);
      if (!title) hits.push(`${label} (${mode}): empty <h2>`);
      h2s.push(title);
    }
    let lastIdx = -1;
    for (const h of h2s) {
      const idx = allowed.indexOf(h);
      if (idx === -1) hits.push(`${label} (${mode}): unexpected <h2> "${h}"`);
      else if (idx < lastIdx) hits.push(`${label} (${mode}): out-of-order <h2> "${h}"`);
      if (idx > lastIdx) lastIdx = idx;
    }
    // Check no empty h2/h3 sections (whitespace/tags only until next same-or-higher heading)
    const hdrMatches = [...view.matchAll(/<(h[23])\b[^>]*>([\s\S]*?)<\/\1>/gi)];
    for (let i = 0; i < hdrMatches.length; i++) {
      const m = hdrMatches[i], tag = m[1].toLowerCase(), title = stripTags(m[2]);
      if (!title) hits.push(`${label} (${mode}): empty <${tag}>`);
      const after = m.index + m[0].length;
      let next = view.length;
      for (let j = i + 1; j < hdrMatches.length; j++) {
        if (tag === 'h3' || hdrMatches[j][1].toLowerCase() === 'h2') { next = hdrMatches[j].index; break; }
      }
      const slice = view.slice(after, next);
      if (!stripTags(slice)) hits.push(`${label} (${mode}): <${tag}> "${title}" has empty body`);
    }
    if (mode === 'beginner') {
      if (/Not available\b|class="[^"]*\b(?:na|gap-honest)\b/i.test(view)) hits.push(`${label} (beginner): "Not available" shown in Beginner`);
      if (expectedKind === 'region' || expectedKind === 'subregion') {
        if (/<h[23]\b[^>]*>(?:Permitted grapes|Grapes named in the production rules|Where the rules allow it)/i.test(view)) hits.push(`${label} (beginner): legal grape list leaked into Beginner`);
        const gRow = view.match(/<dt>(?:Main grapes?|Most planted|Grapes allowed)[\s\S]*?<\/dt><dd>([\s\S]*?)<\/dd>/i);
        if (gRow) {
          const clean = gRow[1].replace(/<span\b[^>]*class="src"[^>]*>[\s\S]*?<\/span>/gi, '');
          const nGrapes = countGrapeList(stripTags(clean));
          if (nGrapes > 3) hits.push(`${label} (beginner): >3 grapes in At a glance (${nGrapes})`);
        }
      }
      if (expectedKind === 'grape' && /<h[23]\b[^>]*>Where the rules allow it/i.test(view)) {
        hits.push(`${label} (beginner): legal appellations leaked into Beginner grape page`);
      }
    }
  }
}

const countriesList = JSON.parse(fs.readFileSync(path.join(ROOT, 'data/web/countries.json'), 'utf8'));
const regionsList = JSON.parse(fs.readFileSync(path.join(ROOT, 'data/web/regions.json'), 'utf8'));
const regById = new Map(regionsList.map(r => [r.id, r]));
const curatedIds = JSON.parse(fs.readFileSync(path.join(ROOT, 'data/web/curated.json'), 'utf8'));

for (const c of countriesList) {
  checkRendered(`country:${c.iso}`, await Panel.countrySheet(c.iso), 'country');
}

const sampleRegions = [
  ...curatedIds,
  'es-ribera-del-duero', 'es-priorat', 'es-jerez-xeres-sherry', 'es-rias-baixas', 'es-bierzo', 'es-penedes',
  'au-barossa', 'za-stellenbosch', 'ca-okanagan-valley', 'br-vale-dos-vinhedos',
  'fr-pauillac', 'fr-ajaccio', 'fr-aloxe-corton-premier-cru-clos-du-chapitre',
  'fr-gevrey-chambertin', 'fr-vosne-romanee', 'fr-meursault', 'fr-puligny-montrachet', 'fr-chablis', 'fr-bourgogne-chitry', 'fr-rose-des-riceys',
  'it-brunello-di-montalcino', 'es-ribera-del-duero', 'de-rheingau', 'pt-acores',
  'gb-english-regional', 'ge-akhmeta', 'cn-helanshan-dong-lu-pu-tao-jiu', 'br-altos-montes',
  'us-sonoma-county', 'us-adelaida-district', 'us-alexander-valley',
  'au-margaret-river', 'au-adelaide-hills', 'ar-balcarce', 'ar-25-de-mayo',
  'za-boberg', 'za-agter-paarl', 'cl-valle-central', 'cl-algarrobo', 'ch-aargau', 'ch-auvernier', 'nz-bannockburn',
].filter((id, i, a) => regById.has(id) && a.indexOf(id) === i);

for (const id of sampleRegions) {
  const rm = regById.get(id);
  const expected = rm.parent && regById.has(rm.parent) ? 'subregion' : 'region';
  const metaPath = rm.tile ? path.join(ROOT, `data/web/tiles/${rm.tile}/meta.json`) : null;
  const meta = metaPath && fs.existsSync(metaPath) ? JSON.parse(fs.readFileSync(metaPath, 'utf8')) : null;
  checkRendered(`region:${id}`, await Panel.regionSheet(id, meta), expected);
}

const sampleGrapes = [
  ...Object.keys(guideDoc.grapes || {}),
  'monastrell', 'palomino-fino', 'mencia', 'alvarinho', 'verdejo-blanco', 'godello',
  'nebbiolo', 'sangiovese', 'barbera-nera', 'syrah', 'merlot-noir', 'cot', 'malvasia-istriana',
  'albillo-mayor', 'chenin-blanc', 'pinot-meunier', 'garnacha-tinta',
  'argaman', 'zinfandel',
].filter((id, i, a) => fs.existsSync(path.join(ROOT, `data/grapes/${id}.json`)) && a.indexOf(id) === i);

for (const gid of sampleGrapes) {
  checkRendered(`grape:${gid}`, await Panel.grapeSheet(gid), 'grape');
}

// 5. Exact search ranking check
await Search.load();
const EXPECTED_SEARCH = [
  ['Struma Valley', 'region', 'bg-dolinata-na-struma'], ['Danubian Plain', 'region', 'bg-dunavska-ravnina'], ['Tuscany', 'region', 'it-toscano'], ['Sicily', 'region', 'it-sicilia'], ['Sardinia', 'region', 'it-isola-dei-nuraghi'], ['Corsica', 'region', 'fr-corse'], ['Rhodes', 'region', 'gr-rodos'], ['Transylvania', 'region', 'ro-dealurile-transilvaniei'], ['Bohemia', 'region', 'cz-cechy'],
  ['Dogliani', 'region', 'it-dogliani'], ['Dolcetto di Dogliani', 'region', 'it-dogliani'], ['Ghemme', 'region', 'it-ghemme'], ['Gattinara', 'region', 'it-gattinara'], ['Oltrepò Pavese', 'region', 'it-oltrepo-pavese'], ['Oltrepo Pavese', 'region', 'it-oltrepo-pavese'], ['Collio', 'region', 'it-collio-goriziano'], ['Collio Goriziano', 'region', 'it-collio-goriziano'], ['Alto Adige', 'region', 'it-alto-adige'], ['Südtirol', 'region', 'it-alto-adige'], ['South Tyrol', 'region', 'it-alto-adige'], ['Trentino', 'region', 'it-trentino'], ['Bardolino', 'region', 'it-bardolino'], ['Chiaretto', 'region', 'it-bardolino'], ['Custoza', 'region', 'it-custoza'], ['Bianco di Custoza', 'region', 'it-custoza'],
  ['Savennières', 'region', 'fr-savennieres'], ['Bourgueil', 'region', 'fr-bourgueil'], ['Saumur-Champigny', 'region', 'fr-saumur-champigny'], ['Saumur Champigny', 'region', 'fr-saumur-champigny'], ['Fleurie', 'region', 'fr-fleurie'], ['Morgon', 'region', 'fr-morgon'], ['Côte du Py', 'region', 'fr-morgon'], ['Moulin-à-Vent', 'region', 'fr-moulin-a-vent'], ['Moulin a Vent', 'region', 'fr-moulin-a-vent'], ['Cornas', 'region', 'fr-cornas'], ['Condrieu', 'region', 'fr-condrieu'], ['Château-Grillet', 'region', 'fr-chateau-grillet'], ['Chateau Grillet', 'region', 'fr-chateau-grillet'],
  ['Seyssuel', 'region', 'fr-cotes-du-rhone'], ['Vienne-Seyssuel', 'region', 'fr-cotes-du-rhone'], ['Côtes du Rhône Villages Chusclan', 'region', 'fr-cotes-du-rhone-villages-chusclan'], ['Cotes du Rhone Villages Vaison-la-Romaine', 'region', 'fr-cotes-du-rhone-villages-vaison-la-romaine'],
  ["Romorantin", 'grape', 'romorantin'], ["Pineau d'Aunis", 'grape', 'pineau-d-aunis'], ["Pineau d’Aunis", 'grape', 'pineau-d-aunis'], ["Chenin Noir", 'grape', 'pineau-d-aunis'], ["Pinot Meunier", 'grape', 'pinot-meunier'], ["Meunier", 'grape', 'pinot-meunier'], ["Schwarzriesling", 'grape', 'pinot-meunier'], ["Auxerrois", 'grape', 'auxerrois'], ["Elbling", 'grape', 'elbling-weiss'], ["Huxelrebe", 'grape', 'huxelrebe'], ["Regner", 'grape', 'regner'], ["Phoenix", 'grape', 'phoenix'], ["Schönburger", 'grape', 'schoenburger'], ["Schoenburger", 'grape', 'schoenburger'], ["Schonburger", 'grape', 'schoenburger'],
  ['Chasselas', 'grape', 'chasselas-blanc'], ['Gutedel', 'grape', 'chasselas-blanc'], ['Petite Arvine', 'grape', 'arvine-petite'], ['Arvine', 'grape', 'arvine-petite'], ['Savagnin', 'grape', 'savagnin-blanc'], ['Poulsard', 'grape', 'poulsard-noir'], ['Ploussard', 'grape', 'poulsard-noir'], ['Trousseau', 'grape', 'trousseau-noir'], ['Bastardo', 'grape', 'trousseau-noir'], ['Merenzao', 'grape', 'trousseau-noir'], ['Mondeuse', 'grape', 'mondeuse-noire'], ['Altesse', 'grape', 'altesse'], ['Jacquère', 'grape', 'jacquere'], ['Jacquere', 'grape', 'jacquere'], ['Gringet', 'grape', 'gringet'], ['Gelber Muskateller', 'grape', 'muscat-a-petits-grains-blancs'],
  ['Utiel-Requena', 'region', 'es-utiel-requena'], ['Requena', 'region', 'es-utiel-requena'], ['Manchuela', 'region', 'es-manchuela'], ['Almansa', 'region', 'es-almansa'], ['La Mancha', 'region', 'es-la-mancha'], ['Marino', 'region', 'it-marino'],
  ['Somontano', 'region', 'es-somontano'], ['Barbastro', 'region', 'es-somontano'], ['Campo de Borja', 'region', 'es-campo-de-borja'], ['Jumilla', 'region', 'es-jumilla'], ['Yecla', 'region', 'es-yecla'], ['Bullas', 'region', 'es-bullas'],
  ['Orvieto', 'region', 'it-orvieto'], ['Orvieto Classico', 'region', 'it-orvieto'], ['Frascati', 'region', 'it-frascati'], ['Taurasi', 'region', 'it-taurasi'], ['Salice Salentino', 'region', 'it-salice-salentino'], ['Cannonau di Sardegna', 'region', 'it-cannonau-di-sardegna'],
  ['Roero', 'region', 'it-roero'], ['Roero Arneis', 'region', 'it-roero'], ['Valtellina', 'region', 'it-valtellina-superiore'], ['Sassella', 'region', 'it-valtellina-superiore'], ['Lugana', 'region', 'it-lugana'], ['Verdicchio dei Castelli di Jesi', 'region', 'it-verdicchio-dei-castelli-di-jesi'],
  ['Gigondas', 'region', 'fr-gigondas'], ['Vacqueyras', 'region', 'fr-vacqueyras'], ['Picpoul de Pinet', 'region', 'fr-picpoul-de-pinet'], ['Picpoul', 'region', 'fr-picpoul-de-pinet'], ['Minervois', 'region', 'fr-minervois'], ['Corbières', 'region', 'fr-corbieres'],
  ['Vouvray', 'region', 'fr-vouvray'], ['Pouilly-Fumé', 'region', 'fr-pouilly-fume'], ['Blanc Fumé', 'region', 'fr-pouilly-fume'], ['Crozes-Hermitage', 'region', 'fr-crozes-hermitage'], ['Crozes', 'region', 'fr-crozes-hermitage'], ['Saint-Joseph', 'region', 'fr-saint-joseph'], ['St Joseph', 'region', 'fr-saint-joseph'],
  ['Commandaria', 'region', 'cy-koumandaria'], ['Thracian Lowlands', 'region', 'bg-trakiyska-nizina'], ['Thracian Valley', 'region', 'bg-trakiyska-nizina'],
  ['Bairrada', 'region', 'pt-bairrada'], ['Lisboa', 'region', 'pt-lisboa'], ['Estremadura', 'region', 'pt-lisboa'], ['Alicante', 'region', 'es-alicante'], ['Fondillon', 'region', 'es-alicante'], ['Calatayud', 'region', 'es-calatayud'],
  ['Kremstal', 'region', 'at-kremstal'], ['Krems', 'region', 'at-kremstal'], ['Südsteiermark', 'region', 'at-sudsteiermark'], ['South Styria', 'region', 'at-sudsteiermark'], ['Mittelrhein', 'region', 'de-mittelrhein'], ['Middle Rhine', 'region', 'de-mittelrhein'],
  ['Hessische Bergstrasse', 'region', 'de-hessische-bergstrasse'], ['Heppenheim', 'region', 'de-hessische-bergstrasse'], ['Aloxe-Corton', 'region', 'fr-aloxe-corton'], ['Aloxe', 'region', 'fr-aloxe-corton'],
  ['Brda', 'region', 'si-goriska-brda'], ['Moravia', 'region', 'cz-morava'], ['Mikulov', 'region', 'cz-morava'], ['Znojmo', 'region', 'cz-znojmo'], ['Piccadilly Valley', 'region', 'au-piccadilly-valley'], ['La Livinière', 'region', 'fr-la-liviniere'], ['La Liviniere', 'region', 'fr-la-liviniere'], ['Small Carpathians', 'region', 'sk-malokarpatska'], ['Little Carpathians', 'region', 'sk-malokarpatska'],
  ['Valais', 'region', 'ch-valais-wallis'], ['Wallis', 'region', 'ch-valais-wallis'], ['Lavaux', 'region', 'ch-lavaux'], ['Luxembourg Moselle', 'region', 'lu-moselle-luxembourgeoise'], ['Moselle Luxembourgeoise', 'region', 'lu-moselle-luxembourgeoise'],
  ['McLaren Vale', 'region', 'au-mclaren-vale'], ['Yarra Valley', 'region', 'au-yarra-valley'], ['Yarra', 'region', 'au-yarra-valley'], ['Clare Valley', 'region', 'au-clare-valley'], ['Coonawarra', 'region', 'au-coonawarra'], ['Tasmania', 'region', 'au-tasmania'], ['Hawkes Bay', 'region', 'nz-hawke-s-bay'], ["Hawke's Bay", 'region', 'nz-hawke-s-bay'], ['Gimblett Gravels', 'region', 'nz-gimblett-gravels'], ['Gimblett', 'region', 'nz-gimblett-gravels'], ['Adelaide Hills', 'region', 'au-adelaide-hills'], ['Eden Valley', 'region', 'au-eden-valley'], ['High Eden', 'region', 'au-high-eden'], ['Mornington', 'region', 'au-mornington-peninsula'], ['Mornington Peninsula', 'region', 'au-mornington-peninsula'], ['Wairarapa', 'region', 'nz-wairarapa'], ['Robertson', 'region', 'za-robertson'], ['Elgin', 'region', 'za-elgin'], ['Elgin Valley', 'region', 'za-elgin'], ['Walker Bay', 'region', 'za-walker-bay'], ['Hermanus', 'region', 'za-walker-bay'], ['Hemel-en-Aarde', 'region', 'za-hemel-en-aarde-valley'], ['Hemel en Aarde', 'region', 'za-hemel-en-aarde-valley'], ['Hemel-en-Aarde Valley', 'region', 'za-hemel-en-aarde-valley'], ['Upper Hemel-en-Aarde', 'region', 'za-upper-hemel-en-aarde-valley'], ['Hemel-en-Aarde Ridge', 'region', 'za-hemel-en-aarde-ridge'], ['Castelli di Jesi', 'region', 'it-verdicchio-dei-castelli-di-jesi'], ['Castelli Jesi', 'region', 'it-verdicchio-dei-castelli-di-jesi'], ['Jesi', 'region', 'it-verdicchio-dei-castelli-di-jesi'], ['Verdicchio Castelli di Jesi', 'region', 'it-verdicchio-dei-castelli-di-jesi'], ['Castelli di Jesi Verdicchio Riserva', 'region', 'it-castelli-di-jesi-verdicchio-riserva'], ['Castelli Romani', 'region', 'it-castelli-romani'], ['Watervale', 'region', 'au-clare-valley'], ['Tamar Valley', 'region', 'au-tasmania'], ['Martinborough', 'region', 'nz-martinborough'], ['Paarl', 'region', 'za-paarl'], ['Constantia', 'region', 'za-constantia'],
  ['Pinot Blanc', 'grape', 'pinot-blanc'], ['Pinot Bianco', 'grape', 'pinot-blanc'], ['Weissburgunder', 'grape', 'pinot-blanc'], ['Müller-Thurgau', 'grape', 'mueller-thurgau-weiss'], ['Rivaner', 'grape', 'mueller-thurgau-weiss'],
  ['Portugieser', 'grape', 'portugieser-blau'], ['Blauer Portugieser', 'grape', 'portugieser-blau'], ['Trebbiano', 'grape', 'trebbiano-toscano'], ['Ugni Blanc', 'grape', 'trebbiano-toscano'], ['Muscat Ottonel', 'grape', 'muscat-ottonel'],
  ['Petit Verdot', 'grape', 'verdot-petit'], ['Grenache Blanc', 'grape', 'garnacha-blanca'], ['Garnacha Blanca', 'grape', 'garnacha-blanca'], ['Marsanne', 'grape', 'marsanne'], ['Roussanne', 'grape', 'roussanne'],
  ['Rueda', 'region', 'es-rueda'], ['Cava', 'region', 'es-cava'], ['Montsant', 'region', 'es-montsant'],
  ['Xarel·lo', 'grape', 'xarello'], ['Xarello', 'grape', 'xarello'], ['Macabeo', 'grape', 'viura'], ['Macabeu', 'grape', 'viura'], ['Viura', 'grape', 'viura'], ['Parellada', 'grape', 'parellada'],
  ['Valdeorras', 'region', 'es-valdeorras'], ['Txakoli', 'region', 'es-getariako-txakolina'], ['Txakolina', 'region', 'es-getariako-txakolina'], ['Chacolí', 'region', 'es-getariako-txakolina'], ['Conca de Barbera', 'region', 'es-conca-de-barbera'],
  ['Trepat', 'grape', 'trepat'], ['Hondarrabi Zuri', 'grape', 'courbu-blanc'], ['Ondarrabi Zuri', 'grape', 'courbu-blanc'], ['Caíño', 'grape', 'borracal'],
  ['Montefalco', 'region', 'it-montefalco'], ['Cerasuolo di Vittoria', 'region', 'it-cerasuolo-di-vittoria'], ['Gavi', 'region', 'it-gavi'],
  ['Sagrantino', 'grape', 'sagrantino'], ['Frappato', 'grape', 'frappato-di-vittoria'], ['Cortese', 'grape', 'cortese'],
  ['Kakheti', 'region', 'ge-kakheti-kakhuri'], ['Kartli', 'region', 'ge-atenuri'], ['Bekaa', 'region', 'lb-bekaa-valley'], ['Obaideh', 'region', 'lb-bekaa-valley'], ['Obeidi', 'region', 'lb-bekaa-valley'],
  ['Saperavi', 'grape', 'saperavi'], ['Rkatsiteli', 'grape', 'rkatsiteli'], ['Chinuri', 'grape', 'chinuri'],
  ['Tokaj', 'region', 'hu-tokaj'], ['Eger', 'region', 'hu-eger'], ['Villany', 'region', 'hu-villany'], ['Egri Bikaver', 'region', 'hu-eger'], ['Furmint', 'grape', 'furmint'], ['Harslevelu', 'grape', 'harslevelue'], ['Kadarka', 'grape', 'kadarka-kek'],
  ['Dealu Mare', 'region', 'ro-dealu-mare'], ['Cotnari', 'region', 'ro-cotnari'], ['Istria', 'region', 'hr-hrvatska-istra'], ['Feteasca Neagra', 'grape', 'feteasca-neagra'], ['Feteasca Alba', 'grape', 'feteasca-alba'], ['Malvazija', 'grape', 'malvasia-istriana'],
  ['Sussex', 'region', 'gb-sussex'], ['Kent', 'region', 'gb-kent'], ['Hampshire', 'region', 'gb-hampshire'], ['Bacchus', 'grape', 'bacchus-weiss'], ['Ortega', 'grape', 'ortega'], ['Siegerrebe', 'grape', 'siegerrebe'],
  ['Niagara Peninsula', 'region', 'ca-niagara-peninsula'], ['Prince Edward County', 'region', 'ca-prince-edward-county'], ['Annapolis Valley', 'region', 'ca-annapolis-valley'], ['Marechal Foch', 'grape', 'marechal-foch'], ['Baco Noir', 'grape', 'baco-noir'], ['Frontenac', 'grape', 'frontenac'],
  ['Yamanashi', 'region', 'jp-shan-li'], ['Nagano', 'region', 'jp-nagano-wine'], ['Hokkaido', 'region', 'jp-hokkaido'], ['Koshu', 'grape', 'koshu'], ['Muscat Bailey A', 'grape', 'muscat-bailey-a'], ['Kerner', 'grape', 'kerner'],
  ['Ningxia', 'region', 'cn-helanshan-dong-lu-pu-tao-jiu'], ['Xinjiang', 'region', 'cn-xinjiang'], ['Hebei', 'region', 'cn-shacheng-pu-tao-jiu'], ['Shacheng', 'region', 'cn-shacheng-pu-tao-jiu'], ['Shandong', 'region', 'cn-yantai-pu-tao-jiu'], ['Marselan', 'grape', 'marselan'], ['Petit Manseng', 'grape', 'manseng-petit-blanc'], ['Longyan', 'grape', 'longyan'],
  ['India', 'country', 'IN'], ['Anjou', 'region', 'fr-anjou'], ['Patagonia', 'region', 'ar-patagonia'], ['La Rioja', 'region', 'es-rioja'], ['Itata', 'region', 'cl-valle-del-itata'], ['Bio Bio', 'region', 'cl-valle-del-biobio'], ['Biobío', 'region', 'cl-valle-del-biobio'], ['Limari', 'region', 'cl-valle-del-limari'], ['Goethe', 'grape', 'goethe'], ['Tintorera', 'grape', 'alicante-henri-bouschet'], ['Garnacha Tintorera', 'grape', 'alicante-henri-bouschet'], ['Cereza', 'grape', 'cereza'], ['Serra Gaúcha', 'region', 'br-serra-gaucha'], ['Serra Gaucha', 'region', 'br-serra-gaucha'], ['Campanha Gaúcha', 'region', 'br-campanha-gaucha'], ['Elqui', 'region', 'cl-valle-del-elqui'], ['Ancellotta', 'grape', 'ancellotta'], ['Isabella', 'grape', 'isabella'], ['Isabel', 'grape', 'isabella'], ['Niagara', 'grape', 'niagara'], ['San Juan', 'region', 'ar-san-juan'], ['La Rioja Argentina', 'region', 'ar-la-rioja-argentina'], ['Criolla Grande', 'grape', 'criolla-grande-sanjuanina'], ['Pedro Giménez', 'grape', 'pedro-gimenez'], ['Moscatel Rosado', 'grape', 'moscatel-rosado'], ['Moscatel Rosada', 'grape', 'moscatel-rosado'], ['Chinon', 'region', 'fr-chinon'], ['Cahors', 'region', 'fr-cahors'], ['Grolleau', 'grape', 'grolleau-noir'], ['Tannat', 'grape', 'tannat'], ['Madiran', 'region', 'fr-madiran'], ['Languedoc', 'region', 'fr-languedoc'], ['Provence', 'region', 'fr-cotes-de-provence'], ['Pecorino', 'grape', 'pecorino'], ['Montepulciano', 'grape', 'montepulciano'], ['Umbria', 'region', 'it-umbria'], ['Abruzzo', 'region', 'it-abruzzo'], ['Puglia', 'region', 'it-puglia'], ['Apulia', 'region', 'it-puglia'], ['Negroamaro', 'grape', 'negro-amaro'], ['Susumaniello', 'grape', 'susumaniello'], ['Nero di Troia', 'grape', 'uva-di-troia'], ['Clairette Blanche', 'grape', 'clairette-blanche'], ['Clairette', 'grape', 'clairette-blanche'], ['Carignan', 'grape', 'carignan-noir'], ['Huanren', 'region', 'cn-huanren-bing-jiu'], ['Nashik', 'region', 'in-nashik'], ['Karnataka', 'region', 'in-karnataka'], ['Nandi Hills', 'region', 'in-karnataka'], ['Delaware', 'grape', 'delaware'], ['Beichun', 'grape', 'beichun'], ['Welschriesling', 'grape', 'welschriesling'], ['Graševina', 'grape', 'welschriesling'], ['Riesling', 'grape', 'riesling-weiss'],
  ['Fraser Valley', 'region', 'ca-fraser-valley'], ['Lake Erie North Shore', 'region', 'ca-lake-erie-north-shore'], ['Vancouver Island', 'region', 'ca-vancouver-island'], ['Marquette', 'grape', 'marquette'], ["L'Acadie Blanc", 'grape', 'l-acadie-blanc'], ['Solaris', 'grape', 'solaris'],
  ['Sauvignon', 'grape', 'sauvignon-blanc'],
  ['Sauvignon Blanc', 'grape', 'sauvignon-blanc'],
  ['Cabernet Sauvignon', 'grape', 'cabernet-sauvignon'],
  ['Chardonnay', 'grape', 'chardonnay-blanc'],
  ['Pinot Noir', 'grape', 'pinot-noir'],
  ['Riesling', 'grape', 'riesling-weiss'],
  ['Tempranillo', 'grape', 'tempranillo-tinto'],
  ['Syrah', 'grape', 'syrah'],
  ['Shiraz', 'grape', 'syrah'],
  ['Merlot', 'grape', 'merlot-noir'],
  ['Chenin Blanc', 'grape', 'chenin-blanc'],
  ['Garnacha', 'grape', 'garnacha-tinta'],
  ['Grenache', 'grape', 'garnacha-tinta'],
  ['Cabernet Franc', 'grape', 'cabernet-franc'],
  ['Cot', 'grape', 'cot'],
  ['Malbec', 'grape', 'cot'],
  ['Nebbiolo', 'grape', 'nebbiolo'],
  ['Spanna', 'grape', 'nebbiolo'],
  ['Sangiovese', 'grape', 'sangiovese'],
  ['Prugnolo Gentile', 'grape', 'sangiovese'],
  ['Barbera', 'grape', 'barbera-nera'],
  ['Monastrell', 'grape', 'monastrell'],
  ['Mourvèdre', 'grape', 'monastrell'],
  ['Palomino', 'grape', 'palomino-fino'],
  ['Mencía', 'grape', 'mencia'],
  ['Ribera del Duero', 'region', 'es-ribera-del-duero'],
  ['Priorat', 'region', 'es-priorat'],
  ['Jerez', 'region', 'es-jerez-xeres-sherry'],
  ['Sherry', 'region', 'es-jerez-xeres-sherry'],
  ['Rías Baixas', 'region', 'es-rias-baixas'],
  ['Rias Baixas', 'region', 'es-rias-baixas'],
  ['Bierzo', 'region', 'es-bierzo'],
  ['Penedès', 'region', 'es-penedes'],
  ['Penedes', 'region', 'es-penedes'],
  ['Albariño', 'grape', 'alvarinho'],
  ['Albarino', 'grape', 'alvarinho'],
  ['Alvarinho', 'grape', 'alvarinho'],
  ['Verdejo', 'grape', 'verdejo-blanco'],
  ['Godello', 'grape', 'godello'],
  ['Barbaresco', 'region', 'it-barbaresco'],
  ['Brunello', 'region', 'it-brunello-di-montalcino'],
  ['Brunello di Montalcino', 'region', 'it-brunello-di-montalcino'],
  ['Valpolicella', 'region', 'it-valpolicella'],
  ['Amarone', 'region', 'it-amarone-della-valpolicella'],
  ['Corvina', 'grape', 'corvina-veronese'],
  ['Aglianico', 'grape', 'aglianico'],
  ['Nero d’Avola', 'grape', 'calabrese'],
  ['Nero d\'Avola', 'grape', 'calabrese'],
  ['Calabrese', 'grape', 'calabrese'],
  ['Etna', 'region', 'it-etna'],
  ['Franciacorta', 'region', 'it-franciacorta'],
  ['Soave', 'region', 'it-soave'],
  ['Garganega', 'grape', 'garganega'],
  ['Glera', 'grape', 'glera'],
  ['Prosecco', 'region', 'it-prosecco'],
  ['Verdicchio', 'grape', 'verdicchio-bianco'],
  ['Chablis', 'region', 'fr-chablis'],
  ['Sancerre', 'region', 'fr-sancerre'],
  ['Alsace', 'region', 'fr-alsace'],
  ['Viognier', 'grape', 'viognier'],
  ['Sémillon', 'grape', 'semillon'],
  ['Semillon', 'grape', 'semillon'],
  ['Gamay', 'grape', 'gamay-noir'],
  ['Saint-Émilion', 'region', 'fr-saint-emilion'],
  ['Saint-Emilion', 'region', 'fr-saint-emilion'],
  ['Pomerol', 'region', 'fr-pomerol'],
  ['Châteauneuf-du-Pape', 'region', 'fr-chateauneuf-du-pape'],
  ['Pinot Gris', 'grape', 'pinot-gris'],
  ['Gewürztraminer', 'grape', 'gewuerztraminer'],
  ['Gewurztraminer', 'grape', 'gewuerztraminer'],
  ['Aligoté', 'grape', 'aligote'],
  ['Beaujolais', 'region', 'fr-beaujolais'], ['Côtes du Rhône', 'region', 'fr-cotes-du-rhone'], ['Muscadet', 'region', 'fr-muscadet'],
  ['Melon de Bourgogne', 'grape', 'melon'], ['Muscat Blanc à Petits Grains', 'grape', 'muscat-a-petits-grains-blancs'],
  ['Cinsault', 'grape', 'cinsaut'], ['Cinsaut', 'grape', 'cinsaut'],
  ['Yantai', 'region', 'cn-yantai-pu-tao-jiu'],
  ['Bourgogne', 'region', 'fr-bourgogne'],
  ['Burgundy', 'region', 'fr-bourgogne'],
  ['Pauillac', 'region', 'fr-pauillac'],
  ['Chianti', 'region', 'it-chianti'],
  ['Chianti Classico', 'region', 'it-chianti-classico'],
  ['Bordeaux', 'region', 'fr-bordeaux'],
  ['Rioja', 'region', 'es-rioja'],
  ['Barolo', 'region', 'it-barolo'],
  ['Barossa', 'region', 'au-barossa'],
  ['Barossa Valley', 'region', 'au-barossa-valley'],
  ['Stellenbosch', 'region', 'za-stellenbosch'],
  ['Okanagan Valley', 'region', 'ca-okanagan-valley'],
  ['Vale dos Vinhedos', 'region', 'br-vale-dos-vinhedos'],
  ['Champagne', 'region', 'fr-champagne'],
  ['Mosel', 'region', 'de-mosel'],
  ['Hermitage', 'region', 'fr-hermitage'],
  ['Napa', 'region', 'us-napa-valley'],
  ['Napa Valley', 'region', 'us-napa-valley'],
  // Batch 7 (Germany and Austria), with the local names and spellings without umlauts
  ['Rheingau', 'region', 'de-rheingau'],
  ['Pfalz', 'region', 'de-pfalz'],
  ['Nahe', 'region', 'de-nahe'],
  ['Silvaner', 'grape', 'silvaner-gruen'],
  ['Rieslaner', 'grape', 'rieslaner'],
  ['Scheurebe', 'grape', 'scheurebe'],
  ['Franken', 'region', 'de-franken'],
  ['Baden', 'region', 'de-baden'],
  ['Ahr', 'region', 'de-ahr'],
  ['Spätburgunder', 'grape', 'pinot-noir'],
  ['Spatburgunder', 'grape', 'pinot-noir'],
  ['Spaetburgunder', 'grape', 'pinot-noir'],
  ['Dornfelder', 'grape', 'dornfelder'],
  ['Wachau', 'region', 'at-wachau'],
  ['Kamptal', 'region', 'at-kamptal'],
  ['Burgenland', 'region', 'at-burgenland'],
  ['Grüner Veltliner', 'grape', 'veltliner-gruen'],
  ['Gruner Veltliner', 'grape', 'veltliner-gruen'],
  ['Gruener Veltliner', 'grape', 'veltliner-gruen'],
  ['Zweigelt', 'grape', 'zweigeltrebe-blau'],
  ['Blaufränkisch', 'grape', 'blaufraenkisch'],
  ['Blaufrankisch', 'grape', 'blaufraenkisch'],
  ['Trollinger', 'grape', 'schiava-grossa'],
  ['Douro', 'region', 'pt-douro'],
  ['Dão', 'region', 'pt-dao'],
  ['Dao', 'region', 'pt-dao'],
  ['Vinho Verde', 'region', 'pt-vinho-verde'],
  ['Touriga Nacional', 'grape', 'touriga-nacional'],
  ['Tinta Roriz', 'grape', 'tempranillo-tinto'],
  ['Aragonez', 'grape', 'tempranillo-tinto'],
  ['Loureiro', 'grape', 'loureiro-blanco'],
  ['Alentejo', 'region', 'pt-alentejo'],
  ['Madeira', 'region', 'pt-madeira'],
  ['Santorini', 'region', 'gr-santorini'],
  ['Baga', 'grape', 'baga'],
  ['Arinto', 'grape', 'arinto'],
  ['Assyrtiko', 'grape', 'assyrtiko'],
  ['Nemea', 'region', 'gr-nemea'],
  ['Naoussa', 'region', 'gr-naousa'],
  ['Naousa', 'region', 'gr-naousa'],
  ['Crete', 'region', 'gr-kriti'],
  ['Kriti', 'region', 'gr-kriti'],
  ['Agiorgitiko', 'grape', 'agiorgitiko'],
  ['Xinomavro', 'grape', 'xynomavro'],
  ['Xynomavro', 'grape', 'xynomavro'],
  ['Vidiano', 'grape', 'vidiano'],
  ['Sonoma', 'region', 'us-sonoma-valley'],
  ['Sonoma Valley', 'region', 'us-sonoma-valley'],
  ['Paso Robles', 'region', 'us-paso-robles'],
  ['Willamette', 'region', 'us-willamette-valley'],
  ['Willamette Valley', 'region', 'us-willamette-valley'],
  ['Zinfandel', 'grape', 'primitivo'],
  ['Primitivo', 'grape', 'primitivo'],
  ['Petite Sirah', 'grape', 'durif'],
  ['Vidal Blanc', 'grape', 'vidal-blanc'],
  ['Columbia Valley', 'region', 'us-columbia-valley'],
  ['Walla Walla', 'region', 'us-walla-walla-valley'],
  ['Walla Walla Valley', 'region', 'us-walla-walla-valley'],
  ['Finger Lakes', 'region', 'us-finger-lakes'],
  ['Cayuga White', 'grape', 'cayuga-white'],
  ['Traminette', 'grape', 'traminette'],
  ['Norton', 'grape', 'cynthiana'],
  ['Cynthiana', 'grape', 'cynthiana'],
  ['Texas Hill Country', 'region', 'us-texas-hill-country'],
  ['Texas', 'region', 'us-texas-hill-country'],
  ['Monticello', 'region', 'us-monticello'],
  ['Monticello Virginia', 'region', 'us-monticello'],
  ['Long Island', 'region', 'us-long-island'],
  ['Blanc du Bois', 'grape', 'blanc-du-bois'],
  ['Chambourcin', 'grape', 'chambourcin'],
  ['Seyval Blanc', 'grape', 'seyval-blanc'],
  ['Cayuga', 'grape', 'cayuga-white'],
  ['Cayuga White', 'grape', 'cayuga-white'],
  ['Cayuga Lake', 'region', 'us-cayuga-lake'],
  // Batch 10 (Southern Hemisphere)
  ['Maipo', 'region', 'cl-valle-del-maipo'],
  ['Maipo Valley', 'region', 'cl-valle-del-maipo'],
  ['Colchagua', 'region', 'cl-valle-de-colchagua'],
  ['Casablanca', 'region', 'cl-valle-de-casablanca'],
  ['Carmenere', 'grape', 'carmenere'],
  ['Pais', 'grape', 'listan-prieto'],
  ['País', 'grape', 'listan-prieto'],
  ['Torrontes', 'grape', 'torrontes-riojano'],
  ['Uco Valley', 'region', 'ar-valle-de-uco'],
  ['Uco', 'region', 'ar-valle-de-uco'],
  ['Salta', 'region', 'ar-salta'],
  ['Swartland', 'region', 'za-swartland'],
  ['Bonarda', 'grape', 'corbeau'],
  ['Bonarda Piemontese', 'grape', 'bonarda-piemontese'],
  ['Pinotage', 'grape', 'pinotage'],
  ['Muscat of Alexandria', 'grape', 'muscat-of-alexandria'],
  ['Shiraz', 'grape', 'syrah'],
  ['Hunter Valley', 'region', 'au-hunter-valley'],
  ['Margaret River', 'region', 'au-margaret-river'],
  ['Central Otago', 'region', 'nz-central-otago'],
  ['Otago', 'region', 'nz-central-otago'],
  ['Fiano', 'grape', 'fiano'],
  ['Vermentino', 'grape', 'vermentino'],
  ['Rolle', 'grape', 'vermentino'],
  ['Arneis', 'grape', 'arneis'],
  ["Dolcetto d'Asti", 'region', 'it-dolcetto-d-asti'],
  ['Dolcetto d’Asti', 'region', 'it-dolcetto-d-asti'],
  ["Dolcetto d'Alba", 'region', 'it-dolcetto-d-alba'],
];
for (const [q, k, id] of EXPECTED_SEARCH) {
  const top = Search.query(q, 5)[0];
  if (!top || top.k !== k || top.id !== id) {
    hits.push(`search "${q}": expected ${k}:${id} #1, got ${top ? `${top.k}:${top.id} (${top.t})` : 'none'}`);
  }
}

// 5a. The list for a full name is shown at once, before any related grapes load (else the half-typed name's list stays up)
{
  const src = fs.readFileSync(path.join(ROOT, 'app/main.js'), 'utf8'), fn = src.slice(src.indexOf('async function runSearch()'), src.indexOf('function showResults('));
  const first = fn.indexOf('showResults(asked, res)'), rel = fn.indexOf('await Search.withRelated');
  if (first < 0 || rel < 0 || first > rel) hits.push('search: the list waits for related grapes before it is shown');
}

// 5b. Every hand-checked region is #1 for its own name, typed with or without accents and hyphens ("Corbieres", 23 Dec 2026)
{
  const plain = t => t.normalize('NFKD').replace(/\p{M}/gu, ''), idx = JSON.parse(fs.readFileSync(path.join(ROOT, 'data/web/search.json'), 'utf8'));
  const title = new Map(idx.filter(x => x.k === 'region').map(x => [x.id, x.t]));
  const countryNames = new Set(idx.filter(x => x.k === 'country').map(x => plain(x.t).toLowerCase()));
  for (const f of fs.readdirSync(path.join(ROOT, 'data/curated'))) {
    const id = f.replace(/\.json$/, ''), t = title.get(id);
    if (!t) continue;
    const isCountryName = countryNames.has(plain(t).toLowerCase());
    for (const q of new Set([t, plain(t), plain(t).replace(/-/g, ' ').toLowerCase()])) {
      const res = await Search.withRelated(Search.query(q));
      const top = isCountryName && res[0]?.k === 'country' ? res[1] : res[0];
      if (!top || top.k !== 'region' || (top.id !== id && plain(top.t) !== plain(t))) hits.push(`search "${q}": expected region:${id} #${isCountryName ? 2 : 1}, got ${top ? `${top.k}:${top.id}` : 'none'}`);
    }
  }
}

// 6. Map centre = origin / main planting across ALL grapes
const plantedMap = JSON.parse(fs.readFileSync(path.join(ROOT, 'data/web/planted.json'), 'utf8'));
const EXPECTED_ORIGIN = [
  ['tempranillo-tinto', 'ES'], ['riesling-weiss', 'DE'], ['sauvignon-blanc', 'FR'],
  ['cabernet-sauvignon', 'FR'], ['chardonnay-blanc', 'FR'], ['pinot-noir', 'FR'],
  ['nebbiolo', 'IT'], ['sangiovese', 'IT'], ['barbera-nera', 'IT'], ['syrah', 'FR'], ['cot', 'FR'],
  ['merlot-noir', 'FR'], ['chenin-blanc', 'FR'], ['garnacha-tinta', 'ES'], ['cabernet-franc', 'FR'],
  ['monastrell', 'ES'], ['palomino-fino', 'ES'], ['mencia', 'ES'],
  ['alvarinho', 'PT'], ['verdejo-blanco', 'ES'], ['godello', 'ES'],
  ['corvina-veronese', 'IT'], ['aglianico', 'IT'], ['calabrese', 'IT'],
  ['garganega', 'IT'], ['glera', 'IT'], ['verdicchio-bianco', 'IT'],
  ['viognier', 'FR'], ['semillon', 'FR'], ['gamay-noir', 'FR'],
  ['pinot-gris', 'FR'], ['gewuerztraminer', 'DE'], ['aligote', 'FR'],
  ['melon', 'FR'], ['muscat-a-petits-grains-blancs', 'GR'], ['cinsaut', 'FR'],
];
for (const [gid, iso] of EXPECTED_ORIGIN) {
  const gObj = JSON.parse(fs.readFileSync(path.join(ROOT, `data/grapes/${gid}.json`), 'utf8'));
  const got = Panel.grapeMapOrigin(gObj, countriesList, regionsList, plantedMap);
  if (got?.iso !== iso) hits.push(`grapeMapOrigin(${gid}): expected ${iso}, got ${JSON.stringify(got)}`);
}
for (const gid of ['tempranillo-tinto', 'merlot-noir', 'syrah', 'chenin-blanc', 'garnacha-tinta', 'cabernet-franc', 'cot', 'sangiovese', 'nebbiolo', 'barbera-nera']) {
  const gObj = JSON.parse(fs.readFileSync(path.join(ROOT, `data/grapes/${gid}.json`), 'utf8'));
  const box = Panel.grapeMapBox(gObj, countriesList, regionsList, plantedMap);
  if (!box?.bbox) hits.push(`grapeMapBox(${gid}): expected non-null bbox`);
  else if (gid === 'tempranillo-tinto' || gid === 'garnacha-tinta') {
    const cx = (box.bbox[0] + box.bbox[2]) / 2, cy = (box.bbox[1] + box.bbox[3]) / 2;
    const span = Math.max(box.bbox[2] - box.bbox[0], box.bbox[3] - box.bbox[1]);
    if (box.iso !== 'ES' || cx < -7 || cx > 1 || cy < 37 || cy > 43 || span > 14) {
      hits.push(`grapeMapBox(${gid}): expected mainland Spain bbox, got ${JSON.stringify(box)}`);
    }
  }
}
const coveredByName = new Map(countriesList.map(c => [c.name.toLowerCase(), c.iso]));
const aliasIso = { 'united states of america': 'US', 'united states': 'US', usa: 'US', dalmatien: 'HR', 'slovenia/croatia': 'SI', 'great britain': 'GB' };
const geoCountries = new Set(regionsList.filter(r => r.xy).map(r => r.c));
for (const f of fs.readdirSync(path.join(ROOT, 'data/grapes')).sort()) {
  if (!f.endsWith('.json') || f === 'index.json') continue;
  const gObj = JSON.parse(fs.readFileSync(path.join(ROOT, 'data/grapes', f), 'utf8'));
  for (const par of (gObj.origin?.parents || [])) {
    if (/see below|bibliography to pedigree/i.test(String(par))) hits.push(`data/grapes/${f}: VIVC bibliography text leaked into origin.parents: "${par}"`);
  }
  const got = Panel.grapeMapOrigin(gObj, countriesList, regionsList, plantedMap);
  if (got?.iso === 'IL') hits.push(`grapeMapOrigin(${gObj.id}): IL must never be returned`);
  const raw = String(gObj.origin?.country || '').trim().toLowerCase();
  const expIso = coveredByName.get(raw) || aliasIso[raw] || null;
  if (expIso && expIso !== 'IL' && geoCountries.has(expIso) && got?.iso !== expIso) {
    hits.push(`grapeMapOrigin(${gObj.id}): origin ${raw} -> expected ${expIso}, got ${JSON.stringify(got)}`);
  }
}
const mainJs = fs.readFileSync(path.join(ROOT, 'app/main.js'), 'utf8');
if (!mainJs.includes('grapeMapBox')) hits.push('app/main.js: grape route must call grapeMapBox');

// 7. Vitaceae Observatory commune maps gate (Expert-only, CC BY 4.0, <=3 pilot embeds, canonical URLs, no prices)
const vitDoc = JSON.parse(fs.readFileSync(path.join(ROOT, 'data/web/vitaceae.json'), 'utf8'));
const vitPilots = Object.entries(vitDoc.regions || {}).filter(([, v]) => v.pilot);
if (vitPilots.length > 3) hits.push(`data/web/vitaceae.json: expected <=3 pilot embeds, got ${vitPilots.length}`);
const vitRaw = JSON.stringify(vitDoc);
if (/vitaceae\.fr\/(?:communes|cartes|atlas)\//i.test(vitRaw)) hits.push('data/web/vitaceae.json: legacy non-canonical Vitaceae URL found');
const vitSlug = s => String(s || '').normalize('NFKD').replace(/\p{M}/gu, '').toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');
const VIT_CONCAT_RE = /vitaceae\.fr\/en\/observatory\/atlas\/(?:burgundy|champagne)\/(?:gevreychambertin|vosneromanee|pulignymontrachet|aloxecorton|auxeyduresses|chambollemusigny|chassagnemontrachet|choreylesbeaune|moreysaintdenis|nuitssaintgeorges|pernandvergelesses|saintaubin|saintromain|savignylesbeaune|lemesnilsuroger|lesriceys)\b/i;
if (VIT_CONCAT_RE.test(vitRaw)) hits.push('data/web/vitaceae.json: hyphen-stripped/concatenated Vitaceae commune slug found');
for (const [rid, entry] of Object.entries(vitDoc.regions || {})) {
  if (!regById.has(rid)) hits.push(`data/web/vitaceae.json: unknown region id "${rid}"`);
  if (!/^https:\/\/vitaceae\.fr\/en\/observatory\/atlas\//.test(entry.url || '')) hits.push(`data/web/vitaceae.json › ${rid}: invalid atlas url "${entry.url}"`);
  const em = (entry.url || '').match(/^https:\/\/vitaceae\.fr\/en\/observatory\/atlas\/(burgundy|champagne)\/(?:([a-z0-9-]+)\/)?$/);
  if (!em) hits.push(`data/web/vitaceae.json › ${rid}: non-canonical atlas url "${entry.url}"`);
  else if (em[2]) {
    const expected = vitSlug((entry.label || '').replace(/\s+commune maps$/i, ''));
    if (em[2] !== expected) hits.push(`data/web/vitaceae.json › ${rid}: commune slug "${em[2]}" does not match expected hyphenated slug "${expected}"`);
  }
  for (const c of (entry.communes || [])) {
    if (!/^https:\/\/vitaceae\.fr\/en\/observatory\/atlas\//.test(c.url || '')) hits.push(`data/web/vitaceae.json › ${rid}.communes: invalid url "${c.url}"`);
    const cm = (c.url || '').match(/^https:\/\/vitaceae\.fr\/en\/observatory\/atlas\/(burgundy|champagne)\/([a-z0-9-]+)\/$/);
    const expected = vitSlug(c.name);
    if (!cm || cm[2] !== expected) hits.push(`data/web/vitaceae.json › ${rid}.communes (${c.name}): slug "${cm?.[2] || ''}" does not match expected hyphenated slug "${expected}"`);
  }
  if (entry.pilot) {
    if (!/^https:\/\/vitaceae\.fr\/en\/observatory\/atlas\//.test(entry.pilot.url || '')) hits.push(`data/web/vitaceae.json › ${rid}.pilot.url: invalid url "${entry.pilot.url}"`);
    const pm = (entry.pilot.url || '').match(/^https:\/\/vitaceae\.fr\/en\/observatory\/atlas\/(burgundy|champagne)\/([a-z0-9-]+)\/$/);
    const expected = vitSlug(entry.pilot.commune);
    if (!pm || pm[2] !== expected) hits.push(`data/web/vitaceae.json › ${rid}.pilot.url: slug "${pm?.[2] || ''}" does not match expected hyphenated slug "${expected}"`);
    if (!/^https:\/\/vitaceae\.fr\/wp-content\/uploads\//.test(entry.pilot.img || '')) hits.push(`data/web/vitaceae.json › ${rid}.pilot.img: invalid img url "${entry.pilot.img}"`);
  }
}
for (const rid of ['fr-champagne', 'fr-bourgogne', 'fr-gevrey-chambertin', 'fr-vosne-romanee', 'fr-meursault', 'fr-puligny-montrachet', 'fr-chablis']) {
  const html = await Panel.regionSheet(rid, null);
  const exp = stripClass(html, 'beginner-only');
  const beg = stripClass(html, 'expert-only');
  for (const req of ['<h2>Commune maps (Vitaceae)</h2>', 'covering lieux-dits, relief, hillside profile, geology and natural areas', 'Maps © ', 'Vitaceae Observatory', 'CC BY 4.0', 'https://creativecommons.org/licenses/by/4.0/']) {
    if (!exp.includes(req)) hits.push(`vitaceae:${rid} (expert): missing "${req}"`);
  }
  if (/vitaceae\.fr\/(?:communes|cartes|atlas)\//i.test(html)) hits.push(`vitaceae:${rid}: legacy non-canonical URL in rendered HTML`);
  if (VIT_CONCAT_RE.test(html)) hits.push(`vitaceae:${rid}: hyphen-stripped/concatenated Vitaceae commune slug in rendered HTML`);
  if (beg.includes('<h2>Commune maps (Vitaceae)</h2>')) hits.push(`vitaceae:${rid} (beginner): heading leaked into Beginner`);
  if (/<img[^>]+vitaceae\.fr/i.test(beg)) hits.push(`vitaceae:${rid} (beginner): map image leaked into Beginner`);
}

// 8. v75 send-back regression checks (Sangiovese parents & Bourgogne Expert grape roles)
const sangHtml = await Panel.grapeSheet('sangiovese');
if (/see below:\s*bibliography/i.test(sangHtml)) hits.push('grape:sangiovese: VIVC bibliography text leaked into rendered HTML');
const bgnHtml = stripClass(await Panel.regionSheet('fr-bourgogne', null), 'beginner-only');
for (const badFrag of ['Pinot gris G et', 'Le cépage césar', 'Pour le seul département', 'Pour les seuls vins issus']) {
  if (bgnHtml.includes(badFrag)) hits.push(`region:fr-bourgogne (expert): raw French grape-role fragment "${badFrag}"`);
}

// 9. ta-v10-78 Growing season & Expert-only 3D study gating checks across pilot regions
const BBCH_NAMES = ['Bud development', 'Leaf development', 'Inflorescence emergence', 'Flowering', 'Fruit development', 'Ripening', 'Senescence'];
for (const rid of ['fr-bordeaux', 'de-mosel', 'ar-mendoza', 'za-stellenbosch', 'nz-marlborough']) {
  const rm = regById.get(rid);
  if (!rm) continue;
  const metaPath = rm.tile ? path.join(ROOT, `data/web/tiles/${rm.tile}/meta.json`) : null;
  const meta = metaPath && fs.existsSync(metaPath) ? JSON.parse(fs.readFileSync(metaPath, 'utf8')) : null;
  const html = await Panel.regionSheet(rid, meta);
  const beg = stripClass(html, 'expert-only');
  const exp = stripClass(html, 'beginner-only');
  if (!beg.includes('<h2>Growing season</h2>')) hits.push(`season:${rid} (beginner): missing Growing season heading`);
  if (/\bBBCH\b/i.test(beg)) hits.push(`season:${rid} (beginner): BBCH code leaked into Beginner`);
  if (/data-open-study|>3D study</i.test(beg)) hits.push(`season:${rid} (beginner): 3D study button leaked into Beginner`);
  if (!exp.includes('<h2>Growing season</h2>')) hits.push(`season:${rid} (expert): missing Growing season heading`);
  if (!exp.includes('data-open-study') || !exp.includes('>3D study<')) hits.push(`season:${rid} (expert): missing "3D study" button`);
  for (const name of BBCH_NAMES) if (!exp.includes(name)) hits.push(`season:${rid} (expert): missing BBCH stage "${name}"`);
  if (!exp.includes('Lorenz et al. (1995)')) hits.push(`season:${rid} (expert): missing BBCH citation`);
}

// 10. ta-v10-81 Garble Gate, negative garble self-test, and Batch 4 send-back checks
for (const bad of ['TECHNICAL FUNCH', 'BlancosWhite', 'DoTejo', '“”']) {
  if (!checkGarble(bad)) hits.push(`garble-gate self-test FAILED to catch "${bad}"`);
}
const b4Files = [
  'data/regions/es-ribera-del-duero.json', 'data/regions/es-priorat.json', 'data/regions/es-jerez-xeres-sherry.json',
  'data/regions/es-rias-baixas.json', 'data/regions/es-bierzo.json', 'data/regions/es-penedes.json',
  'data/grapes/monastrell.json', 'data/grapes/palomino-fino.json', 'data/grapes/mencia.json',
  'data/grapes/alvarinho.json', 'data/grapes/verdejo-blanco.json', 'data/grapes/godello.json',
  'data/web/grape_guides.json', 'data/web/search.json', 'data/web/grape_images/p.json',
];
const ptTejo = JSON.parse(fs.readFileSync(path.join(ROOT, 'data/regions/pt-dotejo.json'), 'utf8'));
if (ptTejo.name?.local !== 'DO Tejo') hits.push(`pt-dotejo.json: name.local expected "DO Tejo", got "${ptTejo.name?.local}"`);
for (const rel of b4Files) {
  const txt = fs.readFileSync(path.join(ROOT, rel), 'utf8');
  const m = checkGarble(txt);
  if (m) hits.push(`${rel}: garbled MT/concatenated text found: "${m[0]}"`);
}
const b4Regions = ['es-ribera-del-duero', 'es-priorat', 'es-jerez-xeres-sherry', 'es-rias-baixas', 'es-bierzo', 'es-penedes'];
for (const rid of b4Regions) {
  const html = await Panel.regionSheet(rid, null);
  const beg = stripClass(html, 'expert-only');
  const exp = stripClass(html, 'beginner-only');
  if (!beg.includes('<h2>Food pairings</h2>')) hits.push(`b4:${rid} (beginner): missing <h2>Food pairings</h2>`);
  if (rid === 'es-priorat') {
    if (!/llicorella/i.test(beg)) hits.push('b4:es-priorat (beginner): missing llicorella');
    if (!/llicorella/i.test(exp)) hits.push('b4:es-priorat (expert): missing llicorella');
  }
}
const b4Grapes = ['monastrell', 'palomino-fino', 'mencia', 'alvarinho', 'verdejo-blanco', 'godello'];
for (const gid of b4Grapes) {
  const html = await Panel.grapeSheet(gid);
  const beg = stripClass(html, 'expert-only');
  const exp = stripClass(html, 'beginner-only');
  if (gid === 'monastrell' && !/<h1[^>]*>[^<]*Monastrell/i.test(html)) hits.push('b4:monastrell: heading must include Monastrell');
  if ((gid === 'mencia' || gid === 'godello') && !/<h2>Serving<\/h2>/i.test(beg)) hits.push(`b4:${gid} (beginner): missing <h2>Serving</h2>`);
  if (gid === 'godello' && !/<h2>Food pairings<\/h2>/i.test(beg)) hits.push('b4:godello (beginner): missing <h2>Food pairings</h2>');
  if (!/<dt>Parents \(DNA\)<\/dt>/i.test(exp)) hits.push(`b4:${gid} (expert): missing Parents (DNA) row`);
}
const searchDoc = JSON.parse(fs.readFileSync(path.join(ROOT, 'data/web/search.json'), 'utf8'));
const monS = searchDoc.find(x => x.k === 'grape' && x.id === 'monastrell');
if (!monS || !/Monastrell/i.test(monS.t)) hits.push('search.json: monastrell title missing Monastrell');
const albS = searchDoc.find(x => x.k === 'grape' && x.id === 'alvarinho');
if (!albS || !/Spain/i.test(albS.s) || !/Portugal/i.test(albS.s)) hits.push('search.json: alvarinho subtitle must mention Spain & Portugal');
const tejS = searchDoc.find(x => x.k === 'region' && x.id === 'pt-dotejo');
if (!tejS || tejS.t !== 'DO Tejo') hits.push(`search.json: pt-dotejo title expected "DO Tejo", got "${tejS?.t}"`);

// 11. ta-v10-82 Batch 5 (Italy): clean English official texts, complete pages, honest gaps, no prices
for (const bad of ['separate appellations, do not merge.', 'despite the shared element; do not merge or nest', 'Grand Cru AOP (do not confuse with Bergheim DGC)', '(cahier II; 7/7 mapped)', '(cahier II; 5/5 identity match)',
  '7 of 9 official DGCs mapped here', 'Later amendments not proven absent in 2026-12-28 searches', 'Visan pending region creation', 'separate AOC Blaye (fr-blaye).'])
  if (!NOTES.some(re => re.test(bad))) hits.push(`builders' notes self-test FAILED to catch "${bad}"`);
for (const ok of ['The two streams merge below the village.', 'Growers do not blend the two.', 'Do not confuse it with the grape Montepulciano.', "About 77% of this area's mapped boundary lies inside it.", 'grown on precisely mapped plots',
  'ceilings 60/60/70', 'granted the registration (05/05/2020)', 'an even match for lamb', 'opens on some days (di-wo-nu-so-jo)', 'grown in the south-east (sub-region)', 'the zone (ny-89)', 'the application is pending'])
  for (const re of NOTES) if (re.test(ok)) hits.push(`builders' notes self-test: false alarm ${re} on "${ok}"`);
const PRICE_SELFTEST = ['€ 12', '15 EUR', 'priced at the top', 'a price range'];
for (const bad of PRICE_SELFTEST) if (!PRICE_TEXT.test(bad) && !CURRENCY_RANGE.test(bad)) hits.push(`price-gate self-test FAILED to catch "${bad}"`);
for (const ok of ['12–14 °C', '45–95 %', 'prized locally']) if (PRICE_TEXT.test(ok) || CURRENCY_RANGE.test(ok)) hits.push(`price-gate self-test: false alarm on "${ok}"`);
// words the offline translator left behind in these texts
const IT_GARBLE_RE = /philhexera|rade to the ground|acom?etric title|Marnous|sandy marne|straterellate|Terziaria|\bOdore\b|\bSapid taste|milleesimato|shady reflections|climate here is tropical|breeding systems|in prov\. of|Question of a new modification|Data di creazione|extract not reduc/i;
for (const bad of ['the philhexera rade', 'sandy marne', 'Odore: intense', 'The climate here is tropical']) if (!IT_GARBLE_RE.test(bad)) hits.push(`Italian garble self-test FAILED to catch "${bad}"`);
const b5Regions = ['it-barbaresco', 'it-brunello-di-montalcino', 'it-valpolicella', 'it-etna', 'it-franciacorta', 'it-soave'];
const b5Grapes = ['corvina-veronese', 'aglianico', 'calabrese', 'garganega', 'glera', 'verdicchio-bianco'];
for (const rid of b5Regions) {
  const rec = JSON.parse(fs.readFileSync(path.join(ROOT, `data/regions/${rid}.json`), 'utf8'));
  for (const [k, t] of Object.entries(rec.official_texts || {})) {
    if (t.translated_by !== 'editorial') hits.push(`b5:${rid}: official_texts.${k} is still raw machine translation`);
    const m = t.text.match(IT_GARBLE_RE) || checkGarble(t.text);
    if (m) hits.push(`b5:${rid}: garbled text in official_texts.${k}: "${m[0]}"`);
  }
  if (!rec.classification?.year_created?.value || !rec.history?.sources?.length) hits.push(`b5:${rid}: founding year or sourced history missing`);
  const html = await Panel.regionSheet(rid, null);
  const beg = stripClass(html, 'expert-only'), exp = stripClass(html, 'beginner-only');
  for (const h of ['Taste', 'Serving', 'Food pairings', 'Story and history']) for (const [m, v] of [['beginner', beg], ['expert', exp]]) if (!v.includes(`<h2>${h}</h2>`)) hits.push(`b5:${rid} (${m}): missing <h2>${h}</h2>`);
  if (!exp.includes('<h2>Pronunciation</h2>')) hits.push(`b5:${rid} (expert): missing Pronunciation`);
  if (rid === 'it-valpolicella') for (const [m, v] of [['beginner', beg], ['expert', exp]]) if (!/appassimento/.test(v)) hits.push(`b5:${rid} (${m}): appassimento not named`);
  if (rid === 'it-franciacorta') for (const [m, v] of [['beginner', beg], ['expert', exp]]) if (!/traditional.method/i.test(v)) hits.push(`b5:${rid} (${m}): traditional method not named`);
  if (/\bDOCG rules|Minimum density|Maximum yield/i.test(beg)) hits.push(`b5:${rid} (beginner): legal detail leaked into Beginner`);
  if (/“\s*”/.test(html)) hits.push(`b5:${rid}: empty pronunciation quotes`);
}
for (const gid of b5Grapes) {
  const html = await Panel.grapeSheet(gid);
  const beg = stripClass(html, 'expert-only'), exp = stripClass(html, 'beginner-only');
  for (const h of ['Taste', 'Serving', 'Food pairings', 'Story and history']) if (!beg.includes(`<h2>${h}</h2>`)) hits.push(`b5:${gid} (beginner): missing <h2>${h}</h2>`);
  if (!exp.includes('<h2>Pronunciation</h2>')) hits.push(`b5:${gid} (expert): missing Pronunciation`);
  if (gid !== 'glera' && !beg.includes('<h2>Pronunciation</h2>')) hits.push(`b5:${gid} (beginner): missing Pronunciation row`);
  if (gid === 'corvina-veronese' && !/<h2>Pronunciation<\/h2>[\s\S]{0,200}kor-VEE-nah/.test(beg)) hits.push(`b5:${gid} (beginner): sourced pronunciation not shown`);
  if (gid === 'glera' && !/<h2>Pronunciation<\/h2>[\s\S]{0,60}Not available:/.test(exp)) hits.push(`b5:${gid} (expert): pronunciation gap not stated`);
  if (!/<dt>Parents \(DNA\)<\/dt><dd[^>]*>[^<]{4,}/i.test(exp)) hits.push(`b5:${gid} (expert): missing Parents (DNA) row`);
  if (/“\s*”/.test(html)) hits.push(`b5:${gid}: empty pronunciation quotes`);
}

// 12. Batch 6 (France): clean English official texts, complete pages, honest gaps, at most 3 grapes for Beginner
// words the offline translator left behind in the French texts
const FR_GARBLE_RE = /\bquiet,? (?:and |dry |white |red |ros[eé] )*wines?\b|\bquiet, (?:white|red)|peaks peak|\bMarnous\b|\bmarnous\b|impermeable marne|\bressault\b|comma oysters|controlled designation of origin|fermentable sugar content \(glucose \+|milliequivalents per litre, or|Detailed information on the geographical area|Description of (?:the )?(?:natural|human) factors|\b(?:janvier|février|mars|avril|juin|juillet|août|septembre|octobre|novembre|décembre) \d{4}/;
for (const bad of ['The wines are quiet, white, red', 'hills whose peaks peak between', 'small comma oysters', 'by decree of 14 novembre 1936']) if (!FR_GARBLE_RE.test(bad)) hits.push(`French garble self-test FAILED to catch "${bad}"`);
for (const ok of ['still, dry white wines', 'decree of 14 November 1936']) if (FR_GARBLE_RE.test(ok)) hits.push(`French garble self-test: false alarm on "${ok}"`);
const b6Regions = ['fr-chablis', 'fr-sancerre', 'fr-alsace', 'fr-saint-emilion', 'fr-pomerol', 'fr-chateauneuf-du-pape', 'fr-beaujolais', 'fr-cotes-du-rhone', 'fr-muscadet'];
const b6Grapes = ['viognier', 'semillon', 'gamay-noir', 'pinot-gris', 'gewuerztraminer', 'aligote', 'melon', 'muscat-a-petits-grains-blancs', 'cinsaut'];
const FOUR = ['Taste', 'Serving', 'Food pairings', 'Story and history'];
for (const rid of b6Regions) {
  const rec = JSON.parse(fs.readFileSync(path.join(ROOT, `data/regions/${rid}.json`), 'utf8'));
  const cur = JSON.parse(fs.readFileSync(path.join(ROOT, `data/curated/${rid}.json`), 'utf8'));
  for (const [k, t] of Object.entries(rec.official_texts || {})) {
    if (t.translated_by !== 'editorial') hits.push(`b6:${rid}: official_texts.${k} is still raw machine translation`);
    const m = t.text.match(FR_GARBLE_RE) || checkGarble(t.text);
    if (m) hits.push(`b6:${rid}: garbled text in official_texts.${k}: "${m[0]}"`);
  }
  const yr = rec.classification?.year_created;
  if (!yr?.value || !rec.history?.sources?.length) hits.push(`b6:${rid}: founding year or sourced history missing`);
  const noTexts = JSON.stringify({ ...rec, official_texts: null }).match(FR_GARBLE_RE);
  if (noTexts) hits.push(`b6:${rid}: French left in the record: "${noTexts[0]}"`);
  if (cur.grape.split(',').length > 3) hits.push(`b6:${rid}: more than 3 main grapes for Beginner`);
  if (cur.checked !== '2026-12-22') hits.push(`b6:${rid}: curated page not re-checked`);
  const html = await Panel.regionSheet(rid, null);
  const beg = stripClass(html, 'expert-only'), exp = stripClass(html, 'beginner-only');
  for (const h of [...FOUR, 'Pronunciation']) for (const [m, v] of [['beginner', beg], ['expert', exp]]) if (!v.includes(`<h2>${h}</h2>`)) hits.push(`b6:${rid} (${m}): missing <h2>${h}</h2>`);
  if (/Minimum density|Maximum yield|Permitted grapes/i.test(beg)) hits.push(`b6:${rid} (beginner): legal detail leaked into Beginner`);
  if (/data-open-study/i.test(beg)) hits.push(`b6:${rid} (beginner): 3D study leaked into Beginner`);
  if (/“\s*”/.test(html)) hits.push(`b6:${rid}: empty pronunciation quotes`);
}
for (const gid of b6Grapes) {
  const html = await Panel.grapeSheet(gid);
  const beg = stripClass(html, 'expert-only'), exp = stripClass(html, 'beginner-only');
  for (const h of [...FOUR, 'Pronunciation']) for (const [m, v] of [['beginner', beg], ['expert', exp]]) if (!v.includes(`<h2>${h}</h2>`)) hits.push(`b6:${gid} (${m}): missing <h2>${h}</h2>`);
  if (!/<dt>Parents \(DNA\)<\/dt><dd[^>]*>[^<]{4,}/i.test(exp)) hits.push(`b6:${gid} (expert): missing Parents (DNA) row`);
  if (/“\s*”/.test(html)) hits.push(`b6:${gid}: empty pronunciation quotes`);
}

// 13. Muscadet's own-name areas follow the specifications of November 2025
const MU25 = { 'fr-muscadet-sevre-et-maine': 1936, 'fr-muscadet-coteaux-de-la-loire': 1936, 'fr-muscadet-cotes-de-grandlieu': 1994,
  'fr-muscadet-sevre-et-maine-clisson': null, 'fr-muscadet-sevre-et-maine-gorges': null, 'fr-muscadet-sevre-et-maine-le-pallet': null };
for (const [rid, year] of Object.entries(MU25)) {
  const rec = JSON.parse(fs.readFileSync(path.join(ROOT, `data/regions/${rid}.json`), 'utf8')), ru = rec.styles?.rules || {};
  if (rec.classification.spec_version?.year !== 2025 || ru.min_planting_density_vines_ha !== 5000 || ru.irrigation !== 'prohibited') hits.push(`mu:${rid}: not on the 2025 rules`);
  if (ru.max_yield_hl_ha !== (year ? 66 : 50)) hits.push(`mu:${rid}: maximum yield ${ru.max_yield_hl_ha}`);
  if ((rec.classification.year_created?.value ?? null) !== year) hits.push(`mu:${rid}: founding year ${rec.classification.year_created?.value}`);
  for (const [k, t] of Object.entries(rec.official_texts || {})) {
    if (t.translated_by !== 'editorial') hits.push(`mu:${rid}: official_texts.${k} is raw machine translation`);
    const m = t.text.match(FR_GARBLE_RE) || checkGarble(t.text);
    if (m) hits.push(`mu:${rid}: garbled text in official_texts.${k}: "${m[0]}"`);
  }
  const html = await Panel.regionSheet(rid, null), beg = stripClass(html, 'expert-only'), exp = stripClass(html, 'beginner-only');
  if (/6,?500 vines|30 November|1 November of the 2nd|1 April of the 2nd|n° 2011-/.test(html)) hits.push(`mu:${rid}: a rule from the 2011 specification is still shown`);
  if (/Minimum density|hl\/ha|Permitted grapes|potential alcohol/i.test(beg)) hits.push(`mu:${rid} (beginner): legal detail leaked into Beginner`);
  for (const h of ['Taste', 'Serving', 'Story and history']) for (const [m, v] of [['beginner', beg], ['expert', exp]]) if (!v.includes(`<h2>${h}</h2>`)) hits.push(`mu:${rid} (${m}): missing <h2>${h}</h2>`);
}

// 14. Italy: the consortia note (decree of 17 November 2026, Gazette of 3 December 2026) is there for Expert only
{
  const html = await Panel.countrySheet('IT'), beg = stripClass(html, 'expert-only'), exp = stripClass(html, 'beginner-only');
  if (!/17 November 2026[\s\S]*no\. 282 of 3 December 2026[\s\S]*domain names/.test(exp)) hits.push('country:IT (expert): consortia note missing');
  if (/consorti|consorzi/i.test(beg)) hits.push('country:IT (beginner): consortia note leaked into Beginner');
  if (/consorzi di tutela/i.test(await Panel.countrySheet('FR'))) hits.push('country:FR: Italian consortia note shown');
}

// 15. Every stored "If you like this" pick of a grape guide is shown, to both readers
const tryOf = v => (v.match(/<h2>If you like this<\/h2>([\s\S]*?)(?=<h2>|$)/) || [, ''])[1];
let nPicks = 0;
for (const [gid, gg] of Object.entries(JSON.parse(fs.readFileSync(path.join(ROOT, 'data/web/grape_guides.json'), 'utf8')).grapes)) {
  if (!gg.try?.length) continue;
  const html = await Panel.grapeSheet(gid);
  for (const [m, v] of [['beginner', stripClass(html, 'expert-only')], ['expert', stripClass(html, 'beginner-only')]]) {
    const body = tryOf(v);
    if (/Not available/.test(body)) hits.push(`try:${gid} (${m}): says "Not available" although picks are stored`);
    for (const x of gg.try) {
      if (!regById.has(x.id)) hits.push(`try:${gid}: unknown region ${x.id}`);
      else if (!body.includes(`"${x.id}"`) && !body.includes(`#/r/${x.id}"`)) hits.push(`try:${gid} (${m}): pick ${x.id} not shown`);
      if (!x.src?.length) hits.push(`try:${gid}: pick ${x.id} has no source`);
      nPicks++;
    }
  }
}
if (!nPicks) hits.push('try: no stored picks found, so nothing was checked');

// 16. Batch 7 (Germany and Austria): clean English official texts, complete pages, honest gaps, at most 3 grapes for Beginner
// words the offline translator left behind in the German texts
const DE_GARBLE_RE = /right-rhine|sea angle|\bPern Age\b|\b(?:flight|sight) sand\b|forecourt zone|Rhine Mountains|Rheinknies|verebnung|verfnung|trench quarry|Covered Riedels|\bRiedels\b|\bRotlegend\b|\bmussel lime\b|Almost exotic rocks|which are to be determined|Naturr[aä]umlich|\bVegen\b|must be binding|Old Paleozoic|\b\d\d [A-ZÄÖÜ][a-zäöüß]+ [A-ZÄÖÜ][a-zäöüß]+er\b/;
for (const bad of ['extends right-rhine, mainly west', 'The Rhine and Mainterrassenverfnungen', 'covered with flight sand', 'limestones of mussel lime', '08 Weißer Burgunder']) if (!DE_GARBLE_RE.test(bad)) hits.push(`German garble self-test FAILED to catch "${bad}"`);
for (const ok of ['on the right bank of the Rhine', 'covered with deep loess', 'Pinot Blanc 1,640 ha']) if (DE_GARBLE_RE.test(ok)) hits.push(`German garble self-test: false alarm on "${ok}"`);
const b7Regions = ['de-rheingau', 'de-pfalz', 'de-nahe', 'de-franken', 'de-baden', 'de-ahr', 'at-wachau', 'at-kamptal', 'at-burgenland'];
const b7Grapes = ['silvaner-gruen', 'rieslaner', 'scheurebe', 'pinot-noir', 'dornfelder', 'schiava-grossa', 'veltliner-gruen', 'zweigeltrebe-blau', 'blaufraenkisch'];
for (const rid of b7Regions) {
  const rec = JSON.parse(fs.readFileSync(path.join(ROOT, `data/regions/${rid}.json`), 'utf8'));
  const cur = JSON.parse(fs.readFileSync(path.join(ROOT, `data/curated/${rid}.json`), 'utf8'));
  for (const [k, t] of Object.entries(rec.official_texts || {})) {
    if (t.translated_by !== 'editorial') hits.push(`b7:${rid}: official_texts.${k} is still raw machine translation`);
    const m = t.text.match(DE_GARBLE_RE) || checkGarble(t.text);
    if (m) hits.push(`b7:${rid}: garbled text in official_texts.${k}: "${m[0]}"`);
  }
  const yr = rec.classification?.year_created;
  if (!(yr?.value ?? yr?.note) || !yr?.sources?.length || !rec.history?.sources?.length) hits.push(`b7:${rid}: sourced founding year (or a note why there is none) or history missing`);
  const noTexts = JSON.stringify({ ...rec, official_texts: null }).match(DE_GARBLE_RE);
  if (noTexts) hits.push(`b7:${rid}: German import residue in the record: "${noTexts[0]}"`);
  if (cur.grape.split(',').length > 3) hits.push(`b7:${rid}: more than 3 main grapes for Beginner`);
  if (cur.checked !== '2026-12-22') hits.push(`b7:${rid}: curated page not re-checked`);
  const html = await Panel.regionSheet(rid, null);
  const beg = stripClass(html, 'expert-only'), exp = stripClass(html, 'beginner-only');
  for (const h of [...FOUR, 'Pronunciation']) if (!exp.includes(`<h2>${h}</h2>`)) hits.push(`b7:${ rid } (expert): missing <h2>${h}</h2>`);
  if (/Not available\b|class="[^"]*\b(?:na|gap-honest)\b/i.test(beg)) hits.push(`b7:${ rid } (beginner): Not available wall shown in Beginner`);
  if (/Minimum density|Maximum yield|Permitted grapes|Oechsle|°\s?Oe\b|KMW|hl\/ha/i.test(beg)) hits.push(`b7:${rid} (beginner): legal detail leaked into Beginner`);
  if (/data-open-study/i.test(beg)) hits.push(`b7:${rid} (beginner): 3D study leaked into Beginner`);
  if (/“\s*”/.test(html)) hits.push(`b7:${rid}: empty pronunciation quotes`);
}
for (const gid of b7Grapes) {
  const html = await Panel.grapeSheet(gid);
  const beg = stripClass(html, 'expert-only'), exp = stripClass(html, 'beginner-only');
  for (const h of [...FOUR, 'Pronunciation']) if (!exp.includes(`<h2>${h}</h2>`)) hits.push(`b7:${ gid } (expert): missing <h2>${h}</h2>`);
  if (/Not available\b|class="[^"]*\b(?:na|gap-honest)\b/i.test(beg)) hits.push(`b7:${ gid } (beginner): Not available wall shown in Beginner`);
  if (!/<dt>Parents \(DNA\)<\/dt><dd[^>]*>[^<]{4,}/i.test(exp)) hits.push(`b7:${gid} (expert): missing Parents (DNA) row`);
  if (/“\s*”/.test(html)) hits.push(`b7:${gid}: empty pronunciation quotes`);
}
// Spätburgunder is Pinot Noir under its German name: the page must say so to Beginner and Expert
{
  const html = await Panel.grapeSheet('pinot-noir');
  for (const c of ['expert-only', 'beginner-only']) if (!/Spätburgunder/.test(stripClass(html, c))) hits.push(`b7:pinot-noir: the German name Spätburgunder is missing (without ${c})`);
}
// Muscadet Sèvre et Maine: the Food section for Beginner is there and sourced to the growers' federation
{
  const html = await Panel.regionSheet('fr-muscadet-sevre-et-maine', null);
  for (const c of ['expert-only', 'beginner-only']) {
    const food = stripClass(html, c).split('<h2>Food pairings</h2>')[1]?.split('<h2>')[0] || '';
    if (!/shellfish/i.test(food) || !food.includes('muscadet.fr')) hits.push(`mu:fr-muscadet-sevre-et-maine: sourced Food pairings missing (without ${c})`);
  }
}

// 17. Batch 8 (Portugal and Greece): clean English official texts, complete pages, honest gaps, at most 3 grapes for Beginner
// words the offline translator left behind in the Portuguese and Greek texts
const PG_GARBLE_RE = /\b(\w+)(?: \1){3}|\bmesological\b|\bburping\b|Mass wine|rugged continental winds|indication of a caste|Great Choice|\bplanura\b|\(sockets built|perfect maintenance of grapes|Nexo causal|\bSertial\b|Half-dried\/Green|Flat acidity|Vulnerable acidity|Sweet Lust|gives it a frame|characteristic metallicity|before the melted|Semi-glucose|\bN\. EMEA\b|\bP\.O\.P\b|\bW\.O\.P\b|biocompose|\bdry-black\b|after the percussion|load per drum|cargo of the shrubs|maleic acid/;
for (const bad of ['red red red red red red', 'soil stains after the burping of the land', 'The characteristic planura of Alentejo', 'Flat acidity expression in acetic acid', 'the name ‘dry-black’ is consistent', 'PDO wines P.O.P. N. EMEA']) if (!PG_GARBLE_RE.test(bad)) hits.push(`Portuguese/Greek garble self-test FAILED to catch "${bad}"`);
for (const ok of ['Red, white and rosé', 'the plains of the Alentejo', 'volatile acidity', 'malic acid', 'a Mass was said here']) if (PG_GARBLE_RE.test(ok)) hits.push(`Portuguese/Greek garble self-test: false alarm on "${ok}"`);
const b8Regions = ['pt-douro', 'pt-dao', 'pt-vinho-verde', 'pt-alentejo', 'pt-madeira', 'gr-santorini', 'gr-nemea', 'gr-naousa', 'gr-kriti'];
const b8Grapes = ['touriga-nacional', 'tempranillo-tinto', 'loureiro-blanco', 'baga', 'arinto', 'assyrtiko', 'agiorgitiko', 'xynomavro', 'vidiano'];
for (const rid of b8Regions) {
  const rec = JSON.parse(fs.readFileSync(path.join(ROOT, `data/regions/${rid}.json`), 'utf8'));
  const cur = JSON.parse(fs.readFileSync(path.join(ROOT, `data/curated/${rid}.json`), 'utf8'));
  for (const [k, t] of Object.entries(rec.official_texts || {})) {
    if (t.translated_by !== 'editorial') hits.push(`b8:${rid}: official_texts.${k} is still raw machine translation`);
    const m = t.text.match(PG_GARBLE_RE) || checkGarble(t.text);
    if (m) hits.push(`b8:${rid}: garbled text in official_texts.${k}: "${m[0]}"`);
  }
  const yr = rec.classification?.year_created;
  if (!(yr?.value ?? yr?.note) || !yr?.sources?.length || !rec.history?.sources?.length) hits.push(`b8:${rid}: sourced founding year (or a note why there is none) or history missing`);
  const noTexts = JSON.stringify({ ...rec, official_texts: null }).match(PG_GARBLE_RE);
  if (noTexts) hits.push(`b8:${rid}: Portuguese/Greek import residue in the record: "${noTexts[0]}"`);
  if (cur.grape.split(',').length > 3) hits.push(`b8:${rid}: more than 3 main grapes for Beginner`);
  if (cur.checked !== '2026-12-22') hits.push(`b8:${rid}: curated page not re-checked`);
  const html = await Panel.regionSheet(rid, null);
  const beg = stripClass(html, 'expert-only'), exp = stripClass(html, 'beginner-only');
  for (const h of [...FOUR, 'Pronunciation']) if (!exp.includes(`<h2>${h}</h2>`)) hits.push(`b8:${ rid } (expert): missing <h2>${h}</h2>`);
  if (/Not available\b|class="[^"]*\b(?:na|gap-honest)\b/i.test(beg)) hits.push(`b8:${ rid } (beginner): Not available wall shown in Beginner`);
  if (/Minimum density|Maximum yield|Permitted grapes|Oechsle|°\s?Oe\b|KMW|hl\/ha/i.test(beg)) hits.push(`b8:${rid} (beginner): legal detail leaked into Beginner`);
  if (/data-open-study/i.test(beg)) hits.push(`b8:${rid} (beginner): 3D study leaked into Beginner`);
  if (/“\s*”/.test(html)) hits.push(`b8:${rid}: empty pronunciation quotes`);
}
for (const gid of b8Grapes) {
  const html = await Panel.grapeSheet(gid);
  const beg = stripClass(html, 'expert-only'), exp = stripClass(html, 'beginner-only');
  for (const h of [...FOUR, 'Pronunciation']) if (!exp.includes(`<h2>${h}</h2>`)) hits.push(`b8:${ gid } (expert): missing <h2>${h}</h2>`);
  if (/Not available\b|class="[^"]*\b(?:na|gap-honest)\b/i.test(beg)) hits.push(`b8:${ gid } (beginner): Not available wall shown in Beginner`);
  if (!/<dt>Parents \(DNA\)<\/dt><dd[^>]*>[^<]{4,}/i.test(exp)) hits.push(`b8:${gid} (expert): missing Parents (DNA) row`);
  if (/“\s*”/.test(html)) hits.push(`b8:${gid}: empty pronunciation quotes`);
}
// Tinta Roriz and Aragonez are Tempranillo under its Portuguese names: the page must say so to Beginner and Expert
{
  const html = await Panel.grapeSheet('tempranillo-tinto');
  for (const n of ['Tinta Roriz', 'Aragonez']) for (const c of ['expert-only', 'beginner-only']) if (!stripClass(html, c).includes(n)) hits.push(`b8:tempranillo-tinto: the Portuguese name ${n} is missing (without ${c})`);
}

// 18. Batch 9 (United States): AVA start dates from the Federal Register, TTB label rules in Expert only, honest gaps
const b9Regions = { 'us-sonoma-valley': '4 January 1982', 'us-paso-robles': '3 November 1983', 'us-willamette-valley': '3 January 1984',
  'us-columbia-valley': '13 December 1984', 'us-walla-walla-valley': '7 March 1984', 'us-finger-lakes': '1 October 1982',
  'us-texas-hill-country': '30 December 1991', 'us-monticello': '22 February 1984', 'us-long-island': '16 July 2001' };
const b9Grapes = ['primitivo', 'durif', 'vidal-blanc', 'cayuga-white', 'traminette', 'cynthiana', 'blanc-du-bois', 'chambourcin', 'seyval-blanc'];
for (const [rid, day] of Object.entries(b9Regions)) {
  const rec = JSON.parse(fs.readFileSync(path.join(ROOT, `data/regions/${rid}.json`), 'utf8'));
  const cur = JSON.parse(fs.readFileSync(path.join(ROOT, `data/curated/${rid}.json`), 'utf8'));
  const yr = rec.classification?.year_created;
  if (!yr?.note?.includes(`took effect on ${day}`) || String(yr.value) !== day.slice(-4)) hits.push(`b9:${rid}: AVA start date is not ${day} (Federal Register)`);
  if (!rec.history?.sources?.length || !rec.official_texts?.link?.sources?.length) hits.push(`b9:${rid}: sourced history or land summary missing`);
  if ((rec.styles?.rules?.ageing || []).length < 4 || !rec.styles.sources?.length) hits.push(`b9:${rid}: TTB label rules or their sources missing`);
  const own = JSON.stringify([rec.history, rec.official_texts.link, rec.styles, cur]);
  const m = checkGarble(own) || own.match(/D EPARTM|Viticultura!|\b(\w+)(?: \1){2}/);
  if (m) hits.push(`b9:${rid}: scan or import residue: "${m[0]}"`);
  if (cur.grape.split(',').length > 3) hits.push(`b9:${rid}: more than 3 main grapes for Beginner`);
  if (cur.checked !== '2026-12-22') hits.push(`b9:${rid}: curated page not checked`);
  const html = await Panel.regionSheet(rid, null);
  const beg = stripClass(html, 'expert-only'), exp = stripClass(html, 'beginner-only');
  for (const h of [...FOUR, 'Pronunciation']) if (!exp.includes(`<h2>${h}</h2>`)) hits.push(`b9:${ rid } (expert): missing <h2>${h}</h2>`);
  if (/Not available\b|class="[^"]*\b(?:na|gap-honest)\b/i.test(beg)) hits.push(`b9:${ rid } (beginner): Not available wall shown in Beginner`);
  if (/27 CFR 4\.\d|Estate bottled|At least (75|85|95)%/i.test(beg)) hits.push(`b9:${rid} (beginner): legal detail leaked into Beginner`);
  if (!/27 CFR 4\.25/.test(exp) || !/Estate bottled/.test(exp)) hits.push(`b9:${rid} (expert): TTB label rules not shown`);
  if (/data-open-study/i.test(beg)) hits.push(`b9:${rid} (beginner): 3D study leaked into Beginner`);
  if (/“\s*”/.test(html)) hits.push(`b9:${rid}: empty pronunciation quotes`);
}
for (const gid of b9Grapes) {
  const html = await Panel.grapeSheet(gid);
  const beg = stripClass(html, 'expert-only'), exp = stripClass(html, 'beginner-only');
  for (const h of [...FOUR, 'Pronunciation']) if (!exp.includes(`<h2>${h}</h2>`)) hits.push(`b9:${ gid } (expert): missing <h2>${h}</h2>`);
  if (/Not available\b|class="[^"]*\b(?:na|gap-honest)\b/i.test(beg)) hits.push(`b9:${ gid } (beginner): Not available wall shown in Beginner`);
  if (!/<dt>Parents \(DNA\)<\/dt><dd[^>]*>[^<]{4,}/i.test(exp)) hits.push(`b9:${gid} (expert): missing Parents (DNA) row`);
  if (/“\s*”/.test(html)) hits.push(`b9:${gid}: empty pronunciation quotes`);
}
// a result found through a second name says so
for (const [q, id, label] of [['Loureiro', 'loureiro-blanco', 'Loureiro'], ['Zinfandel', 'primitivo', 'Zinfandel'], ['Petite Sirah', 'durif', 'Petite Sirah'], ['Norton', 'cynthiana', 'Norton'], ['Cayuga', 'cayuga-white', 'Cayuga']]) {
  const r = Search.query(q, 3).find(x => x.id === id);
  if (r?.why !== `also called “${label}”`) hits.push(`search "${q}": ${id} is not labelled as also called ${label} (got ${JSON.stringify(r?.why)})`);
}
// photo credits: no UTF-8 read as Latin-1 ("Îµ" for "ε")
const MOJIBAKE_RE = /[\u00c2-\u00f4][\u0080-\u009f]|(?:[\u00c3\u00ce\u00cf\u00d0\u00d1][\u00a0-\u00bf]){2}/;
if (!MOJIBAKE_RE.test('ÎµÎ³Ï\u008e Original uploader') || MOJIBAKE_RE.test('εγώ Original uploader, Ursula Brühl, Léon Moreau')) hits.push('photo-credit mojibake self-test failed');
for (const f of [path.join(ROOT, 'data/web/grape_images.json'), ...files(path.join(ROOT, 'data/web/grape_images'), '.json')]) {
  const m = fs.readFileSync(f, 'utf8').match(MOJIBAKE_RE);
  if (m) hits.push(`${path.relative(ROOT, f)}: garbled photo credit near "${m[0]}"`);
}

// 19. Batch 10 (Southern Hemisphere): label law in Expert only, sourced story, honest gaps
const b10Regions = { 'cl-valle-del-maipo': '75%', 'cl-valle-de-colchagua': '75%', 'cl-valle-de-casablanca': '75%',
  'ar-valle-de-uco': '85%', 'ar-salta': '85%', 'za-swartland': '85%',
  'au-hunter-valley': '85%', 'au-margaret-river': '85%', 'nz-central-otago': '85%' };
const b10Grapes = ['carmenere', 'listan-prieto', 'torrontes-riojano', 'corbeau', 'pinotage', 'muscat-of-alexandria', 'fiano', 'vermentino', 'arneis'];
for (const [rid, share] of Object.entries(b10Regions)) {
  const rec = JSON.parse(fs.readFileSync(path.join(ROOT, `data/regions/${rid}.json`), 'utf8'));
  const cur = JSON.parse(fs.readFileSync(path.join(ROOT, `data/curated/${rid}.json`), 'utf8'));
  if (!rec.history?.sources?.length || !rec.official_texts?.link?.sources?.length) hits.push(`b10:${rid}: sourced history or land summary missing`);
  const rules = rec.styles?.rules?.ageing || [];
  if (rules.length < 3 || !rec.styles.sources?.length || !rules.some(x => x.rule.includes(`At least ${share} of the wine must be that grape`))) hits.push(`b10:${rid}: label rules (${share}) or their sources missing`);
  const own = JSON.stringify([rec.history, rec.official_texts?.link, rec.styles, cur]);
  const m = checkGarble(own) || own.match(/\b(\w+)(?: \1){2}/);
  if (m) hits.push(`b10:${rid}: scan or import residue: "${m[0]}"`);
  if (cur.grape.split(',').length > 3) hits.push(`b10:${rid}: more than 3 main grapes for Beginner`);
  const html = await Panel.regionSheet(rid, null);
  const beg = stripClass(html, 'expert-only'), exp = stripClass(html, 'beginner-only');
  for (const h of [...FOUR, 'Pronunciation']) if (!exp.includes(`<h2>${h}</h2>`)) hits.push(`b10:${ rid } (expert): missing <h2>${h}</h2>`);
  if (/Not available\b|class="[^"]*\b(?:na|gap-honest)\b/i.test(beg)) hits.push(`b10:${ rid } (beginner): Not available wall shown in Beginner`);
  if (/At least (75|85)% of the wine|Decreto 464, Article/i.test(beg)) hits.push(`b10:${rid} (beginner): legal detail leaked into Beginner`);
  if (!exp.includes(`At least ${share} of the wine must be that grape`)) hits.push(`b10:${rid} (expert): label rules not shown`);
  if (/data-open-study/i.test(beg)) hits.push(`b10:${rid} (beginner): 3D study leaked into Beginner`);
  if (/“\s*”/.test(html)) hits.push(`b10:${rid}: empty pronunciation quotes`);
}
for (const gid of b10Grapes) {
  const html = await Panel.grapeSheet(gid);
  const beg = stripClass(html, 'expert-only'), exp = stripClass(html, 'beginner-only');
  for (const h of [...FOUR, 'Pronunciation']) if (!exp.includes(`<h2>${h}</h2>`)) hits.push(`b10:${ gid } (expert): missing <h2>${h}</h2>`);
  if (/Not available\b|class="[^"]*\b(?:na|gap-honest)\b/i.test(beg)) hits.push(`b10:${ gid } (beginner): Not available wall shown in Beginner`);
  if (!/<dt>Parents \(DNA\)<\/dt><dd[^>]*>[^<]{4,}/i.test(exp)) hits.push(`b10:${gid} (expert): missing Parents (DNA) row`);
  if (/“\s*”/.test(html)) hits.push(`b10:${gid}: empty pronunciation quotes`);
}
// review of v89: Petite Sirah is Durif only; country names in capitals; no "typical" label stuck to a word; Greek "me" is not a credit
if (Search.query('Petite Sirah', 5).some(x => x.id === 'syrah' && /also called “petite/i.test(x.why || ''))) hits.push('search "Petite Sirah": Syrah is still offered as another name');
if (!/Origin<\/dt><dd>United States of America</.test(await Panel.grapeSheet('cayuga-white'))) hits.push('cayuga-white: origin country is not written “United States of America”');
if (/ in <span class="typ">/.test(await Panel.grapeSheet('cayuga-white'))) hits.push('grape page: “Grown mainly in” runs into its label again');
if (/εγώ|Original uploader/.test(fs.readFileSync(path.join(ROOT, 'data/web/grape_images/a.json'), 'utf8'))) hits.push('Assyrtiko: the picture credit still says “εγώ Original uploader”');

// 20. Batch 11 (Spain and Italy, second round): the current rule books in plain English, complete pages, honest gaps
const b11Regions = ['es-rueda', 'es-cava', 'es-montsant', 'es-valdeorras', 'es-getariako-txakolina', 'es-conca-de-barbera', 'it-montefalco', 'it-cerasuolo-di-vittoria', 'it-gavi'];
const b11Grapes = ['xarello', 'viura', 'parellada', 'trepat', 'courbu-blanc', 'borracal', 'sagrantino', 'frappato-di-vittoria', 'cortese'];
for (const rid of b11Regions) {
  const rec = JSON.parse(fs.readFileSync(path.join(ROOT, `data/regions/${rid}.json`), 'utf8'));
  const cur = JSON.parse(fs.readFileSync(path.join(ROOT, `data/curated/${rid}.json`), 'utf8'));
  const somm = JSON.parse(fs.readFileSync(path.join(ROOT, `data/somm/${rid}.json`), 'utf8'));
  const wines = JSON.parse(fs.readFileSync(path.join(ROOT, `data/wines/${rid}.json`), 'utf8'));
  for (const [k, t] of Object.entries(rec.official_texts || {})) if (t.translated_by !== 'editorial') hits.push(`b11:${rid}: official_texts.${k} is still raw machine translation`);
  // the original wording (text_original, src) is kept in Spanish or Italian on purpose
  const shown = JSON.stringify([rec, cur, somm, wines], (k, v) => ['text_original', 'src', 'sources', 'source'].includes(k) ? undefined : v);
  const m = checkGarble(shown) || shown.match(/\b(\w+)(?: \1){2}/);
  if (m) hits.push(`b11:${rid}: import residue: "${m[0]}"`);
  const yr = rec.classification?.year_created;
  if (!(yr?.value ?? yr?.note) || !yr?.sources?.length || !rec.history?.sources?.length || !rec.classification.governing_body) hits.push(`b11:${rid}: sourced founding year, history or governing body missing`);
  if (wines.styles.list.some(w => !w.name_en)) hits.push(`b11:${rid}: a wine in the list has no English explanation`);
  if (cur.grape.split(',').length > 3) hits.push(`b11:${rid}: more than 3 main grapes for Beginner`);
  const html = await Panel.regionSheet(rid, null);
  const beg = stripClass(html, 'expert-only'), exp = stripClass(html, 'beginner-only');
  for (const h of [...FOUR, 'Pronunciation']) if (!exp.includes(`<h2>${h}</h2>`)) hits.push(`b11:${ rid } (expert): missing <h2>${h}</h2>`);
  if (/Not available\b|class="[^"]*\b(?:na|gap-honest)\b/i.test(beg)) hits.push(`b11:${ rid } (beginner): Not available wall shown in Beginner`);
  if (/Minimum density|Maximum yield|Permitted grapes|hl\/ha/i.test(beg)) hits.push(`b11:${rid} (beginner): legal detail leaked into Beginner`);
  if (/data-open-study/i.test(beg)) hits.push(`b11:${rid} (beginner): 3D study leaked into Beginner`);
  if (/“\s*”/.test(html)) hits.push(`b11:${rid}: empty pronunciation quotes`);
}
for (const gid of b11Grapes) {
  const html = await Panel.grapeSheet(gid);
  const beg = stripClass(html, 'expert-only'), exp = stripClass(html, 'beginner-only');
  for (const h of [...FOUR, 'Pronunciation']) if (!exp.includes(`<h2>${h}</h2>`)) hits.push(`b11:${ gid } (expert): missing <h2>${h}</h2>`);
  if (/Not available\b|class="[^"]*\b(?:na|gap-honest)\b/i.test(beg)) hits.push(`b11:${ gid } (beginner): Not available wall shown in Beginner`);
  if (!/<dt>Parents \(DNA\)<\/dt><dd[^>]*>[^<]{4,}/i.test(exp)) hits.push(`b11:${gid} (expert): missing Parents (DNA) row`);
  if (/“\s*”/.test(html)) hits.push(`b11:${gid}: empty pronunciation quotes`);
}

// 21. Batch 12 (Georgia, Lebanon, Hungary, Romania, Croatia): complete pages in plain English, honest gaps
const b12Areas = ['ge-kakheti-kakhuri', 'ge-atenuri', 'lb-bekaa-valley'];
const b12Regions = ['hu-tokaj', 'hu-eger', 'hu-villany', 'ro-dealu-mare', 'ro-cotnari', 'hr-hrvatska-istra'];
// Batch 13 (England and Canada): areas without an EU single document, checked like the Batch 12 areas
const b14Areas = ['jp-shan-li', 'jp-nagano-wine', 'jp-hokkaido', 'cn-helanshan-dong-lu-pu-tao-jiu', 'cn-xinjiang', 'cn-shacheng-pu-tao-jiu', 'cn-huanren-bing-jiu', 'in-nashik', 'in-karnataka'];
const b16Areas = ['ar-patagonia', 'ar-san-juan', 'ar-la-rioja-argentina', 'br-serra-gaucha', 'br-campanha-gaucha', 'cl-valle-del-elqui', 'cl-valle-del-itata', 'cl-valle-del-biobio', 'cl-valle-del-limari'];
const b16Grapes = ['criolla-grande-sanjuanina', 'pedro-gimenez', 'moscatel-rosado', 'ancellotta', 'isabella', 'niagara', 'goethe', 'alicante-henri-bouschet', 'cereza'];
// Tier 2-3 (Australia, New Zealand, South Africa): checked like the Batch 12 areas
const t23Areas = ['au-mclaren-vale', 'au-yarra-valley', 'au-clare-valley', 'au-coonawarra', 'au-tasmania', 'nz-hawke-s-bay', 'nz-martinborough', 'za-paarl', 'za-constantia'];
// Tier 2-4 (Switzerland to Bulgaria): areas like Batch 12 areas, regions with an EU document like Batch 12 regions
const t24Areas = ['ch-valais-wallis', 'ch-lavaux', 'bg-trakiyska-nizina']; // Bulgaria's wide name has no service record
const t24Regions = ['lu-moselle-luxembourgeoise', 'si-goriska-brda', 'cz-morava', 'sk-malokarpatska', 'cy-koumandaria'];
// Tier 2-5 (Portugal to Burgundy)
const t25Regions = ['pt-bairrada', 'pt-lisboa', 'es-alicante', 'es-calatayud', 'at-kremstal', 'at-sudsteiermark', 'de-mittelrhein', 'de-hessische-bergstrasse', 'fr-aloxe-corton'];
const t22Grapes = ['pinot-blanc', 'mueller-thurgau-weiss', 'portugieser-blau', 'trebbiano-toscano', 'muscat-ottonel', 'verdot-petit', 'garnacha-blanca', 'marsanne', 'roussanne'];
// Tier 3: nine regions a step (France, Italy, Spain), then nine grapes
// Tier 4: nine regions a step
const t4Regions = ['it-dogliani', 'it-ghemme', 'it-gattinara', 'it-oltrepo-pavese', 'it-collio-goriziano', 'it-alto-adige', 'it-trentino', 'it-bardolino', 'it-custoza', 'fr-savennieres', 'fr-bourgueil', 'fr-saumur-champigny', 'fr-fleurie', 'fr-morgon', 'fr-moulin-a-vent', 'fr-cornas', 'fr-condrieu', 'fr-chateau-grillet'];
const t3Regions = ['fr-vouvray', 'fr-pouilly-fume', 'fr-crozes-hermitage', 'fr-saint-joseph', 'fr-gigondas', 'fr-vacqueyras', 'fr-picpoul-de-pinet', 'fr-minervois', 'fr-corbieres',
  'it-roero', 'it-valtellina-superiore', 'it-lugana', 'it-verdicchio-dei-castelli-di-jesi', 'it-orvieto', 'it-frascati', 'it-taurasi', 'it-salice-salentino', 'it-cannonau-di-sardegna', 'es-somontano', 'es-campo-de-borja', 'es-jumilla', 'es-yecla', 'es-bullas', 'es-utiel-requena', 'es-manchuela', 'es-almansa', 'es-la-mancha'];
// T3-5 extra: no jumbled table of figures in the Rhône pages’ French texts (or in the English under them)
for (const f of ['cotes-du-rhone', 'cotes-du-rhone-villages', 'chatillon-en-diois', 'cotes-du-vivarais', 'luberon', 'ventoux', 'rasteau', 'costieres-de-nimes', 'hermitage'].map(x => `fr-${x}.json`)) {
  const w = JSON.parse(fs.readFileSync(path.join(ROOT, 'data/regions', f), 'utf8')).official_texts?.wine;
  if (/TENEUR EN SUCRES|COULEUR DES VINS|HEAVY IN|KEEPING IN|COLOU?RANT INTENSITY|COLORING INTENSITY|Red cows/.test(`${w?.original} ${w?.text}`)) hits.push(`t35:${f}: a jumbled table of figures is shown`);
}
// ta-v10-108: the same on 19 more French pages; own English for their land texts and for those of the Rhône
{
  const more = ['ajaccio', 'alsace', 'bellet', 'bordeaux', 'bourg', 'bourgogne', 'bourgogne-passe-tout-grains', 'collioure', 'cote-de-beaune', 'cote-de-nuits-villages', 'coteaux-bourguignons', 'cotes-de-toul', 'graves-de-vayres', 'limoux', 'macon', 'morey-saint-denis', 'muscat-de-frontignan', 'patrimonio', 'sainte-foy-bordeaux'];
  const rhone = ['cotes-du-rhone', 'cotes-du-rhone-villages', 'chatillon-en-diois', 'cotes-du-vivarais', 'luberon', 'ventoux', 'rasteau', 'costieres-de-nimes', 'hermitage', 'vinsobres'];
  for (const id of [...more, ...rhone]) {
    const t = JSON.parse(fs.readFileSync(path.join(ROOT, 'data/regions', `fr-${id}.json`), 'utf8')).official_texts;
    if (t.link.translated_by !== 'editorial') hits.push(`v108: ${id}: the land text is machine English`);
    if (!more.includes(id)) continue;
    if (t.wine.translated_by !== 'editorial') hits.push(`v108: ${id}: the wine text is machine English`);
    if (/TENEUR MAXIMALE EN SUCRES|TENEUR MAXIMALE en sucres COULEUR|TITRE ALCOOMÉTRIQUE|COULEUR DES VINS|PARAM[EÈ]TRES? |APPELLATION D’ORIGINE/.test(t.wine.original)) hits.push(`v108: ${id}: a jumbled table of figures is shown`);
  }
  // a grape's usual name leads to that grape alone, apart from the 13 pairs that really share one
  const shared = new Set(['boal|malvasia-fina', 'bianchetta genovese|albarola', 'chasselas|chasselas-rose', 'grolleau|grolleau-gris', 'silvaner|silvaner-rot', 'espadeiro|espadeiro-tinto', 'espadeiro|camaraou-noir', 'schiava|schiava-lombarda', 'verduzzo|verduzzo-trevigiano', 'mtsvane|goruli-mtsvane', 'piquepoul|folle-blanche', 'grechetto|pignoletto', 'ribier|alphonse-lavallee']);
  const gs = JSON.parse(fs.readFileSync(path.join(ROOT, 'data/web/search.json'), 'utf8')).filter(e => e.k === 'grape');
  const owner = new Map(gs.map(e => [e.t.toLowerCase(), e.id]));
  for (const e of gs) for (const n of e.n) if (owner.has(n) && owner.get(n) !== e.id && !e.t.normalize('NFD').replace(/\p{M}/gu, '').toLowerCase().startsWith(n) && !shared.has(`${n}|${e.id}`)) hits.push(`v108: ${e.id} is found as ${n}, the usual name of ${owner.get(n)}`);
}
// ta-v10-109: dated rule changes carry a status, a source and a check date, and Expert shows them with that status
{
  const upd = fs.readdirSync(path.join(ROOT, 'data/regions')).map(f => JSON.parse(fs.readFileSync(path.join(ROOT, 'data/regions', f), 'utf8'))).filter(r => r.rule_updates);
  if (upd.length < 38) hits.push(`v109: only ${upd.length} regions carry rule changes`);
  for (const r of upd) for (const u of r.rule_updates) if (!['in_force', 'pending'].includes(u.status) || !u.text || !u.checked || !u.sources?.length) hits.push(`v109: ${r.id}: “${u.title}” lacks a status, text, source or date`);
  for (const id of ['fr-bourgogne', 'fr-coteaux-bourguignons', 'fr-sancerre', 'pt-porto']) if (!upd.find(r => r.id === id)?.rule_updates.some(u => u.status === 'pending')) hits.push(`v109: ${id}: the proposal is not marked pending`);
  // ta-v10-165: the US Farm Bill was signed on 23 December 2026; its nine pages say so from the official record only
  const farm = upd.filter(r => r.rule_updates.some(u => /Farm Bill/.test(u.text)));
  if (farm.length !== 9) hits.push(`v165: ${farm.length} pages speak of the US Farm Bill, not 9`);
  for (const r of farm) for (const u of r.rule_updates.filter(u => /Farm Bill/.test(u.text))) if (u.status !== 'in_force' || !/signed into law on 23 December 2026/.test(u.text) || /waiting|trade press|have not read/i.test(u.text) || u.checked < '2026-12-24' || u.sources.some(s => s.tier !== 'official')) hits.push(`v165: ${r.id}: the Farm Bill item is not the signed law from official sources`);
  for (const r of upd.filter(r => r.id.startsWith('fr-cotes-du-rhone-villages'))) if (!r.styles?.colours?.includes('white') || !r.styles.colours_source) hits.push(`v109: ${r.id}: white wine is missing from the colours`);
  if (upd.find(r => r.id === 'it-chianti-classico')?.rule_updates[0].effective !== '2026-12-24') hits.push('v109: Gran Selezione lacks its start date');
}
// T3-5: nine areas of Australia, New Zealand and South Africa
const t35Areas = ['au-adelaide-hills', 'au-eden-valley', 'au-mornington-peninsula', 'nz-wairarapa', 'nz-gimblett-gravels', 'za-robertson', 'za-elgin', 'za-walker-bay', 'za-hemel-en-aarde-valley'];
const t34Grapes = ['chasselas-blanc', 'arvine-petite', 'savagnin-blanc', 'poulsard-noir', 'trousseau-noir', 'mondeuse-noire', 'altesse', 'jacquere', 'gringet'];
const b15Areas = ['fr-anjou', 'fr-chinon', 'fr-cahors', 'fr-madiran', 'fr-languedoc', 'fr-cotes-de-provence', 'it-umbria', 'it-abruzzo', 'it-puglia'];
const b15Grapes = ['grolleau-noir', 'tannat', 'carignan-noir', 'clairette-blanche', 'pecorino', 'montepulciano', 'negro-amaro', 'susumaniello', 'uva-di-troia'];
const b14Grapes = ['koshu', 'muscat-bailey-a', 'kerner', 'marselan', 'manseng-petit-blanc', 'longyan', 'delaware', 'beichun', 'welschriesling'];
const b13Areas = ['gb-sussex', 'gb-kent', 'gb-hampshire', 'ca-niagara-peninsula', 'ca-prince-edward-county', 'ca-annapolis-valley', 'ca-fraser-valley', 'ca-lake-erie-north-shore', 'ca-vancouver-island'];
const b13Grapes = ['marquette', 'l-acadie-blanc', 'solaris', 'marechal-foch', 'baco-noir', 'frontenac', 'bacchus-weiss', 'ortega', 'siegerrebe'];
const b12Grapes = ['saperavi', 'rkatsiteli', 'chinuri', 'furmint', 'harslevelue', 'kadarka-kek', 'feteasca-neagra', 'feteasca-alba', 'malvasia-istriana'];
for (const rid of [...b12Areas, ...b13Areas, ...b14Areas, ...b15Areas, ...b16Areas, ...t23Areas, ...t24Areas, ...t35Areas, ...b12Regions, ...t24Regions, ...t25Regions, ...t3Regions, ...t4Regions]) {
  const rec = JSON.parse(fs.readFileSync(path.join(ROOT, `data/regions/${rid}.json`), 'utf8'));
  const cur = JSON.parse(fs.readFileSync(path.join(ROOT, `data/curated/${rid}.json`), 'utf8'));
  if (!rec.history?.sources?.length || !rec.official_texts?.link?.sources?.length) hits.push(`b12:${rid}: sourced history or land summary missing`);
  if (cur.grape.split(',').length > 3) hits.push(`b12:${rid}: more than 3 main grapes for Beginner`);
  const recs = [rec, cur];
  if (b12Regions.includes(rid) || t24Regions.includes(rid) || t25Regions.includes(rid) || t3Regions.includes(rid) || t4Regions.includes(rid)) {
    const somm = JSON.parse(fs.readFileSync(path.join(ROOT, `data/somm/${rid}.json`), 'utf8'));
    const wines = JSON.parse(fs.readFileSync(path.join(ROOT, `data/wines/${rid}.json`), 'utf8'));
    recs.push(somm, wines);
    for (const [k, t] of Object.entries(rec.official_texts || {})) if (t.translated_by !== 'editorial') hits.push(`b12:${rid}: official_texts.${k} is still raw machine translation`);
    const yr = rec.classification?.year_created;
    if (!(yr?.value ?? yr?.note) || !yr?.sources?.length) hits.push(`b12:${rid}: sourced founding year missing`);
    if (wines.styles.list.some(w => !w.name_en)) hits.push(`b12:${rid}: a wine in the list has no English explanation`);
  }
  const shown = JSON.stringify(recs, (k, v) => ['text_original', 'src', 'sources', 'source'].includes(k) ? undefined : v);
  const m = checkGarble(shown) || shown.match(/\b(\w+)(?: \1){2}/);
  if (m) hits.push(`b12:${rid}: import residue: "${m[0]}"`);
  if (rid === 'bg-trakiyska-nizina' && Object.values(rec.official_texts).some(t => t.translated_by !== 'editorial')) hits.push(`t24:${rid}: raw machine translation`);
  const html = await Panel.regionSheet(rid, null);
  const beg = stripClass(html, 'expert-only'), exp = stripClass(html, 'beginner-only');
  for (const h of [...FOUR, 'Pronunciation']) if (!exp.includes(`<h2>${h}</h2>`)) hits.push(`b12:${ rid } (expert): missing <h2>${h}</h2>`);
  if (/Not available\b|class="[^"]*\b(?:na|gap-honest)\b/i.test(beg)) hits.push(`b12:${ rid } (beginner): Not available wall shown in Beginner`);
  if (/Minimum density|Maximum yield|Permitted grapes|hl\/ha/i.test(beg)) hits.push(`b12:${rid} (beginner): legal detail leaked into Beginner`);
  if (/data-open-study/i.test(beg)) hits.push(`b12:${rid} (beginner): 3D study leaked into Beginner`);
  if (/“\s*”/.test(html)) hits.push(`b12:${rid}: empty pronunciation quotes`);
}
const t43Grapes = ['romorantin', 'pineau-d-aunis', 'pinot-meunier', 'auxerrois', 'elbling-weiss', 'huxelrebe', 'regner', 'phoenix', 'schoenburger'];
for (const gid of [...b12Grapes, ...b13Grapes, ...b14Grapes, ...b15Grapes, ...b16Grapes, ...t22Grapes, ...t34Grapes, ...t43Grapes]) {
  const html = await Panel.grapeSheet(gid);
  const beg = stripClass(html, 'expert-only'), exp = stripClass(html, 'beginner-only');
  for (const h of [...FOUR, 'Pronunciation']) if (!exp.includes(`<h2>${h}</h2>`)) hits.push(`b12:${ gid } (expert): missing <h2>${h}</h2>`);
  if (/Not available\b|class="[^"]*\b(?:na|gap-honest)\b/i.test(beg)) hits.push(`b12:${ gid } (beginner): Not available wall shown in Beginner`);
  if (!/<dt>Parents \(DNA\)<\/dt><dd[^>]*>[^<]{4,}/i.test(exp)) hits.push(`b12:${gid} (expert): missing Parents (DNA) row`);
  if (/“\s*”/.test(html)) hits.push(`b12:${gid}: empty pronunciation quotes`);
}

// T2-2: the map's 3D study pill (and the whole layer toolbar) is not part of Beginner
{
  const main = fs.readFileSync(path.join(ROOT, 'app/main.js'), 'utf8'), look = fs.readFileSync(path.join(ROOT, 'app/look.css'), 'utf8');
  if (!/classList\.toggle\('mode-expert'[^\n]*\n?[^\n]*placeStudyPill\(\)/.test(main)) hits.push('t22: setMode does not take the 3D study pill out of Beginner');
  if (/\$\('#btn-study'\)/.test(main)) hits.push('t22: main.js looks the 3D pill up in the page, where Beginner does not have it');
  if (!/#app:not\(\.mode-expert\) #toolbar\.map \{ display: none !important; \}/.test(look)) hits.push('t22: the map toolbar shows in Beginner');
}

// T2-1 (22 Dec 2026): small display rules that slipped through before
{
  const Pages = await import(path.join(ROOT, 'app/pages.js')), SearchMod = await import(path.join(ROOT, 'app/search.js'));
  for (const m of Pages.changesSheet().matchAll(/<h2>Version ([^<]*) <span class="src">· ([^<]*)<\/span>/g))
    if (!/^\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \d{4}$/.test(m[2])) hits.push(`t21: What’s new ${m[1]}: date "${m[2]}" is not written like "22 December 2026"`);
  // the version being published has its own entry in What’s new, on top (10.103 went out without one)
  const live = JSON.stringify(JSON.parse(fs.readFileSync(path.join(ROOT, 'version.json'), 'utf8'))).match(/ta-v(\d+)-(\d+)/), first = /<h2>Version ([^<]*?) </.exec(Pages.changesSheet());
  if (!live || first?.[1] !== `${live[1]}.${live[2]}`) hits.push(`t31: What’s new starts with ${first?.[1]}, but version.json says ${live?.[0]}`);
  if (/United States Of/.test(fs.readFileSync(path.join(ROOT, 'data/web/search.json'), 'utf8'))) hits.push('t21: search.json: "United States Of"');
  if (SearchMod.capName('pineau d anjou') !== 'Pineau d’Anjou' || SearchMod.capName('trollinger x riesling') !== 'Trollinger × Riesling') hits.push('t21: synonym names are not capitalised');
  for (const gid of ['bacchus-weiss', 'gaillard-2', 'cynthiana', 'reichensteiner', 'optima', 'uvalino', 'brachetto'])
    if (/<dd>[^<]* X [^<]*<\/dd>/.test(await Panel.grapeSheet(gid))) hits.push(`t21:${gid}: a cross is written with X`);
  // a general guide says so in its own words and by its label; a grape guide never reads as a rule of the region
  for (const f of fs.readdirSync(path.join(ROOT, 'data/curated'))) {
    const c = JSON.parse(fs.readFileSync(path.join(ROOT, 'data/curated', f), 'utf8'));
    for (const fld of ['temp', 'glass', 'decant', 'age', 'food']) {
      const v = c[fld]; if (!v?.text) continue;
      if (!v.src?.length) hits.push(`t21:${c.id}.${fld}: no source`);
      if (/^General guid/.test(v.text) && !v.general && !/general guide for/i.test(v.text)) hits.push(`t21:${c.id}.${fld}: a general guide without its label`);
      if (v.src.some(s => /winefolly\.com\/grapes\//.test(s.url)) && /how to serve/.test(v.src[0].title) && !(v.general && /not a rule of the region/.test(v.text))) hits.push(`t21:${c.id}.${fld}: a grape guide must be labelled as general`);
    }
  }
  for (const h of [await Panel.regionSheet('jp-shan-li', null), await Panel.grapeSheet('tannat'), await Panel.countrySheet('JP')]) {
    if (/<\/span><span class="tag/.test(h)) hits.push('t21: two tags without a space between them (screen readers join the words)');
    if (/-slash-/.test(h.replace(/<[^>]*>/g, ' '))) hits.push('t21: a register web slug is shown');
  }
}

// ta-v10-102: Valdeorras stood in Alicante (the source table had Alicante's towns); its record, map label and view are in Galicia
{
  const J = f => JSON.parse(fs.readFileSync(path.join(ROOT, f), 'utf8')), inside = p => p[0] > -7.3 && p[0] < -6.7 && p[1] > 42.2 && p[1] < 42.6;
  const id = 'es-valdeorras', b = J(`data/web/tiles/s-${id}/meta.json`).bounds;
  if (!inside(J(`data/regions/${id}.json`).location.centroid) || !inside(J('data/web/regions.json').find(r => r.id === id).xy) ||
      !inside(J('data/web/borders/labels.json').features.find(f => f.properties.id === id).geometry.coordinates) || !inside([(b[0] + b[2]) / 2, (b[1] + b[3]) / 2])) hits.push('v102: Valdeorras is not placed in Galicia');
  if (!/#toolbar\.map\.mini #btn-study \{[^}]*justify-content: center/.test(fs.readFileSync(path.join(ROOT, 'app/look.css'), 'utf8'))) hits.push('v102: the "3D study" label is not centred on phones');
}

// ta-v10-107: Walker Bay stood in the sea; its record, map label and view are at Hermanus
{
  const J = f => JSON.parse(fs.readFileSync(path.join(ROOT, f), 'utf8')), near = p => Math.abs(p[0] - 19.24) < .005 && Math.abs(p[1] + 34.413) < .003;
  const id = 'za-walker-bay', b = J(`data/web/tiles/s-${id}/meta.json`).bounds;
  if (!near(J(`data/regions/${id}.json`).location.centroid) || !near(J('data/web/regions.json').find(r => r.id === id).xy) ||
      !near(J('data/web/borders/labels.json').features.find(f => f.properties.id === id).geometry.coordinates) || !near([(b[0] + b[2]) / 2, (b[1] + b[3]) / 2])) hits.push('v107: Walker Bay is not placed at Hermanus');
}

// ta-v10-107: Marino led with three minor grapes and had no Beginner entry; Silvaner was found as “Petite Arvine”
{
  const J = f => JSON.parse(fs.readFileSync(path.join(ROOT, f), 'utf8'));
  const m = J('data/regions/it-marino.json'), c = J('data/curated/it-marino.json');
  if (m.grapes.principal[0] !== 'malvasia-bianca-di-candia' || J('data/wines/it-marino.json').styles.main_grapes[0].id !== 'malvasia-bianca-di-candia' || !/^Malvasia Bianca di Candia/.test(c.grape)) hits.push('v107: Marino does not lead with Malvasia Bianca di Candia');
  if (/Soave/.test(JSON.stringify(m.grapes.spec_names))) hits.push('v107: Marino names Trebbiano di Soave');
  if (!c.food?.text || !c.say?.[0]?.easy) hits.push('v107: Marino has no food or pronunciation for Beginner');
  if (J('data/web/search.json').some(e => e.k === 'grape' && e.id !== 'arvine-petite' && e.n.some(n => n === 'petite arvine'))) hits.push('v107: another grape is found as Petite Arvine');
  const sheet = (await Panel.regionSheet('it-marino', null)).replace(/<[^>]*>/g, ' ');
  if (/Trebbiano di Soave/i.test(sheet)) hits.push('v107: the Marino page shows Trebbiano di Soave');
}

// ta-v10-110 on: pages in pipeline/text/clean/releases.list have clear English in the official texts, checked against the original
{
  const { execFileSync } = await import('node:child_process');
  try { execFileSync('python3', [path.join(ROOT, 'pipeline/src/clean_english.py'), '--check'], { stdio: 'pipe' }); }
  catch (e) { hits.push(`clean: ${`${e.stdout || ''}${e.stderr || ''}`.trim().split('\n').slice(0, 5).join(' / ')}`); }
  const ids = fs.readFileSync(path.join(ROOT, 'pipeline/text/clean/releases.list'), 'utf8').split('\n').filter(l => l && !l.startsWith('#')).flatMap(l => l.split(':')[1].trim().split(/\s+/));
  for (const id of ids) {
    const r = JSON.parse(fs.readFileSync(path.join(ROOT, `data/regions/${id}.json`), 'utf8')), g = r.grapes?.proportion_rules;
    const texts = [...Object.entries(r.official_texts || {}), ...(g && g.lang !== 'it' ? [['shares', g]] : [])];
    for (const [k, t] of texts) {
      if (t.translated_by !== 'editorial') { hits.push(`clean:${id}.${k}: still machine English or untranslated`); continue; }
      const m = checkGarble(t.text) || t.text.match(/[{}]|\b(\w+) \1 \1\b|\b(?:l'encépagement|cépages?|teneurs?)\b/);
      if (m) hits.push(`clean:${id}.${k}: import residue: "${m[0]}"`);
      if (!t.original) hits.push(`clean:${id}.${k}: the original is missing`);
      const tab = (t.original || '').match(/teneur maximale en sucres couleur des vins|Param[èe]tres analytiques Vins|Param[èe]tre analytique Teneur|analytiques générales Titre|COULEUR DES VINS R[ÈE]GLES|R[ÈE]GLES DE PROPORTION/i);
      if (tab) hits.push(`clean:${id}.${k}: a flattened table in the original: "${tab[0]}"`);
    }
    const exp = stripClass(await Panel.regionSheet(id, null), 'beginner-only');
    if (/Machine translation \(offline\)|Proportion rules, in the cahier/.test(exp)) hits.push(`clean:${id}: Expert still shows machine English or raw French shares`);
    // Colour and Serving name every still colour that the French rule book opens with (Bandol said White alone)
    if (id.startsWith('fr-')) {
      const COL = { 'Red': 'rouges?', 'White': 'blancs?', 'Rosé': 'ros[ée]s?' }, any = '(?:rouges?|blancs?|ros[ée]s?|gris)', o = r.official_texts?.wine?.original || '';
      const said = o.match(new RegExp(`\\bvins?(?: secs)? tranquilles?(?: secs)?,?(?: qui se déclinent en vins)? (${any}(?:(?:,| et| ou|, et|, ou) ${any})*)(?![\\wé])`));
      const full = await Panel.regionSheet(id, null), sp = path.join(ROOT, `data/somm/${id}.json`);
      const whites = fs.existsSync(sp) ? (JSON.parse(fs.readFileSync(sp, 'utf8')).wines || []).filter(w => w.colour === 'white') : [], sweetWhite = whites.length > 0 && whites.every(w => w.kind === 'sweet');
      const line = (full.match(/<dt>Colour[\s\S]*?<\/dt><dd>([\s\S]*?)<\/dd>/) || [])[1], serve = [...full.matchAll(/General guide<\/span>[\s\S]*?<\/dl>/g)].map(m => m[0]);
      for (const [name, re] of Object.entries(COL)) if (said && new RegExp(`(?:^|[ ,])${re}(?:$|[ ,])`).test(said[1])) {
        if (line && !line.toLowerCase().includes(name.toLowerCase())) hits.push(`clean:${id}: the Colour line leaves out ${name}`);
        // a white that is only sweet has no general serving line
        if (name === 'White' && sweetWhite) continue;
        for (const s of serve) if (!s.includes(`<dt>${name}</dt>`)) hits.push(`clean:${id}: Serving leaves out ${name}`);
      }
      if (id === 'fr-coteaux-d-aix-en-provence' && ((serve.length || (full.match(/<dt>Serve at<\/dt>/g) || []).length) !== 2 || !/vinsdeprovence\.com/.test(full))) hits.push('clean:fr-coteaux-d-aix-en-provence: Serving is not in both Beginner and Expert with its rosé source');
    }
    if (r.official_texts?.wine && !new RegExp((r.official_texts.wine.summary ? 'Summed up in English' : 'Translated') + ' from the (older )?official').test(exp)) hits.push(`clean:${id}: Expert does not show the new text with its note`);
  }
}

// the rosé line of the Provence wine board is local advice in Provence only; elsewhere it says that it is a general guide
{
  const Panel = await import(`${ROOT}/app/panel.js`);
  for (const [id, far] of [['fr-coteaux-d-aix-en-provence', false], ['fr-palette', false], ['fr-saint-mont', true], ['fr-ventoux', true]]) {
    const h = await Panel.regionSheet(id, null), all = h.split('as the Provence wine board advises').length - 1, said = h.split('General guide, not a local rule: 8–10 °C').length - 1;
    if (all !== 2 || said !== (far ? 2 : 0)) hits.push(`rose:${id}: the rosé line ${far ? 'does not say that it is a general guide' : 'is not the local one'}`);
  }
}

// every area's photo file is its own: named after the area itself, never after another one, and the file exists (10.148 review)
{
  const regs = JSON.parse(fs.readFileSync(path.join(ROOT, 'data/web/regions.json'), 'utf8'));
  for (const r of regs) {
    const f = r.th || r.tile || r.sat;
    if (!f) continue;
    if (f.replace(/^[ast]-/, '') !== r.id && f !== r.id) hits.push(`photo:${r.id}: shows the file of another area (${f})`);
    if (!fs.existsSync(path.join(ROOT, `data/web/thumbs/${f}.webp`))) hits.push(`photo:${r.id}: ${f}.webp is missing`);
  }
}

// a photo or an opening view borrowed from a larger area or the country is said on the page, in Beginner and Expert, naming what
// is shown; an area with its own never says so; the map opens on the nearest area with a position (10.171 review, Bovlei).
// What is borrowed is worked out here again from the raw list, not with the app's own functions.
{
  const Panel = await import(`${ROOT}/app/panel.js`), { rname, nearestArea, placed } = await import(`${ROOT}/app/util.js`);
  const regs = JSON.parse(fs.readFileSync(path.join(ROOT, 'data/web/regions.json'), 'utf8')), by = new Map(regs.map(r => [r.id, r]));
  const land = JSON.parse(fs.readFileSync(path.join(ROOT, 'data/web/badges.json'), 'utf8')).countries;
  const up = (r, has) => { let x = r, n = 0; while (x && !has(x)) { x = by.get(x.parent); if (++n > 4) return null; } return x || null; };
  const main = fs.readFileSync(path.join(ROOT, 'app/main.js'), 'utf8'), look = fs.readFileSync(path.join(ROOT, 'app/look.js'), 'utf8');
  if (!main.includes('const flight = at ? M.toRegion(at)') || !main.includes('nearestArea(r, new Map(regs.map(x => [x.id, x])), placed)')) hits.push('view: main.js no longer opens an area without a position on the nearest larger area');
  if (!look.includes('nearestArea(r, BY, ownPhoto)')) hits.push('photo: look.js no longer picks the photo with the function that the caption reads');
  for (const c of new Set(regs.map(r => r.c))) if (!land[c] && regs.some(r => r.c === c && (r.tile || r.sat))) hits.push(`photo:${c}: no landmark picture, so look.js shows a crop of its main area, which the caption does not name`);
  for (const [c, l] of Object.entries(land)) if (!fs.existsSync(path.join(ROOT, `data/web/badges/${l.file}`)) || !l.landmark) hits.push(`photo:${c}: the landmark picture or its name is missing`);
  let borrowed = 0, unplaced = 0;
  for (const r of regs) {
    const pic = up(r, x => x.th || x.tile || x.sat), at = up(r, x => x.xy || x.bbox);
    if (nearestArea(r, by, placed) !== at) hits.push(`view:${r.id}: opens on the wrong area`);
    if (r.xy && r.bbox && !(r.xy[0] >= r.bbox[0] && r.xy[0] <= r.bbox[2] && r.xy[1] >= r.bbox[1] && r.xy[1] <= r.bbox[3])) hits.push(`view:${r.id}: the pin is outside the box the map opens on`);
    const own = pic === r && at === r;
    if (own && !/no photo of its own|opens on/.test(JSON.parse(fs.readFileSync(path.join(ROOT, `data/regions/${r.id}.json`), 'utf8')).location?.photo_note || '')) continue;
    if (own) { hits.push(`photo:${r.id}: has its own photo and position, but its note says that it has not`); continue; }
    const html = await Panel.regionSheet(r.id, null);
    const want = [];
    if (pic !== r) { borrowed++; want.push(pic ? `The picture is of ${rname(pic)}, the ` : !land[r.c] ? 'There is none for the country either, so the area’s first letter is shown instead.' : `The picture is the one used for the whole country: ${land[r.c]?.landmark}.`); }
    if (at !== r) { unplaced++; want.push(at ? `it has no pin and the map opens on ${rname(at)}` : 'it has no pin and the map opens on the country’s wine areas'); }
    for (const [mode, h] of [['Beginner', stripClass(html, 'expert-only')], ['Expert', stripClass(html, 'beginner-only')]]) {
      const text = h.replace(/<[^>]*>/g, ' ').replace(/&#39;/g, "'").replace(/&amp;/g, '&').replace(/&quot;/g, '"');
      for (const t of want) if (text.split(t).length !== 2) hits.push(`photo:${r.id}: ${mode} ${text.includes(t) ? 'says twice' : 'does not say'} “${t}”`);
    }
  }
  console.log(`Borrowed photos with a caption in both modes: ${borrowed}; areas without a position, opening on a larger area or the country: ${unplaced}`);
}

// three names off a longer official list are "3 of N", never a top three: that list's order is not a ranking (24 Dec 2026)
{
  const Panel = await import(`${ROOT}/app/panel.js`);
  let three = 0;
  for (const f of fs.readdirSync(path.join(ROOT, 'data/regions')).filter(f => f.endsWith('.json'))) {
    const r = JSON.parse(fs.readFileSync(path.join(ROOT, 'data/regions', f), 'utf8')), g = r.grapes;
    if (!(g?.principal?.length > 3) || g.lead?.length || g.no_lead) continue;
    const html = await Panel.regionSheet(r.id, null);
    for (const [mode, h] of [['Beginner', stripClass(html, 'expert-only')], ['Expert', stripClass(html, 'beginner-only')]]) {
      const text = h.replace(/<[^>]*>/g, ' ').replace(/&nbsp;/g, ' ').replace(/\s+/g, ' ');
      if (/\btop (3|three)\b/i.test(text)) hits.push(`three:${r.id}: ${mode} calls the first three names of a list the top three`);
      const row = h.match(/<dt>Main grapes<\/dt><dd>([\s\S]*?)<\/dd>/)?.[1].replace(/&nbsp;/g, ' ').replace(/<[^>]*>/g, '');
      const at = row?.match(/^(.*?)\s*\((3 of .*)\)$/);
      if (!at) { if (!fs.existsSync(path.join(ROOT, `data/curated/${r.id}.json`))) hits.push(`three:${r.id}: ${mode} does not say that three of ${g.principal.length} grapes are shown`); continue; }
      if (mode === 'Beginner') three++;
      if (!new RegExp(`^3 of ${g.principal.length} (main grapes|grapes allowed), not a ranking; the full list is under Expert$`).test(at[2])) hits.push(`three:${r.id}: ${mode} label “${at[2]}”`);
    }
  }
  console.log(`Pages that show three grapes off a longer list and say that it is not a ranking: ${three}`);
}

// Wine colours and styles tell one story (review of 24 Dec 2026: Médoc's white beside a French text of 2011 that knew only red; White 1,256 on
// its page, 1,263 in the Filter):
//   a. the Wine styles list, the style's own page and the Filter show the same number of areas
//   b. an area whose wine list names a red, white, rosé or sparkling wine is listed under that style
//   c. a French original that names only red may not stand under a page with white unless it is marked as the older version, and the reverse
{
  const Styles = await import(`${ROOT}/app/styles.js`), Explore = await import(`${ROOT}/app/explore.js`), { styleAreas, fmt } = await import(`${ROOT}/app/util.js`);
  const S = JSON.parse(fs.readFileSync(path.join(ROOT, 'data/web/styles.json'), 'utf8')).styles, by = Object.fromEntries(S.map(s => [s.key, new Set(styleAreas(s))]));
  const { facets } = await Explore.loadFacets(), list = await Styles.stylesSheet(), shown = [];
  for (const s of S) {
    const n = by[s.key].size, filter = Explore.match(facets, { style: s.key }).ids.size, page = await Styles.styleSheet(s.key, async ids => `<i data-n="${ids.length}"></i>`);
    const head = page.match(/<p class="sub">([\d,]+) areas?/)?.[1], row = list.match(new RegExp(`href="#/s/${s.key}"[^>]*><b>[^<]*</b> · ([\\d,]+) area`))?.[1];
    const linked = [...page.matchAll(/data-n="(\d+)"/g)].reduce((t, m) => t + +m[1], 0);
    if (head !== fmt(n) || row !== fmt(n) || filter !== n || linked !== n) hits.push(`styles:${s.key}: page says ${head}, list ${row}, Filter ${filter}, areas linked ${linked}, all should be ${n}`);
    if (s.ids.length !== n && !page.includes(`The Filter counts the same ${fmt(n)}.`)) hits.push(`styles:${s.key}: the page does not say what its ${n} are made of`);
    shown.push(`${s.key} ${n}`);
  }
  let olds = 0;
  for (const f of fs.readdirSync(path.join(ROOT, 'data/wines'))) {
    const w = JSON.parse(fs.readFileSync(path.join(ROOT, 'data/wines', f), 'utf8')), L = w.styles?.list || [];
    if (!w.id) continue;
    const cols = new Set(L.map(x => x.colour === 'rosé' ? 'rose' : x.colour).filter(c => ['red', 'white', 'rose'].includes(c)));
    if (L.some(x => x.kinds?.includes('sparkling'))) cols.add('sparkling');
    for (const c of cols) if (!by[c].has(w.id)) hits.push(`styles:${w.id}: its wine list names a ${c} wine, but the ${c} style page and the Filter leave it out`);
    const t = JSON.parse(fs.readFileSync(path.join(ROOT, `data/regions/${w.id}.json`), 'utf8')).official_texts?.wine;
    if (t?.original_older) olds++;
    if (t?.lang !== 'fr' || !t.original || t.original_older) continue;
    for (const x of t.original.split(/(?<=[.!?])\s+/)) {   // only a sentence that says which wines the name is for
      if (!/réservée?s? aux (?:différents )?vins|vins sont des vins/i.test(x) || /mention|doux naturels/i.test(x)) continue;
      const red = /\brouges?\b/i.test(x), white = /\bblancs?\b/i.test(x);
      if (cols.has('white') && red && !white) hits.push(`original:${w.id}: the page lists white wine, its French original is for red only`);
      if (cols.has('red') && white && !red) hits.push(`original:${w.id}: the page lists red wine, its French original is for white only`);
    }
  }
  console.log(`Areas per wine style, the same on the list, the page and the Filter: ${shown.join(', ')}; older originals marked as such: ${olds}`);
}

// R2 (ta-v10-214) Wine/Data gates: fame adjectives, 437 curated template parity + flagship history, and 70-query exact search regression
{
  const FAME_RE = /\b(famous|famed|renowned|legendary|iconic|prestigious|celebrated|world-famous|acclaimed|revered|storied|illustrious|world-renowned|beloved|coveted|prized|fabulous)\b/i;
  const curatedList = JSON.parse(fs.readFileSync(path.join(ROOT, 'data/web/curated.json'), 'utf8'));
  let fameHits = 0, parityMiss = 0, histMiss = 0;
  for (const id of curatedList) {
    const c = JSON.parse(fs.readFileSync(path.join(ROOT, `data/curated/${id}.json`), 'utf8'));
    for (const k of ['area', 'grapes', 'levels', 'foods']) {
      if (!(k in c)) { hits.push(`r2-parity:${id}: missing required key "${k}"`); parityMiss++; }
    }
    if (c.foods?.length && (!c.food || c.food.na)) hits.push(`food-tags:${id}: in the food filter while its own food line names no dish`);
    for (const [k, v] of Object.entries(c)) {
      if (k === 'id' || k === 'kind' || k === 'checked') continue;
      const t = typeof v === 'string' ? v : (v && typeof v.text === 'string' ? v.text : '');
      const m = t.match(FAME_RE);
      if (m) { hits.push(`r2-fame:${id}.${k}: fame adjective "${m[0]}" not allowed`); fameHits++; }
    }
    const reg = JSON.parse(fs.readFileSync(path.join(ROOT, `data/regions/${id}.json`), 'utf8'));
    if (!reg.history || !reg.history.text) { hits.push(`r2-history:${id}: curated region missing history in data/regions`); histMiss++; }
  }
  const Search = await import(`${ROOT}/app/search.js`);
  await Search.load();
  const R2_SEARCH_70 = [
    ['Jura', 'region', 'fr-cotes-du-jura'],
    ['Znojmo', 'region', 'cz-znojmo'],
    ['San Rafael', 'region', 'ar-san-rafael-doc'],
    ['Río Negro', 'region', 'ar-rio-negro'],
    ['Luján de Cuyo', 'region', 'ar-lujan-de-cuyo'],
    ['Vale dos Vinhedos', 'region', 'br-vale-dos-vinhedos'],
    ['Burgundy', 'region', 'fr-bourgogne'],
    ['Champagne', 'region', 'fr-champagne'],
    ['Barolo', 'region', 'it-barolo'],
    ['Chablis', 'region', 'fr-chablis'],
    ['Napa Valley', 'region', 'us-napa-valley'],
    ['Napa', 'region', 'us-napa-valley'],
    ['Barossa Valley', 'region', 'au-barossa-valley'],
    ['Marlborough', 'region', 'nz-marlborough'],
    ['Mendoza', 'region', 'ar-mendoza'],
    ['Stellenbosch', 'region', 'za-stellenbosch'],
    ['Rioja', 'region', 'es-rioja'],
    ['Mosel', 'region', 'de-mosel'],
    ['Bordeaux', 'region', 'fr-bordeaux'],
    ['Hermitage', 'region', 'fr-hermitage'],
    ['Prosecco', 'region', 'it-prosecco'],
    ['Chianti Classico', 'region', 'it-chianti-classico'],
    ['Chianti', 'region', 'it-chianti'],
    ['Sancerre', 'region', 'fr-sancerre'],
    ['Pauillac', 'region', 'fr-pauillac'],
    ['Sauternes', 'region', 'fr-sauternes'],
    ['Tokaj', 'region', 'hu-tokaj'],
    ['Priorat', 'region', 'es-priorat'],
    ['Vouvray', 'region', 'fr-vouvray'],
    ['Cahors', 'region', 'fr-cahors'],
    ['Bandol', 'region', 'fr-bandol'],
    ['Tavel', 'region', 'fr-tavel'],
    ['Morgon', 'region', 'fr-morgon'],
    ['Condrieu', 'region', 'fr-condrieu'],
    ['Cornas', 'region', 'fr-cornas'],
    ['Gattinara', 'region', 'it-gattinara'],
    ['Taurasi', 'region', 'it-taurasi'],
    ['Wachau', 'region', 'at-wachau'],
    ['Kamptal', 'region', 'at-kamptal'],
    ['Kremstal', 'region', 'at-kremstal'],
    ['Rheingau', 'region', 'de-rheingau'],
    ['Pfalz', 'region', 'de-pfalz'],
    ['Nahe', 'region', 'de-nahe'],
    ['Bairrada', 'region', 'pt-bairrada'],
    ['Douro', 'region', 'pt-douro'],
    ['Ribera del Duero', 'region', 'es-ribera-del-duero'],
    ['Rías Baixas', 'region', 'es-rias-baixas'],
    ['Cava', 'region', 'es-cava'],
    ['Okanagan Valley', 'region', 'ca-okanagan-valley'],
    ['Swartland', 'region', 'za-swartland'],
    ['Central Otago', 'region', 'nz-central-otago'],
    ['Sherry', 'region', 'es-jerez-xeres-sherry'],
    ['Jerez', 'region', 'es-jerez-xeres-sherry'],
    ['Porto', 'region', 'pt-porto'],
    ['Madeira', 'region', 'pt-madeira'],
    ['Meursault', 'region', 'fr-meursault'],
    ['Margaux', 'region', 'fr-margaux'],
    ['Saint-Julien', 'region', 'fr-saint-julien'],
    ['Saint-Estèphe', 'region', 'fr-saint-estephe'],
    ['Pessac-Léognan', 'region', 'fr-pessac-leognan'],
    ['Côte-Rôtie', 'region', 'fr-cote-rotie'],
    ['Châteauneuf-du-Pape', 'region', 'fr-chateauneuf-du-pape'],
    ['Savennières', 'region', 'fr-savennieres'],
    ['Chinon', 'region', 'fr-chinon'],
    ['Sauvignon Blanc', 'grape', 'sauvignon-blanc'],
    ['Shiraz', 'grape', 'syrah'],
    ['Pinot Grigio', 'grape', 'pinot-gris'],
    ['Garnacha', 'grape', 'garnacha-tinta'],
    ['Cot', 'grape', 'cot'],
    ['Nebbiolo', 'grape', 'nebbiolo'],
  ];
  for (const [q, k, id] of R2_SEARCH_70) {
    const res = Search.query(q, 5);
    if (!res[0] || res[0].k !== k || res[0].id !== id) {
      hits.push(`r2-search:${q}: expected ${k}:${id} #1, got ${res[0] ? `${res[0].k}:${res[0].id} (${res[0].t})` : 'none'}`);
    }
  }
  console.log(`R2 gates: ${curatedList.length} curated parity/fame/history checked (fame=${fameHits}, parity=${parityMiss}, hist=${histMiss}), ${R2_SEARCH_70.length} exact search checks`);
}

// Group A gates (ta-v10-434): exact-token national_tier parity across region JSON, web/regions.json, and search.json,
// plus single-source-of-truth parity between data/countries.json and data/web/countries.json.
{
  const webRegs = JSON.parse(fs.readFileSync(path.join(ROOT, 'data/web/regions.json'), 'utf8'));
  const searchByReg = new Map(JSON.parse(fs.readFileSync(path.join(ROOT, 'data/web/search.json'), 'utf8')).filter(x => x.k === 'region').map(x => [x.id, x]));
  let ntChecked = 0;
  for (const wr of webRegs) {
    const rec = JSON.parse(fs.readFileSync(path.join(ROOT, `data/regions/${wr.id}.json`), 'utf8'));
    const cl = rec.classification || {};
    const wantNt = (cl.national_tier && (cl.national_tier_source || (rec.country === 'FR' && /DGC/.test(cl.level || '')))) ? cl.national_tier : null;
    if ((wr.nt || null) !== wantNt) {
      hits.push(`nt-parity:${wr.id}: web.nt=${JSON.stringify(wr.nt || null)} != expected ${JSON.stringify(wantNt)}`);
    }
    if (wantNt) {
      ntChecked++;
      const si = searchByReg.get(wr.id);
      const firstTok = si?.s ? si.s.split(' · ')[0] : null;
      if (firstTok !== wantNt) {
        hits.push(`nt-search-exact:${wr.id}: search subtitle token ${JSON.stringify(firstTok)} !== ${JSON.stringify(wantNt)}`);
      }
    }
  }
  const masterC = new Map(JSON.parse(fs.readFileSync(path.join(ROOT, 'data/countries.json'), 'utf8')).map(c => [c.iso2, c]));
  const webC = JSON.parse(fs.readFileSync(path.join(ROOT, 'data/web/countries.json'), 'utf8'));
  for (const wc of webC) {
    const mc = masterC.get(wc.iso);
    if (!mc) { hits.push(`country-parity:${wc.iso}: missing from data/countries.json`); continue; }
    if (JSON.stringify(mc.region_register) !== JSON.stringify(wc.register)) {
      hits.push(`country-parity:${wc.iso}: data/countries.json region_register differs from data/web/countries.json`);
    }
    if (JSON.stringify(mc.oiv) !== JSON.stringify(wc.oiv)) {
      hits.push(`country-parity:${wc.iso}: data/countries.json oiv differs from data/web/countries.json`);
    }
  }
  console.log(`Group A gates: ${ntChecked} exact-token national_tier checks + ${webC.length} country master/web parity checks`);
}

if (hits.length) {
  console.error(`Content gate: ${hits.length} item(s) must not be published:\n` + hits.slice(0, 60).join('\n'));
  process.exit(1);
}
console.log(`Content gate: passed (${nData} data files, ${nCode} app files, ${countriesList.length} countries, ${sampleRegions.length} regions/subregions, ${sampleGrapes.length} grapes, ${EXPECTED_SEARCH.length} search checks, garble gate + self-test, Batch 4, 5, 6, 7, 8, 9, 10, 11 and 12 checks, price self-test, and all grapes origin-centered).`);
