// Sommelier layer from the official specifications, grape families and vintage notes (15 Dec 2026, owner request:
// "make it the ultimate wine app"). Everything here is read from official texts or VIVC; nothing is written by hand.
//  - data/somm/<id>.json (pipeline/src/spec_sommelier.py): tasting words, food, grape shares and the ladder of
//    minimum alcohol, must weight and ageing, each with the words of the specification it rests on.
//  - data/web/families.json (pipeline/src/grape_families.py): grapes grouped by the name they share in VIVC.
//  - data/web/vintages.json (pipeline/src/vintage_notes.py): vintage ratings or declarations by official bodies.
import { getJSON, esc, escN, countryCase, norm, srcList } from './util.js';

let ixP = null;
const sommIndex = () => (ixP ||= getJSON('data/web/somm.json').catch(() => ({ regions: {} })));
export async function sommData(id) {
  const ix = await sommIndex();
  return ix.regions?.[id] ? getJSON(`data/somm/${id}.json`).catch(() => null) : null;
}

const COLOUR = { red: 'Red', white: 'White', rose: 'Rosé' };
const KIND = { sparkling: 'sparkling', 'semi-sparkling': 'semi-sparkling', 'dried-grape': 'from dried grapes', fortified: 'fortified',
  sweet: 'sweet', 'late-harvest': 'late harvest' };
const BASIS = { vineyard: 'Share of the vineyard', blend: 'Share of the wine' };
const ROLE = { principal: 'main', complementary: 'complementary', accessory: 'minor' };

/** Words of the specification behind an entry: folded, so the page stays light. */
const quote = (src, lang) => src ? `<details class="quote"><summary>The specification's words</summary><p class="src"${lang ? ` lang="${esc(lang)}"` : ''}>${esc(src)}</p></details>` : '';

function grapeLinker(r, gn) {
  const by = new Map();
  for (const id of r?.grapes?.permitted || []) {
    for (const n of [r.grapes.spec_names?.[id], gn[id]?.[0], r.grapes.named_as?.[id]]) if (n) by.set(norm(n), id);
  }
  return name => {
    const k = norm(name);
    let id = by.get(k);
    if (!id) for (const [n, g] of by) if (n.startsWith(k + ' ') || k.startsWith(n + ' ')) { id = g; break; }
    return id ? `<a class="link" href="#/g/${esc(id)}">${esc(name)}</a>` : esc(name);
  };
}

function share(g) {
  if (g.min != null && g.max != null) return g.min === g.max ? `${g.min}%` : `${g.min}–${g.max}%`;
  if (g.min != null) return g.min === 100 ? '100%' : `at least ${g.min}%`;
  if (g.max != null) return `up to ${g.max}%`;
  return '';
}

function wineTitle(w) {
  const bits = [w.colour && COLOUR[w.colour], w.kind && KIND[w.kind]].filter(Boolean).join(', ');
  return `${esc(w.name || w.name_en || 'Wine')}${bits ? ` ·&nbsp;<wbr><span class="src">${esc(bits)}</span>` : ''}`;
}

function tastingHTML(s, lang, H = 'h3') {
  if (!s.wines?.length) return '';
  const one = w => `<li><b>${wineTitle(w)}</b><dl class="taste">${w.appearance ? `<dt>Look</dt><dd>${esc(w.appearance)}</dd>` : ''}
      ${w.nose ? `<dt>Nose</dt><dd>${esc(w.nose)}</dd>` : ''}${w.palate ? `<dt>Palate</dt><dd>${esc(w.palate)}</dd>` : ''}</dl>${quote(w.src, lang)}</li>`;
  const head = s.wines.slice(0, 4), rest = s.wines.slice(4);
  return `<${H}>Tasting, in the specification's words</${H}>
    ${s.summary ? `<p>${esc(s.summary)}</p>` : ''}
    <ul class="list wines-taste">${head.map(one).join('')}</ul>
    ${rest.length ? `<details class="more"><summary>All ${s.wines.length} wines</summary><ul class="list wines-taste">${rest.map(one).join('')}</ul></details>` : ''}
    ${s.pairings?.length ? `<${H}>Food the specification names</${H}><ul class="list">${s.pairings.map(p => `<li>${esc(p.dish)}${quote(p.src, lang)}</li>`).join('')}</ul>` : ''}`;
}

function sharesHTML(s, link, lang, H = 'h3') {
  if (!s.shares?.length) return '';
  return `<${H}>Grape shares</${H}><ul class="list shares">${s.shares.map(x => `<li><b>${esc(x.wine || 'All wines')}</b>${x.basis ? `&nbsp;<wbr><span class="src">${BASIS[x.basis]}</span>` : ''}
      <ul class="bars">${x.grapes.map(g => {
        const lo = g.min ?? 0, hi = g.max ?? (g.min != null ? 100 : null);
        const bar = hi != null ? `<span class="bar" aria-hidden="true"><i style="left:${lo}%;width:${Math.max(hi - lo, 2)}%"></i><b style="left:${lo}%;width:${Math.max(lo, 0)}%"></b></span>` : '';
        return `<li><span class="gname">${link(g.name)}${g.role ? `&nbsp;<wbr><span class="src">${esc(ROLE[g.role] || g.role)}</span>` : ''}</span><span class="pct">${esc(share(g)) || '<span class="src">share not set</span>'}</span>${bar}</li>`;
      }).join('')}</ul>
      ${x.others ? `<p class="note">${esc(x.others)}</p>` : ''}${quote(x.src, lang)}</li>`).join('')}</ul>`;
}

const months = m => m % 12 === 0 && m >= 12 ? `${m / 12} year${m === 12 ? '' : 's'}` : `${m} months`;
function stepFacts(l) {
  const out = [];
  if (l.min_natural_alcohol != null) out.push(['Grapes must reach', `${l.min_natural_alcohol}% potential alcohol`]);
  if (l.min_must_weight) out.push(['Must weight', `≥ ${l.min_must_weight.value} ${l.min_must_weight.unit}`]);
  if (l.min_total_alcohol != null) out.push(['Wine at least', `${l.min_total_alcohol}% alcohol${l.alcohol_by_mass ? ' by mass, as the specification states it' : ''}`]);
  if (l.min_ageing_months != null && l.bottle_months === l.min_ageing_months && l.wood_months == null) {
    out.push(['Ageing in bottle', `at least ${months(l.min_ageing_months)}`]);
  } else {
    if (l.min_ageing_months != null) out.push(['Ageing', `at least ${months(l.min_ageing_months)}`]);
    if (l.wood_months != null) out.push(['In wood', `at least ${months(l.wood_months)}`]);
    if (l.bottle_months != null) out.push(['In bottle', `at least ${months(l.bottle_months)}`]);
  }
  if (l.counted_from) out.push(['Counted from', l.counted_from]);
  if (l.release) out.push(['Release', l.release]);
  return out;
}
function ladderHTML(s, lang, H = 'h3') {
  if (!s.ladder?.length) return '';
  return `<${H}>Ageing and ripeness ladder</${H}>
    <ol class="ladder">${s.ladder.map(l => `<li><b>${esc(l.term)}</b><dl>${stepFacts(l).map(([k, v]) => `<dt>${esc(k)}</dt><dd>${esc(v)}</dd>`).join('')}</dl>${quote(l.src, lang)}</li>`).join('')}</ol>
    <p class="note">Legal minimums from the specification, in the order it gives them. “Potential alcohol” is what the grapes' sugar could give; “wine at least” is the alcohol the finished wine must have.</p>`;
}

/** The block on a region page: tasting, food, grape shares, ladder. Open for experts, folded parts for beginners. */
export function sommBlock(s, r, gn = {}, opt = {}) {
  if (!s) return '';
  const H = opt.heading || 'h2', Hsub = H === 'h3' ? 'h4' : 'h3';
  const lang = s.source?.lang || null, link = grapeLinker(r, gn);
  const src = srcList([{ ...s.source, tier: 'official' }]);
  const how = `<p class="note">Read from the official text; each entry keeps the words it rests on. Where the text describes no wine, nothing is shown.${s.notes ? ` ${escN(s.notes)}` : ''}</p>`;
  if (opt.beginner) {
    return `<${H}>From the official specification</${H}>${tastingHTML(s, lang, Hsub)}
      ${s.shares?.length || s.ladder?.length ? `<details class="fold"><summary>Grape shares and the ageing ladder</summary>${sharesHTML(s, link, lang, Hsub)}${ladderHTML(s, lang, Hsub)}</details>` : ''}
      ${how}${src}`;
  }
  return `<${H}>From the official specification</${H}>${tastingHTML(s, lang, Hsub)}${sharesHTML(s, link, lang, Hsub)}${ladderHTML(s, lang, Hsub)}${how}${src}`;
}

// ---- compare: one-line forms of the same data
// the French and Italian specifications write varieties in lower case with a berry-colour code (blanc, noir, gris,
// rose, rouge): shown as a name with the colour in words
const BERRY = { B: 'white', N: 'black', G: 'grey', Rs: 'pink', Rg: 'red' };
const cap = t => t ? t[0].toUpperCase() + t.slice(1) : t;
export const grapeLabel = n => { const m = String(n || '').match(/^(.*?)\s+(B|N|G|Rs|Rg)$/); return m ? `${cap(m[1])} (${BERRY[m[2]]})` : cap(String(n || '')); };
export const cmpShares = s => s?.shares?.length ? s.shares.map(x => `${x.wine ? `<b>${esc(cap(x.wine))}</b>: ` : ''}${x.grapes
  .map(g => `${esc(grapeLabel(g.name))}${share(g) ? ' ' + esc(share(g)) : ''}`).join(', ')}`).join('<br>') : '—';
export const cmpLadder = s => s?.ladder?.length ? s.ladder.slice(0, 4).map(l => `<b>${esc(l.term)}</b>: ${esc(stepFacts(l).filter(([k]) => k !== 'Counted from' && k !== 'Release')
  .map(([k, v]) => `${k.toLowerCase()} ${v}`).join(', ') || '—')}`).join('<br>') + (s.ladder.length > 4 ? '<br>…' : '') : '—';
export const cmpTaste = s => s?.summary ? esc(s.summary) : s?.wines?.[0] ? esc([s.wines[0].appearance, s.wines[0].nose, s.wines[0].palate].filter(Boolean).join('; ')) : '—';

// ---- grape families
const famP = () => getJSON('data/web/families.json');
export async function familyOf(gid) {
  const f = await famP().catch(() => null);
  const fid = f?.of?.[gid];
  return fid ? f.families.find(x => x.id === fid) : null;
}
export async function familyLink(gid, opt = {}) {
  const fam = await familyOf(gid);
  if (!fam) return '';
  const H = opt.heading || 'h2';
  const others = fam.members.filter(m => m.id !== gid);
  return `<${H}>Family: ${esc(fam.name)}</${H}><p>${others.slice(0, 8).map(m => `<a class="link" href="#/g/${esc(m.id)}">${esc(m.name)}</a>`).join(', ')}${others.length > 8 ? ` and ${others.length - 8} more` : ''}</p>
    <p><a class="rowbtn" href="#/fam/${esc(fam.id)}" style="text-decoration:none">All ${fam.members.length} ${esc(fam.name)} grapes and where each is allowed ›</a></p>`;
}
const SKIN = { blanc: 'white', noir: 'black', rouge: 'red', rose: 'pink', gris: 'grey' };
export async function familiesSheet() {
  const f = await famP();
  return `<h1>Grape families</h1><p class="sub">Grapes that share a name in VIVC, the international variety catalogue</p>
    ${f.families.slice().sort((a, b) => a.name.localeCompare(b.name)).map(x => `<a class="rowbtn" href="#/fam/${esc(x.id)}" style="text-decoration:none"><b>${esc(x.name)}</b> · ${x.members.length} grapes ›</a>`).join('')}
    <p class="note">${escN(f.families[0]?.note || '')}</p>${srcList([f.source])}`;
}
export async function familySheet(id, regionLinks) {
  const f = await famP(), fam = f.families.find(x => x.id === id);
  if (!fam) return null;
  const mem = fam.members.slice().sort((a, b) => b.regions.length - a.regions.length || a.name.localeCompare(b.name));
  // Phase 5 (Pinot: thousands of links in the page): each grape's areas are built only when its fold is opened
  const parts = await Promise.all(mem.map(async m => `<details class="fold"><summary>${esc(m.name)} · ${m.regions.length ? `${m.regions.length} appellation${m.regions.length === 1 ? '' : 's'}` : 'no appellation lists it'}</summary>
      <p><a class="link" href="#/g/${esc(m.id)}">Grape page</a>${m.colour ? ` · ${esc(SKIN[m.colour] || m.colour)} berries` : ''}${m.origin ? ` · origin ${esc(countryCase(m.origin))}` : ''} · VIVC ${m.vivc}</p>
      ${m.regions.length ? `<div data-lazy-links="${esc(m.regions.join(','))}" data-home="${esc(m.origin || '')}"></div>` : ''}</details>`));
  return `<h1>${esc(fam.name)} family</h1><p class="sub">${mem.length} grapes that share the name in VIVC</p>
    <p class="note">${escN(fam.note)}</p>${parts.join('')}${srcList([f.source])}`;
}

// ---- vintage notes from official bodies
let vinP = null;
export async function vintageBlock(id, opt = {}) {
  const v = await (vinP ||= getJSON('data/web/vintages.json').catch(() => null));
  const e = v?.regions?.[id];
  if (!e) return '';
  const H = opt.heading || 'h2';
  const body = v.bodies[e.body];
  const rows = e.years.slice().sort((a, b) => b.year - a.year);
  const head = rows.slice(0, 12), rest = rows.slice(12);
  const li = y => `<dt>${y.year}</dt><dd>${esc(y.rating)}${y.note ? `&nbsp;<wbr><span class="src">${escN(y.note)}</span>` : ''}</dd>`;
  return `<${H}>Vintages (${esc(body.name)})</${H}><p class="note">${esc(e.what)}</p>
    <dl class="vintages">${head.map(li).join('')}</dl>
    ${rest.length ? `<details class="more"><summary>Earlier years</summary><dl class="vintages">${rest.map(li).join('')}</dl></details>` : ''}
    ${srcList(e.sources)}`;
}
