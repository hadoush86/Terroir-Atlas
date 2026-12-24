// Botanical plates: original drawings of a grape's bunch, leaf and berries, made for this app by the code below.
// Nothing is copied or traced from a photo or an existing plate: every outline is worked out from numbers. The numbers
// are the variety's own where an official description gives them (data/web/grape_plates/<letter>.json, on the scales of the OIV
// descriptor list); where none does, the plate uses the typical value in TYPICAL and the caption says so.
// Pure functions, no DOM, so tests/plates_gate.mjs can draw every plate in Node.

/** Traits on OIV-like 1 to 9 scales (5 = medium). lobes: 1, 3, 5 or 7. */
export const TYPICAL = { leaf: 5, blade: 'pentagonal', lobes: 5, cut: 5, sinus: 'open', teeth: 5, bunch: 5, form: 'conical', wings: 1, dense: 5, berry: 4, shape: 'round' };
export const TRAITS = Object.keys(TYPICAL);
export const LEAF_TRAITS = ['leaf', 'blade', 'lobes', 'cut', 'sinus', 'teeth'], BUNCH_TRAITS = ['bunch', 'form', 'wings', 'dense'], BERRY_TRAITS = ['berry', 'shape'];
// width : length of a berry
export const SHAPES = { flat: 1.1, round: 1, 'short oval': .9, 'blunt oval': .88, 'egg-shaped': .84, oval: .8, long: .66 };
// reach of the four lobe tips on each side (middle, upper, lower, base) for each blade shape
export const BLADES = { pentagonal: [1, .9, .74, .58], round: [.92, .95, .92, .82], wedge: [1, .98, .55, .34], heart: [1.1, .74, .74, .74], kidney: [.74, .95, 1, .84] };
export const FORMS = ['cylindrical', 'conical', 'funnel'];
export const SINUS = ['wide', 'open', 'narrow', 'closed', 'overlapping'];

// Berry skins: light, body, shade, line, bloom (the pale film on ripe berries)
const SKIN = {
  noir: [['#7f86b4', '#343964', '#14152f'], ['#8a82ac', '#3d3360', '#19122e'], ['#7480a6', '#2b3459', '#10152c']],
  rouge: [['#cf8a90', '#8a2f45', '#46101f'], ['#c97e80', '#7c273a', '#3d0d1a'], ['#d79a96', '#97394b', '#521625']],
  rose: [['#f3d3c4', '#d18f86', '#97554f'], ['#efc9bd', '#c57f7c', '#8b4a49'], ['#f1d9bd', '#d49d84', '#9d624d']],
  gris: [['#dccfd3', '#a08a97', '#67525f'], ['#d3c4cf', '#927b8d', '#5b4757'], ['#e0d2c8', '#ab9391', '#705a5a']],
  blanc: [['#eef1c0', '#b4c06a', '#728039'], ['#e9efb6', '#a6b75e', '#657632'], ['#f1efc4', '#bfc278', '#7f8443']],
};
const INK = '#2f2a22', PAPER = ['#fbf7ec', '#efe7d3'];

/** Small seeded random source: the same grape always gets the same plate. */
export function seeded(text) {
  let h = 1779033703 ^ text.length;
  for (let i = 0; i < text.length; i++) { h = Math.imul(h ^ text.charCodeAt(i), 3432918353); h = (h << 13) | (h >>> 19); }
  return () => { h = (h + 0x6D2B79F5) | 0; let t = Math.imul(h ^ (h >>> 15), 1 | h); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
}
const n1 = v => +v.toFixed(1), rad = d => d * Math.PI / 180, mix = (a, b, t) => a + (b - a) * t, clamp = (v, a, b) => Math.min(b, Math.max(a, v));
const line = pts => pts.map((p, i) => `${i ? 'L' : 'M'}${n1(p[0])} ${n1(p[1])}`).join('');
/** Smooth curve through points (Catmull-Rom as cubic Béziers). */
function curve(p) {
  let d = `M${n1(p[0][0])} ${n1(p[0][1])}`;
  for (let i = 0; i < p.length - 1; i++) {
    const a = p[i - 1] || p[i], b = p[i], c = p[i + 1], e = p[i + 2] || c;
    d += `C${n1(b[0] + (c[0] - a[0]) / 6)} ${n1(b[1] + (c[1] - a[1]) / 6)} ${n1(c[0] - (e[0] - b[0]) / 6)} ${n1(c[1] - (e[1] - b[1]) / 6)} ${n1(c[0])} ${n1(c[1])}`;
  }
  return d;
}

/* ---- Leaf: an outline in polar form around the point where the stalk joins, 0° = tip of the middle lobe ---- */
function leaf(t, rnd, size, look) {
  const B = BLADES[t.blade], n = t.lobes, deep = (t.cut - 1) / 8;
  // lobe tips [angle, reach] and the notches between them [angle, reach]; a leaf with fewer lobes has shallower notches
  const up = n === 1 ? .04 : n === 3 ? mix(.12, .5, deep) : mix(.12, .62, deep);
  const low = n <= 3 ? .03 : mix(.07, .5, deep), extra = n === 7 ? mix(.2, .44, deep) : 0;
  const pet = { wide: 74, open: 36, narrow: 17, closed: 5, overlapping: -16 }[t.sinus];
  const side = s => {
    const j = () => (rnd() - .5);
    const T = [[0, B[0]], [s * (54 + 3 * j()), B[1] + .03 * j()], [s * (103 + 4 * j()), B[2] + .03 * j()], [s * (146 + 3 * j()), B[3]]];
    const V = [[s * (27 + 2 * j()), (B[0] + B[1]) * .479 * (1 - up)], [s * (79 + 2 * j()), (B[1] + B[2]) * .488 * (1 - low)], [s * (126 + 2 * j()), (B[2] + B[3]) * .493 * (1 - extra)]];
    const end = [s * (180 - pet / 2), B[3] * .83];
    return [T[0], V[0], T[1], V[1], T[2], V[2], T[3], end];
  };
  const env = s => {
    const k = side(s), out = [];
    for (let i = 0; i < k.length - 1; i++) {
      const [a0, r0] = k[i], [a1, r1] = k[i + 1], tip = i % 2 === 0;
      for (let q = 0; q < 14; q++) {
        const u = q / 14, e = tip ? Math.pow(u, .82) : 1 - Math.pow(1 - u, .82);       // lobes are full, notches are narrow
        const w = (1 - Math.cos(Math.PI * e)) / 2;
        out.push([mix(a0, a1, u), mix(r0, r1, w)]);
      }
    }
    out.push(k[k.length - 1]);
    return out;
  };
  const P = (a, r) => [Math.sin(rad(a)) * r * size, -Math.cos(rad(a)) * r * size];
  // teeth: walk along the outline and push it out into points
  const bite = mix(.014, .088, (t.teeth - 1) / 8);
  const toothed = s => {
    const e = env(s), pts = e.map(([a, r]) => P(a, r)), L = [0];
    for (let i = 1; i < pts.length; i++) L.push(L[i - 1] + Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]));
    const total = L[L.length - 1], out = [], tips = [];
    const at = d => { let i = 1; while (i < L.length - 1 && L[i] < d) i++; const u = (d - L[i - 1]) / (L[i] - L[i - 1] || 1); return [mix(e[i - 1][0], e[i][0], u), mix(e[i - 1][1], e[i][1], u)]; };
    let d = 0; const step = size * mix(.085, .118, (t.teeth - 1) / 8);
    while (d < total - step * .3) {
      const w = Math.min(step * (.72 + .62 * rnd()), total - d), h = bite * (.7 + .6 * rnd());
      const [a0, r0] = at(d), [am, rm] = at(d + w * .42), [ae, re] = at(d + w * .86);
      out.push(P(a0, r0 - .006), P(mix(a0, am, .55), mix(r0, rm, .55) + h * .72), P(am, rm + h), P(ae, re + h * .3));
      tips.push([am, rm + h * .8]);
      d += w;
    }
    const last = e[e.length - 1]; out.push(P(last[0], last[1]));
    return { out, tips };
  };
  const R = toothed(1), Lf = toothed(-1);
  const outline = [...Lf.out.slice().reverse(), ...R.out.slice(1)];
  const stalk = [0, 0], notch = [0, size * (t.sinus === 'wide' ? .02 : .05)];
  const body = `${line(outline)}Q${n1(P(178, .2)[0])} ${n1(P(180, .24)[1])} ${notch.map(n1).join(' ')}Q${n1(-P(178, .2)[0])} ${n1(P(180, .24)[1])} ${outline[0].map(n1).join(' ')}Z`;
  // veins: five main ones to the lobe tips, side veins to the teeth
  const edge = a => { const s = Math.sign(a) || 1, e = env0[s > 0 ? 0 : 1]; let b = e[0]; for (const q of e) if (Math.abs(q[0] - a) < Math.abs(b[0] - a)) b = q; return b[1]; };
  const env0 = [env(1), env(-1)];
  const mains = [0, 54, -54, 103, -103, 148, -148].map(a => ({ a, r: edge(a) * .95 }));
  const main = [], sideV = [], web = [];
  for (const { a, r } of mains) {
    const bend = a ? Math.sign(a) * -look.bend : look.mid;
    const pts = [stalk, P(a + bend, r * .4), P(a + bend * .4, r * .75), P(a, r)];
    main.push([curve(pts), Math.abs(a) > 140 ? .55 : Math.abs(a) > 90 ? .8 : 1]);
    const k = Math.abs(a) > 140 ? 2 : look.veins;
    for (let i = 0; i < k; i++) for (const s of [-1, 1]) {
      const u = .2 + i * (.66 / k) + (s > 0 ? look.step : 0), base = P(a + bend * (1 - u), r * u);
      const ang = a + s * (mix(47, 34, u) + look.fan), reach = (Math.abs(a) > 90 ? .2 : .32) * (1 - u * .72);
      let end = [base[0] + Math.sin(rad(ang)) * reach * size, base[1] - Math.cos(rad(ang)) * reach * size];
      const th = Math.atan2(end[0], -end[1]) * 180 / Math.PI, rr = Math.hypot(...end) / size, lim = edge(th) * .96;
      if (Math.abs(th) > 180 - pet / 2 - 3) continue;
      if (rr > lim) end = P(th, lim);
      const m = [mix(base[0], end[0], .5) + Math.sin(rad(a)) * size * .012, mix(base[1], end[1], .5) - Math.cos(rad(a)) * size * .012];
      sideV.push(curve([base, m, end]));
      for (const v of [.4, .72]) { const c = [mix(base[0], end[0], v), mix(base[1], end[1], v)], g = rad(ang + s * 62), q = size * .055 * (1 - u * .4); web.push(`M${n1(c[0])} ${n1(c[1])}l${n1(Math.sin(g) * q)} ${n1(-Math.cos(g) * q)}`); }
    }
  }
  // soft light between the side veins, so the blade reads as gently raised
  const puffs = [];
  for (const { a, r } of mains.slice(0, 5)) for (const s of [-1, 1]) for (const u of [.42, .66]) {
    const c = P(a + s * mix(15, 9, u), r * u); puffs.push(`<ellipse cx="${n1(c[0])}" cy="${n1(c[1])}" rx="${n1(size * .06)}" ry="${n1(size * .1)}" transform="rotate(${n1(a + s * 24)} ${n1(c[0])} ${n1(c[1])})"/>`);
  }
  return { body, main, side: sideV.join(''), web: web.join(''), puffs: puffs.join('') };
}

/* ---- Bunch: berries placed in the round about a stem, then drawn back to front ---- */
function bunch(t, rnd) {
  const len = mix(235, 455, (t.bunch - 1) / 8), br = mix(11.5, 27, (t.berry - 1) / 8);
  const wide = clamp(len * { cylindrical: .2, conical: .285, funnel: .29 }[t.form], br * 2.3, 118);
  const prof = u => { // half-width along the bunch, 0 = top
    const cap = Math.sqrt(clamp(u / .09, 0, 1)) , tail = Math.sqrt(clamp((1 - u) / .1, 0, 1));
    const f = t.form === 'cylindrical' ? 1 - .12 * u : t.form === 'conical' ? 1 - .68 * u : u < .3 ? 1 - .3 * u : .91 * mix(.72, .42, (u - .3) / .7);
    return wide * f * Math.min(1, .55 + .45 * cap) * tail;
  };
  const parts = [{ x: 0, y: 0, len, prof, tilt: 0 }];
  const wing = (s, k, y) => { const l = len * k; parts.push({ x: s * wide * .62, y, len: l, tilt: s * 21, prof: u => l * .3 * (1 - .55 * u) * Math.sqrt(clamp(u / .12, 0, 1)) * Math.sqrt(clamp((1 - u) / .15, 0, 1)) }); };
  const s0 = rnd() < .5 ? -1 : 1;
  const wn = t.wings === 1.5 ? (rnd() < .5 ? 1 : 2) : Math.floor(t.wings);        // 1.5 = "one or two wings", 3.5 = "three or four"
  if (wn >= 1) wing(s0, .4, len * .02);
  if (wn >= 2) wing(-s0, .32, len * .05);
  if (wn >= 3) wing(s0, .26, len * .2);
  const gap = mix(1.12, .74, (t.dense - 1) / 8) * 2 * br;      // distance between berry centres
  const B = [], S = SHAPES[t.shape], cell = new Map(), key = (x, y) => Math.floor(x / gap) + ',' + Math.floor(y / gap);
  for (const [pi, p] of parts.entries()) {
    const tries = pi ? 1200 : 5200, c = Math.cos(rad(p.tilt)), s = Math.sin(rad(p.tilt));
    for (let i = 0; i < tries; i++) {
      const u = rnd(), R = p.prof(u); if (R < br * .2) continue;
      const a = rnd() * 2 * Math.PI, q = R * Math.sqrt(mix(.2, 1, rnd()));
      const x0 = Math.cos(a) * q, y0 = u * p.len, x = p.x + x0 * c + y0 * s, y = p.y + y0 * c - x0 * s * .4, z = Math.sin(a) * q;
      if (z < -wide * .55) continue;
      let ok = true; const gx = Math.floor(x / gap), gy = Math.floor(y / gap);
      for (let dx = -1; ok && dx < 2; dx++) for (let dy = -1; ok && dy < 2; dy++) for (const o of cell.get((gx + dx) + ',' + (gy + dy)) || [])
        if ((o.x - x) ** 2 + ((o.y - y) * Math.min(1, S * 1.05)) ** 2 + ((o.z - z) * .9) ** 2 < gap * gap) { ok = false; break; }
      if (!ok) continue;
      const b = { x, y, z, stem: [p.x + y0 * s, p.y + (y0 - br * 2.2) * c], part: pi }; B.push(b);
      const k = key(x, y); if (!cell.has(k)) cell.set(k, []); cell.get(k).push(b);
    }
  }
  B.sort((a, b) => a.z - b.z);
  return { B, br, S, len, wide, parts };
}

/** Full description of the traits drawn: a grape's own values over the typical ones. */
export const traitsOf = own => ({ ...TYPICAL, ...(own || {}) });

/** The plate as an SVG string. id seeds the arrangement; colour is VIVC's berry colour; own holds the sourced traits. */
export function plateSVG(id, name, colour, own, label) {
  const skin = SKIN[colour]; if (!skin) return '';
  const t = traitsOf(own), rnd = seeded(id), u = 'p' + id.replace(/[^a-z0-9]/gi, '');
  const flip = rnd() < .5 ? -1 : 1, W = 600, H = 700;
  // small differences for looks only, never a trait: how the leaf hangs, a few per cent in scale (under half a step of
  // the leaf size scale) and how its veins branch. Seeded on their own, so the same grape always draws the same way.
  const lr = seeded(`${id}/leaf`), look = { veins: 5 + Math.floor(lr() * 3), fan: mix(-6, 6, lr()), bend: mix(1.5, 7, lr()), mid: mix(-3, 3, lr()), step: mix(.02, .08, lr()) };
  const size = mix(118, 186, (t.leaf - 1) / 8) * mix(.97, 1.03, lr()), lf = leaf(t, rnd, size, look), bn = bunch(t, rnd);
  const topY = 150, cx = 300 - flip * 92, tilt = flip * mix(8, 44, lr());
  const node = [cx + flip * 6, 62], reach = size * .96 + 22, leafAt = [clamp(cx + flip * (bn.wide * .8 + size * .92), reach, W - reach), 206 + 18 * lr()];
  // cane across the top, tendril on the far side
  const cane = [[cx - flip * 172, 78 + 8 * rnd()], [cx - flip * 88, 58], node, [cx + flip * 130, 46], [cx + flip * 348, 62 - 14 * rnd()]];
  const caneD = curve(cane), tn = [cx - flip * 84, 60], turns = 2.4 + rnd();
  const tend = [tn, [tn[0] - flip * 26, 106], [tn[0] - flip * 44, 152]];
  for (let i = 1; i <= 16; i++) { const a = i / 16 * turns * 2 * Math.PI, r = 19 * (1 - i / 21); tend.push([tn[0] - flip * (44 + 19) + flip * Math.cos(a) * r, 156 + Math.sin(a) * r + i * 1.7]); }
  const stalkEnd = [leafAt[0], leafAt[1]];
  const petiole = curve([[node[0] + flip * 8, node[1] - 2], [mix(node[0], stalkEnd[0], .45), node[1] + 44], [stalkEnd[0] - flip * 16, stalkEnd[1] - 46], stalkEnd]);
  const px = cx, stem = curve([node, [px + flip * 5, 96], [px - flip * 2, 124], [px, topY + 14]]);
  // stems inside the bunch, seen between loose berries
  const rachis = curve([[0, 0], [flip * 3, bn.len * .3], [-flip * 2, bn.len * .62], [0, bn.len * .9]]);
  const loose = t.dense <= 5;
  const ped = bn.B.filter(b => b.z > -bn.wide * .3).map(b => `M${n1(b.stem[0])} ${n1(b.stem[1])}Q${n1(mix(b.stem[0], b.x, .55))} ${n1(b.stem[1] + 2)} ${n1(b.x)} ${n1(b.y - bn.br * .8)}`).join('');
  const wingStems = bn.parts.slice(1).map(p => `M0 4Q${n1(p.x * .6)} ${n1(p.y - 8)} ${n1(p.x)} ${n1(p.y + 8)}`).join('');
  const ry = bn.br / Math.sqrt(bn.S), rx = bn.br * Math.sqrt(bn.S);
  const zs = bn.wide, back = b => clamp((b.z + zs * .55) / (zs * 1.35), 0, 1);
  const berries = bn.B.map(b => {
    const k = Math.floor(rnd() * 3), lean = clamp((b.x / (bn.wide || 1)) * -16, -24, 24) + (rnd() - .5) * 14, d = back(b);
    const sc = mix(.93, 1.03, rnd());
    const at = `translate(${n1(b.x)} ${n1(b.y)})rotate(${n1(lean)})scale(${(sc).toFixed(2)})`;
    return `<use href="#${u}b${k}${d < .3 ? 'z' : d < .58 ? 'y' : 'x'}" transform="${at}"/>`;
  }).join('');
  const hex = (a, b, w) => '#' + [1, 3, 5].map(i => Math.round(mix(parseInt(a.slice(i, i + 2), 16), parseInt(b.slice(i, i + 2), 16), w)).toString(16).padStart(2, '0')).join('');
  // three depths: x in front, y behind it, z deep in the bunch and in shade
  const berryDef = [['x', 0], ['y', .3], ['z', .62]].map(([k, w]) => skin.map(c => [hex(c[0], c[2], w), hex(c[1], c[2], w), c[2]]).map((c, i) => `<radialGradient id="${u}g${i}${k}" cx=".36" cy=".3" r=".78"><stop offset="0" stop-color="${c[0]}"/><stop offset=".42" stop-color="${c[1]}"/><stop offset="1" stop-color="${c[2]}"/></radialGradient>
<g id="${u}b${i}${k}"><ellipse rx="${n1(rx)}" ry="${n1(ry)}" fill="url(#${u}g${i}${k})" stroke="${c[2]}" stroke-width=".9"/>${[.62, .76, .9].map((v, q) => `<path d="M${n1(rx * v * .96)} ${n1(-ry * .22 + q * 2)}A${n1(rx * v)} ${n1(ry * v)} 0 0 1 ${n1(-rx * .28)} ${n1(ry * v * .95)}" fill="none" stroke="${c[2]}" stroke-width=".7" opacity="${[.3, .42, .55][q]}"/>`).join('')}<ellipse cx="${n1(-rx * .34)}" cy="${n1(-ry * .4)}" rx="${n1(rx * .26)}" ry="${n1(ry * .15)}" fill="#fff" opacity="${[.5, .32, .14]['xyz'.indexOf(k)]}" transform="rotate(-34 ${n1(-rx * .34)} ${n1(-ry * .4)})"/><circle cx="${n1(rx * .12)}" cy="${n1(ry * .78)}" r="${n1(Math.max(1, bn.br * .07))}" fill="${c[2]}" opacity=".8"/></g>`).join('')).join('');
  const bottom = Math.max(...bn.B.map(b => b.y)) + ry, scale = Math.min(1, (618 - topY) / bottom);
  const fs = clamp(620 / Math.max(12, name.length) * 1.15, 17, 30);
  const E = s => s.replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  return `<svg class="plate" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${W} ${H}" width="${W}" height="${H}" role="img" aria-label="${E(label)}"><g aria-hidden="true">
<defs><radialGradient id="${u}p" cx=".5" cy=".42" r=".75"><stop offset="0" stop-color="${PAPER[0]}"/><stop offset="1" stop-color="${PAPER[1]}"/></radialGradient>
<radialGradient id="${u}l" gradientUnits="userSpaceOnUse" cx="0" cy="${n1(-size * .3)}" r="${n1(size * 1.05)}"><stop offset="0" stop-color="#93ab5f"/><stop offset=".6" stop-color="#6f8f48"/><stop offset="1" stop-color="#56763a"/></radialGradient>${berryDef}</defs>
<rect width="${W}" height="${H}" fill="url(#${u}p)"/><rect x="16" y="16" width="${W - 32}" height="${H - 32}" fill="none" stroke="${INK}" stroke-width="1" opacity=".38"/>
<path d="${curve(tend)}" fill="none" stroke="#7d8a4a" stroke-width="3" stroke-linecap="round"/>
<path d="${caneD}" fill="none" stroke="#5a4028" stroke-width="13" stroke-linecap="round"/><path d="${caneD}" fill="none" stroke="#a37d52" stroke-width="10" stroke-linecap="round"/><path d="${caneD}" fill="none" stroke="#7b5836" stroke-width="10" stroke-dasharray="1 7 16 5 3 9" opacity=".45"/><ellipse cx="${n1(node[0])}" cy="${node[1]}" rx="12" ry="9" fill="#8f6a43" stroke="#5a4028"/>
<path d="${petiole}" fill="none" stroke="#5b5a30" stroke-width="6" stroke-linecap="round"/><path d="${petiole}" fill="none" stroke="#a9a55c" stroke-width="4" stroke-linecap="round"/>
<g transform="translate(${n1(leafAt[0])} ${leafAt[1]})rotate(${n1(180 - tilt)})"><path d="${lf.body}" fill="url(#${u}l)" stroke="#34491f" stroke-width="1.6" stroke-linejoin="round"/><g fill="#c3d28a" opacity=".2">${lf.puffs}</g>
<path d="${lf.web}" fill="none" stroke="#3f5a26" stroke-width=".7" opacity=".5"/><path d="${lf.side}" fill="none" stroke="#3f5a26" stroke-width="2.3" opacity=".45"/><path d="${lf.side}" fill="none" stroke="#c9d59a" stroke-width="1.2"/>${lf.main.map(([d, w]) => `<path d="${d}" fill="none" stroke="#3f5a26" stroke-width="${n1(4.6 * w)}" opacity=".5"/><path d="${d}" fill="none" stroke="#dbe3b0" stroke-width="${n1(2.7 * w)}" stroke-linecap="round"/>`).join('')}</g>
<path d="${stem}" fill="none" stroke="#4f5528" stroke-width="7.5" stroke-linecap="round"/><path d="${stem}" fill="none" stroke="#9aa256" stroke-width="5" stroke-linecap="round"/>
<g transform="translate(${n1(px)} ${topY})scale(${scale.toFixed(3)})"><path d="${rachis}${wingStems}" fill="none" stroke="#7f8b45" stroke-width="5" stroke-linecap="round"/>${loose ? `<path d="${ped}" fill="none" stroke="#87934c" stroke-width="2"/>` : ''}${berries}</g>
<text x="${W / 2}" y="652" text-anchor="middle" font-family="'Cormorant Garamond', Georgia, serif" font-style="italic" font-weight="500" font-size="${n1(fs)}" fill="${INK}">${E(name)}</text><text x="${W / 2}" y="674" text-anchor="middle" font-family="'Cormorant Garamond', Georgia, serif" font-weight="500" font-size="15" letter-spacing="1.6" fill="${INK}" opacity=".78">Illustration</text></g></svg>`;
}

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
};
const PLAIN = { leaf: 'leaf size', blade: 'leaf outline', lobes: 'number of lobes', cut: 'depth of the lobes', sinus: 'gap at the leaf stalk', teeth: 'leaf teeth', bunch: 'bunch size', form: 'bunch shape', wings: 'bunch wings', dense: 'how tightly the berries sit', berry: 'berry size', shape: 'berry shape' };
// span: the source gives a range of lobes ([3, 5], or [7, 9] for seven or more); the plate draws one of them, the words give both
const N = { 1: 'no lobes', 3: 'three', 5: 'five', 7: 'seven', 9: 'nine' };
const lobeWords = ([a, b]) => a === 1 ? `${N[1]} or ${b === 3 ? 'three' : `up to ${N[b]}`} lobes` : `${N[a]} ${b - a > 2 ? 'to' : 'or'} ${N[b]} lobes`;
// long: the source gives the length of the bunch, not its overall size
const lengthWords = v => v < 3 ? 'very short' : v === 3 ? 'short' : v < 5 ? 'short to medium-long' : v === 5 ? 'medium-long' : v < 7 ? 'medium-long to long' : v < 9 ? 'long' : 'very long';
export const listed = (own, keys) => keys.filter(k => own?.[k] !== undefined).map(k => k === 'lobes' && own.span ? lobeWords(own.span) : k === 'bunch' && own.long ? `${lengthWords(own.bunch)} bunch` : SAY[k](own[k]));
export const guessed = own => TRAITS.filter(k => own?.[k] === undefined).map(k => PLAIN[k]);
const and = a => a.length < 2 ? a.join('') : `${a.slice(0, -1).join(', ')} and ${a[a.length - 1]}`;
/** Which of leaf, bunch and berries rest on a source for this variety. */
export const partsSourced = own => [['leaf', LEAF_TRAITS], ['bunch', BUNCH_TRAITS], ['berries', BERRY_TRAITS]].filter(([, k]) => k.some(x => own?.[x] !== undefined)).map(([n]) => n);

/** Text for screen readers: the plate in words, sourced traits first. */
export function plateAlt(name, colour, own) {
  const seen = listed(own, TRAITS);
  return `Illustration, not a photo: botanical plate of ${name} with ${COLOUR[colour]} berries. ${seen.length ? `Described for this grape: ${seen.join(', ')}.` : 'No description of its shape was found, so a typical leaf and bunch are drawn.'}`;
}
/** Captions as plain text: one line for Beginner, the full account for Expert. */
export function plateWords(name, colour, own, colourFrom) {
  const parts = partsSourced(own), miss = guessed(own), typical = ['leaf', 'bunch', 'berries'].filter(n => !parts.includes(n));
  const lead = 'Illustration drawn for this app, not a photo.', be = a => a.length > 1 || a[0] === 'berries';
  // a leaf known only by its size or teeth still has a typical outline, and the caption says so
  const outline = parts.includes('leaf') && own.blade === undefined && own.lobes === undefined;
  const begin = !parts.length ? `${lead} Only the berry colour is that of ${name}: no official description of its shape was found, so the leaf, the bunch and the berry shape are typical of a grapevine, not of this grape.`
    : typical.length ? `${lead} The ${and(parts)} follow${be(parts) ? '' : 's'} a published description of ${name}. The ${and(typical)} ${be(typical) ? 'are' : 'is'} typical of a grapevine, not of this grape.${outline ? ' So is the outline of the leaf.' : ''}`
      : `${lead} Leaf, bunch and berries follow published descriptions of ${name}.${outline ? ' The outline of the leaf is typical of a grapevine, not of this grape.' : miss.length ? ' Details they leave out are drawn as typical for a grapevine.' : ''}`;
  const rows = [['Leaf', LEAF_TRAITS], ['Bunch', BUNCH_TRAITS], ['Berries', BERRY_TRAITS]].map(([n, k]) => [n, listed(own, k)]).filter(([, a]) => a.length).map(([n, a]) => `${n}: ${a.join(', ')}.`);
  return { begin, expert: `${rows.join(' ')}${rows.length ? ' ' : ''}Berry colour: ${COLOUR[colour]} (${colourFrom}).`, typical: miss.length ? `Drawn as typical, no source found: ${miss.join(', ')}.` : '' };
}
