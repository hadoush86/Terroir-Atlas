// Phase 5 tools: filter sheet (grape, skin colour, category, soil, GDD band, altitude, classification, Old/New World),
// compare view (2-3 regions) and the elevation-profile chart. Facets come from data/web/facets.json (build_web.py):
// climate, soil and altitude exist only for regions with a terrain model; nothing is estimated for the rest.
import { getJSON, esc, norm, fmt, rname, styleAreas } from './util.js';
import { sommData, cmpShares, cmpLadder, cmpTaste } from './somm.js';

// WRB reference soil groups gathered into a few plain families for the filter (audit item 4); the WRB name stays
// beside each group so nothing is hidden.
export const SOIL_FAMILY = {
  'Young brown soils': ['Cambisols', 'Regosols', 'Umbrisols'],
  'Thin, stony soils': ['Leptosols'],
  'Clay soils': ['Luvisols', 'Vertisols', 'Alisols', 'Acrisols', 'Lixisols', 'Nitisols', 'Planosols', 'Stagnosols', 'Retisols'],
  'Lime and gypsum soils': ['Calcisols', 'Gypsisols', 'Durisols'],
  'Dark, humus-rich soils': ['Chernozems', 'Kastanozems', 'Phaeozems'],
  'Sandy soils': ['Arenosols', 'Podzols'],
  'River and wet soils': ['Fluvisols', 'Gleysols', 'Histosols'],
  'Volcanic soils': ['Andosols'],
  'Salty soils': ['Solonchaks', 'Solonetz'],
  'Tropical red soils': ['Ferralsols', 'Plinthosols'],
  'Man-made soils': ['Anthrosols', 'Technosols'],
};
const FAMILY_OF = Object.fromEntries(Object.entries(SOIL_FAMILY).flatMap(([f, l]) => l.map(c => [c, f])));
export const soilFamily = c => FAMILY_OF[c] || 'Other soils';
const soilMatch = (want, have) => want.startsWith('fam:') ? soilFamily(have) === want.slice(4) : have === want;

// Winkler regions in growing degree-days (base 10 °C, Apr–Oct / Oct–Apr), converted from the original °F bands.
export const WINKLER = [['Ia', 850, 1111], ['Ib', 1111, 1389], ['II', 1389, 1667], ['III', 1667, 1944], ['IV', 1944, 2222], ['V', 2222, 2700]];
// Winkler (1974) defined I–V; the Ia/Ib split for cool regions is from Jones et al. (2010), Am. J. Enol. Vitic. 61:313.
export const winklerOf = g => g == null ? null : (WINKLER.find(([, a, b]) => g >= a && g < b) || (g < 850 ? ['below Ia'] : ['V']))[0];

const DEF = { grape: null, skin: null, cat: null, soil: null, lvl: null, world: null, gdd: null, alt: null, style: null, country: null, food: null };
export const filter = { ...DEF };
export function resetFilter() { Object.assign(filter, DEF); }
export const activeCount = () => Object.values(filter).filter(v => v != null).length;

// Style (the atlas's style pages), country, and the food filter (Phase 2 rework; no prices, owner decision 17 Dec): food exists only
// where checked typical guidance has been written (data/web/curated_facets.json); nothing is guessed for the rest.
let facetsP = null;
export function loadFacets() {
  return (facetsP ||= Promise.all([getJSON('data/web/facets.json'), getJSON('data/web/regions.json'), getJSON('data/web/grapes.json'),
    getJSON('data/web/styles.json'), getJSON('data/web/curated_facets.json').catch(() => ({ food_tags: {}, regions: {} }))])
    .then(([facets, regs, grapes, st, cf]) => {
      for (const r of regs) if (facets[r.id]) facets[r.id].c = r.c;
      for (const s of st.styles) for (const id of styleAreas(s)) if (facets[id]) (facets[id].st ||= []).push(s.key);
      for (const [id, x] of Object.entries(cf.regions)) if (facets[id] && x.fd) facets[id].fd = x.fd;
      return { facets, regs, grapes, styles: st.styles.map(s => [s.key, s.key === 'sparkling' ? 'Sparkling, incl. lightly sparkling' : s.name]), foodTags: cf.food_tags };
    }));
}

/** Returns {ids: Set of matching region ids, nodata: number excluded only because a climate/soil/altitude value is not baked yet}. */
export function match(facets, f = filter) {
  const ids = new Set(); let nodata = 0;
  const needsTile = f.gdd || f.alt || f.soil;
  for (const [id, x] of Object.entries(facets)) {
    if (f.grape && !x.g?.includes(f.grape)) continue;
    if (f.skin && !x.sk?.includes(f.skin)) continue;
    if (f.cat && !x.cat?.includes(f.cat)) continue;
    if (f.lvl && x.lvl !== f.lvl) continue;
    if (f.world && x.w !== f.world) continue;
    if (f.style && !x.st?.includes(f.style)) continue;
    if (f.country && x.c !== f.country) continue;
    if (f.food && !x.fd?.includes(f.food)) continue;
    if (needsTile && x.gdd == null && x.alt == null && x.soil == null) { nodata++; continue; }
    if (f.soil && !(x.soil && soilMatch(f.soil, x.soil))) continue;
    if (f.gdd && (x.gdd == null || x.gdd < f.gdd[0] || x.gdd > f.gdd[1])) continue;
    if (f.alt && (x.alt == null || x.alt < f.alt[0] || x.alt > f.alt[1])) continue;
    ids.add(id);
  }
  return { ids, nodata };
}

/** The filter lists are drawn by the page, not the browser's own dropdown: Safari on a Mac let a mouse choice in the
 *  native list fall back to "Any" (review, v10.50 to v10.55), while keyboard and touch worked. One list now behaves the
 *  same for mouse, touch and keyboard. items: [[value, text]] or, for groups, [[groupName, [[value, text]]]]. */
function pick(id, key, label, items, cur, grouped = false) {
  const flat = grouped ? items.flatMap(([, l]) => l) : items;
  const curText = flat.find(([v]) => v === cur)?.[1] || 'Any';
  const o = (v, t) => `<li role="option" tabindex="-1" data-v="${esc(v)}" aria-selected="${v === (cur || '')}">${esc(t)}</li>`;
  const body = o('', 'Any') + (grouped
    ? items.map(([g, l]) => `<li role="presentation" class="pick-g">${esc(g)}</li>${l.map(([v, t]) => o(v, t)).join('')}`).join('')
    : items.map(([v, t]) => o(v, t)).join(''));
  return `<div class="pick" data-key="${key}"><span class="pick-l" id="${id}-l">${esc(label)}</span>
    <button type="button" class="pick-b" id="${id}" aria-haspopup="listbox" aria-expanded="false" aria-labelledby="${id}-l ${id}"
      data-v="${esc(cur || '')}">${esc(curText)}</button>
    <ul class="pick-list" role="listbox" aria-labelledby="${id}-l" hidden>${body}</ul></div>`;
}

function soilGroups(vals) {
  const fam = new Map();
  for (const [v, n] of vals) { const f = soilFamily(v); if (!fam.has(f)) fam.set(f, []); fam.get(f).push([v, n]); }
  return [...fam].sort((a, b) => b[1].reduce((s, x) => s + x[1], 0) - a[1].reduce((s, x) => s + x[1], 0))
    .map(([f, l]) => [f, [['fam:' + f, `All ${f.toLowerCase()} (${l.reduce((s, x) => s + x[1], 0)})`], ...l.map(([v, n]) => [v, `${v} (${n})`])]]);
}
export async function filterSheet() {
  const { facets, regs, grapes, styles, foodTags } = await loadFacets();
  const vals = k => { const s = new Map(); for (const x of Object.values(facets)) for (const v of [].concat(x[k] ?? [])) s.set(v, (s.get(v) || 0) + 1); return [...s].sort((a, b) => b[1] - a[1]); };
  const { ids, nodata } = match(facets);
  const name = Object.fromEntries(regs.map(r => [r.id, r]));
  const cn = Object.fromEntries((await getJSON('data/web/countries.json')).map(c => [c.iso, c.name]));
  const byName = (a, b) => (rname(a)).localeCompare(rname(b));
  const num = k => (a, b) => (facets[a.id]?.[k] ?? -1e9) === (facets[b.id]?.[k] ?? -1e9) ? byName(a, b) : (facets[b.id]?.[k] ?? -1e9) - (facets[a.id]?.[k] ?? -1e9);
  const SORTS = { name: byName, country: (a, b) => (cn[a.c] || a.c).localeCompare(cn[b.c] || b.c) || byName(a, b), gdd: num('gdd'), alt: num('alt') };
  const list = [...ids].map(id => name[id]).filter(Boolean).sort(SORTS[fview.sort] || byName);
  lastList = list.map(r => [rname(r), cn[r.c] || r.c, r.lvl, facets[r.id]?.gdd ?? '', facets[r.id]?.alt ?? '', `#/r/${r.id}`]);
  const gname = filter.grape ? grapes[filter.grape]?.[0] : '';
  const g = filter.gdd || [850, 2700], a = filter.alt || [0, 1500];
    const total = Object.keys(facets).length;
  return `<h1>Filter regions</h1>
  <p class="note">Results update as soon as you change a choice.</p>
  <dl class="fcounts" id="f-count" aria-live="polite">
    <div><dt>Matching</dt><dd>${activeCount() ? fmt(ids.size) : 'All'}</dd></div>
    <div><dt>Regions in the atlas</dt><dd>${fmt(total)}</dd></div>
    ${nodata ? `<div><dt>Left out: no climate, soil or altitude data</dt><dd>${fmt(nodata)}</dd></div>` : ''}
    <div><dt>Filters on</dt><dd>${activeCount() || 'None'}</dd></div></dl>
  <form id="filters" class="filters" data-no-submit="1">
    <label for="f-grape">Grape (permitted by the rules)</label>
      <input id="f-grape" value="${esc(gname)}" placeholder="Type a grape, e.g. Nebbiolo" autocomplete="off" autocapitalize="off" spellcheck="false"
        role="combobox" aria-autocomplete="list" aria-controls="f-sugg" aria-expanded="false">
      <ul id="f-sugg" class="fsugg" role="listbox" aria-label="Matching grapes" hidden></ul>
      <p class="note" id="f-grape-hint" hidden></p>
    ${pick('f-style', 'style', 'Wine style', styles.map(([k, n]) => [k, `${n} (${fmt(vals('st').find(v => v[0] === k)?.[1] || 0)})`]), filter.style)}
    ${pick('f-country', 'country', 'Country', vals('c').map(([v, n]) => [v, `${cn[v] || v} (${n})`]).sort((a, b) => a[1].localeCompare(b[1])), filter.country)}
    ${pick('f-food', 'food', 'Goes with (typical)', Object.entries(foodTags).map(([k, t]) => [k, `${t} (${vals('fd').find(v => v[0] === k)?.[1] || 0})`]), filter.food)}
    <p class="note">Goes with covers ${fmt(Object.values(facets).filter(x => x.fd).length)} regions so far.</p>
    ${pick('f-skin', 'skin', 'Permitted grape skin colour', [['white', 'White (blanc)'], ['black', 'Black (noir)'], ['grey/pink', 'Grey or pink (gris, rose)']], filter.skin)}
    ${pick('f-cat', 'cat', 'Product category (EU)', vals('cat').map(([v, n]) => [v, `${v} (${n})`]), filter.cat)}
    ${pick('f-lvl', 'lvl', 'Classification', vals('lvl').map(([v, n]) => [v, `${v} (${n})`]), filter.lvl)}
    ${pick('f-world', 'world', 'Old or New World', [['old', 'Old World'], ['new', 'New World']], filter.world)}
    ${pick('f-soil', 'soil', 'Dominant soil (SoilGrids)', soilGroups(vals('soil')), filter.soil, true)}
    <fieldset><legend>Growing degree-days (Winkler) <output id="o-gdd">${filter.gdd ? `${g[0]}–${g[1]}` : 'any'}</output></legend>
      <div class="bands" role="group" aria-label="Winkler region">${WINKLER.map(([n, lo, hi]) => `<button type="button" class="chip sm" data-band="${lo},${hi}"
        aria-pressed="${!!filter.gdd && filter.gdd[0] === lo && filter.gdd[1] === hi}">${n}</button>`).join('')}</div>
      <div class="range2"><input type="range" id="f-gdd0" min="850" max="2700" step="10" value="${g[0]}" aria-label="Minimum growing degree-days">
        <input type="range" id="f-gdd1" min="850" max="2700" step="10" value="${g[1]}" aria-label="Maximum growing degree-days"></div></fieldset>
    <fieldset><legend>Vineyard altitude, m <output id="o-alt">${filter.alt ? `${a[0]}–${a[1]}` : 'any'}</output></legend>
      <div class="range2"><input type="range" id="f-alt0" min="0" max="1500" step="10" value="${a[0]}" aria-label="Minimum altitude in metres">
        <input type="range" id="f-alt1" min="0" max="1500" step="10" value="${a[1]}" aria-label="Maximum altitude in metres"></div></fieldset>
    <button type="button" class="rowbtn" id="f-reset">Clear all filters</button>
  </form>
  <p class="note">Counts beside each option show how many registered wine areas have published data for that field (not total wine production). Grape lists come from the EU product specifications (1,066 regions so far). Climate is TerraClimate 1991–2020 (version 1.1, over the vineyards only, where the old average took in mountains or land without vines),
   soil is SoilGrids 2.0, altitude is the Copernicus DEM over mapped vineyard parcels (or the whole area where none are mapped).
   These three filters cover the regions with terrain and climate data. GDD uses the monthly method: months with a mean below 10 °C count as zero, so cool regions whose spring and autumn means sit near 10 °C (for example Central Otago) read clearly lower than published daily-data GDD, and may fall below Winkler Ia.</p>
  <div id="f-results"><h2>Matching regions (${list.length > fview.shown ? `${fmt(fview.shown)} of ${fmt(list.length)}` : fmt(list.length)})</h2>
  ${list.length ? `<div class="f-tools"><label for="f-sort">Sort by</label> <select id="f-sort">${[['name', 'Name'], ['country', 'Country'], ['gdd', 'Warmest first (GDD)'], ['alt', 'Highest first']].map(([v, t]) => `<option value="${v}"${fview.sort === v ? ' selected' : ''}>${t}</option>`).join('')}</select>
    <button type="button" class="chip sm" data-fcsv>Save list (CSV)</button></div>` : ''}
  ${list.slice(0, fview.shown).map(r => { const x = facets[r.id]; return `<button class="rowbtn" data-go="#/r/${esc(r.id)}">${esc(rname(r))}
     <span class="src">${esc(cn[r.c] || r.c)} · ${esc(r.lvl)}${x.gdd != null ? ` · ${fmt(x.gdd)} GDD (${winklerOf(x.gdd)})` : ''}${x.alt != null ? ` · ${fmt(x.alt)} m` : ''}</span></button>`; }).join('')
    || `<p class="note">No wine area matches all active filters. Try clearing one filter, or reset all filters below.</p>
        <p><button type="button" class="rowbtn" data-freset>Clear all filters and show all areas</button></p>
        <p><a class="link" href="#/regions">Browse curated regions ›</a> · <a class="link" href="#/s">Browse by wine style ›</a></p>`}
  ${list.length > fview.shown ? `<button type="button" class="rowbtn" data-fmore>Show ${fmt(Math.min(100, list.length - fview.shown))} more</button>` : ''}</div>`;
}

// result list view (Phase 5: the list stopped at 150): sort, 100 at a time, and a CSV of the whole list. Not filters,
// so they never count as "Filters on".
const fview = { sort: 'name', shown: 100 };
let lastList = [];
export const fviewReset = () => { fview.shown = 100; };
function saveCsv() {
  const q = v => {
    const s = String(v ?? '');
    const safe = /^[=+\-@\t\r]/.test(s) ? "'" + s : s;
    return /[",\n\r]/.test(safe) ? `"${safe.replace(/"/g, '""')}"` : safe;
  };
  const base = location.href.split('#')[0];
  const rows = [['Region', 'Country', 'Kind of name', 'Growing degree-days', 'Altitude (m)', 'Link'], ...lastList.map(r => [...r.slice(0, 5), base + r[5]])];
  const blob = new Blob(['\ufeff' + rows.map(r => r.map(q).join(',')).join('\r\n')], { type: 'text/csv' });
  const a = document.createElement('a'); a.href = URL.createObjectURL(blob); a.download = 'terroir-atlas-regions.csv';
  document.body.append(a); a.click(); a.remove(); setTimeout(() => URL.revokeObjectURL(a.href), 4000);
}

/** Wire the filter form; onChange re-renders the sheet and the globe dots. */
export function bindFilter(root, grapes, onChange, facets = {}) {
  const form = root.querySelector('#filters'); if (!form) return;
  bindPicks(form, onChange);
  if (!root.dataset.fview) { // once per sheet: the results block is replaced on each change, so listen above it
    root.dataset.fview = '1';
    root.addEventListener('click', e => {
      if (e.target.closest('[data-fmore]')) { fview.shown += 100; root._fchange?.({ keepView: true }); }
      else if (e.target.closest('[data-fcsv]')) saveCsv();
      else if (e.target.closest('[data-freset]')) { resetFilter(); root._fchange?.({ reset: true }); }
    });
    root.addEventListener('change', e => { if (e.target.id === 'f-sort') { fview.sort = e.target.value; root._fchange?.({ keepView: true }); } });
  }
  root._fchange = onChange;
  // grape: suggestions as you type; a name only applies when it is a real grape, and while a name is half-typed the
  // old results are hidden with a plain hint, never silently replaced by all regions
  const gi = form.querySelector('#f-grape'), sug = form.querySelector('#f-sugg'), hint = form.querySelector('#f-grape-hint');
  const res = { set hidden(v) { const e = root.querySelector('#f-results'); if (e) e.hidden = v; } }; // the results block is replaced on each change
  // the count beside each suggestion is the number of regions the filter will then show
  const per = new Map(); for (const x of Object.values(facets)) for (const g of x.g || []) per.set(g, (per.get(g) || 0) + 1);
  const all = Object.entries(grapes).filter(([id]) => per.get(id)).map(([id, v]) => ({ id, t: v[0], n: per.get(id), k: norm(v[0]) }));
  const pick = id => { filter.grape = id; onChange(); };
  const show = () => {
    const n = norm(gi.value);
    if (!n) { sug.hidden = true; hint.hidden = true; gi.setAttribute('aria-expanded', 'false'); if (res) res.hidden = false;
      if (filter.grape) pick(null); return; }
    const exact = all.find(x => x.k === n);
    const hits = all.filter(x => x.k.startsWith(n) || x.k.includes(' ' + n)).concat(all.filter(x => !x.k.startsWith(n) && !x.k.includes(' ' + n) && x.k.includes(n)))
      .slice(0, 8);
    sug.innerHTML = hits.map(x => `<li role="option" tabindex="-1" data-g="${esc(x.id)}">${esc(x.t)} <span class="src">${x.n} region${x.n === 1 ? '' : 's'}</span></li>`).join('');
    sug.hidden = !hits.length; gi.setAttribute('aria-expanded', String(!!hits.length));
    if (exact && exact.id === filter.grape) { hint.hidden = true; if (res) res.hidden = false; return; }
    hint.hidden = false; if (res) res.hidden = true;
    hint.textContent = hits.length ? `Choose a grape from the list to see its regions (${hits.length === 8 ? '8 or more' : hits.length} match “${gi.value.trim()}”).`
      : `No grape with a region in the atlas matches “${gi.value.trim()}”. Check the spelling, or try another name.`;
  };
  gi.addEventListener('input', show);
  gi.addEventListener('keydown', e => {
    if (e.key === 'Enter') { e.preventDefault(); const f = sug.querySelector('[data-g]'); if (f && !sug.hidden) pick(f.dataset.g); }
    else if (e.key === 'ArrowDown' && !sug.hidden) { e.preventDefault(); sug.querySelector('[data-g]')?.focus(); }
  });
  sug.addEventListener('click', e => { const li = e.target.closest('[data-g]'); if (li) pick(li.dataset.g); });
  sug.addEventListener('keydown', e => {
    const li = e.target.closest('[data-g]'); if (!li) return;
    if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); pick(li.dataset.g); }
    else if (e.key === 'ArrowDown') { e.preventDefault(); li.nextElementSibling?.focus(); }
    else if (e.key === 'ArrowUp') { e.preventDefault(); (li.previousElementSibling || gi).focus(); }
  });
  const pair = (a, b, key, out, unit = '') => {
    const ia = form.querySelector(a), ib = form.querySelector(b), o = form.querySelector(out);
    const upd = commit => {
      let lo = +ia.value, hi = +ib.value; if (lo > hi) [lo, hi] = [hi, lo];
      o.textContent = `${lo}–${hi}${unit}`;
      if (commit) { filter[key] = (lo === +ia.min && hi === +ia.max) ? null : [lo, hi]; onChange(); }
    };
    for (const i of [ia, ib]) { i.addEventListener('input', () => upd(false)); i.addEventListener('change', () => upd(true)); }
  };
  pair('#f-gdd0', '#f-gdd1', 'gdd', '#o-gdd'); pair('#f-alt0', '#f-alt1', 'alt', '#o-alt');
  form.querySelectorAll('[data-band]').forEach(b => b.addEventListener('click', () => {
    const v = b.dataset.band.split(',').map(Number);
    filter.gdd = filter.gdd && filter.gdd[0] === v[0] && filter.gdd[1] === v[1] ? null : v; onChange();
  }));
  form.querySelector('#f-reset').addEventListener('click', () => { resetFilter(); onChange({ reset: true }); });
}

let outside = null;
/** One handler set on the form serves every list, also after Clear all redraws them. */
function bindPicks(form, onChange) {
  const opts = ul => [...ul.querySelectorAll('[role=option]')];
  const close = (p, focusBtn) => { if (!p) return; const b = p.querySelector('.pick-b'), ul = p.querySelector('.pick-list');
    ul.hidden = true; b.setAttribute('aria-expanded', 'false'); p.classList.remove('open'); if (focusBtn) b.focus(); };
  const open = p => {
    for (const q of form.querySelectorAll('.pick.open')) if (q !== p) close(q);
    const b = p.querySelector('.pick-b'), ul = p.querySelector('.pick-list');
    ul.hidden = false; b.setAttribute('aria-expanded', 'true'); p.classList.add('open');
    const s = ul.querySelector('[aria-selected=true]') || opts(ul)[0]; s?.focus({ preventScroll: true });
    if (s) ul.scrollTop = s.offsetTop - ul.clientHeight / 2 + s.offsetHeight / 2;
    p.scrollIntoView({ block: 'nearest' });
  };
  const choose = li => {
    const p = li.closest('.pick'), b = p.querySelector('.pick-b'), key = p.dataset.key, v = li.dataset.v || null;
    for (const o of opts(p)) o.setAttribute('aria-selected', String(o === li));
    b.textContent = li.textContent; b.dataset.v = v || '';
    close(p, true);
    if (filter[key] !== v) { filter[key] = v; onChange(); }
  };
  form.addEventListener('click', e => {
    const li = e.target.closest('.pick [role=option]'); if (li) { choose(li); return; }
    const b = e.target.closest('.pick-b'); if (b) { const p = b.closest('.pick'); p.classList.contains('open') ? close(p) : open(p); }
  });
  form.addEventListener('keydown', e => {
    const b = e.target.closest('.pick-b');
    if (b && (e.key === 'ArrowDown' || e.key === 'ArrowUp')) { e.preventDefault(); open(b.closest('.pick')); return; }
    const li = e.target.closest('.pick [role=option]'); if (!li) return;
    const p = li.closest('.pick'), all = opts(p), i = all.indexOf(li);
    const go = j => { e.preventDefault(); all[Math.max(0, Math.min(all.length - 1, j))]?.focus(); };
    if (e.key === 'ArrowDown') go(i + 1); else if (e.key === 'ArrowUp') go(i - 1);
    else if (e.key === 'Home') go(0); else if (e.key === 'End') go(all.length - 1);
    else if (e.key === 'PageDown') go(i + 8); else if (e.key === 'PageUp') go(i - 8);
    else if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); choose(li); }
    else if (e.key === 'Escape') { e.preventDefault(); e.stopPropagation(); close(p, true); }
    else if (e.key === 'Tab') close(p);
    else if (e.key.length === 1 && /\S/.test(e.key)) { // type a letter to jump to the next item starting with it
      const k = e.key.toLowerCase(), n = all.length;
      for (let s = 1; s <= n; s++) { const o = all[(i + s) % n]; if (o.textContent.trim().toLowerCase().startsWith(k)) { go((i + s) % n); break; } }
    }
  });
  // a click or tap anywhere else closes an open list
  outside?.abort(); outside = new AbortController();
  document.addEventListener('pointerdown', e => { if (!form.isConnected) return; for (const p of form.querySelectorAll('.pick.open')) if (!p.contains(e.target)) close(p); }, { signal: outside.signal });
}

// ---------------------------------------------------------------- compare
const KEY = 'ta-compare';
export function compareList() { try { return JSON.parse(localStorage.getItem(KEY) || '[]'); } catch { return []; } }
export function toggleCompare(id) {
  let l = id === '*' ? [] : compareList();
  if (id !== '*') l = l.includes(id) ? l.filter(x => x !== id) : [...l, id].slice(-3);
  try { localStorage.setItem(KEY, JSON.stringify(l)); } catch {}
  return l;
}

export async function compareSheet(ids) {
  const { facets, regs, grapes } = await loadFacets();
  const cn = Object.fromEntries((await getJSON('data/web/countries.json')).map(c => [c.iso, c.name]));
  const recs = await Promise.all(ids.map(id => getJSON(`data/regions/${id}.json`).catch(() => null)));
  const sds = await Promise.all(ids.map(id => sommData(id).catch(() => null)));
  // typical guidance and planting statistics (Phase 2): what most New World areas have instead of legal limits
  const ix = async f => new Set(await getJSON(f).catch(() => []));
  const [cuIx, tyIx] = await Promise.all([ix('data/web/curated.json'), ix('data/web/typical.json')]);
  const cus = await Promise.all(ids.map(id => cuIx.has(id) ? getJSON(`data/curated/${id}.json`).catch(() => null) : null));
  const tys = await Promise.all(ids.map(id => tyIx.has(id) ? getJSON(`data/typical/${id}.json`).catch(() => null) : null));
  const R = ids.map((id, i) => ({ id, r: regs.find(x => x.id === id), f: facets[id] || {}, rec: recs[i], s: sds[i], cu: cus[i], ty: tys[i] })).filter(x => x.r);
  const rm = x => `<button type="button" class="chip sm" data-uncompare="${esc(x.id)}" aria-label="Remove ${esc(rname(x.r))} from compare">Remove</button>`;
  if (R.length < 2) return `<h1>Compare</h1><p>Add two or three regions with the <b>+ Compare</b> button on a region page.
    ${R.length ? `You have chosen ${R.length === 1 ? 'one' : R.length} so far — add one more to see them side by side.` : 'None chosen yet.'}</p>
    ${R.map(x => `<div class="cmp-item"><a class="rowbtn" href="#/r/${esc(x.id)}">${esc(rname(x.r))} <span class="src">${esc(cn[x.r.c] || x.r.c)}</span></a>${rm(x)}</div>`).join('')}
    ${R.length === 0 ? `<div class="empty-chips" role="group" aria-label="Try a starter comparison">
      <button type="button" class="chip sm" data-cmp-pair="fr-champagne,it-franciacorta">Champagne vs Franciacorta</button>
      <button type="button" class="chip sm" data-cmp-pair="it-barolo,it-barbaresco">Barolo vs Barbaresco</button>
      <button type="button" class="chip sm" data-cmp-pair="fr-bordeaux,us-napa-valley">Bordeaux vs Napa Valley</button>
    </div>` : ''}
    <p><a class="rowbtn" href="#/regions" style="text-decoration:none"><b>Browse curated regions</b> to pick areas to compare ›</a></p>
    <p><a class="rowbtn" href="#/f" style="text-decoration:none"><b>Filter wine areas</b> by grape, style, climate or altitude ›</a></p>`;
  const rules = x => x.rec?.styles?.rules || {};
  const PLAIN_LVL = { PDO: 'Protected origin name (PDO)', 'AOC/AOP': 'Protected origin name (AOC)', PGI: 'Protected regional name (PGI)',
    AVA: 'Official US wine area (AVA)', Region: 'Registered wine region', Zone: 'Registered wine zone', 'Registered GI': 'Registered wine region', 'I.G.': 'Registered wine region (I.G.)' };
  const cu = k => x => { const v = x.cu?.[k]; return v?.text ? esc(v.text) : v?.na ? `<span class="na">${esc(v.na)}</span>` : '—'; };
  const pc = v => v < 10 ? v.toFixed(1) : Math.round(v);
  const planted = x => x.ty ? `${x.ty.grapes.slice(0, 3).map(g => `${esc(g.name)} ${pc(g.pct)}%`).join(', ')} <span class="src">${x.ty.year}</span>`
    : x.cu?.grape ? esc(x.cu.grape) : '—';
  const permitted = x => x.f.g ? `${x.f.g.length}: ${x.f.g.slice(0, 12).map(g => esc(grapes[g]?.[0] || g)).join(', ')}${x.f.g.length > 12 ? `, and ${x.f.g.length - 12} more` : ''}`
    : x.rec?.grapes && !(x.rec.grapes.permitted || []).length && x.rec.grapes.note ? 'None listed: the rules set no grape list' : '—';
  // third item 1: shown in Beginner too; the rest only in Expert. Typical lines only appear when one of the areas has them.
  // Phase 5 (audit: Hermitage vs Barossa had holes on both sides): one line per question, each cell from the best source
  // that area has (its rules, the official tasting text, typical guidance or the general serving guide), labelled
  const tag = t => ` <span class="typ">${t}</span>`;
  const mainG = x => { const p = x.rec?.grapes?.principal; if (p?.length) return p.map(g => esc(x.rec.grapes.spec_names?.[g] || grapes[g]?.[0] || g)).join(', ') + tag('rules');
    const pm = x.rec?.grapes?.permitted || [];
    if (pm.length && pm.length <= 5) { // a short official list says it all (Hermitage: Syrah; Marsanne, Roussanne)
      const by = k => pm.filter(g => (grapes[g]?.[1] === 'noir') === (k === 'red')).map(g => esc(grapes[g]?.[0] || g));
      const r = by('red'), w = by('white');
      return [r.length ? `${r.join(', ')} (red)` : '', w.length ? `${w.join(', ')} (white)` : ''].filter(Boolean).join('; ') + tag('rules'); }
    const v = planted(x); return v === '—' ? v : v + tag('typical'); };
  const wineNames = x => [...new Set((x.s?.wines || []).map(w => w.name_en).filter(Boolean).map(n => n.length < 14 || /^(red|white|ros)/i.test(n) ? `${rname(x.r)} ${n.charAt(0).toLowerCase()}${n.slice(1)}` : n))];
  const COLW = { red: 'red', white: 'white', rose: 'rosé', orange: 'amber', sparkling: 'sparkling' };
  const styleOf = x => { const c = [...COLS(x)]; return c.length ? `${c.map(k => COLW[k] || k).join(', ').replace(/, ([^,]*)$/, ' and $1').replace(/^./, m => m.toUpperCase())} wine${c.length > 1 ? 's' : ''}` : '—'; };
  const taste = x => x.cu?.taste?.text ? esc(x.cu.taste.text) + tag(x.cu.kind === 'legal' ? 'rules' : 'typical') : x.s ? (v => v === '—' ? v : v + tag('official'))(cmpTaste(x.s)) : '—';
  const COLS = x => { const w = x.s?.wines || []; const c = new Set(w.flatMap(v => (v.kind === 'sparkling' || v.kind === 'semi-sparkling') ? ['sparkling'] : v.colour ? [v.colour] : ['red', 'white'].filter(k => new RegExp(`\\b${k}\\b`, 'i').test(v.name_en || ''))));
    if (!c.size) for (const k of x.rec?.styles?.colours || []) c.add(k);
    if (!c.size && x.cu?.colour) for (const k of ['red', 'white', 'sparkling']) if (new RegExp(k, 'i').test(x.cu.colour)) c.add(k);
    return c; };
  const GEN = { sparkling: 'sparkling 6–8 °C', white: 'white 10–14 °C', red: 'red 16–17 °C' };
  const serve = x => { if (x.cu?.temp?.text) return esc(x.cu.temp.text) + tag(x.cu.temp.general ? 'general guide' : 'typical');
    const c = COLS(x), t = ['sparkling', 'white', 'red'].filter(k => c.has(k)).map(k => GEN[k]); return t.length ? `${t.join('; ')}${tag('general guide')}` : '—'; };
  const typical = [
    ['Main wine', x => x.cu?.wine ? esc(x.cu.wine) + tag(x.cu.kind === 'legal' ? 'rules' : 'typical') : wineNames(x).length ? wineNames(x).slice(0, 4).map(esc).join('; ') + tag('rules') : '—', 1], ['Main grapes', mainG, 1],
    ['Style', x => x.cu?.style?.text ? esc(x.cu.style.text) + tag(x.cu.kind === 'legal' ? 'rules' : 'typical') : styleOf(x) !== '—' ? styleOf(x) + tag('rules') : '—', 1], ['Taste', taste, 1], ['Serve at', serve, 1],
    ['Keeps', cu('age'), 1], ['Food', cu('food'), 1],
    ['The area', cu('area'), 0],
  ].filter(([, fn]) => R.some(x => fn(x) !== '—'));
  const rows = [
    ['Country', x => esc(cn[x.r.c] || x.r.c), 1], ['Kind of name', x => esc(PLAIN_LVL[x.r.lvl] || x.r.lvl), 1], ...typical,
    ['Growing degree-days', x => x.f.gdd != null ? `${fmt(x.f.gdd)} (${winklerOf(x.f.gdd)})` : '—'],
    ['Huglin index', x => fmt(x.f.hi)], ['Growing-season mean', x => x.f.gst != null ? `${fmt(x.f.gst, 1)} °C` : '—'],
    ['Annual rain', x => x.f.rain != null ? `${fmt(x.f.rain)} mm` : '—'], ['Köppen', x => esc(x.f.kop || '—')],
    ['Altitude (mean)', x => x.f.alt != null ? `${fmt(x.f.alt)} m <span class="src">${x.f.alt_src === 'vineyards' ? 'vineyards' : 'whole area'}</span>` : '—'],
    ['Slope (mean)', x => x.f.slope != null ? `${fmt(x.f.slope, 1)}°` : '—'], ['Dominant soil (WRB)', x => esc(x.f.soil || '—')],
    ['Max yield', x => rules(x).max_yield_hl_ha ? `${rules(x).max_yield_hl_ha} hl/ha` : rules(x).max_yield_kg_ha ? `${fmt(rules(x).max_yield_kg_ha)} kg/ha` : '—'],
    ['Min. density', x => rules(x).min_planting_density_vines_ha ? `${fmt(rules(x).min_planting_density_vines_ha)} vines/ha` : '—'],
    ['Min. alcohol', x => rules(x).min_alcohol_pct ? `${rules(x).min_alcohol_pct} %` : '—'],
    ['Grape shares', x => cmpShares(x.s)],
    ['Ageing and ripeness', x => cmpLadder(x.s)],
    ['Permitted grapes', permitted],
    ['Categories', x => esc((x.f.cat || []).join(', ') || '—')],
  ];
  const MODEL = new Set(['Growing degree-days', 'Huglin index', 'Growing-season mean', 'Annual rain', 'Köppen', 'Altitude (mean)', 'Slope (mean)', 'Dominant soil (WRB)']);
  const LAW = new Set(['Max yield', 'Min. density', 'Min. alcohol', 'Grape shares', 'Ageing and ripeness', 'Tasting (specification)', 'Categories', 'Permitted grapes']);
  const why = t => MODEL.has(t) ? '<span class="na">Not available: no checked figure for this area yet</span>'
    : LAW.has(t) ? '<span class="na">Not available: not in the rules the atlas holds for this name</span>'
    : t === 'Food' || t === 'Keeps' ? '<span class="na">No checked source gives this for this area yet</span>'
    : '<span class="na">No checked source yet</span>';
  const shown = rows.filter(([, fn]) => R.some(x => fn(x) !== '—')).map(([t, fn, b]) => [t, x => { const v = fn(x); return v === '—' ? why(t) : v; }, b]);
  // shared grapes: a quick sommelier cue for substitution
  const shared = R.every(x => x.f.g) ? R.map(x => new Set(x.f.g)).reduce((a, b) => new Set([...a].filter(v => b.has(v)))) : new Set();
  return `<h1>Compare</h1>
  <div class="cmp-chips" role="group" aria-label="Regions in this comparison">${R.map((x, i) => `<button type="button" class="chip sm" data-uncompare="${esc(x.id)}" aria-label="Remove ${esc(rname(x.r))} from compare"><b>${i + 1}</b> ${esc(rname(x.r))} <span aria-hidden="true">✕</span></button>`).join('')}
    <button type="button" class="chip sm" data-uncompare="*">Clear all</button></div>
  <div class="cmp-wrap"><table class="cmp"><caption class="sr-only">Comparison of ${R.length} regions</caption>
    <thead><tr><th scope="col"></th>${R.map(x => `<th scope="col"><a href="#/r/${esc(x.id)}">${esc(rname(x.r))}</a>
      ${rm(x)}</th>`).join('')}</tr></thead>
    <tbody>${shown.map(([t, fn, b]) => `<tr${b ? '' : ' class="expert-row"'}><th scope="row">${t}</th>${R.map(x => `<td>${fn(x)}</td>`).join('')}</tr>`).join('')}</tbody></table></div>
  ${shared.size ? `<p><b>Grapes permitted in all:</b> ${[...shared].map(g => esc(grapes[g]?.[0] || g)).join(', ')}</p>` : ''}
  <p class="note beginner-only">Beginner shows the main lines; switch to Expert for every figure and legal limit.</p>
  <p class="note">Lines marked typical come from the region's wine body or another named source on its page, not from law.
   <span class="expert-only">Climate, soil and terrain figures exist for areas with their own 3D terrain model. Yields, density, alcohol, shares and ageing are the legal limits from the product specification; tasting words are the specification's own.</span></p>`;
}

// ---------------------------------------------------------------- elevation profile
/** Sample n points between grid coords a and b; returns [{d (m), z (m)}]. */
export function sampleProfile(tile, a, b, n = 240) {
  const res = tile.meta.grid.res_m, out = [];
  const L = Math.hypot(b[0] - a[0], b[1] - a[1]) * res;
  for (let i = 0; i <= n; i++) { const t = i / n; out.push({ d: L * t, z: tile.height(a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t) }); }
  return out;
}
export function profileSVG(pts) {
  const W = 320, H = 130, P = 30, zs = pts.map(p => p.z), zmin = Math.min(...zs), zmax = Math.max(...zs), L = pts.at(-1).d || 1;
  const span = Math.max(20, zmax - zmin), y = z => H - 18 - (z - zmin) / span * (H - 30), x = d => P + d / L * (W - P - 6);
  let up = 0, down = 0, maxg = 0;
  for (let i = 1; i < pts.length; i++) {
    const dz = pts[i].z - pts[i - 1].z, dd = pts[i].d - pts[i - 1].d; dz > 0 ? up += dz : down -= dz;
    if (dd > 0) maxg = Math.max(maxg, Math.abs(dz / dd));
  }
  const path = pts.map((p, i) => `${i ? 'L' : 'M'}${x(p.d).toFixed(1)},${y(p.z).toFixed(1)}`).join('');
  const km = L >= 1000;
  return `<svg viewBox="0 0 ${W} ${H}" role="img" aria-label="Elevation profile: ${Math.round(L)} m long, from ${Math.round(pts[0].z)} m to ${Math.round(pts.at(-1).z)} m, lowest ${Math.round(zmin)} m, highest ${Math.round(zmax)} m">
    <path d="${path}L${x(L)},${H - 18}L${P},${H - 18}Z" fill="#9b2c4b33"/><path d="${path}" fill="none" stroke="#c94b6d" stroke-width="2"/>
    <text x="2" y="${y(zmax) + 4}" class="ax">${Math.round(zmax)}</text><text x="2" y="${y(zmin)}" class="ax">${Math.round(zmin)}</text>
    <text x="${P}" y="${H - 4}" class="ax">0</text><text x="${W - 6}" y="${H - 4}" class="ax" text-anchor="end">${km ? (L / 1000).toFixed(1) + ' km' : Math.round(L) + ' m'}</text></svg>
    <p class="pstats">Climb ${Math.round(up)} m · descent ${Math.round(down)} m · steepest ${Math.round(Math.atan(maxg) * 180 / Math.PI)}° · ${tile_res_note}</p>`;
}
let tile_res_note = '';
export function setProfileRes(res, product) { tile_res_note = `${product || 'DEM'}, sampled on a ${Math.round(res)} m grid`; }
