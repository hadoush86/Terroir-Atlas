// Fuzzy, accent-insensitive search over countries, regions (local/translit/alt names) and grapes (incl. synonyms).
import { getJSON, norm } from './util.js';
import { STYLE_SEARCH } from './styles.js';
import { PAGE_SEARCH } from './pages.js';

let items = null, byId = null;
const tri = s => { const t = new Set(), p = `  ${s} `; for (let i = 0; i < p.length - 2; i++) t.add(p.slice(i, i + 3)); return t; };

export async function load() {
  if (items) return items;
  const raw = (await getJSON('data/web/search.json'))
    .concat(STYLE_SEARCH.map(([id, t, n]) => ({ k: 'style', id, t, s: 'Wine style', n: n.map(norm) })),
      PAGE_SEARCH.map(([id, t, s, n]) => ({ k: 'page', id, t, s, n: n.map(norm) })));
  // trigrams computed once here, not on every keystroke (audit item 9)
  items = raw.map(x => { const nt = norm(x.t); return { ...x, nt, tt: tri(nt), tris: x.n.map(k => tri(k)) }; });
  byId = new Map(items.map(x => [x.k + ':' + x.id, x]));
  return items;
}

/** How well one name matches the query (0 = no match). A whole word beats part of a word, so "Napa" finds Napa Valley
 *  before Napareuli; within the same kind of match a shorter name comes first. */
function nameScore(k, nq, qt, kt) {
  if (k === nq) return 100;
  if (k.startsWith(nq + ' ')) return 90 - Math.min(6, (k.length - nq.length) / 8);       // "napa" -> "napa valley"
  if (k.startsWith(nq)) return 78 - Math.min(8, (k.length - nq.length) / 4);             // "napa" -> "napareuli"
  if (k.endsWith(' ' + nq) || k.includes(' ' + nq + ' ')) return 74;                     // "lebanon" -> "mount lebanon"
  if (k.includes(' ' + nq)) return 68;
  if (k.includes(nq)) return 55;
  if (nq.length >= 4 && Math.abs(k.length - nq.length) <= 6) {
    let inter = 0; for (const t of qt) if (kt.has(t)) inter++;
    const dice = 2 * inter / (qt.size + kt.size);
    if (dice >= 0.45) return 30 + 20 * dice;
  }
  // a typo in the first word of a longer name ("barosa" -> "barossa valley"): matched on that word alone
  const sp = k.indexOf(' ');
  if (nq.length >= 4 && sp > 0 && Math.abs(sp - nq.length) <= 2) {
    const ft = tri(k.slice(0, sp)); let inter = 0; for (const t of qt) if (ft.has(t)) inter++;
    const dice = 2 * inter / (qt.size + ft.size);
    if (dice >= 0.5) return 28 + 20 * dice;
  }
  return 0;
}

// A grape found only through one of its VIVC synonyms (e.g. "Champagne" is a historical synonym of several grapes) is
// never ranked above a place or a grape matched by its own name, and only a few of them are shown, each labelled.
const SYN_CAP = 3, SYN_MAX = 52;

/** Results: [{k, id, t, s, score, why}] where why says why a result is there when its own name does not match. */
export function query(q, limit = 12) {
  const nq = norm(q);
  if (!items || nq.length < 2) return [];
  const qt = tri(nq);
  const direct = [], syn = [];
  for (const it of items) {
    let own = nameScore(it.nt, nq, qt, it.tt), best = own, via = null;
    for (let j = 0; j < it.n.length; j++) {
      const s = nameScore(it.n[j], nq, qt, it.tris[j]);
      if (s > best) { best = s; via = it.n[j]; }
    }
    if (!best) continue;
    const kindBoost = it.k === 'country' ? 3 : it.k === 'region' || it.k === 'style' ? 2 : 1;
    // other spellings of a place (local or alternative names) count as its own name; for grapes they are VIVC synonyms
    const isSyn = it.k === 'grape' && via && own < best;
    const r = { ...it, tris: undefined, tt: undefined, score: (isSyn ? Math.min(best, SYN_MAX) : best) + kindBoost, why: isSyn ? `also called “${via}”` : null };
    (isSyn ? syn : direct).push(r);
  }
  const order = (a, b) => b.score - a.score || (b.w || 0) - (a.w || 0) || a.t.localeCompare(b.t);
  direct.sort(order); syn.sort(order);
  return [...direct, ...syn.slice(0, SYN_CAP)].sort(order).slice(0, limit);
}

/** When the query names a region exactly and its official permitted-variety list is short, two of those grapes follow
 *  it, labelled with the reason ("Champagne" -> Chardonnay, Pinot noir: "permitted in Champagne (official list)").
 *  The official lists do not rank grapes by importance, so they are ordered by how many appellations permit each one,
 *  and long lists (Rioja, Mosel, Bordeaux) add nothing rather than an order that would mislead. */
const REL_MAX_LIST = 7, REL_SHOW = 2;
export async function withRelated(res, limit = 12) {
  const top = res[0];
  if (!top || top.k !== 'region' || top.score < 100) return res;
  let rec;
  try { rec = await getJSON(`data/regions/${top.id}.json`); } catch { return res; }
  const ids = rec.grapes?.permitted || [];
  if (!ids.length || ids.length > REL_MAX_LIST) return res;
  const label = `permitted in ${top.t} (official list)`;
  const rel = ids.map(id => byId.get('grape:' + id)).filter(Boolean).sort((a, b) => (b.w || 0) - (a.w || 0)).slice(0, REL_SHOW)
    .map(x => ({ ...x, tris: undefined, tt: undefined, score: 0, why: label }));
  const seen = new Set(rel.map(x => x.id));
  const rest = res.slice(1).filter(x => !(x.k === 'grape' && seen.has(x.id)));
  return [top, ...rel, ...rest].slice(0, limit);
}
