// The Explore menu (Phase 5: "persistent Countries/Regions/Grapes/Styles/Learn menu; Glossary/Coverage/Sources not
// buried"). Four list pages (#/countries, #/regions, #/grapes, #/learn) built only from the atlas's own data files.
import { getJSON, esc, fmt, rname, norm } from './util.js';

const grapeLabel = s => s ? s.replace(/^\p{Ll}/u, c => c.toUpperCase()) : '';
const grapeCol = c => c === 'noir' || c === 'rouge' ? 'red' : c === 'blanc' ? 'white' : c === 'rose' || c === 'gris' ? 'rose' : '';
let grapeRowsCache = null;

export const NAV = [['#/countries', 'Countries'], ['#/regions', 'Regions'], ['#/grapes', 'Grapes'], ['#/s', 'Styles'], ['#/learn', 'Learn']];
export const NAV_PAGES = new Set(['#/countries', '#/regions', '#/grapes', '#/learn']);

const row = (href, title, sub) => `<a class="rowbtn" href="${esc(href)}" style="text-decoration:none"><b>${esc(title)}</b>${sub ? ` <span class="src">${esc(sub)}</span>` : ''} ›</a>`;

export async function navSheet(h) {
  if (h === '#/countries') {
    const [cs, rs] = await Promise.all([getJSON('data/web/countries.json'), getJSON('data/web/regions.json')]);
    const n = new Map(); for (const r of rs) n.set(r.c, (n.get(r.c) || 0) + 1);
    const have = cs.filter(c => n.get(c.iso)).sort((a, b) => a.name.localeCompare(b.name));
    return ['Countries', `<h1>Countries</h1><p class="sub">${have.length} countries with wine areas in the atlas</p>
      <p class="note">The number is how many protected names the atlas holds there. It shows how finely each country’s law divides its land, not how important its wine is.</p>
      ${have.map(c => row(`#/c/${c.iso}`, c.name, `${fmt(n.get(c.iso))} area${n.get(c.iso) === 1 ? '' : 's'}`)).join('')}
      <p><a class="link" href="#/coverage">What the atlas covers, and what not yet ›</a></p>`];
  }
  if (h === '#/regions') {
    const [ids, rs, cs] = await Promise.all([getJSON('data/web/curated.json').catch(() => []), getJSON('data/web/regions.json'), getJSON('data/web/countries.json')]);
    const by = new Map(rs.map(r => [r.id, r])), cn = new Map(cs.map(c => [c.iso, c.name]));
    const list = ids.map(id => by.get(id)).filter(Boolean).sort((a, b) => rname(a).localeCompare(rname(b)));
    return ['Regions', `<h1>Regions</h1><p class="sub">Start with these ${list.length}: each has a full plain-English page</p>
      ${list.map(r => row(`#/r/${r.id}`, rname(r), cn.get(r.c) || r.c)).join('')}
      <p class="note">These pages say what the wine tastes like, how to serve it and what to try next, each line with its source. Every other area in the atlas (${fmt(rs.length)} in all) has its official facts; find them by country, by search, or with the Filter.</p>
      <p><a class="link" href="#/countries">All countries ›</a> · <a class="link" href="#/f">Filter all ${fmt(rs.length)} areas ›</a></p>`];
  }
  if (h === '#/grapes') {
    const [gs, sr] = await Promise.all([getJSON('data/web/grapes.json'), getJSON('data/web/search.json').catch(() => [])]);
    const synMap = new Map();
    for (const x of sr) if (x.k === 'grape') synMap.set(x.id, [...(x.n || []), ...(x.a || []).map(norm)]);
    const all = Object.entries(gs).filter(([, v]) => v[2] > 0).map(([id, v]) => {
      const label = grapeLabel(v[0]);
      return { id, label, col: grapeCol(v[1]), count: v[2], nLabel: norm(label), syns: synMap.get(id) || [] };
    }).sort((a, b) => b.count - a.count || a.label.localeCompare(b.label));
    grapeRowsCache = all;
    const top = all.slice(0, 40), rest = all.slice(40);
    const li = g => row(`#/g/${g.id}`, g.label, `allowed in ${fmt(g.count)} appellation${g.count === 1 ? '' : 's'}`);
    return ['Grapes', `<h1>Grapes</h1><p class="sub">The ${top.length} grapes named in the most wine rules</p>
      <p class="note">Ordered by how many protected names allow each grape, which is a legal count, not a measure of how much is planted. Each grape page also shows where it is planted, where figures exist.</p>
      <label class="list-find"><span class="sr-only">Find a grape by name or synonym</span>
        <input type="search" id="g-find" placeholder="Find a grape or synonym…" autocomplete="off" spellcheck="false"></label>
      <div class="g-filters" role="group" aria-label="Filter by berry colour">
        <button type="button" class="chip sm" data-gcol="all" aria-pressed="true">All</button>
        <button type="button" class="chip sm" data-gcol="red" aria-pressed="false">Red</button>
        <button type="button" class="chip sm" data-gcol="white" aria-pressed="false">White</button>
        <button type="button" class="chip sm" data-gcol="rose" aria-pressed="false">Rosé</button>
      </div>
      <p class="note" id="g-find-count" aria-live="polite" hidden></p>
      <div id="g-filtered" hidden></div>
      <div id="g-default">${top.map(li).join('')}
        ${rest.length ? `<details class="fold"><summary>All ${fmt(all.length)} grapes</summary><div data-lazy-grapes="40"></div></details>` : ''}</div>
      <p><a class="link" href="#/fam">Grape families (Pinot, Muscat, Malvasia…) ›</a></p>`];
  }
  if (h === '#/learn') {
    return ['Learn', `<h1>Learn</h1><p class="sub">The words, the rules and how the atlas works</p>
      ${row('#/glossary', 'Glossary', 'tannin, acidity, body, PDO, AVA and more')}
      ${row('#/s', 'Wine styles', 'red, sparkling, sweet, orange: which names are legal')}
      ${row('#/fam', 'Grape families', 'Pinot, Muscat, Malvasia')}
      ${row('#/help', 'How to use the atlas', 'map, search, filter, compare')}
      ${row('#/coverage', 'Coverage', 'what the atlas covers, and what not yet')}
      ${row('#/sources', 'Sources', 'how each fact is sourced and kept up to date')}
      ${row('#/changes', 'What’s new', 'change log')}`];
  }
  return null;
}

function updateGrapeList() {
  const inp = document.getElementById('g-find'), def = document.getElementById('g-default'),
    flt = document.getElementById('g-filtered'), cnt = document.getElementById('g-find-count');
  if (!inp || !def || !flt || !cnt || !grapeRowsCache) return;
  const rawQ = inp.value.trim(), nq = norm(rawQ);
  const colBtn = document.querySelector('.g-filters [data-gcol][aria-pressed="true"]');
  const col = colBtn?.dataset.gcol || 'all';
  if (!nq && col === 'all') {
    def.hidden = false; flt.hidden = true; flt.innerHTML = ''; cnt.hidden = true;
    return;
  }
  const hits = grapeRowsCache.filter(g => {
    if (col !== 'all' && g.col !== col) return false;
    if (!nq) return true;
    return g.nLabel.includes(nq) || g.syns.some(s => s.includes(nq));
  });
  def.hidden = true; flt.hidden = false;
  flt.innerHTML = hits.map(g => row(`#/g/${g.id}`, g.label, `allowed in ${fmt(g.count)} appellation${g.count === 1 ? '' : 's'}`)).join('');
  const colName = col === 'red' ? 'red ' : col === 'white' ? 'white ' : col === 'rose' ? 'rosé ' : '';
  cnt.hidden = false;
  cnt.textContent = hits.length
    ? (nq ? `${fmt(hits.length)} ${colName}grape${hits.length === 1 ? '' : 's'} match “${rawQ}”.` : `${fmt(hits.length)} ${colName}grape${hits.length === 1 ? '' : 's'}.`)
    : `No ${colName}grape matches${nq ? ` “${rawQ}”` : ''}.`;
}
document.addEventListener('input', e => { if (e.target?.id === 'g-find') updateGrapeList(); });
document.addEventListener('click', e => {
  const b = e.target.closest?.('.g-filters [data-gcol]');
  if (!b) return;
  b.parentElement.querySelectorAll('[data-gcol]').forEach(x => x.setAttribute('aria-pressed', String(x === b)));
  updateGrapeList();
});

/** "All grapes" is built only when opened. */
document.addEventListener('toggle', async e => {
  const d = e.target, el = d instanceof HTMLDetailsElement && d.open ? d.querySelector(':scope > [data-lazy-grapes]') : null;
  if (!el) return;
  const skip = +el.dataset.lazyGrapes; delete el.dataset.lazyGrapes;
  const gs = await getJSON('data/web/grapes.json');
  el.innerHTML = Object.entries(gs).filter(([, v]) => v[2] > 0).sort((a, b) => b[1][2] - a[1][2] || grapeLabel(a[1][0]).localeCompare(grapeLabel(b[1][0]))).slice(skip)
    .map(([id, v]) => `<a class="link" href="#/g/${esc(id)}">${esc(grapeLabel(v[0]))}</a>`).join(', ');
}, true);
