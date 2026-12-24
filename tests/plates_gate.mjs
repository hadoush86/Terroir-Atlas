// Painted botanical plates: every grape listed in data/web/grape_plates, its traits, sources, caption and picture are checked. Exit 1 with a list on any fault.
// Usage: node tests/plates_gate.mjs
import fs from 'node:fs';
import { createHash } from 'node:crypto';
import { plateAlt, plateWords, partsSourced, TRAITS, LEAF_TRAITS, BUNCH_TRAITS, BERRY_TRAITS, SHAPES, BLADES, FORMS, SINUS } from '../app/plate.js';

const root = new URL('../', import.meta.url), read = p => JSON.parse(fs.readFileSync(new URL(p, root), 'utf8'));
const list = o => Array.isArray(o) ? o : Object.keys(o);
const scale = v => Number.isFinite(v) && v >= 1 && v <= 9;
const OK = { leaf: scale, cut: scale, teeth: scale, bunch: scale, dense: scale, berry: scale, blade: v => list(BLADES).includes(v), lobes: v => [1, 3, 5, 7].includes(v),
  sinus: v => list(SINUS).includes(v), form: v => list(FORMS).includes(v), wings: v => [0, 1, 1.5, 2, 3, 3.5].includes(v), shape: v => list(SHAPES).includes(v) };
const PART = { leaf: LEAF_TRAITS, bunch: BUNCH_TRAITS, berry: BERRY_TRAITS };
const COLOURS = ['blanc', 'noir', 'rouge', 'rose', 'gris'];
const bad = [], drawn = new Map(), n = { all: 0, part: 0, none: 0, form: 0, outline: 0 };
let most = 0, bytes = 0;
const sha = x => createHash('sha256').update(x).digest('hex');
for (const f of fs.readdirSync(new URL('data/web/grape_plates/', root))) {
  const pics = fs.existsSync(new URL(`data/web/grape_images/${f}`, root)) ? read(`data/web/grape_images/${f}`) : {};
  for (const [id, e] of Object.entries(read(`data/web/grape_plates/${f}`))) {
    const say = m => bad.push(`${id}: ${m}`);
    if ((/^[a-z]/.test(id) ? id[0] : '_') + '.json' !== f) say(`is in ${f}`);
    if (!fs.existsSync(new URL(`data/grapes/${id}.json`, root))) { say('no such grape'); continue; }
    const g = read(`data/grapes/${id}.json`), colour = e.skin?.colour || g.berry_colour;
    if (pics[id]) say('already has a photo or historic plate');
    if (!COLOURS.includes(colour)) { say('no known berry colour, so it must keep "Not available"'); continue; }
    for (const [k, v] of Object.entries(e.t)) {
      if (k === 'span') { if (!(Array.isArray(v) && v.length === 2 && v[0] < v[1] && v.every(n => [1, 3, 5, 7, 9].includes(n)) && e.t.lobes >= v[0] && e.t.lobes <= v[1])) say(`the drawn lobes do not fit the range ${v}`); }
      else if (k === 'tone') { if (v !== 'violet' || !['noir', 'rouge'].includes(colour) || !e.s.some(s => s.for.includes('berry'))) say('a red-violet skin goes with a black or red grape and a berry source'); }
      else if (k === 'long') { if (v !== true || !e.t.bunch) say('long goes with a bunch length only'); }
      else if (!TRAITS.includes(k)) say(`unknown trait ${k}`); else if (!OK[k](v)) say(`${k} cannot be ${v}`);
    }
    for (const [part, keys] of Object.entries(PART)) {
      const has = keys.some(k => k in e.t), src = e.s.some(s => s.for.includes(part));
      if (has !== src) say(`${part}: ${has ? 'traits without a source' : 'a source without traits'}`);
    }
    for (const s of [...e.s, ...(e.skin ? [e.skin] : [])]) {
      if (!/^https?:\/\/[^\s"<>]+$/.test(s.url) || !s.name || !/^\d{4}-\d\d-\d\d$/.test(s.checked)) say('source needs a name, an address and a date');
      if (/wikipedia|wine-searcher|winefolly|amazon|nursery|\bshop\b/i.test(s.url)) say(`not an official source: ${s.url}`);
    }
    // the picture: there, painted from exactly these traits, of the stated size, light enough, and like no other
    const name = g.display_name, file = new URL(`app/img/plates/${id}.webp`, root);
    if (!fs.existsSync(file)) { say('no painted picture'); continue; }
    const b = fs.readFileSync(file), stamp = `ta-plate:${sha(JSON.stringify([colour, e.t])).slice(0, 16)}`;
    if (b.toString('latin1', 0, 4) !== 'RIFF' || b.toString('latin1', 8, 16) !== 'WEBPVP8X') { say('picture is not in the expected format'); continue; }
    if (!Array.isArray(e.pic) || e.pic[0] !== 1 + b.readUIntLE(24, 3) || e.pic[1] !== 1 + b.readUIntLE(27, 3) || e.pic[0] !== 1000) say(`size ${e.pic} is not the size of the picture`);
    if (!b.includes(stamp)) say('painted from other traits or another colour: paint it again');
    if (b.length > 130000) say(`picture is ${b.length} bytes (limit 130,000)`);
    if (!/^Illustration, not a photo: /.test(plateAlt(name, colour, e.t)) || !plateAlt(name, colour, e.t).includes(name)) say('not labelled as an illustration');
    const w = plateWords(name, colour, e.t, 'VIVC'), text = `${w.begin} ${w.expert} ${w.typical}`;
    if (!w.begin.startsWith('Illustration painted for this app, not a photo.') || /undefined|NaN/.test(text)) say('caption is broken');
    if (TRAITS.some(k => !(k in e.t)) !== !!w.typical) say('caption hides what is only typical');
    // the one-line Beginner caption names every part, the leaf outline and the bunch shape, when typical and not this grape's own
    const told = w.begin.split('.').filter(x => /typical/.test(x)).join('.'), sourced = partsSourced(e.t);
    for (const part of ['leaf', 'bunch', sourced.length ? 'berries' : 'berry shape']) if (!sourced.includes(part) && !told.includes(part)) say(`caption does not say the ${part} is typical`);
    if (sourced.includes('leaf') && !('blade' in e.t) && !('lobes' in e.t) && !/outline of the leaf/.test(told)) say('caption does not say the leaf outline is typical');
    if (sourced.includes('bunch') && !('form' in e.t) && !/shape of the bunch/.test(told)) say('caption does not say the bunch shape is typical');
    if (!('form' in e.t)) n.form++; if (!('blade' in e.t) && !('lobes' in e.t)) n.outline++;
    const same = sha(b); if (drawn.has(same)) say(`same picture as ${drawn.get(same)}`);
    drawn.set(same, id); most = Math.max(most, b.length); bytes += b.length;
    const p = partsSourced(e.t).length; n[p === 3 ? 'all' : p ? 'part' : 'none']++;
  }
}
for (const f of fs.readdirSync(new URL('app/img/plates/', root))) if (![...drawn.values()].includes(f.replace(/\.webp$/, ''))) bad.push(`${f}: picture without an entry in data/web/grape_plates`);
console.log(`plates: ${drawn.size} painted; leaf, bunch and berries sourced ${n.all}, partly ${n.part}, typical only ${n.none}; typical bunch shape ${n.form}, typical leaf outline ${n.outline}; heaviest ${Math.round(most / 1000)} KB, average ${Math.round(bytes / drawn.size / 1000)} KB`);
if (bad.length) { console.error(bad.join('\n')); process.exit(1); }
