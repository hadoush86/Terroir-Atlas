// Fuzzy, accent-insensitive search over countries, regions (local/translit/alt names) and grapes (incl. synonyms).
import { getJSON, norm } from './util.js';
import { STYLE_SEARCH } from './styles.js';
import { PAGE_SEARCH, GLOSS_SEARCH } from './pages.js';

let items = null, byId = null, loading = null, curatedIds = new Set();
const tri = s => { const t = new Set(), p = `  ${s} `; for (let i = 0; i < p.length - 2; i++) t.add(p.slice(i, i + 3)); return t; };

async function _load() {
  curatedIds = new Set(await getJSON('data/web/curated.json').catch(() => []));
  const raw = (await getJSON('data/web/search.json'))
    .concat(STYLE_SEARCH.map(([id, t, n]) => ({ k: 'style', id, t, s: 'Wine style', n: n.map(norm) })),
      PAGE_SEARCH.map(([id, t, s, n]) => ({ k: 'page', id, t, s, n: n.map(norm) })),
      GLOSS_SEARCH().map(([id, t, s, n]) => ({ k: 'term', id, t, s, n: n.map(norm) })));
  // trigrams computed once here, not on every keystroke (audit item 9)
  const list = raw.map(x => { const nt = norm(x.t), idNorm = x.k === 'grape' ? norm(x.id.replace(/-/g, ' ')) : ''; return { ...x, nt, tt: tri(nt), tris: x.n.map(k => tri(k)), idNorm, idTri: idNorm ? tri(idNorm) : null, al: (x.a || []).map(n => ({ n, k: norm(n), t: tri(norm(n)) })) }; });
  const idMap = new Map(list.map(x => [x.k + ':' + x.id, x]));
  // French villages inside official appellation areas (Phase 5: "Épernay" found nothing): each opens the smallest area
  // that contains it, labelled "village in …", so a village is never mistaken for the name of a wine
  try {
    const vs = (await getJSON('data/web/villages.json')).v;
    const seenVil = new Map();
    for (const [name, ids, inside = 1] of vs) {
      const areas = ids.map(id => idMap.get('region:' + id)).filter(Boolean);
      if (!areas.length) continue;
      const nt = norm(name);
      if (idMap.has('region:' + ids[0]) && norm(areas[0].t) === nt) continue; // the village is itself an appellation name
      const key = nt + ':' + areas[0].id;
      const prev = seenVil.get(key);
      if (prev && (prev._inside >= inside)) continue;
      const entry = { k: 'village', id: areas[0].id, t: name, s: areas.map(a => a.t).join(' · '), n: [], nt, tt: tri(nt), tris: [], al: [],
        via: `village ${inside ? 'in' : 'next to'} ${areas[0].t}`, _inside: inside };
      seenVil.set(key, entry);
    }
    for (const { _inside, ...entry } of seenVil.values()) list.push(entry);
  } catch { /* villages are an extra; search works without them */ }
  byId = idMap;
  items = list;
  return items;
}

export function load() {
  if (items) return Promise.resolve(items);
  return (loading ||= _load().catch(e => { loading = null; throw e; }));
}

/** How well one name matches the query (0 = no match). A whole word beats part of a word, so "Napa" finds Napa Valley
 *  before Napareuli; within the same kind of match a shorter name comes first. */
function nameScore(k, nq, qt, kt) {
  if (k === nq) return 100;
  if (k.startsWith(nq + ' ')) return 90;                                                // "napa" -> "napa valley"
  if (k.startsWith(nq)) return 78;                                                      // "napa" -> "napareuli"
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
// the index holds plain lower-case names without accents or apostrophes: "pineau d anjou" is shown as "Pineau d’Anjou"
export const capName = s => s.replace(/(^| )(\p{L})/gu, (m, a, b) => a + b.toUpperCase()).replace(/ X /g, ' × ')
  .replace(/(^| )([DL]) (?=\p{L}{2})/gu, (m, a, b) => a + (a ? b.toLowerCase() : b) + '’').replace(/ (De|Du|Des|Di|Del|Della|Dell|Of)(?= )/g, m => m.toLowerCase());
const SYN_CAP = 3, SYN_MAX = 52;

/** Results: [{k, id, t, s, score, why}] where why says why a result is there when its own name does not match. */
export function query(q, limit = 12) {
  const nq = norm(q);
  if (!items || nq.length < 2) return [];
  const qt = tri(nq);
  const direct = [], syn = [];
  for (const it of items) {
    let own = nameScore(it.nt, nq, qt, it.tt);
    // a hit on the VIVC name behind the title ("Loureiro" -> Loureira) or on a well-known second name ("Zinfandel" ->
    // Primitivo) counts as the grape's own name, and the result says which name was matched
    let aka = null;
    if (it.idTri) { const s = nameScore(it.idNorm, nq, qt, it.idTri); if (s > own) { own = s; if (s >= 68) aka = capName(it.n.find(n => n === nq) || it.idNorm); } }
    for (const x of it.al) { const s = nameScore(x.k, nq, qt, x.t); if (s > own) { own = s; aka = x.n; } }
    let best = own, via = null;
    for (let j = 0; j < it.n.length; j++) {
      const s = nameScore(it.n[j], nq, qt, it.tris[j]);
      if (s > best) { best = s; via = it.n[j]; }
    }
    if (!best) continue;
    if (it.k === 'village' && best < 74) continue; // villages: whole-word matches only, never fuzzy
    const kindBoost = it.k === 'country' ? 3 : it.k === 'region' || it.k === 'style' ? 2 : it.k === 'village' ? -1 : 1;
    // other spellings of a place (local or alternative names) count as its own name; for grapes they are VIVC synonyms
    // a whole synonym ("Trollinger" = Schiava) comes before a longer one that only contains it ("Trollinger x Riesling" = Kerner)
    const synCap = it.k === 'grape' && via && best > own ? (best === 100 ? SYN_MAX : Math.min(best, SYN_MAX - 1)) : 0;
    const isSyn = it.k === 'grape' && synCap > own;
    const base = it.k === 'grape' ? (isSyn ? synCap : own) : best;
    if (!base) continue;
    const aliasWhy = it.k === 'region' && via && best > own && best >= 100 ? `also called “${capName(via)}”` : null;
    const r = { ...it, tris: undefined, tt: undefined, idTri: undefined, idNorm: undefined, al: undefined, score: base + kindBoost, why: isSyn ? `also called “${capName(via)}”` : aka ? `also called “${aka}”` : aliasWhy || it.via || null };
    (isSyn ? syn : direct).push(r);
  }
  // at the same score, the place that carries the name itself comes before one that only lists it ("Znojmo" before Moravia)
  const ownName = x => x.k === 'region' && (x.nt === nq || (curatedIds.has(x.id) && (x.nt.endsWith(' ' + nq) || x.nt.startsWith(nq + ' ')))) ? 1 : 0;
  const isCur = x => x.k === 'region' && curatedIds.has(x.id) ? 1 : 0;
  const order = (a, b) => b.score - a.score || ownName(b) - ownName(a) || isCur(b) - isCur(a) || (b.w || 0) - (a.w || 0) || a.nt.length - b.nt.length || a.t.localeCompare(b.t) || a.id.length - b.id.length;
  direct.sort(order); syn.sort(order);
  // If an exact direct match already owns the query (e.g. region "Champagne", grape "Syrah" via "Shiraz",
  // or "Pinot gris" via "Pinot Grigio"), demote historical VIVC grape synonyms strictly below all direct hits.
  const exactDirect = direct[0] && direct[0].score >= 100;
  const synFinal = exactDirect
    ? (direct[0].k === 'grape' ? [] : syn.slice(0, SYN_CAP).map(x => ({ ...x, score: Math.min(x.score, 20) })))
    : syn.slice(0, SYN_CAP);
  const vil = direct.filter(x => x.k === 'village').slice(0, 4), rest = direct.filter(x => x.k !== 'village');
  return [...rest, ...vil, ...synFinal].sort(order).slice(0, limit);
}

/** When the query names a region exactly and its official permitted-variety list is short, two of those grapes follow
 *  it, labelled with the reason ("Champagne" -> Chardonnay, Pinot noir: "permitted in Champagne (official list)").
 *  The official lists do not rank grapes by importance, so they are ordered by how many appellations permit each one,
 *  and long lists (Rioja, Mosel, Bordeaux) add nothing rather than an order that would mislead. */
const REL_MAX_LIST = 8, REL_SHOW = 2;
export async function withRelated(res, limit = 12) {
  const top = res[0];
  if (!top || top.k !== 'region' || top.score < 100) return res;
  let rec;
  try { rec = await getJSON(`data/regions/${top.id}.json`); } catch { return res; }
  const ids = rec.grapes?.permitted || [];
  if (!ids.length || ids.length > REL_MAX_LIST) return res;
  const label = `permitted in ${top.t} (official list)`;
  const principal = new Set(rec.grapes?.principal || []);
  const pri = x => (principal.has(x.id) ? 1 : 0);
  const rel = ids.map(id => byId.get('grape:' + id)).filter(Boolean)
    .sort((a, b) => pri(b) - pri(a) || (b.w || 0) - (a.w || 0) || a.t.localeCompare(b.t))
    .slice(0, REL_SHOW)
    .map(x => ({ ...x, tris: undefined, tt: undefined, score: 0, why: label }));
  const seen = new Set(rel.map(x => x.id));
  const rest = res.slice(1).filter(x => !(x.k === 'grape' && seen.has(x.id)));
  return [top, ...rel, ...rest].slice(0, limit);
}
