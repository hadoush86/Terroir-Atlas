// Wine style pages (#/s and #/s/<key>), Phase 2. Lists come from data/web/styles.json, built by
// pipeline/src/build_styles.py from official texts only; typical (planted) lists are labelled apart.
import { getJSON, esc, escN, fmt, srcList, styleAreas } from './util.js';

let stP = null;
const load = () => (stP ||= getJSON('data/web/styles.json'));

/** Search entries for the style pages (kind 'style'). */
export const STYLE_SEARCH = [
  ['red', 'Red wine', ['red', 'red wine', 'rouge', 'tinto', 'rosso']],
  ['white', 'White wine', ['white', 'white wine', 'blanc', 'blanco', 'bianco']],
  ['rose', 'Rosé wine', ['rose', 'rose wine', 'rosado', 'rosato', 'pink wine']],
  ['sparkling', 'Sparkling wine', ['sparkling', 'sparkling wine', 'bubbles', 'mousseux', 'espumoso', 'spumante', 'sekt', 'fizz']],
  ['sweet', 'Sweet wine', ['sweet', 'sweet wine', 'dessert wine', 'late harvest', 'noble rot', 'botrytis']],
  ['fortified', 'Fortified wine', ['fortified', 'fortified wine', 'liqueur wine', 'vin doux naturel']],
  ['orange', 'Orange (amber) wine', ['orange', 'orange wine', 'amber wine', 'skin contact', 'qvevri']],
  ['pet-nat', 'Pét-nat (ancestral method)', ['pet nat', 'pet-nat', 'petillant naturel', 'methode ancestrale', 'ancestral method']],
  ['low', 'Low and no alcohol wine', ['low alcohol', 'no alcohol', 'alcohol free', 'dealcoholised', 'dealcoholized', 'non alcoholic']],
];

export async function stylesSheet() {
  const d = await load();
  return `<h1>Wine styles</h1><p class="sub">Find the areas that make each kind of wine</p>
    ${d.styles.map(s => `<a class="rowbtn" href="#/s/${esc(s.key)}" style="text-decoration:none"><b>${esc(s.name)}</b> · ${fmt(styleAreas(s).length)} area${styleAreas(s).length === 1 ? '' : 's'} ›</a>`).join('')}
    <p class="note">${escN(d.about)}</p>`;
}

/** The area ids a style page lists (to frame them on the map). */
export async function styleIds(key) {
  const d = await load(), s = d.styles.find(x => x.key === key);
  return s ? styleAreas(s) : [];
}

// Phase 5 (audit: say plainly which style names are legal): the legal status of each name, from the texts the style pages cite
const LEGAL_NOTE = {
  orange: 'No. “Orange wine” is a trade name, not an EU legal term. Areas are listed only where their own rules define a white wine made with skin contact.',
  'pet-nat': 'No. “Pét-nat” is a trade name. The legal term closest to it is France’s “méthode ancestrale”, used where an area’s rules name it.',
  low: 'Yes, in the EU since Regulation (EU) 2021/2117: “dealcoholised” (no more than 0.5% alcohol) and “partially dealcoholised”.',
  sparkling: 'Yes. EU law defines sparkling wine (at least 3 bar), quality sparkling wine (at least 3.5 bar) and semi-sparkling wine (1 to 2.5 bar).',
  fortified: 'Yes, as “liqueur wine” in EU law (usually 15% to 22% alcohol, with grape spirit added). “Fortified” is the everyday word.',
  sweet: 'Partly. On EU labels “sweet” means at least 45 g of sugar per litre; “dessert wine” is not a legal term.' };
export async function styleSheet(key, regionLinks) {
  const d = await load(), s = d.styles.find(x => x.key === key);
  if (!s) return null;
  const n = s.ids.length, all = styleAreas(s).length;
  const parts = [`${fmt(n)} where an official text names this style`, s.semi?.length ? `${fmt(s.semi.length)} that make only lightly sparkling wine` : '',
    s.typical?.length ? `${fmt(s.typical.length)} known only from planting statistics, listed apart below as typical` : ''].filter(Boolean);
  return `<h1>${esc(s.name)}</h1><p class="sub">${fmt(all)} area${all === 1 ? '' : 's'}${parts.length > 1 ? '' : ' where an official text names this style'}</p>
    ${parts.length > 1 ? `<p class="note">${parts.join(', and ')}. The Filter counts the same ${fmt(all)}.</p>` : ''}
    ${LEGAL_NOTE[key] ? `<p class="flag"><b>Is this a legal term?</b> ${LEGAL_NOTE[key]}</p>` : ''}
    <p>${escN(s.what)}</p>
    ${n ? await regionLinks(s.ids) : '<p class="note">No area in the atlas has an official text naming this style.</p>'}
    ${s.semi?.length ? `<h2>Semi-sparkling only (${fmt(s.semi.length)})</h2><p class="note">Lightly fizzy wines (EU category 8, 1 to 2.5 bar), in areas that do not also list a fully sparkling wine.</p>${await regionLinks(s.semi)}` : ''}
    ${s.typical?.length ? `<h2>From planting statistics (${fmt(s.typical.length)}) <span class="typ">typical</span></h2><p class="note">${escN(s.typical_what)} These areas' rules do not name wine styles.</p>${await regionLinks(s.typical)}` : ''}
    <p class="note">Not every area is listed: the atlas includes an area under a style only when it has read an official text that names the style. An area missing here may still make it.</p>
    ${srcList(s.sources)}
    <p><a class="link" href="#/s">All wine styles ›</a></p>`;
}
