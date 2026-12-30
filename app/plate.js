// Words for the painted plates on the grape pages: what a plate shows, which parts rest on a published description of that
// grape and which are typical. Traits: data/web/grape_plates/<letter>.json, on the scales of the OIV descriptor list. The
// pictures (app/img/plates) are painted from the same numbers by pipeline/src/paint_plates.py; nothing is copied or traced.
// Pure functions, no DOM, so tests/plates_gate.mjs can check every caption in Node.

/** Traits on OIV-like 1 to 9 scales (5 = medium). lobes: 1, 3, 5 or 7. */
export const TYPICAL = { leaf: 5, blade: 'pentagonal', lobes: 5, cut: 5, sinus: 'open', teeth: 5, bunch: 5, form: 'conical', wings: 1, dense: 5, berry: 4, shape: 'round' };
export const TRAITS = Object.keys(TYPICAL);
export const LEAF_TRAITS = ['leaf', 'blade', 'lobes', 'cut', 'sinus', 'teeth'], BUNCH_TRAITS = ['bunch', 'form', 'wings', 'dense'], BERRY_TRAITS = ['berry', 'shape'], BERRY_SAID = [...BERRY_TRAITS, 'tone'];
// width : length of a berry
export const SHAPES = { flat: 1.1, round: 1, 'short oval': .9, 'blunt oval': .88, 'egg-shaped': .84, oval: .8, long: .66 };
// reach of the four lobe tips on each side (middle, upper, lower, base) for each blade shape
export const BLADES = { pentagonal: [1, .9, .74, .58], round: [.92, .95, .92, .82], wedge: [1, .98, .55, .34], heart: [1.1, .74, .74, .74], kidney: [.74, .95, 1, .84] };
export const FORMS = ['cylindrical', 'conical', 'funnel'];
export const SINUS = ['wide', 'open', 'narrow', 'closed', 'overlapping'];


/* ---- Words: what the plate shows and where each trait comes from ---- */
const size = v => v <= 2 ? 'very small' : v <= 3 ? 'small' : v < 5 ? 'small to medium' : v === 5 ? 'medium' : v < 7 ? 'medium to large' : v < 9 ? 'large' : 'very large';
const COLOUR = { noir: 'black', rouge: 'red', rose: 'pink', gris: 'grey', blanc: 'white' };
const SAY = {
  leaf: v => `${size(v)} leaf`,
  blade: v => ({ pentagonal: 'five-sided blade', round: 'round blade', wedge: 'wedge-shaped blade', heart: 'heart-shaped blade', kidney: 'kidney-shaped blade' }[v]),
  lobes: v => v === 1 ? 'no lobes' : `${{ 3: 'three', 5: 'five', 7: 'seven' }[v]} lobes`,
  cut: v => v <= 3 ? 'shallow cuts between the lobes' : v <= 5 ? 'medium-deep cuts between the lobes' : 'deep cuts between the lobes',
  sinus: v => v === 'overlapping' ? 'lobes overlapping where the stalk joins' : `${v} gap where the stalk joins`,
  teeth: v => v <= 3 ? 'short teeth' : v <= 5 ? 'medium teeth' : 'long teeth',
  bunch: v => `${size(v)} bunch`,
  form: v => ({ cylindrical: 'cylindrical shape', conical: 'conical shape', funnel: 'funnel shape' }[v]),
  wings: v => v === 0 ? 'no wings' : v === 1 ? 'one wing' : v === 1.5 ? 'one or two wings' : v === 3.5 ? 'three or four wings' : `${{ 2: 'two', 3: 'three' }[v]} wings`,
  dense: v => v <= 3 ? 'loosely packed' : v < 5 ? 'fairly loosely packed' : v === 5 ? 'medium density' : v < 7 ? 'fairly densely packed' : 'densely packed',
  berry: v => `${size(v)} berries`,
  shape: v => ({ flat: 'slightly flattened', round: 'round', 'short oval': 'short oval', 'blunt oval': 'blunt oval', 'egg-shaped': 'egg-shaped', oval: 'oval', long: 'long oval' }[v]),
  tone: v => ({ violet: 'dark red-violet skin' }[v]),
};
const PLAIN = { leaf: 'leaf size', blade: 'leaf outline', lobes: 'number of lobes', cut: 'depth of the lobes', sinus: 'gap at the leaf stalk', teeth: 'leaf teeth', bunch: 'bunch size', form: 'bunch shape', wings: 'bunch wings', dense: 'how tightly the berries sit', berry: 'berry size', shape: 'berry shape' };
// span: the source gives a range of lobes ([3, 5], or [7, 9] for seven or more); the plate draws one of them, the words give both
const N = { 1: 'no lobes', 3: 'three', 5: 'five', 7: 'seven', 9: 'nine' };
const lobeWords = ([a, b]) => a === 1 ? `${N[1]} or ${b === 3 ? 'three' : `up to ${N[b]}`} lobes` : `${N[a]} ${b - a > 2 ? 'to' : 'or'} ${N[b]} lobes`;
// long: the source gives the length of the bunch, not its overall size
const lengthWords = v => v < 3 ? 'very short' : v === 3 ? 'short' : v < 5 ? 'short to medium-long' : v === 5 ? 'medium-long' : v < 7 ? 'medium-long to long' : v < 9 ? 'long' : 'very long';
// tone: a black or red grape whose skin the source calls dark red-violet, not blue-black
export const listed = (own, keys) => keys.filter(k => own?.[k] !== undefined).map(k => k === 'lobes' && own.span ? lobeWords(own.span) : k === 'bunch' && own.long ? `${lengthWords(own.bunch)} bunch` : SAY[k](own[k]));
export const guessed = own => TRAITS.filter(k => own?.[k] === undefined).map(k => PLAIN[k]);
const and = a => a.length < 2 ? a.join('') : `${a.slice(0, -1).join(', ')} and ${a[a.length - 1]}`;
/** Which of leaf, bunch and berries rest on a source for this variety. */
export const partsSourced = own => [['leaf', LEAF_TRAITS], ['bunch', BUNCH_TRAITS], ['berries', BERRY_TRAITS]].filter(([, k]) => k.some(x => own?.[x] !== undefined)).map(([n]) => n);

/** Text for screen readers: the plate in words, sourced traits first. */
export function plateAlt(name, colour, own) {
  const seen = listed(own, [...TRAITS, 'tone']);
  return `Illustration, not a photo: botanical plate of ${name} with ${COLOUR[colour]} berries. ${seen.length ? `Described for this grape: ${seen.join(', ')}.` : 'No description of its shape was found, so a typical leaf and bunch are painted.'}`;
}
/** Captions as plain text: one line for Beginner, the full account for Expert. */
export function plateWords(name, colour, own, colourFrom) {
  const parts = partsSourced(own), miss = guessed(own), typical = ['leaf', 'bunch', 'berries'].filter(n => !parts.includes(n));
  const lead = 'Illustration painted for this app, not a photo.', be = a => a.length > 1 || a[0] === 'berries';
  // a leaf known only by its size or teeth still has a typical outline, and a bunch known only by its size a typical shape: the caption says so
  const outline = parts.includes('leaf') && own.blade === undefined && own.lobes === undefined, form = parts.includes('bunch') && own.form === undefined;
  const drawn = [outline && 'the outline of the leaf', form && 'the shape of the bunch'].filter(Boolean), cap = t => t[0].toUpperCase() + t.slice(1);
  const also = drawn.length ? ` ${cap(and(drawn))} ${be(drawn) ? 'are' : 'is'}${typical.length ? ' typical too.' : ' typical of a grapevine, not of this grape.'}` : '';
  const begin = !parts.length ? `${lead} Only the berry colour is that of ${name}: no official description of its shape was found, so the leaf, the bunch and the berry shape are typical of a grapevine, not of this grape.`
    : typical.length ? `${lead} The ${and(parts)} follow${be(parts) ? '' : 's'} an official description or photo of ${name}. The ${and(typical)} ${be(typical) ? 'are' : 'is'} typical of a grapevine, not of this grape.${also}`
      : `${lead} Leaf, bunch and berries follow official descriptions or photos of ${name}.${also || (miss.length ? ' Details they leave out are painted as typical for a grapevine.' : '')}`;
  const rows = [['Leaf', LEAF_TRAITS], ['Bunch', BUNCH_TRAITS], ['Berries', BERRY_SAID]].map(([n, k]) => [n, listed(own, k)]).filter(([, a]) => a.length).map(([n, a]) => `${n}: ${a.join(', ')}.`);
  return { begin, expert: `${rows.join(' ')}${rows.length ? ' ' : ''}Berry colour: ${COLOUR[colour]} (${colourFrom}).`, typical: miss.length ? `Painted as typical, no source found: ${miss.join(', ')}.` : '' };
}
