// Shared helpers: data loading (memoised), normalisation, UTM projection, HTML escaping.
const cache = new Map();
export function getJSON(url) {
  if (!cache.has(url)) {
    const p = fetch(url, { cache: 'no-cache' }).then(r => { if (!r.ok) throw new Error(`${url}: HTTP ${r.status}`); return r.json(); });
    // a failed fetch is forgotten, so the next call (e.g. Retry) fetches again instead of reusing the rejection
    p.catch(() => { if (cache.get(url) === p) cache.delete(url); });
    cache.set(url, p);
  }
  return cache.get(url);
}
/** Folder of a terrain tile. Tiles that did not fit on the main GitHub Pages site (1 GB limit) are served by two more
 * Pages sites of the same account (same origin, so the service worker caches them like any other tile); the lists are in
 * data/web/tile_sites.json, written by tools/tile_sites.py. Anywhere else (local copy, tests) every tile is local. */
export async function tileBase(id) {
  const sites = await getJSON('data/web/tile_sites.json').catch(() => null);
  if (sites && location.hostname.endsWith('github.io')) {
    if (sites.third_base && (sites.third || []).includes(id)) return `${sites.third_base}${id}/`;
    if (sites.remote_base && (sites.remote || []).includes(id)) return `${sites.remote_base}${id}/`;
  }
  return `data/web/tiles/${id}/`;
}
export const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));

/** Accent-insensitive, case-insensitive form; matches pipeline/src/build_web.py:norm(). */
export function norm(s) {
  return (s || '').normalize('NFKD').replace(/\p{M}/gu, '').toLowerCase().replace(/[^\p{L}\p{N}]+/gu, ' ').trim();
}

export const reducedMotion = () => matchMedia('(prefers-reduced-motion: reduce)').matches;

/** WGS84 lon/lat -> UTM easting/northing for an EPSG:326zz/327zz code (Krüger series, accurate to mm in-zone). */
export function makeUTM(crs) {
  const code = +String(crs).split(':')[1];
  const south = code >= 32700, zone = code % 100;
  const a = 6378137, f = 1 / 298.257223563, k0 = 0.9996;
  const n = f / (2 - f), A = a / (1 + n) * (1 + n * n / 4 + n ** 4 / 64);
  const al = [n / 2 - 2 * n * n / 3 + 5 * n ** 3 / 16, 13 * n * n / 48 - 3 * n ** 3 / 5, 61 * n ** 3 / 240];
  const lon0 = ((zone - 1) * 6 - 180 + 3) * Math.PI / 180;
  const e = Math.sqrt(f * (2 - f));
  return (lon, lat) => {
    const phi = lat * Math.PI / 180, lam = lon * Math.PI / 180 - lon0;
    const t = Math.sinh(Math.atanh(Math.sin(phi)) - e * Math.atanh(e * Math.sin(phi)));
    const xi = Math.atan2(t, Math.cos(lam)), eta = Math.atanh(Math.sin(lam) / Math.sqrt(1 + t * t));
    let E = eta, N = xi;
    for (let j = 1; j <= 3; j++) { E += al[j - 1] * Math.cos(2 * j * xi) * Math.sinh(2 * j * eta); N += al[j - 1] * Math.sin(2 * j * xi) * Math.cosh(2 * j * eta); }
    return [500000 + k0 * A * E, (south ? 10000000 : 0) + k0 * A * N];
  };
}

export function fmt(n, d = 0) { return n == null || Number.isNaN(n) ? '—' : Number(n).toLocaleString('en', { maximumFractionDigits: d, minimumFractionDigits: d }); }

export const httpsUrl = u => (u && /^http:\/\//i.test(u) ? u.replace(/^http:\/\//i, 'https://') : u);

export function srcList(sources) {
  if (!sources?.length) return '';
  const seen = new Set();
  const normKey = s => (s.url ? s.url.replace(/^http:\/\//i, 'https://').replace(/\/+$/, '') : s.title);
  // one source per line, wrapped in full (never cut off), so long official titles stay readable on a phone
  const items = sources.filter(s => { const k = normKey(s); if (seen.has(k)) return false; seen.add(k); return true; })
    .map(s => `${s.url ? `<a href="${esc(httpsUrl(s.url))}" target="_blank" rel="noopener">${esc(s.title || s.publisher)}</a>` : esc(s.title || s.publisher)}` +
      ` (${esc(s.publisher)}${s.accessed ? ', accessed ' + esc(s.accessed) : ''}${s.tier ? ', ' + esc(s.tier) : ''})`);
  return items.length === 1 ? `<div class="src srcs">Source: ${items[0]}</div>`
    : `<div class="src srcs">Sources:<ul>${items.map(x => `<li>${x}</li>`).join('')}</ul></div>`;
}

/** Heights in metres from a height tile's RGBA pixels (see pipeline/src/tile_codec.py). Two forms: plain
 *  code = R*256 + G, or (meta.height_predictor === 'med') the zigzag residual G*256 + R of the MED predictor. */
export function decodeHeights(px, W, H, meta) {
  const step = meta.height_step_dm || 1, base = meta.base_dm, h = new Float32Array(W * H);
  if (meta.height_predictor !== 'med') {
    for (let i = 0, k = 0; i < W * H; i++, k += 4) h[i] = ((px[k] << 8 | px[k + 1]) * step + base) / 10;
    return h;
  }
  const c = new Int32Array(W * H);
  for (let y = 0, i = 0; y < H; y++) for (let x = 0; x < W; x++, i++) {
    const k = i * 4, z = px[k + 1] << 8 | px[k], r = z & 1 ? -((z + 1) >> 1) : z >> 1;
    let p;
    if (y === 0) p = x ? c[i - 1] : 0;
    else if (x === 0) p = c[i - W];
    else {
      const a = c[i - 1], b = c[i - W], d = c[i - W - 1], mx = a > b ? a : b, mn = a > b ? b : a;
      p = d >= mx ? mn : d <= mn ? mx : a + b - d;
    }
    c[i] = p + r;
    h[i] = (c[i] * step + base) / 10;
  }
  return h;
}

/** Middle East, North Africa and the Caucasus: every place name is shown in English (or its Latin transliteration),
 *  with no Arabic-only or other-script label (sim test, 16 Dec 2026). The local spelling stays in the data. */
export const LATIN_ONLY = new Set(['AM', 'AZ', 'CY', 'DZ', 'EG', 'GE', 'IL', 'IQ', 'IR', 'JO', 'LB', 'LY', 'MA', 'PS', 'SY', 'TN', 'TR']);
const NON_LATIN = /[^\u0000-ɏḀ-ỿ -⁯₠-⃏\s]/u;
export const nonLatin = s => NON_LATIN.test(s || '');
/** A region's display name (regions.json row): transliteration, else English where the local name is in another
 *  script, else the local name. */
// a region whose stored id is unreadable gets a plain address: #/r/jp-yamanashi opens the page stored as jp-shan-li
// (the Chinese reading of 山梨, as the UK register spells it); old links keep working
const PLAIN_ID = { 'jp-shan-li': 'jp-yamanashi' };
export const plainId = id => PLAIN_ID[id] || id;
export const storedId = id => Object.keys(PLAIN_ID).find(k => PLAIN_ID[k] === id) || id;
export const rname = r => !r ? '' : r.tr || (r.en && nonLatin(r.local) ? r.en : r.local) || r.en || r.id || '';
/** The same for a region file's name object ({local, translit, en}). */
export const nname = n => !n ? '' : n.translit || (n.en && nonLatin(n.local) ? n.en : n.local) || n.en || '';
/** A secondary (local-script) label, left out in the countries above when it is not in Latin script. */
export const localAlt = (s, iso) => s && LATIN_ONLY.has(iso) && nonLatin(s) ? '' : (s || '');
/** A level label without a non-Latin gloss in the countries above, e.g. 'Appellation of origin (ადგილ...)'. */
export const lvlName = (s, iso) => s && LATIN_ONLY.has(iso) ? s.replace(/\s*\([^)]*\)/g, m => nonLatin(m) ? '' : m).trim() : (s || '');

// Notes written while the data was built can name the build's own files ("saved as pipeline/raw/...") or its data
// fields ("min_total_alcohol", "left null"). Shown to readers, those sentences go and the field names become words.
const FIELD = { min_total_alcohol: 'the minimum total alcohol', min_natural_alcohol: 'the minimum natural alcohol',
  min_must_weight: 'the minimum must weight', min_ageing_months: 'the minimum ageing', wood_months: 'the time in wood',
  bottle_months: 'the time in bottle', counted_from: 'the start of the ageing count', alcohol_by_mass: 'alcohol by mass',
  styles_omitted: 'the count of omitted styles', gdd_winkler: 'Winkler GDD' };
export function plainNote(t) {
  if (!t || typeof t !== 'string') return t || '';
  let s = t;
  if (/pipeline\//.test(s)) {
    s = s.replace(/Text in pipeline\/\S+ \(OCR for scanned files\)\./, 'Scanned pages were read by OCR (machine text recognition).');
    s = s.replace(/\s*\((?:[^()]*?)pipeline\/[^()]*\)/g, ''); // a bracketed file reference
    s = s.split(/(?<=[.;])\s+/).filter(x => !/pipeline\//.test(x)).join(' ').trim();
    s = s.replace(/;$/, '.');
  }
  s = s.replace(/\b([a-z]+(?:_[a-z]+)+)\s*=\s*(\d+(?:\.\d+)?)/g, (m, k, v) => FIELD[k] ? `${FIELD[k]} as ${v}${/_months$/.test(k) ? ' months' : ''}` : m)
    .replace(/(\b[A-ZÀ-Ý][\wÀ-ÿ]* )?\b([a-z]+(?:_[a-z]+)+) (\d+(?:\.\d+)?)\b/g, (m, w, k, v) => FIELD[k] ? `${w ? w.trim() + ': ' : ''}${w ? FIELD[k].replace(/^the /, '') : FIELD[k]} of ${v}${/_months$/.test(k) ? ' months' : ''}` : m)
    .replace(/\b(min_total_alcohol|min_natural_alcohol|min_must_weight|min_ageing_months|wood_months|bottle_months|counted_from|alcohol_by_mass|styles_omitted|gdd_winkler)\b/g, k => FIELD[k])
    .replace(/\b(?:is |are |was )?left null\b/g, m => m.startsWith('are') ? 'are not given' : 'not given')
    .replace(/\bis null\b/g, 'is not given').replace(/\bnull\b/g, 'not given')
    .replace(/\bgiven kind '(\w+)'/g, "given the style '$1'")
    .replace(/\bso ((?:the )?[a-z][a-z ]*?) not given/g, (m, x) => /\b(are|is|was)$/.test(x) ? m : `so ${x} is not given`);
  return s.replace(/\s{2,}/g, ' ').trim();
}
export const escN = t => esc(plainNote(t));

/** VIVC writes countries in capitals: "UNITED STATES OF AMERICA" becomes "United States of America". */
export const countryCase = c => c.toLowerCase().replace(/(^|[\s\-(/])(\p{L}+)/gu, (m, gap, w) => gap + (gap && /^(of|and|the)$/.test(w) ? w : w[0].toUpperCase() + w.slice(1)));

// ---------------------------------------------------------------- areas that borrow a picture or a view
// Two old satellite crops are mostly night-black or empty sea (checked by mean brightness, 17 Dec 2026) and are never shown.
const DARK = new Set(['cl-rapa-nui-isla-de-pascua', 'za-western-cape']);
/** The file name of an area's own round photo: its own crop (tools/area_thumbs.py), else its 3D tile, else its flat satellite view. */
export const ownPhoto = r => { const t = r?.th || r?.tile || r?.sat; return t && !DARK.has(t) ? t : ''; };
/** The first area, from `r` up through the areas it belongs to, that passes `ok`; null when none does. */
export function nearestArea(r, by, ok) {
  for (let x = r, d = 0; x && d <= 4; x = by.get(x.parent), d++) if (ok(x)) return x;
  return null;
}
export const placed = r => !!(r.xy || r.bbox);
const KIND = { 'WO ward': 'ward', 'WO district': 'district', 'WO region': 'region' };
/** Beginner and Expert: what the picture and the opening view show when they are not the area's own. It reads the same
 *  functions that choose them, so it cannot say anything else. `landmark` is the subject of the
 *  country's picture: '' when the country has none (a letter shows instead), null when the list could not be read. */
export function borrowedNote(r, by, landmark) {
  const kind = KIND[r.lvl] || 'area', out = [];
  const larger = x => `${rname(x)}, the ${KIND[x.lvl] || 'larger area'} it belongs to`;
  const pic = nearestArea(r, by, ownPhoto), at = nearestArea(r, by, placed);
  if (pic !== r) out.push(`This ${kind} has no photo of its own. ${pic ? `The picture is of ${larger(pic)}.`
    : landmark === '' ? 'There is none for the country either, so the area’s first letter is shown instead.'
      : `The picture is the one used for the whole country${landmark ? `: ${landmark}` : ''}.`}`);
  if (at !== r) out.push(`No confirmed position was found for this ${kind}, so it has no pin and the map opens on ${at ? at === pic ? rname(at) : larger(at) : 'the country’s wine areas'}.`);
  return out.join(' ');
}

/** Every area of a wine style: named by an official text, only lightly sparkling, or known from planting statistics.
 *  The Wine styles list, the style's own page, the map frame and the Filter all count with this, so they show one number. */
export const styleAreas = s => [...new Set([...s.ids, ...(s.semi || []), ...(s.typical || [])])];
