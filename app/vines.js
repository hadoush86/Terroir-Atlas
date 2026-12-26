// Terroir Atlas: grounded human-scale 3D vineyard engine (ta-v10-79; every row in real leaf and fruit since ta-v10-153).
// One reusable scene rendered directly on the shared WebGLRenderer (#gl in main.js) — no second WebGL context.
// Scale: 1 unit = 1 metre. Continuous hillside grade matches sourced regional mean slope (e.g. Mosel 12.8°),
// every post and gnarled trunk uses outward-wound merged bark geometry anchored 35 cm deep into tilled soil
// with earth contact mounds and directional cast shadows, 3D wire tubes, dense non-black 3D palmate foliage,
// helical tendrils, floral inflorescences (BBCH 53-69), smooth packed grape bunches (BBCH 71-89),
// autumn colour/fall (BBCH 91-97), and winter pruned wood with buds (BBCH 00).
import * as THREE from 'three';

const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const mix = (a, b, t) => a + (b - a) * t;
const smooth = (a, b, x) => { const t = clamp((x - a) / (b - a)); return t * t * (3 - 2 * t); };
function rng(seed) { let s = (seed >>> 0) || 1; return () => ((s = (s * 1664525 + 1013904223) >>> 0) / 4294967296); }

// Hero row geometry constants (human scale, metres)
export const VINES = 7;
export const SPACING = 1.2;
export const ROW_GAP = 2.0;
export const DEPTH_ROWS = 5; // rows at z = -2.0, -4.0, -6.0, -8.0, -10.0 m
const DEPTH_HALF = 12, DEPTH_BAY = 2.4, DEPTH_BAYS = 10; // every row behind runs 24 m, so the block reads as a real parcel from the air
export const SHOOTS_PER_VINE = 8;
export const LATERALS_PER_VINE = 4;
export const NODES = 8;
export const BERRIES_PER_BUNCH = 16;
export const FLORETS_PER_PANICLE = 20;
export const FALLEN_LEAVES = 84;
const FALLEN_PER_ROW = 70;
const CORDON_Y = 0.78;
const POST_XS = [-1.8, 1.8]; // between the vines, so no post hides a trunk

// Every row is drawn from the front row's own vines, leaf by leaf and bunch by bunch. Only how finely each leaf and
// berry is cut depends on the distance (metres, as seen through a 40 degree lens); nothing is ever left out for a shape.
export const DETAIL = [
  { name: 'near', upTo: 3.2 },
  { name: 'mid', upTo: 8.5 },
  { name: 'far', upTo: Infinity },
];
const HERO_SWAP = 7.5; // past this the front row is drawn the same way as the others

const Y_AXIS = new THREE.Vector3(0, 1, 0);
const M4 = new THREE.Matrix4();
const Q = new THREE.Quaternion();
const P = new THREE.Vector3();
const S = new THREE.Vector3();
const E = new THREE.Euler();
const C = new THREE.Color();
const C2 = new THREE.Color();
const HIDE = new THREE.Matrix4().makeScale(0, 0, 0);

const PALETTE = {
  leafYoung: new THREE.Color(0xa8c84e),
  leafMid: new THREE.Color(0x5d8d32),
  leafDeep: new THREE.Color(0x477325),
  leafBronze: new THREE.Color(0x988d3e),
  leafEmissiveGreen: new THREE.Color(0x213612),
  leafEmissiveAutumn: new THREE.Color(0x3e2408),
  autumnGold: new THREE.Color(0xdfb83e),
  autumnAmber: new THREE.Color(0xd78f2f),
  autumnRusset: new THREE.Color(0xae4d2e),
  shootGreen: new THREE.Color(0x769f44),
  shootTip: new THREE.Color(0xa1bf5a),
  caneBrown: new THREE.Color(0x7e5b3d),
  tendrilGreen: new THREE.Color(0x7ca24b),
  tendrilBrown: new THREE.Color(0x7d5d3f),
  budDormant: new THREE.Color(0x634830),
  budWool: new THREE.Color(0xb29d7d),
  budGreen: new THREE.Color(0xa5c859),
  floretClosed: new THREE.Color(0x88aa47),
  floretOpen: new THREE.Color(0xf2ecc0),
  berryGreen: new THREE.Color(0x82a946),
  berryRose: new THREE.Color(0x974860),
  berryNoir: new THREE.Color(0x342144),
  berryNoirAlt: new THREE.Color(0x452d56),
  berryBlanc: new THREE.Color(0xcbc468),
  berryBlancAlt: new THREE.Color(0xb8b053),
  berryGris: new THREE.Color(0xa67478),
  berryGrisAlt: new THREE.Color(0x8d6572),
  berryEmissiveNoir: new THREE.Color(0x140c1a),
  berryEmissiveBlanc: new THREE.Color(0x1f1d0b),
  berryEmissiveGris: new THREE.Color(0x1c1113),
  soilSpring: new THREE.Color(0x8c7961),
  soilSummer: new THREE.Color(0x9a866a),
  soilAutumn: new THREE.Color(0x8a7456),
  soilWinter: new THREE.Color(0x6f6251),
  hillSpring: new THREE.Color(0x708854),
  hillSummer: new THREE.Color(0x5b7645),
  hillAutumn: new THREE.Color(0x817448),
  hillWinter: new THREE.Color(0x605e52),
  skyZenithDay: new THREE.Color(0x4e82bd),
  skyHorizonDay: new THREE.Color(0xd2e2ee),
  skyGlowDay: new THREE.Color(0xfff0d6),
  skyZenithDark: new THREE.Color(0x2e4c73),
  skyHorizonDark: new THREE.Color(0x8598a8),
  skyGlowDark: new THREE.Color(0xe2c9a7),
  skyZenithAutumn: new THREE.Color(0x5a7ba6),
  skyHorizonAutumn: new THREE.Color(0xdfd0bc),
  skyZenithWinter: new THREE.Color(0x68839e),
  skyHorizonWinter: new THREE.Color(0xcad5dc),
};

/** Continuous vineyard ground height (metres) with full-extent sourced hillside pitch. */
export function groundY(x, z, slopeDeg = 1.5) {
  const rowDist = Math.abs(z - Math.round(z / ROW_GAP) * ROW_GAP);
  const inVineBand = z <= 1.2 && z >= -(DEPTH_ROWS * ROW_GAP + 1.2);
  // Subtle cultivated under-vine soil berm along each row
  const berm = inVineBand ? 0.038 * Math.exp(-(rowDist * rowDist) / 0.16) : 0;
  // Gentle micro-undulation along rows
  const micro = 0.012 * Math.sin(x * 0.55 + z * 0.35) + 0.006 * Math.cos(x * 1.1 - z * 0.6);
  // Full continuous hillside slope across foreground (+z), hero row (0), and upslope depth rows (-z)
  const pitchTan = Math.tan((clamp(slopeDeg, 0, 26) * Math.PI) / 180);
  const crossTan = slopeDeg > 4 ? Math.tan((clamp((slopeDeg - 2) * (slopeDeg >= 8 ? 0.45 : 0.40), 0, 7) * Math.PI) / 180) : 0;
  const hillGrade = -z * pitchTan + Math.tanh(x / 5.5) * 5.5 * crossTan;
  // Rolling perimeter hills/valley walls enclosing the horizon (scaled steeper for steep-slope regions)
  const r = Math.hypot(x * 0.78, z + 6);
  let hills = 0;
  if (r > 18) {
    const k = smooth(18, 95, r);
    const backScale = z < -10 ? (1 + pitchTan * 1.8) : 1;
    hills = k * backScale * (4.2 + 3.0 * Math.sin(x * 0.055 + 0.8) * Math.cos(z * 0.048 - 0.3) + 1.6 * Math.sin(z * 0.09 + x * 0.04));
  }
  return berm + micro + hillGrade + hills;
}

/** Height of the drawn soil: straight between the corners of its 0.67 x 1 m mesh, so flat things can lie on it. */
function soilY(x, z, slopeDeg) {
  const w = 28 / 42, x0 = Math.floor((x + 14) / w) * w - 14, z0 = Math.floor(z), u = (x - x0) / w, v = z - z0;
  return mix(mix(groundY(x0, z0, slopeDeg), groundY(x0 + w, z0, slopeDeg), u), mix(groundY(x0, z0 + 1, slopeDeg), groundY(x0 + w, z0 + 1, slopeDeg), u), v);
}

/** Merge indexed BufferGeometries that share position, normal, color, and uv attributes. */
function mergeGeometries(geos) {
  let vTotal = 0, iTotal = 0;
  for (const g of geos) {
    vTotal += g.attributes.position.count;
    iTotal += g.index ? g.index.count : g.attributes.position.count;
  }
  const positions = new Float32Array(vTotal * 3);
  const normals = new Float32Array(vTotal * 3);
  const colors = new Float32Array(vTotal * 3);
  const uvs = new Float32Array(vTotal * 2);
  const indices = new Uint32Array(iTotal);
  let vOff = 0, iOff = 0;
  for (const g of geos) {
    const p = g.attributes.position;
    const n = g.attributes.normal;
    const c = g.attributes.color;
    const uv = g.attributes.uv;
    positions.set(p.array, vOff * 3);
    if (n) normals.set(n.array, vOff * 3);
    if (c) colors.set(c.array, vOff * 3);
    else colors.fill(1, vOff * 3, (vOff + p.count) * 3);
    if (uv) uvs.set(uv.array, vOff * 2);
    if (g.index) {
      const ia = g.index.array;
      for (let k = 0; k < ia.length; k++) indices[iOff + k] = ia[k] + vOff;
      iOff += ia.length;
    } else {
      for (let k = 0; k < p.count; k++) indices[iOff + k] = vOff + k;
      iOff += p.count;
    }
    vOff += p.count;
    g.dispose();
  }
  const merged = new THREE.BufferGeometry();
  merged.setAttribute('position', new THREE.Float32BufferAttribute(positions, 3));
  merged.setAttribute('normal', new THREE.Float32BufferAttribute(normals, 3));
  merged.setAttribute('color', new THREE.Float32BufferAttribute(colors, 3));
  merged.setAttribute('uv', new THREE.Float32BufferAttribute(uvs, 2));
  merged.setIndex(Array.from(indices));
  return merged;
}

/**
 * Twist-free, strictly outward-wound bark tube geometry with closed end cap.
 * Right-handed frame (N, B, T) where N x B = T ensures triangle (a, d, b) faces outward (+1.0 dot normal).
 */
function woodTube(curve, tubularSegs, radialSegs, rFn, seed = 1, colBase = 0x624a36, colDark = 0x3b2c20, soilCollarMaxU = 0) {
  const r = rng(seed);
  const positions = [];
  const colors = [];
  const uvs = [];
  const indices = [];
  const cA = new THREE.Color(colBase);
  const cB = new THREE.Color(colDark);
  const cSoil = new THREE.Color(0x2b2118);
  const tmp = new THREE.Vector3();
  const N = new THREE.Vector3();
  const B = new THREE.Vector3();
  const ref = new THREE.Vector3();

  for (let i = 0; i <= tubularSegs; i++) {
    const u = i / tubularSegs;
    const p = curve.getPointAt(u);
    const T = curve.getTangentAt(u).normalize();
    if (Math.abs(T.y) > 0.75) ref.set(0, 0, 1);
    else ref.set(0, 1, 0);
    N.crossVectors(ref, T).normalize();
    B.crossVectors(T, N).normalize();

    const rad = typeof rFn === 'function' ? rFn(u) : mix(rFn[0], rFn[1], Math.pow(u, 0.85));
    const soilMix = soilCollarMaxU > 0 ? clamp(1 - u / soilCollarMaxU) : 0;

    for (let j = 0; j <= radialSegs; j++) {
      const v = j / radialSegs;
      const theta = v * Math.PI * 2;
      const ridge = 1 + 0.08 * Math.sin(theta * 5 + u * 8 + seed) * (1 - u * 0.35) + (r() - 0.5) * 0.04;
      const rx = rad * ridge * Math.cos(theta);
      const ry = rad * ridge * Math.sin(theta);
      tmp.copy(p).addScaledVector(N, rx).addScaledVector(B, ry);
      positions.push(tmp.x, tmp.y, tmp.z);
      uvs.push(u, v);
      const shade = 0.52 + 0.48 * (0.5 + 0.5 * Math.sin(theta * 4 + u * 5)) * (0.72 + 0.28 * u);
      C.copy(cB).lerp(cA, shade);
      if (soilMix > 0) C.lerp(cSoil, soilMix * 0.85);
      colors.push(C.r, C.g, C.b);
    }
  }

  const stride = radialSegs + 1;
  for (let i = 0; i < tubularSegs; i++) {
    for (let j = 0; j < radialSegs; j++) {
      const a = i * stride + j;
      const b = (i + 1) * stride + j;
      const c = (i + 1) * stride + (j + 1);
      const d = i * stride + (j + 1);
      // Outward winding: (d - a) x (b - a) = +radial
      indices.push(a, d, b, b, d, c);
    }
  }

  // Closed dark end cap at u = 1 so pruned spurs never look hollow or wear a pale disc
  const endPt = curve.getPointAt(1);
  const capIdx = positions.length / 3;
  positions.push(endPt.x, endPt.y, endPt.z);
  uvs.push(0.5, 0.5);
  C.copy(cB).lerp(cA, 0.35);
  colors.push(C.r, C.g, C.b);
  const ringStart = tubularSegs * stride;
  for (let j = 0; j < radialSegs; j++) {
    indices.push(capIdx, ringStart + j, ringStart + j + 1);
  }

  const geo = new THREE.BufferGeometry();
  geo.setAttribute('position', new THREE.Float32BufferAttribute(positions, 3));
  geo.setAttribute('color', new THREE.Float32BufferAttribute(colors, 3));
  geo.setAttribute('uv', new THREE.Float32BufferAttribute(uvs, 2));
  geo.setIndex(indices);
  geo.computeVertexNormals();
  return geo;
}

// Lighter cuts of the same leaf: a point on each of the five lobes and in the gaps between them
const LEAF_CUTS = {
  mid: [-3.1416, -2.62, -2.08, -1.55, -1.02, -0.58, 0, 0.58, 1.02, 1.55, 2.08, 2.62, 3.1416],
  far: [-3.1416, -2.08, -1.55, -1.02, 0, 1.02, 1.55, 2.08, 3.1416],
};

/**
 * Custom 3D curved 5-lobed ampelographic grape leaf + petiole BufferGeometry (24 tris).
 * Sculpted with petiolar sinus, toothed lobes, downward midrib arch, V-fold cupping,
 * organic undulation, bright palmate-vein vertex colours (no black silhouettes).
 */
export function buildGrapeLeaf3D(detail = 'near') {
  const thetas = LEAF_CUTS[detail] || Array.from({ length: 19 }, (_, i) => -Math.PI + (i / 18) * Math.PI * 2);
  const segs = thetas.length - 1;
  const positions = [];
  const colors = [];
  const uvs = [];
  const indices = [];

  positions.push(0, 0.068, 0.34);
  uvs.push(0.5, 0.45);
  colors.push(0.98, 1.0, 0.88);

  const ringPoint = theta => {
    const tAbs = Math.abs(theta);
    const l0 = Math.exp(-Math.pow(tAbs / 0.48, 2)) * 0.36;
    const l1 = Math.exp(-Math.pow((tAbs - 1.02) / 0.42, 2)) * 0.27;
    const l2 = Math.exp(-Math.pow((tAbs - 2.08) / 0.44, 2)) * 0.21;
    const sinus = Math.exp(-Math.pow((Math.PI - tAbs) / 0.42, 2)) * 0.48;
    const teeth = 1 + 0.055 * Math.sin(tAbs * 19);
    const r = Math.max(0.11, (0.34 + l0 + l1 + l2 - sinus * 0.52) * teeth);
    const x = Math.sin(theta) * r;
    const z = Math.cos(theta) * r + 0.30;
    const u = clamp(z / 0.96, 0, 1);
    const cup = 0.16 * Math.abs(x) * (1 - 0.3 * u);
    const arch = -0.24 * u * u + 0.08 * u;
    const wave = 0.03 * Math.sin(theta * 5 + 0.3);
    const y = cup + arch + wave;
    const vein = Math.max(
      Math.exp(-Math.pow(tAbs / 0.14, 2)),
      Math.exp(-Math.pow((tAbs - 1.02) / 0.12, 2)),
      Math.exp(-Math.pow((tAbs - 2.08) / 0.12, 2))
    );
    return { x, y, z, vein };
  };

  for (let i = 0; i <= segs; i++) {
    const p = ringPoint(thetas[i]);
    positions.push(p.x, p.y, p.z);
    uvs.push(0.5 + p.x * 0.65, 0.5 - p.z * 0.5);
    const v = 0.86 + 0.16 * p.vein; // >= 0.86 everywhere so blades stay luminous
    colors.push(Math.min(1, v * 0.96), Math.min(1, v), Math.min(1, v * 0.88));
  }

  for (let i = 0; i < segs; i++) {
    indices.push(0, 1 + i, 1 + i + 1);
  }

  // Petiole stalk (6 tris)
  const pBase = positions.length / 3;
  const pPts = detail === 'far' ? [] : [
    [0, -0.025, -0.20],
    [0.013, -0.01, -0.20],
    [-0.013, -0.01, -0.20],
    [0, 0.03, 0.18],
    [0.011, 0.036, 0.18],
    [-0.011, 0.036, 0.18],
  ];
  for (const pt of pPts) {
    positions.push(pt[0], pt[1], pt[2]);
    uvs.push(0.5, 0);
    colors.push(0.84, 0.90, 0.68);
  }
  if (detail === 'mid') indices.push(pBase + 1, pBase + 2, pBase + 5, pBase + 1, pBase + 5, pBase + 4);
  if (detail === 'near') indices.push(
    pBase, pBase + 1, pBase + 4, pBase, pBase + 4, pBase + 3,
    pBase, pBase + 3, pBase + 5, pBase, pBase + 5, pBase + 2,
    pBase + 1, pBase + 2, pBase + 5, pBase + 1, pBase + 5, pBase + 4
  );

  const geo = new THREE.BufferGeometry();
  geo.setAttribute('position', new THREE.Float32BufferAttribute(positions, 3));
  geo.setAttribute('color', new THREE.Float32BufferAttribute(colors, 3));
  geo.setAttribute('uv', new THREE.Float32BufferAttribute(uvs, 2));
  geo.setIndex(indices);
  geo.computeVertexNormals();
  return geo;
}

/** Helical curling tendril geometry (36 tris). */
function buildTendrilGeometry() {
  const pts = [];
  for (let i = 0; i <= 12; i++) {
    const t = i / 12;
    const rad = t < 0.35 ? 0.004 : 0.014 * smooth(0.3, 0.9, t);
    const ang = t * Math.PI * 5.0;
    pts.push(new THREE.Vector3(Math.cos(ang) * rad, t * 0.035, 0.045 * t + Math.sin(ang) * rad));
  }
  return new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts), 6, 0.0022, 3, false);
}

/** Small round shape for berries, buds and flowers in the rows behind: 20 faces close by, 8 further off, smoothly lit. */
function buildBead(fine) {
  const t = (1 + Math.sqrt(5)) / 2;
  const v = fine
    ? [-1, t, 0, 1, t, 0, -1, -t, 0, 1, -t, 0, 0, -1, t, 0, 1, t, 0, -1, -t, 0, 1, -t, t, 0, -1, t, 0, 1, -t, 0, -1, -t, 0, 1]
    : [1, 0, 0, -1, 0, 0, 0, 1, 0, 0, -1, 0, 0, 0, 1, 0, 0, -1];
  const ix = fine
    ? [0, 11, 5, 0, 5, 1, 0, 1, 7, 0, 7, 10, 0, 10, 11, 1, 5, 9, 5, 11, 4, 11, 10, 2, 10, 7, 6, 7, 1, 8, 3, 9, 4, 3, 4, 2, 3, 2, 6, 3, 6, 8, 3, 8, 9, 4, 9, 5, 2, 4, 11, 6, 2, 10, 8, 6, 7, 9, 8, 1]
    : [0, 2, 4, 4, 2, 1, 1, 2, 5, 5, 2, 0, 4, 3, 0, 1, 3, 4, 5, 3, 1, 0, 3, 5];
  const l = fine ? Math.hypot(1, t) : 1;
  const geo = new THREE.BufferGeometry();
  geo.setAttribute('position', new THREE.Float32BufferAttribute(v.map(x => x / l), 3));
  geo.setAttribute('normal', new THREE.Float32BufferAttribute(v.map(x => x / l), 3));
  geo.setIndex(ix);
  return geo;
}

/** One flat strip per shoot length, turned 45 degrees so it shows from the front and from the row's end (2 tris). */
function buildShootStrip() {
  const geo = new THREE.BufferGeometry(), w = 0.9, n = Math.SQRT1_2;
  geo.setAttribute('position', new THREE.Float32BufferAttribute([-w, 0, w, w, 0, -w, w, 1, -w, -w, 1, w], 3));
  geo.setAttribute('normal', new THREE.Float32BufferAttribute([n, 0, n, n, 0, n, n, 0, n, n, 0, n], 3));
  geo.setIndex([0, 1, 2, 0, 2, 3]);
  return geo;
}

/**
 * Procedural ground texture (28 m × 26 m, z in [-18, +8]) with gravelly loam or slate soil strips,
 * cover-crop alleys, contact ambient-occlusion rings under every trunk & post, and angled cast shadows.
 */
function makeGroundTexture(slopeDeg = 1.5, south = false) {
  if (typeof document === 'undefined') return null;
  const w = 512, h = 512;
  const c = document.createElement('canvas');
  c.width = w; c.height = h;
  const ctx = c.getContext('2d');
  const r = rng(99);
  const isSlate = slopeDeg >= 10;

  const xMin = -14, xMax = 14, zMin = -18, zMax = 8;
  const xToU = x => ((x - xMin) / (xMax - xMin)) * w;
  const zToV = z => ((z - zMin) / (zMax - zMin)) * h;

  // Alley base: fractured blue-grey Devonian slate scree on steep slopes, muted gravelly loam & cover crop elsewhere
  ctx.fillStyle = isSlate ? '#5a5d62' : '#7b7459';
  ctx.fillRect(0, 0, w, h);
  for (let i = 0; i < 4500; i++) {
    const px = r() * w, py = r() * h;
    if (isSlate) {
      const sh = 68 + Math.floor(r() * 58);
      ctx.fillStyle = `rgba(${sh},${sh + 2},${sh + 8},0.34)`;
      ctx.fillRect(px, py, 2 + r() * 5, 1.5 + r() * 3.2);
    } else {
      ctx.fillStyle = r() < 0.48 ? 'rgba(92,102,64,0.28)' : 'rgba(136,118,86,0.28)';
      ctx.fillRect(px, py, 2 + r() * 4, 2 + r() * 3);
    }
  }

  // Twin tractor/footpath wheel tracks in inter-row alleys (grounds scale and breaks up uniform lawn look)
  for (let row = -1; row < DEPTH_ROWS; row++) {
    const midZ = -(row + 0.5) * ROW_GAP;
    for (const off of [-0.34, 0.34]) {
      const ty = zToV(midZ + off);
      const th = (0.28 / (zMax - zMin)) * h;
      ctx.fillStyle = isSlate ? 'rgba(54,56,60,0.40)' : 'rgba(108,88,62,0.34)';
      ctx.fillRect(0, ty - th / 2, w, th);
    }
  }

  // Cultivated under-vine soil strips (fractured blue-grey slate on steep Mosel slopes, gravelly loam otherwise)
  for (let row = 0; row <= DEPTH_ROWS; row++) {
    const z = -row * ROW_GAP;
    const cy = zToV(z);
    const bandH = (0.95 / (zMax - zMin)) * h;
    const grad = ctx.createLinearGradient(0, cy - bandH, 0, cy + bandH);
    if (isSlate) {
      grad.addColorStop(0, 'rgba(72,75,80,0)');
      grad.addColorStop(0.26, 'rgba(78,82,88,0.94)');
      grad.addColorStop(0.5, 'rgba(96,100,108,0.98)');
      grad.addColorStop(0.74, 'rgba(74,78,84,0.94)');
      grad.addColorStop(1, 'rgba(72,75,80,0)');
    } else {
      grad.addColorStop(0, 'rgba(114,94,70,0)');
      grad.addColorStop(0.26, 'rgba(128,104,76,0.94)');
      grad.addColorStop(0.5, 'rgba(148,120,84,0.98)');
      grad.addColorStop(0.74, 'rgba(120,97,72,0.94)');
      grad.addColorStop(1, 'rgba(114,94,70,0)');
    }
    ctx.fillStyle = grad;
    ctx.fillRect(0, cy - bandH, w, bandH * 2);

    // Fine gravel / slate chips along the cultivated soil strip
    for (let k = 0; k < 620; k++) {
      const gx = r() * w, gy = cy + (r() - 0.5) * bandH * 1.4;
      const sz = 1 + r() * (isSlate ? 4.2 : 3.2);
      const light = isSlate ? (84 + Math.floor(r() * 76)) : (116 + Math.floor(r() * 76));
      ctx.fillStyle = isSlate
        ? `rgba(${light},${light + 2},${light + 8},0.62)`
        : `rgba(${light},${light - 14},${light - 28},0.58)`;
      ctx.fillRect(gx, gy, sz, sz * 0.72);
    }
  }

  // Painted contact AO ellipses & directional cast shadows at every hero & depth post/trunk base
  const shDirX = 0.28;
  const shDirZ = south ? 0.52 : -0.52;
  const drawContactAndShadow = (wx, wz, aoRx, aoRz, shLen, alpha) => {
    const ux = xToU(wx), vy = zToV(wz);
    const rxPx = (aoRx / (xMax - xMin)) * w;
    const ryPx = (aoRz / (zMax - zMin)) * h;
    // Directional cast shadow streak
    const sx2 = xToU(wx + shDirX * shLen);
    const sy2 = zToV(wz + shDirZ * shLen);
    ctx.save();
    ctx.strokeStyle = `rgba(18, 16, 12, ${(alpha * 0.62).toFixed(2)})`;
    ctx.lineWidth = Math.max(2.2, rxPx * 1.15);
    ctx.lineCap = 'round';
    ctx.beginPath();
    ctx.moveTo(ux, vy);
    ctx.lineTo(sx2, sy2);
    ctx.stroke();
    // Crisp dark AO contact ring directly under wood-to-soil emergence
    const g = ctx.createRadialGradient(ux, vy, 0.5, ux, vy, Math.max(rxPx, ryPx) * 1.45);
    g.addColorStop(0, `rgba(14, 12, 9, ${alpha.toFixed(2)})`);
    g.addColorStop(0.55, `rgba(16, 14, 10, ${(alpha * 0.55).toFixed(2)})`);
    g.addColorStop(1, 'rgba(16, 14, 10, 0)');
    ctx.fillStyle = g;
    ctx.beginPath();
    ctx.ellipse(ux, vy, rxPx * 1.45, ryPx * 1.45, 0, 0, Math.PI * 2);
    ctx.fill();
    ctx.restore();
  };

  // Hero row posts & trunks
  for (const px of [...POST_XS, -4.25, 4.25]) drawContactAndShadow(px, 0, 0.16, 0.14, 1.35, 0.68);
  for (let v = 0; v < VINES; v++) {
    const vx = (v - (VINES - 1) / 2) * SPACING;
    drawContactAndShadow(vx, 0, 0.19, 0.16, 1.10, 0.65);
  }
  // Depth rows posts & trunks
  for (let row = 1; row <= DEPTH_ROWS; row++) {
    const rz = -row * ROW_GAP;
    for (let i = 0; i <= DEPTH_BAYS; i++) {
      const x = -DEPTH_HALF + i * DEPTH_BAY;
      drawContactAndShadow(x, rz, 0.14, 0.12, 0.95, 0.48);
      if (i < DEPTH_BAYS) {
        drawContactAndShadow(x + 0.6, rz, 0.14, 0.12, 0.85, 0.44);
        drawContactAndShadow(x + 1.8, rz, 0.14, 0.12, 0.85, 0.44);
      }
    }
  }

  const tex = new THREE.CanvasTexture(c);
  tex.colorSpace = THREE.SRGBColorSpace;
  tex.wrapS = THREE.ClampToEdgeWrapping;
  tex.wrapT = THREE.ClampToEdgeWrapping;
  tex.minFilter = THREE.LinearMipmapLinearFilter;
  tex.magFilter = THREE.LinearFilter;
  return tex;
}

/** Procedural crisp-core soft-edge RGBA shadow texture (used with white material color). */
function makeShadowTexture() {
  if (typeof document === 'undefined') return null;
  const c = document.createElement('canvas');
  c.width = 128; c.height = 128;
  const ctx = c.getContext('2d');
  const gr = ctx.createRadialGradient(64, 64, 8, 64, 64, 62);
  gr.addColorStop(0, 'rgba(16,14,10,0.68)');
  gr.addColorStop(0.45, 'rgba(16,14,10,0.42)');
  gr.addColorStop(0.78, 'rgba(16,14,10,0.14)');
  gr.addColorStop(1, 'rgba(16,14,10,0)');
  ctx.fillStyle = gr;
  ctx.fillRect(0, 0, 128, 128);
  const tex = new THREE.CanvasTexture(c);
  tex.minFilter = THREE.LinearFilter;
  tex.magFilter = THREE.LinearFilter;
  return tex;
}

/**
 * Create a self-contained, reusable human-scale 3D vineyard scene.
 * Works identically for every wine region (parameterised by hemisphere, slopeDeg, variety colour).
 */
export function createVineyardScene({ south = false, slopeDeg = 1.5, dark = false } = {}) {
  const isSlate = slopeDeg >= 10;
  const scene = new THREE.Scene();
  scene.background = new THREE.Color(dark ? 0x8598a8 : 0xd2e2ee);
  scene.fog = new THREE.Fog(dark ? 0x8598a8 : 0xd2e2ee, 18, 122);

  // Balanced sky dome
  const skyUniforms = {
    uZenith: { value: (dark ? PALETTE.skyZenithDark : PALETTE.skyZenithDay).clone() },
    uHorizon: { value: (dark ? PALETTE.skyHorizonDark : PALETTE.skyHorizonDay).clone() },
    uGlow: { value: (dark ? PALETTE.skyGlowDark : PALETTE.skyGlowDay).clone() },
    uSun: { value: new THREE.Vector3(-0.45, 0.52, south ? -0.72 : 0.72).normalize() },
  };
  const skyGeo = new THREE.SphereGeometry(140, 20, 10);
  const skyMat = new THREE.ShaderMaterial({
    side: THREE.BackSide,
    depthWrite: false,
    fog: false,
    uniforms: skyUniforms,
    vertexShader: 'varying vec3 vDir; void main(){ vDir = position; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0); }',
    fragmentShader: `
      uniform vec3 uZenith, uHorizon, uGlow, uSun;
      varying vec3 vDir;
      void main() {
        vec3 d = normalize(vDir);
        float h = clamp(d.y, 0.0, 1.0);
        vec3 col = mix(uHorizon, uZenith, pow(h, 0.58));
        if (d.y < 0.0) col = mix(uHorizon, uHorizon * 0.85, clamp(-d.y * 4.0, 0.0, 1.0));
        float sd = max(dot(d, normalize(uSun)), 0.0);
        col += uGlow * (pow(sd, 10.0) * 0.2 + pow(sd, 96.0) * 0.28) * smoothstep(-0.04, 0.16, d.y + 0.04);
        gl_FragColor = vec4(col, 1.0);
      }`,
  });
  const sky = new THREE.Mesh(skyGeo, skyMat);
  sky.name = 'skyDome';
  sky.renderOrder = -10;
  scene.add(sky);

  // Bright, balanced canopy-bounce lighting (eliminates black leaf silhouettes)
  const hemi = new THREE.HemisphereLight(dark ? 0xb8cbe2 : 0xe2ecf7, 0x7c8363, dark ? 1.08 : 1.24);
  scene.add(hemi);
  const sun = new THREE.DirectionalLight(0xfff1dc, dark ? 1.85 : 2.15);
  sun.position.set(-4.5, 7.5, south ? -5.5 : 5.5);
  scene.add(sun);
  const fill = new THREE.DirectionalLight(0xdce8ca, 0.72);
  fill.position.set(3.8, 2.2, south ? -4.8 : 4.8);
  scene.add(fill);

  // Foreground grounded vineyard soil mesh (28 m × 26 m, z in [-18, +8]; iy=18 sits EXACTLY on z=0)
  const fgGeo = new THREE.PlaneGeometry(28, 26, 42, 26);
  fgGeo.rotateX(-Math.PI / 2);
  const fgPos = fgGeo.attributes.position;
  for (let i = 0; i < fgPos.count; i++) {
    const x = fgPos.getX(i);
    const z = fgPos.getZ(i) - 5;
    fgPos.setZ(i, z);
    const onRim = Math.abs(x) >= 13.9 || z <= -17.9 || z >= 7.9;
    fgPos.setY(i, groundY(x, z, slopeDeg) - (onRim ? 0.14 : 0));
  }
  fgGeo.computeVertexNormals();
  const groundTex = makeGroundTexture(slopeDeg, south);
  const fgMat = new THREE.MeshStandardMaterial({
    color: groundTex ? 0xffffff : (isSlate ? 0x67635c : 0x7b6a52),
    map: groundTex || null,
    roughness: 0.96,
    metalness: 0,
  });
  const soilMesh = new THREE.Mesh(fgGeo, fgMat);
  soilMesh.name = 'soilStrip';
  scene.add(soilMesh);

  // Outer rolling hillside mesh closing the horizon completely (no void)
  const hillGeo = new THREE.PlaneGeometry(220, 220, 44, 44);
  hillGeo.rotateX(-Math.PI / 2);
  const hillPos = hillGeo.attributes.position;
  for (let i = 0; i < hillPos.count; i++) {
    const x = hillPos.getX(i);
    const z = hillPos.getZ(i) - 18;
    hillPos.setZ(i, z);
    const insideFg = Math.abs(x) < 13.2 && z > -17.2 && z < 7.2;
    hillPos.setY(i, groundY(x, z, slopeDeg) - (insideFg ? 0.25 : 0.02));
  }
  hillGeo.computeVertexNormals();
  const hillMat = new THREE.MeshStandardMaterial({ color: isSlate ? 0x5c6258 : 0x5b7645, roughness: 0.98, metalness: 0 });
  const hillMesh = new THREE.Mesh(hillGeo, hillMat);
  hillMesh.name = 'horizonHills';
  scene.add(hillMesh);

  // Shared materials (dark weathered wood + soil contact mounds + 3D galvanized wire tubes)
  const barkMat = new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.94, metalness: 0 });
  const postMat = new THREE.MeshStandardMaterial({ color: 0x46392d, roughness: 0.92, metalness: 0 });
  const moundMat = new THREE.MeshStandardMaterial({ color: isSlate ? 0x3a3732 : 0x3d3124, roughness: 0.98, metalness: 0 });
  const wireTubeMat = new THREE.MeshStandardMaterial({ color: 0x5d656d, roughness: 0.55, metalness: 0.35 });
  const depthWireMat = new THREE.LineBasicMaterial({ color: 0x6f767c, transparent: true, opacity: 0.55 });
  const shadowTex = makeShadowTexture();

  // Groups for structural inspection & disposal
  const postsGroup = new THREE.Group(); postsGroup.name = 'posts';
  const trunksGroup = new THREE.Group(); trunksGroup.name = 'trunks';
  const cordonsGroup = new THREE.Group(); cordonsGroup.name = 'cordons';
  const wiresGroup = new THREE.Group(); wiresGroup.name = 'wires';
  const shadowsGroup = new THREE.Group(); shadowsGroup.name = 'shadows';
  const depthGroup = new THREE.Group(); depthGroup.name = 'depthRows';
  const moundsGroup = new THREE.Group(); moundsGroup.name = 'soilMounds';
  const terracesGroup = new THREE.Group(); terracesGroup.name = 'terraces';
  scene.add(postsGroup, trunksGroup, cordonsGroup, wiresGroup, shadowsGroup, depthGroup, moundsGroup, terracesGroup);

  const r = rng(17);
  const shoots = [];
  const budAnchors = [];
  const fallenData = [];
  const rowShadowStrips = [];

  // Build Hero Row (z = 0)
  const heroXMin = -((VINES - 1) * SPACING) / 2 - 0.65; // -4.25
  const heroXMax = ((VINES - 1) * SPACING) / 2 + 0.65;  // +4.25

  // Soil mounds and front-row wires are gathered here and drawn as one mesh each (ta-v10-151: fewer draw calls)
  const moundGeos = [];
  const wireGeos = [];
  const postMoundGeo = new THREE.CylinderGeometry(0.055, 0.17, 0.05, 8, 1, true);
  const trunkMoundGeo = new THREE.CylinderGeometry(0.065, 0.20, 0.055, 8, 1, true);

  // Weathered dark-chestnut interior posts planted 35 cm deep below groundY
  for (const px of POST_XS) {
    const gy = groundY(px, 0, slopeDeg);
    const pH = 2.15;
    const pGeo = new THREE.CylinderGeometry(0.044, 0.052, pH, 7);
    const pm = new THREE.Mesh(pGeo, postMat);
    pm.position.set(px, gy - 0.35 + pH / 2, 0);
    postsGroup.add(pm);
    moundGeos.push(postMoundGeo.clone().translate(px, gy + 0.008, 0));
  }

  // 2 end anchor posts with diagonal timber struts & guy wires planted 35 cm deep
  for (const sign of [-1, 1]) {
    const ex = sign * 4.25;
    const gy = groundY(ex, 0, slopeDeg);
    const eH = 2.22;
    const endP = new THREE.Mesh(new THREE.CylinderGeometry(0.050, 0.058, eH, 7), postMat);
    endP.position.set(ex, gy - 0.35 + eH / 2, 0);
    endP.rotation.z = -sign * 0.10;
    postsGroup.add(endP);
    moundGeos.push(postMoundGeo.clone().translate(ex, gy + 0.008, 0));

    const sxBase = ex - sign * 0.72;
    const strutCurve = new THREE.CatmullRomCurve3([
      new THREE.Vector3(sxBase, groundY(sxBase, 0, slopeDeg) - 0.22, 0),
      new THREE.Vector3(ex - sign * 0.06, gy + 1.15, 0),
    ]);
    postsGroup.add(new THREE.Mesh(new THREE.TubeGeometry(strutCurve, 2, 0.028, 5, false), postMat));
    const ax = ex + sign * 0.55;
    const guyCurve = new THREE.CatmullRomCurve3([
      new THREE.Vector3(ex + sign * 0.08, gy + 1.56, 0),
      new THREE.Vector3(ax, groundY(ax, 0, slopeDeg) - 0.12, 0),
    ]);
    wireGeos.push(new THREE.TubeGeometry(guyCurve, 2, 0.0024, 4, false));
  }

  // 3D galvanized trellis wire tubes passing straight through posts (never floating hairlines)
  const wireHeights = [[CORDON_Y, 0], [1.10, -0.032], [1.10, 0.032], [1.48, 0]];
  for (const [wy, wz] of wireHeights) {
    const pts = [];
    for (let i = 0; i <= 10; i++) {
      const wx = mix(heroXMin, heroXMax, i / 10);
      pts.push(new THREE.Vector3(wx, groundY(wx, 0, slopeDeg) + wy, wz));
    }
    wireGeos.push(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts), 16, 0.0024, 4, false));
  }

  // Subdivided terrain-conforming seasonal canopy cast shadow decal (white material * dark RGBA canvas)
  const heroShadowGeo = new THREE.PlaneGeometry(heroXMax - heroXMin + 0.9, 1.45, 36, 8);
  heroShadowGeo.rotateX(-Math.PI / 2);
  const hsPos = heroShadowGeo.attributes.position;
  for (let i = 0; i < hsPos.count; i++) {
    const sx = hsPos.getX(i);
    const sz = hsPos.getZ(i) + (south ? 0.32 : -0.32);
    hsPos.setZ(i, sz);
    hsPos.setY(i, groundY(sx, sz, slopeDeg) + 0.006);
  }
  heroShadowGeo.computeVertexNormals();
  const heroShadowMat = new THREE.MeshBasicMaterial({
    color: 0xffffff,
    map: shadowTex || null,
    transparent: true,
    opacity: shadowTex ? 0.56 : 0.2,
    depthWrite: false,
  });
  const heroShadow = new THREE.Mesh(heroShadowGeo, heroShadowMat);
  shadowsGroup.add(heroShadow);
  rowShadowStrips.push(heroShadowMat);
  // The same soft shadow under every row behind, as one mesh: full along the row, fading at both ends and sides
  const rowShadowGeos = [];
  for (let row = 1; row <= DEPTH_ROWS; row++) {
    const g = new THREE.PlaneGeometry(DEPTH_HALF * 2 + 1.2, 1.45, 38, 4);
    g.rotateX(-Math.PI / 2);
    const gp = g.attributes.position, gu = g.attributes.uv;
    for (let i = 0; i < gp.count; i++) {
      const sx = gp.getX(i), sz = gp.getZ(i) - row * ROW_GAP + (south ? 0.25 : -0.25), end = DEPTH_HALF + 0.6 - Math.abs(sx);
      gp.setXYZ(i, sx, soilY(sx, sz, slopeDeg) + 0.01, sz);
      gu.setX(i, 0.5 - Math.sign(sx) * 0.5 * (1 - clamp(end / 1.4)));
    }
    rowShadowGeos.push(g);
  }
  const rowShadows = new THREE.Mesh(mergeGeometries(rowShadowGeos), heroShadowMat);
  rowShadows.name = 'rowShadows';
  shadowsGroup.add(rowShadows);

  // Merge all hero trunks into 1 mesh and all cordons/spurs into 1 mesh (outward normals, zero floating collars/caps)
  const trunkGeos = [];
  const cordonGeos = [];
  const vineWood = Array.from({ length: VINES }, () => []); // each vine's trunk, arms and spurs, to be drawn again in the rows behind
  const wood = (list, v, curve, tub, rad, ...rest) => { vineWood[v].push([curve, tub, rad, ...rest]); list.push(woodTube(curve, tub, rad, ...rest)); };
  for (let v = 0; v < VINES; v++) {
    const vx = (v - (VINES - 1) / 2) * SPACING;
    const gy = groundY(vx, 0, slopeDeg);

    // Gnarled trunk planted 34 cm deep below soil with root-crown flare at y = gy
    const tCurve = new THREE.CatmullRomCurve3([
      new THREE.Vector3(vx, gy - 0.34, 0),
      new THREE.Vector3(vx + (r() - 0.5) * 0.03, gy + 0.04, (r() - 0.5) * 0.02),
      new THREE.Vector3(vx + (r() - 0.5) * 0.055, gy + 0.42, (r() - 0.5) * 0.035),
      new THREE.Vector3(vx + (r() - 0.5) * 0.02, gy + CORDON_Y - 0.01, 0),
    ]);
    wood(trunkGeos, v,
      tCurve, 10, 7,
      u => u <= 0.30 ? 0.068 : mix(0.068, 0.029, Math.pow((u - 0.30) / 0.70, 0.65)),
      100 + v * 13, 0x624a36, 0x3b2c20, 0.36
    );
    // Tilled soil contact mound wrapping trunk base
    moundGeos.push(trunkMoundGeo.clone().translate(vx, gy + 0.008, 0));

    // Continuous bilateral cordon arms spanning to ±0.59 m along fruiting wire
    for (const dir of [-1, 1]) {
      const armCurve = new THREE.CatmullRomCurve3([
        new THREE.Vector3(vx, gy + CORDON_Y - 0.01, 0),
        new THREE.Vector3(vx + dir * 0.30, gy + CORDON_Y + (r() - 0.5) * 0.022, (r() - 0.5) * 0.018),
        new THREE.Vector3(vx + dir * 0.59, gy + CORDON_Y + (r() - 0.5) * 0.025, (r() - 0.5) * 0.02),
      ]);
      wood(cordonGeos, v, armCurve, 6, 6, [0.025, 0.016], 200 + v * 17 + dir, 0x624a36, 0x3d2e22, 0);
    }

    // 8 pruned 2-bud woody spurs along cordon (closed dark tips, zero cream caps)
    for (let sIdx = 0; sIdx < SHOOTS_PER_VINE; sIdx++) {
      const sx = vx - 0.50 + (sIdx / (SHOOTS_PER_VINE - 1)) * 1.00;
      const sy = gy + CORDON_Y;
      const tiltX = (r() - 0.5) * 0.24;
      const tiltZ = (r() - 0.5) * 0.20;
      const spTop = new THREE.Vector3(sx + Math.sin(tiltX) * 0.082, sy + 0.080, Math.sin(tiltZ) * 0.082);
      const spCurve = new THREE.CatmullRomCurve3([
        new THREE.Vector3(sx, sy, 0),
        new THREE.Vector3(sx + tiltX * 0.04, sy + 0.044, tiltZ * 0.03),
        spTop,
      ]);
      wood(cordonGeos, v, spCurve, 3, 5, [0.011, 0.0075], 300 + v * 31 + sIdx, 0x6e5138, 0x463222, 0);

      for (const frac of [0.46, 0.86]) {
        const bp = spCurve.getPointAt(frac);
        budAnchors.push({ pos: bp.clone().add(new THREE.Vector3((r() - 0.5) * 0.009, 0.005, (r() < 0.5 ? 1 : -1) * 0.009)), seed: r() * 1e7 });
      }

      // 6 fruiting shoots per vine (42 well-spaced visible clusters in fruiting zone)
      const isFruiting = sIdx !== 3 && sIdx !== 7;
      shoots.push({
        vine: v,
        isLateral: false,
        x: spTop.x,
        y: spTop.y,
        z: spTop.z,
        len: 0.84 + r() * 0.50,
        leanX: (r() - 0.5) * 0.26,
        leanZ: (r() - 0.5) * 0.22,
        archSide: r() < 0.5 ? -1 : 1,
        archAmt: 0.22 + r() * 0.34,
        twist: r() * Math.PI * 2,
        fruit: isFruiting,
        seed: r() * 1e8,
      });
    }

    // 4 shorter lateral shoots per vine for dense natural layered foliage
    for (let lIdx = 0; lIdx < LATERALS_PER_VINE; lIdx++) {
      const lx = vx - 0.42 + lIdx * 0.28 + (r() - 0.5) * 0.10;
      const ly = gy + CORDON_Y + 0.34 + r() * 0.38;
      shoots.push({
        vine: v,
        isLateral: true,
        x: lx,
        y: ly,
        z: (r() - 0.5) * 0.16,
        len: 0.38 + r() * 0.32,
        leanX: (r() - 0.5) * 0.48,
        leanZ: (r() < 0.5 ? -1 : 1) * (0.28 + r() * 0.28),
        archSide: r() < 0.5 ? -1 : 1,
        archAmt: 0.24 + r() * 0.28,
        twist: r() * Math.PI * 2,
        fruit: false,
        seed: r() * 1e8,
      });
    }
  }
  const trunksMesh = new THREE.Mesh(mergeGeometries(trunkGeos), barkMat);
  trunksMesh.name = 'heroTrunks';
  trunksGroup.add(trunksMesh);
  const cordonsMesh = new THREE.Mesh(mergeGeometries(cordonGeos), barkMat);
  cordonsMesh.name = 'heroCordons';
  cordonsGroup.add(cordonsMesh);
  wiresGroup.add(new THREE.Mesh(mergeGeometries(wireGeos), wireTubeMat));
  moundsGroup.add(new THREE.Mesh(mergeGeometries(moundGeos), moundMat));
  postMoundGeo.dispose(); trunkMoundGeo.dispose();

  // Fallen autumn leaf positions resting cleanly on the ground strip
  for (let i = 0; i < FALLEN_LEAVES; i++) {
    const fx = (r() - 0.5) * 9.5;
    const fz = (r() - 0.5) * 2.4;
    fallenData.push({
      x: fx,
      y: groundY(fx, fz, slopeDeg) + 0.014 + r() * 0.008,
      z: fz,
      yaw: r() * Math.PI * 2,
      scale: 0.15 + r() * 0.09,
      thresh: r(),
      seed: r() * 1e8,
    });
  }
  // The same litter under the rows behind
  const lr = rng(4242);
  for (let i = 0; i < DEPTH_ROWS * FALLEN_PER_ROW; i++) {
    const fx = (lr() - 0.5) * (DEPTH_HALF * 2 + 0.6), fz = -(1 + (i % DEPTH_ROWS)) * ROW_GAP + (lr() - 0.5) * 1.7;
    fallenData.push({ x: fx, y: soilY(fx, fz, slopeDeg) + 0.016 + lr() * 0.008, z: fz, yaw: lr() * Math.PI * 2, scale: 0.15 + lr() * 0.09, thresh: lr(), seed: lr() * 1e8 });
  }

  // Instanced meshes for hero row botanical elements
  const segGeo = new THREE.CylinderGeometry(1, 1.12, 1, 3, 1, true);
  segGeo.translate(0, 0.5, 0);
  const segMesh = new THREE.InstancedMesh(segGeo, new THREE.MeshStandardMaterial({ roughness: 0.80 }), shoots.length * NODES);
  segMesh.name = 'shoots';

  const budGeo = new THREE.SphereGeometry(1, 5, 3);
  const budMesh = new THREE.InstancedMesh(budGeo, new THREE.MeshStandardMaterial({ roughness: 0.82 }), budAnchors.length);
  budMesh.name = 'buds';

  const leafGeo = buildGrapeLeaf3D();
  const leafMat = new THREE.MeshStandardMaterial({
    vertexColors: true,
    side: THREE.DoubleSide,
    roughness: 0.62,
    metalness: 0.0,
    emissive: PALETTE.leafEmissiveGreen.clone(),
    emissiveIntensity: 0.34,
  });
  const leafMesh = new THREE.InstancedMesh(leafGeo, leafMat, shoots.length * NODES * 2);
  leafMesh.name = 'leaves';

  const fallenMesh = new THREE.InstancedMesh(leafGeo, leafMat, fallenData.length);
  fallenMesh.name = 'fallenLeaves';

  const tendrilGeo = buildTendrilGeometry();
  const maxTendrils = shoots.filter(s => !s.isLateral).length;
  const tendrilMesh = new THREE.InstancedMesh(tendrilGeo, new THREE.MeshStandardMaterial({ roughness: 0.78 }), maxTendrils);
  tendrilMesh.name = 'tendrils';

  const fruitingShoots = shoots.filter(s => s.fruit);
  const numClusters = fruitingShoots.length; // 1 prominent, well-exposed cluster per fruiting shoot (42 clusters)
  const pedGeo = new THREE.CylinderGeometry(0.0028, 0.0042, 0.11, 4, 1, true);
  pedGeo.translate(0, -0.055, 0);
  const pedMesh = new THREE.InstancedMesh(pedGeo, new THREE.MeshStandardMaterial({ roughness: 0.78 }), numClusters);
  pedMesh.name = 'peduncles';

  const floretGeo = new THREE.SphereGeometry(1, 4, 2);
  const floretMesh = new THREE.InstancedMesh(floretGeo, new THREE.MeshStandardMaterial({ roughness: 0.70 }), numClusters * FLORETS_PER_PANICLE);
  floretMesh.name = 'florets';

  const berryGeo = new THREE.SphereGeometry(1, 8, 4); // 48 tris/berry: smooth circular grape silhouette
  const berryMat = new THREE.MeshStandardMaterial({
    roughness: 0.34,
    metalness: 0.02,
    emissive: PALETTE.berryEmissiveNoir.clone(),
    emissiveIntensity: 0.22,
  });
  const berryMesh = new THREE.InstancedMesh(berryGeo, berryMat, numClusters * BERRIES_PER_BUNCH);
  berryMesh.name = 'berries';

  for (const m of [segMesh, budMesh, leafMesh, fallenMesh, tendrilMesh, pedMesh, floretMesh, berryMesh]) {
    m.instanceMatrix.setUsage(THREE.DynamicDrawUsage);
    m.frustumCulled = false;
    m.setColorAt(0, PALETTE.shootGreen);
    m.setMatrixAt(0, HIDE);
    scene.add(m);
  }

  // Tight shouldered-conical 16-berry cluster layout (unmistakable grape bunch silhouette)
  const br = rng(123);
  const berryShape = [];
  for (let i = 0; i < BERRIES_PER_BUNCH; i++) {
    const t = i / (BERRIES_PER_BUNCH - 1);
    const shoulder = Math.sin(Math.pow(t, 0.58) * Math.PI);
    const radial = (0.044 * shoulder * (1 - t * 0.42) + 0.005) * (0.68 + 0.38 * br());
    const ang = i * 2.39996 + (br() - 0.5) * 0.30;
    const y = -0.020 - t * 0.145;
    berryShape.push({
      x: Math.cos(ang) * radial,
      y,
      z: Math.sin(ang) * radial,
      phase: br(),
    });
  }
  const floretShape = [];
  for (let i = 0; i < FLORETS_PER_PANICLE; i++) {
    const t = i / (FLORETS_PER_PANICLE - 1);
    const shoulder = Math.sin(Math.pow(t, 0.62) * Math.PI);
    const radial = (0.042 * shoulder * (1 - t * 0.42) + 0.006) * (0.65 + 0.45 * br());
    const ang = i * 2.39996;
    floretShape.push({ x: Math.cos(ang) * radial, y: -0.014 - t * 0.105, z: Math.sin(ang) * radial });
  }

  // Depth rows fading behind (z = -2.0, -4.0, -6.0, -8.0, -10.0 m), all posts & trunks anchored 35 cm deep
  const depthPostMatrices = [];
  const depthVines = [];
  const depthWirePts = [];
  const dr = rng(777);
  for (let row = 1; row <= DEPTH_ROWS; row++) {
    const rz = -row * ROW_GAP;
    const xStart = -DEPTH_HALF, xEnd = DEPTH_HALF;
    for (let i = 0; i <= DEPTH_BAYS; i++) {
      const x = xStart + i * DEPTH_BAY;
      const gy = groundY(x, rz, slopeDeg);
      const pH = 2.10;
      M4.compose(P.set(x, gy - 0.35 + pH / 2, rz), Q.identity(), S.set(0.046, pH, 0.046));
      depthPostMatrices.push(M4.clone());
      if (i < DEPTH_BAYS) {
        for (const ox of [0.6, 1.8]) {
          const tx = x + ox;
          const tgy = groundY(tx, rz, slopeDeg);
          // One of the seven front-row vines, a touch larger or smaller and turned a little, never the same as its neighbour
          const n = i * 2 + (ox > 1 ? 1 : 0);
          depthVines.push({ v: (n * 3 + row * 2 + Math.floor(n / VINES)) % VINES, x: tx, y: tgy, z: rz, yaw: (dr() - 0.5) * 0.12, size: 0.97 + dr() * 0.06, tone: 0.93 + dr() * 0.14 });
        }
      }
    }
    for (const wy of [CORDON_Y, 1.10, 1.48]) {
      for (let i = 0; i < DEPTH_BAYS; i++) {
        for (const wx of [xStart + i * DEPTH_BAY, xStart + (i + 1) * DEPTH_BAY]) depthWirePts.push(new THREE.Vector3(wx, groundY(wx, rz, slopeDeg) + wy, rz));
      }
    }
  }
  const depthWire = new THREE.LineSegments(new THREE.BufferGeometry().setFromPoints(depthWirePts), depthWireMat);
  depthGroup.add(depthWire);
  const dPostMesh = new THREE.InstancedMesh(new THREE.CylinderGeometry(1, 1.12, 1, 5, 1, true), postMat, depthPostMatrices.length);
  depthPostMatrices.forEach((m, i) => dPostMesh.setMatrixAt(i, m));
  dPostMesh.instanceMatrix.needsUpdate = true;
  depthGroup.add(dPostMesh);

  // Stepped dry-stone slate terrace retaining walls on steep slopes (e.g. Mosel, Priorat)
  if (slopeDeg >= 8) {
    const tr = rng(909);
    const segs = 16;
    const tPos = [];
    const tCol = [];
    const tIdx = [];
    const wallMat = new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.96, metalness: 0.02, side: THREE.DoubleSide });
    let vOff = 0;
    const pushQuad = (a, b, c, d, col) => {
      for (const v of [a, b, c, d]) { tPos.push(v[0], v[1], v[2]); tCol.push(col[0], col[1], col[2]); }
      tIdx.push(vOff, vOff + 1, vOff + 2, vOff, vOff + 2, vOff + 3);
      vOff += 4;
    };
    for (let row = 1; row <= DEPTH_ROWS; row++) {
      const wz = -(row - 0.5) * ROW_GAP;
      const xStart = -DEPTH_HALF - 0.6;
      const xEnd = DEPTH_HALF + 0.6;
      for (let i = 0; i < segs; i++) {
        const x0 = mix(xStart, xEnd, i / segs);
        const x1 = mix(xStart, xEnd, (i + 1) / segs);
        const gy0Low = groundY(x0, wz + 0.14, slopeDeg) - 0.35;
        const gy1Low = groundY(x1, wz + 0.14, slopeDeg) - 0.35;
        const gy0Top = groundY(x0, wz - 0.14, slopeDeg) + 0.12;
        const gy1Top = groundY(x1, wz - 0.14, slopeDeg) + 0.12;
        const midY0 = (gy0Low + gy0Top) * 0.5;
        const midY1 = (gy1Low + gy1Top) * 0.5;
        // Two horizontal courses for legible dry-stone banding
        const cLow = 0.25 + tr() * 0.08;
        const cHigh = 0.34 + tr() * 0.10;
        const moss = tr() < 0.22 ? 0.04 : 0;
        pushQuad([x0, gy0Low, wz + 0.14], [x1, gy1Low, wz + 0.14], [x1, midY1, wz + 0.06], [x0, midY0, wz + 0.06], [cLow, cLow + 0.02 + moss, cLow + 0.05]);
        pushQuad([x0, midY0, wz + 0.06], [x1, midY1, wz + 0.06], [x1, gy1Top, wz - 0.02], [x0, gy0Top, wz - 0.02], [cHigh, cHigh + 0.02, cHigh + 0.06]);
        // Narrow weathered slate top coping strip
        pushQuad([x0, gy0Top, wz - 0.02], [x1, gy1Top, wz - 0.02], [x1, gy1Top - 0.03, wz - 0.28], [x0, gy0Top - 0.03, wz - 0.28], [cHigh + 0.06, cHigh + 0.07, cHigh + 0.09]);
      }
    }
    const tGeo = new THREE.BufferGeometry();
    tGeo.setAttribute('position', new THREE.Float32BufferAttribute(tPos, 3));
    tGeo.setAttribute('color', new THREE.Float32BufferAttribute(tCol, 3));
    tGeo.setIndex(tIdx);
    tGeo.computeVertexNormals();
    const wallMesh = new THREE.Mesh(tGeo, wallMat);
    wallMesh.name = 'slateTerraceWalls';
    terracesGroup.add(wallMesh);
  }

  // ---- The rows behind: the front row's seven vines, drawn again from shared geometry ----
  // One material for all of it. A four-texel strip says which part a vertex belongs to: leaf, berry, or wood and shoots.
  const PART = { leaf: 0.125, berry: 0.375, wood: 0.625 };
  const glowTex = new THREE.DataTexture(new Uint8Array(16), 4, 1);
  glowTex.colorSpace = THREE.SRGBColorSpace;
  const roughTex = new THREE.DataTexture(new Uint8Array([0, 158, 0, 255, 0, 87, 0, 255, 0, 222, 0, 255, 0, 222, 0, 255]), 4, 1);
  roughTex.needsUpdate = true;
  const vineMat = new THREE.MeshStandardMaterial({ vertexColors: true, side: THREE.DoubleSide, roughness: 1, metalness: 0, roughnessMap: roughTex, emissive: 0xffffff, emissiveIntensity: 0.34, emissiveMap: glowTex });

  const strip = buildShootStrip(), bead = buildBead(true), dot = buildBead(false);
  const midLeaf = buildGrapeLeaf3D('mid'), farLeaf = buildGrapeLeaf3D('far');
  // [front-row mesh, parts per vine, shape at each distance, part, size at each distance, which to keep when far]
  const PARTS = [
    [leafMesh, [leafGeo, midLeaf, farLeaf], PART.leaf],
    [segMesh, [segGeo, segGeo, strip], PART.wood],
    [budMesh, [budGeo, dot, dot], PART.wood],
    [tendrilMesh, [tendrilGeo, null, null], PART.wood],
    [pedMesh, [pedGeo, pedGeo, null], PART.wood],
    [floretMesh, [floretGeo, dot, dot], PART.wood, i => i % 2 === 0, 1.35],
    [berryMesh, [berryGeo, bead, dot], PART.berry, i => ![2, 5, 8, 10, 12, 14].includes(i % BERRIES_PER_BUNCH), 1.2],
  ].map(([mesh, shapes, part, keep, grow]) => ({ mesh, shapes: shapes.map(g => g && shapeOf(g)), part, keep, grow, per: mesh.instanceMatrix.count / VINES }));
  const heroMeshes = [segMesh, budMesh, leafMesh, tendrilMesh, pedMesh, floretMesh, berryMesh, trunksMesh, cordonsMesh];
  for (const g of [strip, bead, dot, midLeaf, farLeaf]) g.dispose();

  const vineX = v => (v - (VINES - 1) / 2) * SPACING;
  const WOOD_CUT = [[1, 1], [0.5, 0.7], [0.34, 0.5]];
  /** Trunk, arms, spurs and the soil mound of front-row vine v, measured from its own foot. */
  function woodOf(v, d) {
    const [along, round] = WOOD_CUT[d];
    const geos = vineWood[v].map(([curve, tub, rad, ...rest]) => woodTube(curve, Math.max(1, Math.round(tub * along)), Math.max(3, Math.round(rad * round)), ...rest));
    const mound = new THREE.CylinderGeometry(0.065, 0.20, 0.055, [8, 7, 5][d], 1, true).translate(vineX(v), groundY(vineX(v), 0, slopeDeg) + 0.008, 0);
    const mc = new Float32Array(mound.attributes.position.count * 3);
    for (let i = 0; i < mc.length; i += 3) moundMat.color.toArray(mc, i);
    mound.setAttribute('color', new THREE.Float32BufferAttribute(mc, 3));
    const g = mergeGeometries([...geos, mound]).translate(-vineX(v), -groundY(vineX(v), 0, slopeDeg), 0);
    const out = shapeOf(g); g.dispose();
    return out;
  }

  const heroVines = Array.from({ length: VINES }, (_, v) => ({ v, x: vineX(v), y: groundY(vineX(v), 0, slopeDeg), z: 0, yaw: 0, size: 1, tone: 1, hero: true }));
  const allVines = [...heroVines, ...depthVines].map(o => ({ ...o, m: new THREE.Matrix4().compose(P.set(o.x, o.y, o.z), Q.setFromEuler(E.set(0, o.yaw, 0, 'XYZ')), S.setScalar(o.size)).elements.slice(), dist: 0 }));
  const SOLO_VINE = Math.floor(VINES / 2); // exact centre vine (v=3, x=0)
  const soloVine = allVines.find(o => o.hero && o.v === SOLO_VINE);
  // One drawn mesh per vine and distance; its shape is only filled in when a vine at that distance is in view
  const vineMeshes = DETAIL.map(({ name }, d) => Array.from({ length: VINES }, (_, v) => {
    const mesh = new THREE.InstancedMesh(new THREE.BufferGeometry(), vineMat, allVines.filter(o => o.v === v).length);
    mesh.name = `rowVine-${name}-${v}`;
    mesh.instanceMatrix.setUsage(THREE.DynamicDrawUsage);
    mesh.setColorAt(0, C.setScalar(1));
    mesh.frustumCulled = false;
    mesh.visible = false;
    mesh.count = 0;
    depthGroup.add(mesh);
    return { mesh, d, v, wood: null, pose: -1 };
  }));
  let pose = 0;

  /** Write front-row vine v, as it stands today, into the shared geometry for this distance. */
  function fillVine(vm) {
    const { mesh, d, v } = vm, geo = mesh.geometry;
    if (!vm.wood) {
      vm.wood = woodOf(v, d);
      let nv = vm.wood.n, ni = vm.wood.ix.length;
      for (const p of PARTS) if (p.shapes[d]) { nv += p.shapes[d].n * p.per; ni += p.shapes[d].ix.length * p.per; }
      for (const [k, n] of [['position', 3], ['normal', 3], ['color', 3], ['uv', 2]]) {
        geo.setAttribute(k, new THREE.Float32BufferAttribute(new Float32Array(nv * n), n));
        geo.attributes[k].setUsage(THREE.DynamicDrawUsage);
      }
      geo.setIndex(new Array(ni).fill(0));
      geo.index.setUsage(THREE.DynamicDrawUsage);
    }
    const pos = geo.attributes.position.array, nor = geo.attributes.normal.array, col = geo.attributes.color.array, uv = geo.attributes.uv.array, idx = geo.index.array;
    let nv = 0, ni = 0;
    const w = vm.wood;
    pos.set(w.p); nor.set(w.q); col.set(w.c); idx.set(w.ix);
    for (let i = 0; i < w.n; i++) { uv[i * 2] = PART.wood; uv[i * 2 + 1] = 0.5; }
    nv = w.n; ni = w.ix.length;
    const ox = vineX(v), oy = groundY(ox, 0, slopeDeg);
    for (const { mesh: from, shapes, part, keep, grow } of PARTS) {
      const g = shapes[d];
      if (!g) continue;
      const a = from.instanceMatrix.array, cc = from.instanceColor.array, [i0, i1] = from.userData.vineRange[v];
      const thin = d === 2 && keep, k = thin ? grow : 1;
      for (let i = i0; i < i1; i++) {
        if (thin && !keep(i)) continue;
        const o = i * 16, m0 = a[o] * k, m1 = a[o + 1] * k, m2 = a[o + 2] * k, m4 = a[o + 4] * k, m5 = a[o + 5] * k, m6 = a[o + 6] * k, m8 = a[o + 8] * k, m9 = a[o + 9] * k, m10 = a[o + 10] * k;
        const tx = a[o + 12] - ox, ty = a[o + 13] - oy, tz = a[o + 14];
        const s0 = 1 / (m0 * m0 + m1 * m1 + m2 * m2), s1 = 1 / (m4 * m4 + m5 * m5 + m6 * m6), s2 = 1 / (m8 * m8 + m9 * m9 + m10 * m10);
        const r0 = cc[i * 3], g0 = cc[i * 3 + 1], b0 = cc[i * 3 + 2];
        for (let j = 0; j < g.n; j++) {
          const f = j * 3, t = (nv + j) * 3, x = g.p[f], y = g.p[f + 1], z = g.p[f + 2], nx = g.q[f] * s0, ny = g.q[f + 1] * s1, nz = g.q[f + 2] * s2;
          pos[t] = m0 * x + m4 * y + m8 * z + tx; pos[t + 1] = m1 * x + m5 * y + m9 * z + ty; pos[t + 2] = m2 * x + m6 * y + m10 * z + tz;
          const qx = m0 * nx + m4 * ny + m8 * nz, qy = m1 * nx + m5 * ny + m9 * nz, qz = m2 * nx + m6 * ny + m10 * nz, ql = 1 / (Math.sqrt(qx * qx + qy * qy + qz * qz) || 1);
          nor[t] = qx * ql; nor[t + 1] = qy * ql; nor[t + 2] = qz * ql;
          col[t] = r0 * g.c[f]; col[t + 1] = g0 * g.c[f + 1]; col[t + 2] = b0 * g.c[f + 2];
          uv[(nv + j) * 2] = part; uv[(nv + j) * 2 + 1] = 0.5;
        }
        for (let j = 0; j < g.ix.length; j++) idx[ni + j] = g.ix[j] + nv;
        nv += g.n; ni += g.ix.length;
      }
    }
    geo.setDrawRange(0, ni);
    for (const [at, n] of [[geo.attributes.position, nv * 3], [geo.attributes.normal, nv * 3], [geo.attributes.color, nv * 3], [geo.attributes.uv, nv * 2], [geo.index, ni]]) { at.clearUpdateRanges(); at.addUpdateRange(0, n); at.needsUpdate = true; }
    vm.pose = pose;
  }

  /**
   * Before each picture: which vines are in view, and how finely to cut each one. Same leaves, same places, same colours at
   * every distance, so nothing changes shape as you move. Runs from the scene itself, so every camera move is covered.
   */
  const VP = new THREE.Matrix4(), lastVP = new THREE.Matrix4();
  let lastPose = -1, solo = false;
  function setSolo(on) {
    const next = !!on;
    if (solo === next) return;
    solo = next;
    postsGroup.visible = !solo;
    moundsGroup.visible = !solo;
    terracesGroup.visible = !solo;
    rowShadows.visible = !solo;
    dPostMesh.visible = !solo;
    depthWire.visible = !solo;
    fallenMesh.visible = !solo;
    lastPose = -1;
  }
  function fitDetail(camera) {
    VP.multiplyMatrices(camera.projectionMatrix, camera.matrixWorldInverse);
    if (!pose || (lastPose === pose && VP.equals(lastVP))) return;
    lastVP.copy(VP); lastPose = pose;
    for (const row of vineMeshes) for (const vm of row) vm.mesh.count = 0;
    if (solo && soloVine) {
      for (const m of heroMeshes) m.visible = false;
      const vm = vineMeshes[0][SOLO_VINE];
      vm.mesh.instanceMatrix.array.set(soloVine.m, 0);
      vm.mesh.instanceColor.array.fill(1, 0, 3);
      vm.mesh.count = 1;
      for (const row of vineMeshes) for (const item of row) {
        item.mesh.visible = item.mesh.count > 0;
        if (!item.mesh.visible) continue;
        if (item.pose !== pose) fillVine(item);
        item.mesh.instanceMatrix.needsUpdate = true;
        item.mesh.instanceColor.needsUpdate = true;
      }
      return;
    }
    const e = VP.elements, cw = camera.matrixWorld.elements, lens = Math.tan(((camera.fov || 40) * Math.PI) / 360) / Math.tan(Math.PI / 9) / (camera.zoom || 1);
    let heroNear = Infinity;
    for (const o of allVines) {
      o.dist = Math.hypot(o.x - cw[12], o.y + 1.1 - cw[13], o.z - cw[14]) * lens;
      if (o.hero) heroNear = Math.min(heroNear, o.dist);
    }
    const heroAsRow = heroNear > HERO_SWAP;
    for (const m of heroMeshes) m.visible = !heroAsRow;
    allVines.sort((a, b) => a.dist - b.dist); // nearest first, so what they hide is skipped
    for (const o of allVines) {
      if (o.hero && !heroAsRow) continue;
      let seen = true;
      for (let r = 0; r < 3 && seen; r++) for (const sg of [1, -1]) {
        const a = e[3] + sg * e[r], b = e[7] + sg * e[4 + r], c = e[11] + sg * e[8 + r], w = e[15] + sg * e[12 + r];
        if (a * o.x + b * (o.y + 1.05) + c * o.z + w < -1.4 * Math.hypot(a, b, c)) { seen = false; break; }
      }
      if (!seen) continue;
      const { mesh } = vineMeshes[DETAIL.findIndex(l => o.dist < l.upTo)][o.v];
      mesh.instanceMatrix.array.set(o.m, mesh.count * 16);
      mesh.instanceColor.array.fill(o.tone, mesh.count * 3, mesh.count * 3 + 3);
      mesh.count++;
    }
    for (const row of vineMeshes) for (const vm of row) {
      vm.mesh.visible = vm.mesh.count > 0;
      if (!vm.mesh.visible) continue;
      if (vm.pose !== pose) fillVine(vm);
      vm.mesh.instanceMatrix.needsUpdate = true;
      vm.mesh.instanceColor.needsUpdate = true;
    }
  }
  scene.onBeforeRender = (renderer, sc, camera) => fitDetail(camera);

  const stats = { activeShoots: 0, activeLeaves: 0, activeFallen: 0, activeTendrils: 0, activeFlorets: 0, activeBerries: 0 };

  /** Pose every seasonal mesh for vine state `st` and cultivar skin colour (`'noir'|'blanc'|'gris'`). */
  function update(st, colour = 'noir') {
    if (!st) return stats;
    let si = 0, li = 0, ti = 0, pi = 0, fi = 0, bi = 0;

    // Seasonal sky, ground & sun elevation
    const elevRad = (st.sunElevDeg * Math.PI) / 180;
    const sunDir = new THREE.Vector3(-0.48 * Math.cos(elevRad), Math.sin(elevRad), (south ? -0.82 : 0.82) * Math.cos(elevRad)).normalize();
    sun.position.copy(sunDir).multiplyScalar(12);
    skyUniforms.uSun.value.copy(sunDir);

    const zBase = dark ? PALETTE.skyZenithDark : PALETTE.skyZenithDay;
    const hBase = dark ? PALETTE.skyHorizonDark : PALETTE.skyHorizonDay;
    C.copy(zBase);
    C2.copy(hBase);
    if (st.autumn > 0.1) {
      C.lerp(PALETTE.skyZenithAutumn, st.autumn * 0.55);
      C2.lerp(PALETTE.skyHorizonAutumn, st.autumn * 0.55);
    }
    if (st.pruned) {
      C.lerp(PALETTE.skyZenithWinter, dark ? 0.25 : 0.45);
      C2.lerp(PALETTE.skyHorizonWinter, dark ? 0.25 : 0.45);
    }
    skyUniforms.uZenith.value.copy(C);
    skyUniforms.uHorizon.value.copy(C2);
    scene.fog.color.copy(C2);
    scene.background.copy(C2);

    const hCol = st.pruned ? PALETTE.hillWinter : (st.autumn > 0.25 ? PALETTE.hillAutumn : (st.shootGrow > 0.5 ? PALETTE.hillSummer : PALETTE.hillSpring));
    hillMat.color.copy(hCol);
    if (isSlate) hillMat.color.lerp(C2.setHex(0x5c6258), st.pruned ? 0.45 : 0.62);
    if (!groundTex) {
      fgMat.color.copy(st.pruned ? PALETTE.soilWinter : (st.autumn > 0.25 ? PALETTE.soilAutumn : PALETTE.soilSummer));
    }
    for (const sm of rowShadowStrips) sm.opacity = mix(0.18, 0.62, st.canopyShadow);

    // Shift emissive bounce tint warmly during autumn senescence
    leafMat.emissive.copy(PALETTE.leafEmissiveGreen).lerp(PALETTE.leafEmissiveAutumn, clamp(st.autumn * 0.95));

    const isNoir = colour === 'noir';
    const isGris = colour === 'gris';
    berryMat.emissive.copy(isNoir ? PALETTE.berryEmissiveNoir : (isGris ? PALETTE.berryEmissiveGris : PALETTE.berryEmissiveBlanc));

    // 1. Compound buds on pruned spurs
    for (let i = 0; i < budAnchors.length; i++) {
      const b = budAnchors[i];
      if (st.shootGrow > 0.22) {
        budMesh.setMatrixAt(i, HIDE);
        continue;
      }
      const sc = st.pruned ? 0.0085 : (0.0095 + 0.0085 * st.budSwelling);
      M4.compose(b.pos, Q.identity(), S.set(sc, sc * 1.25, sc));
      budMesh.setMatrixAt(i, M4);
      C.copy(PALETTE.budDormant).lerp(PALETTE.budWool, st.budSwelling * 0.85);
      if (st.budSwelling > 0.65 && !st.pruned) C.lerp(PALETTE.budGreen, (st.budSwelling - 0.65) / 0.35);
      budMesh.setColorAt(i, C);
    }

    // 2. Shoots, dense non-black layered 3D leaves, tendrils, peduncles, floral panicles & smooth bunches
    for (const sh of shoots) {
      const sr = rng(sh.seed);
      const effLen = st.pruned ? 0 : sh.len * st.shootGrow;
      const segLen = sh.len / NODES;
      const activeNodes = st.pruned ? 0 : Math.ceil(effLen / segLen);
      let pos = new THREE.Vector3(sh.x, sh.y, sh.z);
      const nodes = [];

      for (let k = 0; k < NODES; k++) {
        const have = clamp(effLen / segLen - k);
        if (st.pruned || k >= activeNodes || have <= 0.02) {
          segMesh.setMatrixAt(si++, HIDE);
          nodes.push(null);
          continue;
        }
        const f = k / NODES;
        const bendX = sh.leanX * f + Math.sin(sh.twist + k * 0.85) * 0.14 + (k >= 7 ? sh.archSide * sh.archAmt * (k - 6) * 0.45 : 0);
        const bendZ = sh.leanZ * f + Math.cos(sh.twist + k * 0.72) * 0.13 + (k >= 6 ? sh.archSide * (k % 2 ? 1 : -1) * 0.24 * (k - 5) * 0.38 : 0);
        const dir = new THREE.Vector3(Math.sin(bendX), Math.cos(Math.hypot(bendX, bendZ) * 0.85), Math.sin(bendZ)).normalize();
        const thick = (sh.isLateral ? 0.0042 : 0.0066) * (1 - f * 0.45);
        Q.setFromUnitVectors(Y_AXIS, dir);
        M4.compose(pos, Q, S.set(thick, segLen * have, thick));
        segMesh.setMatrixAt(si, M4);

        const lignify = clamp(st.wood * 1.4 - f * 0.55);
        C.copy(k >= activeNodes - 2 && st.wood < 0.5 ? PALETTE.shootTip : PALETTE.shootGreen).lerp(PALETTE.caneBrown, lignify);
        segMesh.setColorAt(si++, C);
        nodes.push({ p: pos.clone(), dir, age: clamp((effLen / segLen - k) / 1.4) });
        pos = pos.clone().addScaledVector(dir, segLen * have);
      }

      // 3D curved palmate grape leaves across 3 depth layers (selective front leaf pulling exposes fruiting zone)
      for (let k = 0; k < NODES; k++) {
        const nd = nodes[k];
        for (let j = 0; j < 2; j++) {
          const dropThresh = 0.06 + 0.88 * sr();
          const fallen = st.leafFall >= 0.99 || st.leafFall > dropThresh;
          const outZ = (j === 1 ? -1 : 1) * (0.04 + sr() * 0.16);
          const skipLateral = sh.isLateral && (k >= 6 || (j === 1 && (k === 0 || k === 5)));
          const skipBase = !sh.isLateral && k === 0 && j === 0;
          const pulledForFruit = st.hasBerries && sh.fruit && k <= 1 && outZ > 0.02;
          if (!nd || fallen || skipLateral || skipBase || pulledForFruit) {
            leafMesh.setMatrixAt(li++, HIDE);
            continue;
          }
          const mature = smooth(0, 1, nd.age) * (k < 1 ? 0.72 : 1) * (k >= NODES - 2 ? 0.68 : 1);
          const sz = (j === 1 ? 0.21 : 0.27) * (0.45 + 0.55 * mature) * (sh.isLateral ? 0.82 : 1);
          const side = (k + j) % 2 === 0 ? 1 : -1;
          const pitch = -0.45 + sr() * 0.62 + st.autumn * 0.25;
          const yaw = side * (0.55 + sr() * 1.15) + (outZ > 0 ? 0 : Math.PI * 0.65);
          const roll = (sr() - 0.5) * 0.48;
          E.set(pitch, yaw, roll, 'YXZ');
          Q.setFromEuler(E);
          P.copy(nd.p).add(S.set(side * 0.028, 0.012 + sr() * 0.024, outZ));
          M4.compose(P, Q, S.set(sz, sz, sz));
          leafMesh.setMatrixAt(li, M4);

          C.copy(PALETTE.leafYoung).lerp(sr() < 0.42 ? PALETTE.leafDeep : PALETTE.leafMid, clamp(mature * 0.95));
          if (k >= activeNodes - 2 && st.wood < 0.4) C.lerp(PALETTE.leafBronze, 0.22);
          C.multiplyScalar(0.90 + sr() * 0.22); // never below 0.90 -> zero black leaves
          if (st.autumn > 0) {
            const aPick = sr();
            C2.copy(aPick < 0.36 && isNoir ? PALETTE.autumnRusset : (aPick < 0.65 ? PALETTE.autumnGold : PALETTE.autumnAmber));
            C.lerp(C2, clamp(st.autumn * (0.76 + sr() * 0.42)));
          }
          leafMesh.setColorAt(li++, C);
        }
      }

      // Helical curling tendril on primary shoots
      if (!sh.isLateral) {
        const nd = nodes[4];
        if (!nd || st.pruned || st.shootGrow < 0.42) {
          tendrilMesh.setMatrixAt(ti++, HIDE);
        } else {
          const side = sh.vine % 2 === 0 ? 1 : -1;
          E.set((sr() - 0.5) * 0.5, side * 1.2 + (sr() - 0.5) * 0.6, (sr() - 0.5) * 0.5);
          Q.setFromEuler(E);
          const sc = 0.85 + 0.5 * sr();
          M4.compose(nd.p, Q, S.set(sc, sc, sc));
          tendrilMesh.setMatrixAt(ti, M4);
          C.copy(PALETTE.tendrilGreen).lerp(PALETTE.tendrilBrown, st.wood);
          tendrilMesh.setColorAt(ti++, C);
        }
      }

      // 1 prominent cluster per fruiting shoot (node k=1, clearly exposed in fruiting zone z in [0.01, +0.10 m])
      if (sh.fruit) {
        const nd = nodes[1] || nodes[2];
        const showPed = nd && (st.hasFlowers || st.hasBerries);
        if (showPed) {
          const frontZ = 0.045 + 0.045 * ((sh.vine * 3 + Math.round(sh.x * 10)) & 1);
          const cAnchor = new THREE.Vector3(nd.p.x, nd.p.y - 0.02, nd.p.z + frontZ);
          M4.compose(cAnchor, Q.identity(), S.set(1, 0.78 + 0.32 * Math.max(st.inflorescence, st.berrySize), 1));
          pedMesh.setMatrixAt(pi, M4);
          C.copy(PALETTE.shootGreen).lerp(PALETTE.caneBrown, st.wood * 0.75);
          pedMesh.setColorAt(pi++, C);

          for (let f = 0; f < FLORETS_PER_PANICLE; f++) {
            if (!st.hasFlowers) {
              floretMesh.setMatrixAt(fi++, HIDE);
              continue;
            }
            const fp = floretShape[f];
            const fRad = 0.0028 + 0.0022 * st.bloom;
            const fScale = 0.6 + 0.4 * st.inflorescence;
            P.set(cAnchor.x + fp.x * fScale, cAnchor.y + fp.y * fScale, cAnchor.z + fp.z * fScale);
            M4.compose(P, Q.identity(), S.set(fRad, fRad, fRad));
            floretMesh.setMatrixAt(fi, M4);
            C.copy(PALETTE.floretClosed).lerp(PALETTE.floretOpen, st.bloom * (0.75 + 0.25 * ((f * 13) % 7) / 6));
            floretMesh.setColorAt(fi++, C);
          }

          for (let b = 0; b < BERRIES_PER_BUNCH; b++) {
            if (!st.hasBerries) {
              berryMesh.setMatrixAt(bi++, HIDE);
              continue;
            }
            const bp = berryShape[b];
            const bScale = 0.60 + 0.40 * st.berrySize;
            const bRad = 0.0068 + 0.0108 * st.berrySize; // plump smooth 1.76 cm ripe berries
            P.set(cAnchor.x + bp.x * bScale, cAnchor.y + bp.y * bScale, cAnchor.z + bp.z * bScale);
            M4.compose(P, Q.identity(), S.set(bRad, bRad * 1.08, bRad));
            berryMesh.setMatrixAt(bi, M4);

            const berryVer = clamp((st.verProgress - bp.phase * 0.62) / 0.38);
            C.copy(PALETTE.berryGreen);
            if (berryVer > 0) {
              if (isNoir) {
                if (berryVer < 0.5) C.lerp(PALETTE.berryRose, berryVer * 2);
                else C.copy(PALETTE.berryRose).lerp(b % 2 ? PALETTE.berryNoir : PALETTE.berryNoirAlt, (berryVer - 0.5) * 2);
              } else if (isGris) {
                C.lerp(b % 2 ? PALETTE.berryGris : PALETTE.berryGrisAlt, berryVer);
              } else {
                C.lerp(b % 2 ? PALETTE.berryBlanc : PALETTE.berryBlancAlt, berryVer);
              }
            }
            berryMesh.setColorAt(bi++, C);
          }
        } else {
          pedMesh.setMatrixAt(pi++, HIDE);
          for (let f = 0; f < FLORETS_PER_PANICLE; f++) floretMesh.setMatrixAt(fi++, HIDE);
          for (let b = 0; b < BERRIES_PER_BUNCH; b++) berryMesh.setMatrixAt(bi++, HIDE);
        }
      }
    }

    // 3. Fallen autumn leaves resting on soil
    let fCount = 0;
    for (let i = 0; i < fallenData.length; i++) {
      const fl = fallenData[i];
      if (st.fallenLeaves <= 0.02 || fl.thresh > st.fallenLeaves) {
        fallenMesh.setMatrixAt(i, HIDE);
        continue;
      }
      fCount++;
      const fr = rng(fl.seed);
      E.set(-0.08 + fr() * 0.16, fl.yaw, (fr() - 0.5) * 0.18);
      Q.setFromEuler(E);
      M4.compose(P.set(fl.x, fl.y, fl.z), Q, S.set(fl.scale, fl.scale * 0.35, fl.scale));
      fallenMesh.setMatrixAt(i, M4);
      C.copy(isNoir && fr() < 0.35 ? PALETTE.autumnRusset : (fr() < 0.55 ? PALETTE.autumnAmber : PALETTE.autumnGold)).multiplyScalar(0.88 + fr() * 0.18);
      fallenMesh.setColorAt(i, C);
    }

    for (const m of [segMesh, budMesh, leafMesh, fallenMesh, tendrilMesh, pedMesh, floretMesh, berryMesh]) {
      packVisible(m);
      m.instanceMatrix.needsUpdate = true;
      if (m.instanceColor) m.instanceColor.needsUpdate = true;
    }

    // 4. The rows behind follow the front row: their shared vines are refilled when next seen
    glowTex.image.data.set([...glow(leafMat.emissive, 1), ...glow(berryMat.emissive, berryMat.emissiveIntensity / vineMat.emissiveIntensity), 0, 0, 0, 255, 0, 0, 0, 255]);
    glowTex.needsUpdate = true;
    pose++;

    stats.activeShoots = segMesh.count;
    stats.activeLeaves = leafMesh.count;
    stats.activeFallen = fCount;
    stats.activeTendrils = tendrilMesh.count;
    stats.activeFlorets = floretMesh.count;
    stats.activeBerries = berryMesh.count;
    return stats;
  }

  function dispose() {
    groundTex?.dispose?.();
    shadowTex?.dispose?.();
    glowTex.dispose(); roughTex.dispose();
    const seenGeos = new Set();
    const seenMats = new Set();
    scene.traverse(obj => {
      if (obj.isInstancedMesh && typeof obj.dispose === 'function') obj.dispose();
      if (obj.geometry && !seenGeos.has(obj.geometry)) { seenGeos.add(obj.geometry); obj.geometry.dispose(); }
      if (obj.material) {
        const mats = Array.isArray(obj.material) ? obj.material : [obj.material];
        for (const mt of mats) {
          if (!seenMats.has(mt)) { seenMats.add(mt); mt.map?.dispose?.(); mt.dispose?.(); }
        }
      }
    });
  }

  return { scene, update, dispose, stats, fitDetail, setSolo, groundY: (x, z) => groundY(x, z, slopeDeg) };
}

/** sRGB bytes of a colour, for the small texture that gives each part its own glow. */
function glow(color, k) { const h = C.copy(color).multiplyScalar(k).getHex(THREE.SRGBColorSpace); return [h >> 16, (h >> 8) & 255, h & 255, 255]; }

/** Plain arrays of a geometry, ready to be stamped into a vine. */
function shapeOf(g) {
  const p = g.attributes.position, n = p.count;
  return { n, p: Float32Array.from(p.array), q: Float32Array.from(g.attributes.normal.array), c: g.attributes.color ? Float32Array.from(g.attributes.color.array) : new Float32Array(n * 3).fill(1), ix: Array.from(g.index.array) };
}

/** Move the parts that show today to the front and draw only those: hidden parts cost the graphics chip nothing. Remembers which parts belong to which front-row vine. */
function packVisible(m) {
  const a = m.instanceMatrix.array, c = m.instanceColor.array, max = a.length / 16, per = Math.ceil(max / VINES);
  const ranges = (m.userData.vineRange ||= Array.from({ length: VINES }, () => [0, 0]));
  let n = 0;
  for (let i = 0; i < max; i++) {
    if (i % per === 0) ranges[i / per][0] = n;
    const o = i * 16;
    if (Math.abs(a[o]) + Math.abs(a[o + 5]) + Math.abs(a[o + 10]) > 1e-6) {
      if (n !== i) { a.copyWithin(n * 16, o, o + 16); c.copyWithin(n * 3, i * 3, i * 3 + 3); }
      n++;
    }
    if (i % per === per - 1 || i === max - 1) ranges[Math.floor(i / per)][1] = n;
  }
  m.count = n;
}
