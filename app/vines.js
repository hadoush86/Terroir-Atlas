// Terroir Atlas: grounded human-scale 3D vineyard engine (ta-v10-78).
// One reusable scene rendered directly on the shared WebGLRenderer (#gl in main.js) — no second WebGL context.
// Scale: 1 unit = 1 metre. Every post and vine trunk is planted into continuous undulating vineyard soil with
// rolling perimeter hills, balanced sky dome, soft ground shadows, 3D curved palmate leaves, helical tendrils,
// floral inflorescences (BBCH 53-69), packed grape bunches (BBCH 71-89), autumn colour/fall (BBCH 91-97),
// and winter pruned wood with buds (BBCH 00). No appellation boundary lines ever cut through the vines.
import * as THREE from 'three';

const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const mix = (a, b, t) => a + (b - a) * t;
const smooth = (a, b, x) => { const t = clamp((x - a) / (b - a)); return t * t * (3 - 2 * t); };
function rng(seed) { let s = (seed >>> 0) || 1; return () => ((s = (s * 1664525 + 1013904223) >>> 0) / 4294967296); }

// Hero row geometry constants (human scale, metres)
export const VINES = 7;
export const SPACING = 1.2;
export const ROW_GAP = 2.2;
export const DEPTH_ROWS = 4; // rows at z = -2.2, -4.4, -6.6, -8.8 m
export const SHOOTS_PER_VINE = 7;
export const LATERALS_PER_VINE = 2;
export const NODES = 8;
export const BERRIES_PER_BUNCH = 26;
export const FLORETS_PER_PANICLE = 24;
export const FALLEN_LEAVES = 84;
const CORDON_Y = 0.78;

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
  leafYoung: new THREE.Color(0x9fb84a),
  leafMid: new THREE.Color(0x466d28),
  leafDeep: new THREE.Color(0x2f511c),
  leafBronze: new THREE.Color(0x8d823b),
  autumnGold: new THREE.Color(0xdcb439),
  autumnAmber: new THREE.Color(0xd3882a),
  autumnRusset: new THREE.Color(0xa64628),
  shootGreen: new THREE.Color(0x6e953f),
  shootTip: new THREE.Color(0x98b552),
  caneBrown: new THREE.Color(0x7c593b),
  tendrilGreen: new THREE.Color(0x769b46),
  tendrilBrown: new THREE.Color(0x795a3d),
  budDormant: new THREE.Color(0x5d442d),
  budWool: new THREE.Color(0xab9676),
  budGreen: new THREE.Color(0x9fc254),
  floretClosed: new THREE.Color(0x7fa140),
  floretOpen: new THREE.Color(0xeee8b8),
  berryGreen: new THREE.Color(0x7b9f42),
  berryRose: new THREE.Color(0x8e4259),
  berryNoir: new THREE.Color(0x2c1d38),
  berryNoirAlt: new THREE.Color(0x3a2646),
  berryBlanc: new THREE.Color(0xc5bc62),
  berryBlancAlt: new THREE.Color(0xb1a94d),
  berryGris: new THREE.Color(0x9b6b6f),
  berryGrisAlt: new THREE.Color(0x835c69),
  soilSpring: new THREE.Color(0x8e7c64),
  soilSummer: new THREE.Color(0x9b886d),
  soilAutumn: new THREE.Color(0x8b7558),
  soilWinter: new THREE.Color(0x716453),
  hillSpring: new THREE.Color(0x6d8452),
  hillSummer: new THREE.Color(0x587143),
  hillAutumn: new THREE.Color(0x7c7046),
  hillWinter: new THREE.Color(0x5c5b4f),
  skyZenithDay: new THREE.Color(0x4b7db8),
  skyHorizonDay: new THREE.Color(0xcfe0ec),
  skyGlowDay: new THREE.Color(0xfff0d4),
  skyZenithDark: new THREE.Color(0x2a4569),
  skyHorizonDark: new THREE.Color(0x7c8e9e),
  skyGlowDark: new THREE.Color(0xdfc6a4),
  skyZenithAutumn: new THREE.Color(0x5878a1),
  skyHorizonAutumn: new THREE.Color(0xdccdb8),
  skyZenithWinter: new THREE.Color(0x667f99),
  skyHorizonWinter: new THREE.Color(0xc8d2d9),
};

/** Continuous vineyard ground height (metres). Hero row sits near y = 0 with cultivated soil berms. */
export function groundY(x, z, slopeDeg = 1.5) {
  const rowDist = Math.abs(z - Math.round(z / ROW_GAP) * ROW_GAP);
  const inVineBand = z <= 1.2 && z >= -(DEPTH_ROWS * ROW_GAP + 1.2);
  // Subtle cultivated under-vine soil berm along each row
  const berm = inVineBand ? 0.042 * Math.exp(-(rowDist * rowDist) / 0.14) : 0;
  // Gentle micro-undulation along rows
  const micro = 0.014 * Math.sin(x * 0.55 + z * 0.35) + 0.008 * Math.cos(x * 1.1 - z * 0.6);
  // Gentle hill slope starting behind the hero row so depth rows step gracefully upward
  const tanS = Math.tan((clamp(slopeDeg, 0, 8) * Math.PI) / 180);
  const backSlope = z < -1.2 ? (-z - 1.2) * Math.min(0.11, tanS * 0.85) : 0;
  // Rolling perimeter hills enclosing the horizon (no hard edge or brown void)
  const r = Math.hypot(x * 0.78, z + 6);
  let hills = 0;
  if (r > 18) {
    const k = smooth(18, 95, r);
    hills = k * (4.5 + 3.2 * Math.sin(x * 0.055 + 0.8) * Math.cos(z * 0.048 - 0.3) + 1.8 * Math.sin(z * 0.09 + x * 0.04));
  }
  return berm + micro + backSlope + hills;
}

/** Tapered, bark-ridged woody tube geometry with vertex colour variation. */
function taperedWoodTube(curve, tubularSegs, radialSegs, rStart, rEnd, seed = 1, colBase = 0x5c4634, colDark = 0x3b2c20) {
  const r = rng(seed);
  const frames = curve.computeFrenetFrames(tubularSegs, false);
  const positions = [];
  const colors = [];
  const uvs = [];
  const indices = [];
  const cA = new THREE.Color(colBase);
  const cB = new THREE.Color(colDark);
  const tmp = new THREE.Vector3();

  for (let i = 0; i <= tubularSegs; i++) {
    const u = i / tubularSegs;
    const p = curve.getPointAt(u);
    const N = frames.normals[i];
    const B = frames.binormals[i];
    // Root flare near ground base on trunks
    const rad = mix(rStart, rEnd, Math.pow(u, 0.85));
    for (let j = 0; j <= radialSegs; j++) {
      const v = j / radialSegs;
      const theta = v * Math.PI * 2;
      const ridge = 1 + 0.1 * Math.sin(theta * 5 + u * 9 + seed) * (1 - u * 0.4) + (r() - 0.5) * 0.05;
      const rx = rad * ridge * Math.cos(theta);
      const ry = rad * ridge * Math.sin(theta);
      tmp.copy(p).addScaledVector(N, rx).addScaledVector(B, ry);
      positions.push(tmp.x, tmp.y, tmp.z);
      uvs.push(u, v);
      const shade = 0.55 + 0.45 * (0.5 + 0.5 * Math.sin(theta * 4 + u * 6)) * (0.7 + 0.3 * u);
      C.copy(cB).lerp(cA, shade);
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
      indices.push(a, b, d, b, c, d);
    }
  }
  const geo = new THREE.BufferGeometry();
  geo.setAttribute('position', new THREE.Float32BufferAttribute(positions, 3));
  geo.setAttribute('color', new THREE.Float32BufferAttribute(colors, 3));
  geo.setAttribute('uv', new THREE.Float32BufferAttribute(uvs, 2));
  geo.setIndex(indices);
  geo.computeVertexNormals();
  return geo;
}

/**
 * Custom 3D curved 5-lobed ampelographic grape leaf + petiole BufferGeometry.
 * Sculpted with petiolar sinus, toothed lobes, downward midrib arch, V-fold cupping,
 * organic lobe undulation, smooth 3D normals, and palmate-vein vertex colours.
 */
export function buildGrapeLeaf3D() {
  const segs = 26;
  const positions = [];
  const colors = [];
  const uvs = [];
  const indices = [];

  // Blade centre slightly above petiole attachment
  positions.push(0, 0.068, 0.34);
  uvs.push(0.5, 0.45);
  colors.push(0.95, 1.0, 0.85); // lighter bright vein hub

  const ringPoint = theta => {
    const tAbs = Math.abs(theta);
    // Five ampelographic lobes: terminal (0), upper lateral (+-58°), basal (+-118°)
    const l0 = Math.exp(-Math.pow(tAbs / 0.48, 2)) * 0.36;
    const l1 = Math.exp(-Math.pow((tAbs - 1.02) / 0.42, 2)) * 0.27;
    const l2 = Math.exp(-Math.pow((tAbs - 2.08) / 0.44, 2)) * 0.21;
    // Deep basal notch (petiolar sinus) where the petiole enters
    const sinus = Math.exp(-Math.pow((Math.PI - tAbs) / 0.42, 2)) * 0.48;
    const teeth = 1 + 0.055 * Math.sin(tAbs * 19);
    const r = Math.max(0.11, (0.34 + l0 + l1 + l2 - sinus * 0.52) * teeth);
    const x = Math.sin(theta) * r;
    const z = Math.cos(theta) * r + 0.30;
    const u = clamp(z / 0.96, 0, 1);
    const cup = 0.16 * Math.abs(x) * (1 - 0.3 * u);
    const arch = -0.24 * u * u + 0.08 * u;
    const wave = 0.032 * Math.sin(theta * 5 + 0.3);
    const y = cup + arch + wave;
    const vein = Math.max(
      Math.exp(-Math.pow(tAbs / 0.14, 2)),
      Math.exp(-Math.pow((tAbs - 1.02) / 0.12, 2)),
      Math.exp(-Math.pow((tAbs - 2.08) / 0.12, 2))
    );
    return { x, y, z, vein };
  };

  for (let i = 0; i <= segs; i++) {
    const theta = -Math.PI + (i / segs) * Math.PI * 2;
    const p = ringPoint(theta);
    positions.push(p.x, p.y, p.z);
    uvs.push(0.5 + p.x * 0.65, 0.5 - p.z * 0.5);
    const v = 0.68 + 0.24 * p.vein;
    colors.push(v * 0.95, v * 0.99, v * 0.84);
  }

  for (let i = 0; i < segs; i++) {
    indices.push(0, 1 + i, 1 + i + 1);
  }

  // Petiole stalk (thin tapered 3D stem from origin into the blade notch)
  const pBase = positions.length / 3;
  const pPts = [
    [0, -0.025, -0.22],
    [0.013, -0.01, -0.22],
    [-0.013, -0.01, -0.22],
    [0, 0.03, 0.18],
    [0.011, 0.036, 0.18],
    [-0.011, 0.036, 0.18],
  ];
  for (const pt of pPts) {
    positions.push(pt[0], pt[1], pt[2]);
    uvs.push(0.5, 0);
    colors.push(0.76, 0.82, 0.55);
  }
  indices.push(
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

/** Helical curling tendril geometry. */
function buildTendrilGeometry() {
  const pts = [];
  for (let i = 0; i <= 14; i++) {
    const t = i / 14;
    const rad = t < 0.35 ? 0.004 : 0.014 * smooth(0.3, 0.9, t);
    const ang = t * Math.PI * 5.0;
    pts.push(new THREE.Vector3(Math.cos(ang) * rad, t * 0.035, 0.045 * t + Math.sin(ang) * rad));
  }
  return new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts), 9, 0.0019, 3, false);
}

/** Soft low-poly organic canopy puff geometry for background depth rows (never flat cards). */
function buildCanopyPuffGeometry() {
  const geo = new THREE.SphereGeometry(1, 7, 5);
  const pos = geo.attributes.position;
  const r = rng(42);
  for (let i = 0; i < pos.count; i++) {
    const x = pos.getX(i), y = pos.getY(i), z = pos.getZ(i);
    const bump = 0.84 + 0.28 * Math.abs(Math.sin(x * 3.1 + y * 2.4 + z * 2.7)) + (r() - 0.5) * 0.08;
    pos.setXYZ(i, x * bump * 1.15, y * bump * 0.85, z * bump * 0.72);
  }
  geo.computeVertexNormals();
  return geo;
}

/** Procedural ground texture with cultivated gravelly soil strips under rows and cover-crop alleys. */
function makeGroundTexture() {
  if (typeof document === 'undefined') return null;
  const w = 512, h = 512;
  const c = document.createElement('canvas');
  c.width = w; c.height = h;
  const ctx = c.getContext('2d');
  const r = rng(99);
  ctx.fillStyle = '#9a9483';
  ctx.fillRect(0, 0, w, h);

  // World ground plane spans z in [-18, +8] (total 26 m). Rows at z = 0, -2.2, -4.4, -6.6, -8.8.
  const zMin = -18, zMax = 8;
  const zToV = z => ((z - zMin) / (zMax - zMin)) * h;
  // Cover-crop grassy/earth inter-rows
  ctx.fillStyle = '#6f7e50';
  ctx.fillRect(0, 0, w, h);
  for (let i = 0; i < 4200; i++) {
    const px = r() * w, py = r() * h;
    ctx.fillStyle = r() < 0.5 ? 'rgba(90,108,58,0.28)' : 'rgba(138,128,92,0.24)';
    ctx.fillRect(px, py, 2 + r() * 4, 2 + r() * 3);
  }
  // Cultivated under-vine soil strips (subtle pebbles + loam variation)
  for (let row = 0; row <= DEPTH_ROWS; row++) {
    const z = -row * ROW_GAP;
    const cy = zToV(z);
    const bandH = (0.85 / (zMax - zMin)) * h;
    const grad = ctx.createLinearGradient(0, cy - bandH, 0, cy + bandH);
    grad.addColorStop(0, 'rgba(116,96,72,0)');
    grad.addColorStop(0.28, 'rgba(128,104,76,0.92)');
    grad.addColorStop(0.5, 'rgba(146,120,88,0.98)');
    grad.addColorStop(0.72, 'rgba(122,99,73,0.92)');
    grad.addColorStop(1, 'rgba(116,96,72,0)');
    ctx.fillStyle = grad;
    ctx.fillRect(0, cy - bandH, w, bandH * 2);
    // Fine gravel & clod speckles along the soil strip
    for (let k = 0; k < 520; k++) {
      const gx = r() * w, gy = cy + (r() - 0.5) * bandH * 1.3;
      const sz = 1 + r() * 3;
      const light = 115 + Math.floor(r() * 75);
      ctx.fillStyle = `rgba(${light},${light - 14},${light - 28},0.55)`;
      ctx.fillRect(gx, gy, sz, sz * 0.8);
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

/** Procedural soft elliptical shadow decal texture. */
function makeShadowTexture() {
  if (typeof document === 'undefined') return null;
  const c = document.createElement('canvas');
  c.width = 128; c.height = 128;
  const ctx = c.getContext('2d');
  const gr = ctx.createRadialGradient(64, 64, 6, 64, 64, 60);
  gr.addColorStop(0, 'rgba(18,16,12,0.52)');
  gr.addColorStop(0.45, 'rgba(18,16,12,0.28)');
  gr.addColorStop(0.8, 'rgba(18,16,12,0.08)');
  gr.addColorStop(1, 'rgba(18,16,12,0)');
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
  const scene = new THREE.Scene();
  scene.background = new THREE.Color(dark ? 0x7c8e9e : 0xcfe0ec);
  scene.fog = new THREE.Fog(dark ? 0x7c8e9e : 0xcfe0ec, 18, 122);

  // Balanced sky dome (no overexposed bloom)
  const skyUniforms = {
    uZenith: { value: (dark ? PALETTE.skyZenithDark : PALETTE.skyZenithDay).clone() },
    uHorizon: { value: (dark ? PALETTE.skyHorizonDark : PALETTE.skyHorizonDay).clone() },
    uGlow: { value: (dark ? PALETTE.skyGlowDark : PALETTE.skyGlowDay).clone() },
    uSun: { value: new THREE.Vector3(-0.45, 0.52, south ? -0.72 : 0.72).normalize() },
  };
  const skyGeo = new THREE.SphereGeometry(140, 32, 16);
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

  // Lights
  const hemi = new THREE.HemisphereLight(dark ? 0xb4c7de : 0xdde8f5, 0x5c4f3a, dark ? 0.95 : 1.08);
  scene.add(hemi);
  const sun = new THREE.DirectionalLight(0xfff1dc, dark ? 1.75 : 2.05);
  sun.position.set(-4.5, 7.5, south ? -5.5 : 5.5);
  scene.add(sun);
  const fill = new THREE.DirectionalLight(0xbfd4ea, 0.42);
  fill.position.set(5, 3, south ? 4 : -4);
  scene.add(fill);

  // Foreground grounded vineyard soil mesh (28 m × 26 m, z in [-18, +8])
  const fgGeo = new THREE.PlaneGeometry(28, 26, 44, 38);
  fgGeo.rotateX(-Math.PI / 2);
  const fgPos = fgGeo.attributes.position;
  for (let i = 0; i < fgPos.count; i++) {
    const x = fgPos.getX(i);
    const z = fgPos.getZ(i) - 5; // centre plane at z = -5 so z covers [-18, +8]
    fgPos.setZ(i, z);
    fgPos.setY(i, groundY(x, z, slopeDeg));
  }
  fgGeo.computeVertexNormals();
  const groundTex = makeGroundTexture();
  const fgMat = new THREE.MeshStandardMaterial({
    color: groundTex ? 0xffffff : 0x7b6a52,
    map: groundTex || null,
    roughness: 0.96,
    metalness: 0,
  });
  const soilMesh = new THREE.Mesh(fgGeo, fgMat);
  soilMesh.name = 'soilStrip';
  scene.add(soilMesh);

  // Outer rolling hillside mesh closing the horizon completely (no void)
  const hillGeo = new THREE.PlaneGeometry(220, 220, 28, 28);
  hillGeo.rotateX(-Math.PI / 2);
  const hillPos = hillGeo.attributes.position;
  for (let i = 0; i < hillPos.count; i++) {
    const x = hillPos.getX(i);
    const z = hillPos.getZ(i) - 18;
    hillPos.setZ(i, z);
    const insideFg = Math.abs(x) < 13.6 && z > -17.6 && z < 7.6;
    hillPos.setY(i, groundY(x, z, slopeDeg) - (insideFg ? 0.08 : 0.01));
  }
  hillGeo.computeVertexNormals();
  const hillMat = new THREE.MeshStandardMaterial({ color: 0x587143, roughness: 0.98, metalness: 0 });
  const hillMesh = new THREE.Mesh(hillGeo, hillMat);
  hillMesh.name = 'horizonHills';
  scene.add(hillMesh);

  // Shared materials
  const barkMat = new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.96, metalness: 0 });
  const postMat = new THREE.MeshStandardMaterial({ color: 0x6f5e4d, roughness: 0.92, metalness: 0 });
  const cutWoodMat = new THREE.MeshStandardMaterial({ color: 0xbfa37d, roughness: 0.9 });
  const wireMat = new THREE.LineBasicMaterial({ color: 0xa2a9b0, transparent: true, opacity: 0.72 });
  const shadowTex = makeShadowTexture();
  const shadowMat = new THREE.MeshBasicMaterial({
    color: 0x16120c,
    map: shadowTex || null,
    transparent: true,
    opacity: shadowTex ? 0.42 : 0.16,
    depthWrite: false,
  });

  // Groups for clean structural inspection & disposal
  const postsGroup = new THREE.Group(); postsGroup.name = 'posts';
  const trunksGroup = new THREE.Group(); trunksGroup.name = 'trunks';
  const cordonsGroup = new THREE.Group(); cordonsGroup.name = 'cordons';
  const wiresGroup = new THREE.Group(); wiresGroup.name = 'wires';
  const shadowsGroup = new THREE.Group(); shadowsGroup.name = 'shadows';
  const depthGroup = new THREE.Group(); depthGroup.name = 'depthRows';
  scene.add(postsGroup, trunksGroup, cordonsGroup, wiresGroup, shadowsGroup, depthGroup);

  const r = rng(17);
  const shoots = [];
  const spursPos = [];
  const budAnchors = [];
  const fallenData = [];
  const rowShadowStrips = [];

  // Build Hero Row (z = 0)
  const heroXMin = -((VINES - 1) * SPACING) / 2 - 0.65; // -4.25
  const heroXMax = ((VINES - 1) * SPACING) / 2 + 0.65;  // +4.25

  // Line posts planted deep below groundY
  const postXs = [-3.0, -0.6, 1.8];
  for (const px of postXs) {
    const gy = groundY(px, 0, slopeDeg);
    const pGeo = new THREE.CylinderGeometry(0.036, 0.044, 1.94, 7);
    const pm = new THREE.Mesh(pGeo, postMat);
    pm.position.set(px, gy + 1.94 / 2 - 0.16, 0);
    postsGroup.add(pm);
    // Soft post ground shadow
    const sh = new THREE.Mesh(new THREE.PlaneGeometry(0.36, 0.72), shadowMat);
    sh.rotation.x = -Math.PI / 2;
    sh.position.set(px + 0.06, gy + 0.008, south ? 0.18 : -0.18);
    shadowsGroup.add(sh);
  }
  // End anchor posts with diagonal timber struts & guy wires
  for (const sign of [-1, 1]) {
    const ex = sign * 4.25;
    const gy = groundY(ex, 0, slopeDeg);
    const endP = new THREE.Mesh(new THREE.CylinderGeometry(0.048, 0.056, 2.02, 8), postMat);
    endP.position.set(ex, gy + 2.02 / 2 - 0.18, 0);
    endP.rotation.z = -sign * 0.13;
    postsGroup.add(endP);
    // Diagonal brace strut planted in soil
    const strutCurve = new THREE.CatmullRomCurve3([
      new THREE.Vector3(ex - sign * 0.72, groundY(ex - sign * 0.72, 0, slopeDeg) - 0.08, 0),
      new THREE.Vector3(ex - sign * 0.08, gy + 1.15, 0),
    ]);
    const strut = new THREE.Mesh(new THREE.TubeGeometry(strutCurve, 2, 0.026, 6, false), postMat);
    postsGroup.add(strut);
    // Anchor guy-wire pinned into ground
    const ax = ex + sign * 0.55;
    const guyPts = [new THREE.Vector3(ex + sign * 0.08, gy + 1.56, 0), new THREE.Vector3(ax, groundY(ax, 0, slopeDeg) - 0.04, 0)];
    wiresGroup.add(new THREE.Line(new THREE.BufferGeometry().setFromPoints(guyPts), wireMat));
  }

  // Trellis wires spanning end-to-end
  const wireHeights = [[CORDON_Y, 0], [1.08, -0.036], [1.08, 0.036], [1.44, -0.036], [1.44, 0.036], [1.72, 0]];
  for (const [wy, wz] of wireHeights) {
    const pts = [];
    for (let i = 0; i <= 10; i++) {
      const wx = mix(heroXMin, heroXMax, i / 10);
      pts.push(new THREE.Vector3(wx, groundY(wx, 0, slopeDeg) + wy, wz));
    }
    wiresGroup.add(new THREE.Line(new THREE.BufferGeometry().setFromPoints(pts), wireMat));
  }

  // Hero row soft canopy shadow decal
  const heroShadowGeo = new THREE.PlaneGeometry(heroXMax - heroXMin + 0.8, 1.4);
  heroShadowGeo.rotateX(-Math.PI / 2);
  const hsPos = heroShadowGeo.attributes.position;
  for (let i = 0; i < hsPos.count; i++) {
    const sx = hsPos.getX(i), sz = hsPos.getZ(i) + (south ? 0.34 : -0.34);
    hsPos.setZ(i, sz);
    hsPos.setY(i, groundY(sx, sz, slopeDeg) + 0.009);
  }
  const heroShadowMat = new THREE.MeshBasicMaterial({
    color: 0x15110b,
    map: shadowTex || null,
    transparent: true,
    opacity: 0.35,
    depthWrite: false,
  });
  const heroShadow = new THREE.Mesh(heroShadowGeo, heroShadowMat);
  shadowsGroup.add(heroShadow);
  rowShadowStrips.push(heroShadowMat);

  // Vines along the hero row: trunks planted into soil, bilateral cordons, pruned spurs, buds
  const spurCapGeo = new THREE.CylinderGeometry(0.007, 0.007, 0.005, 6);
  for (let v = 0; v < VINES; v++) {
    const vx = (v - (VINES - 1) / 2) * SPACING;
    const gy = groundY(vx, 0, slopeDeg);

    // Gnarled trunk planted at gy - 0.14 m up to fruiting wire
    const tCurve = new THREE.CatmullRomCurve3([
      new THREE.Vector3(vx, gy - 0.14, 0),
      new THREE.Vector3(vx + (r() - 0.5) * 0.04, gy + 0.12, (r() - 0.5) * 0.03), // graft union area
      new THREE.Vector3(vx + (r() - 0.5) * 0.06, gy + 0.44, (r() - 0.5) * 0.04),
      new THREE.Vector3(vx + (r() - 0.5) * 0.02, gy + CORDON_Y - 0.02, 0),
    ]);
    const trunk = new THREE.Mesh(taperedWoodTube(tCurve, 10, 7, 0.048, 0.025, 100 + v * 13), barkMat);
    trunksGroup.add(trunk);

    // Subtle graft-union collar near soil level
    const collar = new THREE.Mesh(new THREE.IcosahedronGeometry(0.045, 1), barkMat);
    collar.scale.set(1.12, 0.72, 1.08);
    collar.position.set(vx, gy + 0.11, 0);
    // Give vertex colors to match barkMat
    const cp = collar.geometry.attributes.position, cc = [];
    for (let i = 0; i < cp.count; i++) cc.push(0.36, 0.28, 0.2);
    collar.geometry.setAttribute('color', new THREE.Float32BufferAttribute(cc, 3));
    trunksGroup.add(collar);

    // Bilateral cordon arms along the fruiting wire
    for (const dir of [-1, 1]) {
      const armCurve = new THREE.CatmullRomCurve3([
        new THREE.Vector3(vx, gy + CORDON_Y - 0.01, 0),
        new THREE.Vector3(vx + dir * 0.26, gy + CORDON_Y + (r() - 0.5) * 0.025, (r() - 0.5) * 0.02),
        new THREE.Vector3(vx + dir * 0.53, gy + CORDON_Y + (r() - 0.5) * 0.03, (r() - 0.5) * 0.025),
      ]);
      const arm = new THREE.Mesh(taperedWoodTube(armCurve, 6, 6, 0.023, 0.014, 200 + v * 17 + dir), barkMat);
      cordonsGroup.add(arm);
    }

    // Pruned 2-bud woody spurs along cordon (always visible in winter dormancy!)
    for (let sIdx = 0; sIdx < SHOOTS_PER_VINE; sIdx++) {
      const sx = vx - 0.46 + (sIdx / (SHOOTS_PER_VINE - 1)) * 0.92;
      const sy = gy + CORDON_Y;
      const tiltX = (r() - 0.5) * 0.28;
      const tiltZ = (r() - 0.5) * 0.24;
      const spTop = new THREE.Vector3(sx + Math.sin(tiltX) * 0.085, sy + 0.082, Math.sin(tiltZ) * 0.085);
      const spCurve = new THREE.CatmullRomCurve3([
        new THREE.Vector3(sx, sy, 0),
        new THREE.Vector3(sx + tiltX * 0.04, sy + 0.045, tiltZ * 0.03),
        spTop,
      ]);
      const spur = new THREE.Mesh(taperedWoodTube(spCurve, 3, 5, 0.010, 0.007, 300 + v * 31 + sIdx, 0x6f5239, 0x4b3626), barkMat);
      cordonsGroup.add(spur);
      // Fresh pruning-cut face at top of spur
      const cap = new THREE.Mesh(spurCapGeo, cutWoodMat);
      cap.position.copy(spTop);
      cordonsGroup.add(cap);
      spursPos.push(spTop);

      // 2 compound winter buds per spur
      for (const frac of [0.46, 0.86]) {
        const bp = spCurve.getPointAt(frac);
        budAnchors.push({ pos: bp.clone().add(new THREE.Vector3((r() - 0.5) * 0.009, 0.005, (r() < 0.5 ? 1 : -1) * 0.009)), seed: r() * 1e7 });
      }

      // Shoot metadata (varied vigour, 3D lean/arch so canopy top is naturally irregular)
      const isFruiting = sIdx % 2 === 1;
      shoots.push({
        vine: v,
        isLateral: false,
        x: spTop.x,
        y: spTop.y,
        z: spTop.z,
        len: 0.82 + r() * 0.52, // natural irregular top height 1.68..2.22 m!
        leanX: (r() - 0.5) * 0.28,
        leanZ: (r() - 0.5) * 0.24,
        archSide: r() < 0.5 ? -1 : 1,
        archAmt: 0.22 + r() * 0.34,
        twist: r() * Math.PI * 2,
        fruit: isFruiting,
        seed: r() * 1e8,
      });
    }

    // Add 3 shorter lateral shoots per vine for fuller natural layered foliage
    for (let lIdx = 0; lIdx < LATERALS_PER_VINE; lIdx++) {
      const lx = vx - 0.34 + lIdx * 0.34 + (r() - 0.5) * 0.12;
      const ly = gy + CORDON_Y + 0.38 + r() * 0.35;
      shoots.push({
        vine: v,
        isLateral: true,
        x: lx,
        y: ly,
        z: (r() - 0.5) * 0.14,
        len: 0.38 + r() * 0.32,
        leanX: (r() - 0.5) * 0.5,
        leanZ: (r() < 0.5 ? -1 : 1) * (0.28 + r() * 0.28),
        archSide: r() < 0.5 ? -1 : 1,
        archAmt: 0.25 + r() * 0.3,
        twist: r() * Math.PI * 2,
        fruit: false,
        seed: r() * 1e8,
      });
    }
  }

  // Fallen autumn leaf positions resting cleanly on the ground strip
  for (let i = 0; i < FALLEN_LEAVES; i++) {
    const fx = (r() - 0.5) * 9.5;
    const fz = (r() - 0.5) * 2.4;
    fallenData.push({
      x: fx,
      y: groundY(fx, fz, slopeDeg) + 0.014 + r() * 0.008,
      z: fz,
      yaw: r() * Math.PI * 2,
      scale: 0.14 + r() * 0.09,
      thresh: r(),
      seed: r() * 1e8,
    });
  }

  // Instanced meshes for hero row botanical elements
  const segGeo = new THREE.CylinderGeometry(1, 1.12, 1, 4, 1, true);
  segGeo.translate(0, 0.5, 0);
  const segMesh = new THREE.InstancedMesh(segGeo, new THREE.MeshStandardMaterial({ roughness: 0.82 }), shoots.length * NODES);
  segMesh.name = 'shoots';

  const budGeo = new THREE.SphereGeometry(1, 5, 3);
  const budMesh = new THREE.InstancedMesh(budGeo, new THREE.MeshStandardMaterial({ roughness: 0.85 }), budAnchors.length);
  budMesh.name = 'buds';

  const leafGeo = buildGrapeLeaf3D();
  const leafMat = new THREE.MeshStandardMaterial({ vertexColors: true, side: THREE.DoubleSide, roughness: 0.68, metalness: 0.0 });
  const leafMesh = new THREE.InstancedMesh(leafGeo, leafMat, shoots.length * NODES * 2);
  leafMesh.name = 'leaves';

  const fallenMesh = new THREE.InstancedMesh(leafGeo, leafMat, FALLEN_LEAVES);
  fallenMesh.name = 'fallenLeaves';

  const tendrilGeo = buildTendrilGeometry();
  const maxTendrils = shoots.filter(s => !s.isLateral).length;
  const tendrilMesh = new THREE.InstancedMesh(tendrilGeo, new THREE.MeshStandardMaterial({ roughness: 0.8 }), maxTendrils);
  tendrilMesh.name = 'tendrils';

  const fruitingShoots = shoots.filter(s => s.fruit);
  const numClusters = fruitingShoots.length * 2;
  const pedGeo = new THREE.CylinderGeometry(0.0024, 0.0038, 0.11, 4);
  pedGeo.translate(0, -0.055, 0);
  const pedMesh = new THREE.InstancedMesh(pedGeo, new THREE.MeshStandardMaterial({ roughness: 0.8 }), numClusters);
  pedMesh.name = 'peduncles';

  const floretGeo = new THREE.SphereGeometry(1, 4, 2);
  const floretMesh = new THREE.InstancedMesh(floretGeo, new THREE.MeshStandardMaterial({ roughness: 0.72 }), numClusters * FLORETS_PER_PANICLE);
  floretMesh.name = 'florets';

  const berryGeo = new THREE.SphereGeometry(1, 5, 3);
  const berryMesh = new THREE.InstancedMesh(berryGeo, new THREE.MeshStandardMaterial({ roughness: 0.42, metalness: 0.02 }), numClusters * BERRIES_PER_BUNCH);
  berryMesh.name = 'berries';

  for (const m of [segMesh, budMesh, leafMesh, fallenMesh, tendrilMesh, pedMesh, floretMesh, berryMesh]) {
    m.instanceMatrix.setUsage(THREE.DynamicDrawUsage);
    m.frustumCulled = false;
    m.setColorAt(0, PALETTE.shootGreen);
    m.setMatrixAt(0, HIDE);
    scene.add(m);
  }

  // Packed shouldered-conical grape cluster layout (tight packing -> real bunch, never bead string!)
  const br = rng(123);
  const berryShape = [];
  for (let i = 0; i < BERRIES_PER_BUNCH; i++) {
    const t = i / (BERRIES_PER_BUNCH - 1); // 0 = top shoulder, 1 = bottom tip
    const shoulder = Math.sin(Math.pow(t, 0.62) * Math.PI);
    const radial = (0.036 * shoulder * (1 - t * 0.45) + 0.005) * (0.65 + 0.45 * br());
    const ang = i * 2.39996 + (br() - 0.5) * 0.35; // golden-angle phyllotaxis packing
    const y = -0.022 - t * 0.145;
    berryShape.push({
      x: Math.cos(ang) * radial,
      y,
      z: Math.sin(ang) * radial,
      phase: br(), // individual berry colour-change order during véraison
    });
  }
  const floretShape = berryShape.slice(0, FLORETS_PER_PANICLE).map(b => ({
    x: b.x * 1.18,
    y: b.y * 0.72 + 0.01,
    z: b.z * 1.18,
  }));

  // Build Depth Rows fading behind (z = -2.2, -4.4, -6.6, -8.8 m)
  const depthPostMatrices = [];
  const depthWoodMatrices = [];
  const depthCanopyAnchors = [];
  const dr = rng(777);
  for (let row = 1; row <= DEPTH_ROWS; row++) {
    const rz = -row * ROW_GAP;
    const xStart = -6.5 - row * 1.8;
    const xEnd = 6.5 + row * 1.8;
    const step = 2.4;
    for (let x = xStart; x <= xEnd; x += step) {
      const gy = groundY(x, rz, slopeDeg);
      // Planted post
      M4.compose(P.set(x, gy + 0.78, rz), Q.identity(), S.set(0.036, 1.84, 0.036));
      depthPostMatrices.push(M4.clone());
      // Trunks & cordon segment between posts
      if (x + step <= xEnd) {
        for (const ox of [0.6, 1.8]) {
          const tx = x + ox;
          const tgy = groundY(tx, rz, slopeDeg);
          M4.compose(P.set(tx, tgy + 0.33, rz), Q.identity(), S.set(0.028, 0.90, 0.028));
          depthWoodMatrices.push(M4.clone());
          M4.compose(P.set(tx, tgy + CORDON_Y, rz), Q.setFromEuler(E.set(0, 0, Math.PI / 2)), S.set(0.018, 1.08, 0.018));
          depthWoodMatrices.push(M4.clone());
          depthCanopyAnchors.push({ x: tx, y: tgy + 1.24, z: rz, seed: dr() * 1e7, scale: 0.42 + dr() * 0.22 });
        }
      }
    }
    // Depth row wire
    const wPts = [new THREE.Vector3(xStart, groundY(xStart, rz, slopeDeg) + CORDON_Y, rz), new THREE.Vector3(xEnd, groundY(xEnd, rz, slopeDeg) + CORDON_Y, rz)];
    depthGroup.add(new THREE.Line(new THREE.BufferGeometry().setFromPoints(wPts), wireMat));
  }
  const dPostMesh = new THREE.InstancedMesh(new THREE.CylinderGeometry(1, 1.12, 1, 6), postMat, depthPostMatrices.length);
  depthPostMatrices.forEach((m, i) => dPostMesh.setMatrixAt(i, m));
  dPostMesh.instanceMatrix.needsUpdate = true;
  depthGroup.add(dPostMesh);

  const dWoodMesh = new THREE.InstancedMesh(new THREE.CylinderGeometry(0.9, 1.1, 1, 5), new THREE.MeshStandardMaterial({ color: 0x564231, roughness: 0.96 }), depthWoodMatrices.length);
  depthWoodMatrices.forEach((m, i) => dWoodMesh.setMatrixAt(i, m));
  dWoodMesh.instanceMatrix.needsUpdate = true;
  depthGroup.add(dWoodMesh);

  const dCanopyMesh = new THREE.InstancedMesh(buildCanopyPuffGeometry(), new THREE.MeshStandardMaterial({ roughness: 0.86 }), depthCanopyAnchors.length * 2);
  dCanopyMesh.instanceMatrix.setUsage(THREE.DynamicDrawUsage);
  dCanopyMesh.frustumCulled = false;
  dCanopyMesh.setColorAt(0, PALETTE.leafMid);
  dCanopyMesh.name = 'depthCanopy';
  depthGroup.add(dCanopyMesh);

  // Counters for headless verification gates
  const stats = { activeShoots: 0, activeLeaves: 0, activeFallen: 0, activeTendrils: 0, activeFlorets: 0, activeBerries: 0 };

  /** Pose every seasonal mesh for vine state `st` and cultivar skin colour (`'noir'|'blanc'|'gris'`). */
  function update(st, colour = 'noir') {
    if (!st) return stats;
    let si = 0, li = 0, ti = 0, pi = 0, fi = 0, bi = 0;

    // Seasonal sky, ground & sun elevation (balanced exposure, never washed out)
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

    // Subtle seasonal hillside & soil tint
    const hCol = st.pruned ? PALETTE.hillWinter : (st.autumn > 0.25 ? PALETTE.hillAutumn : (st.shootGrow > 0.5 ? PALETTE.hillSummer : PALETTE.hillSpring));
    hillMat.color.copy(hCol);
    if (!groundTex) {
      fgMat.color.copy(st.pruned ? PALETTE.soilWinter : (st.autumn > 0.25 ? PALETTE.soilAutumn : PALETTE.soilSummer));
    }
    for (const sm of rowShadowStrips) sm.opacity = (shadowTex ? 0.52 : 0.2) * st.canopyShadow;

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
    budMesh.instanceMatrix.needsUpdate = true;
    if (budMesh.instanceColor) budMesh.instanceColor.needsUpdate = true;

    // 2. Shoots, layered 3D leaves, tendrils, peduncles, floral panicles & packed grape bunches
    const isNoir = colour === 'noir';
    const isGris = colour === 'gris';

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
        const thick = (sh.isLateral ? 0.0038 : 0.0062) * (1 - f * 0.48);
        Q.setFromUnitVectors(Y_AXIS, dir);
        M4.compose(pos, Q, S.set(thick, segLen * have, thick));
        segMesh.setMatrixAt(si, M4);

        // Shoot colour: green -> brown lignified cane from base upward
        const lignify = clamp(st.wood * 1.4 - f * 0.55);
        C.copy(k >= activeNodes - 2 && st.wood < 0.5 ? PALETTE.shootTip : PALETTE.shootGreen).lerp(PALETTE.caneBrown, lignify);
        segMesh.setColorAt(si++, C);
        nodes.push({ p: pos.clone(), dir, age: clamp((effLen / segLen - k) / 1.4) });
        pos = pos.clone().addScaledVector(dir, segLen * have);
      }

      // 3D curved palmate grape leaves along shoot nodes
      for (let k = 0; k < NODES; k++) {
        const nd = nodes[k];
        for (let j = 0; j < 2; j++) {
          const dropThresh = 0.06 + 0.88 * sr();
          const fallen = st.leafFall >= 0.99 || st.leafFall > dropThresh;
          if (!nd || fallen || (j === 1 && (k < 2 || nd.age < 0.65 || sh.isLateral))) {
            leafMesh.setMatrixAt(li++, HIDE);
            continue;
          }
          const mature = smooth(0, 1, nd.age) * (k < 1 ? 0.65 : 1) * (k >= NODES - 2 ? 0.6 : 1);
          const sz = (j === 1 ? 0.165 : 0.225) * (0.38 + 0.62 * mature) * (sh.isLateral ? 0.8 : 1);
          const side = (k + j) % 2 === 0 ? 1 : -1;
          const outZ = (rDir(sr) * (0.04 + 0.055 * j));
          // Natural angled phyllotaxis facing out and slightly up toward sun
          const pitch = -0.35 + sr() * 0.9 + st.autumn * 0.35;
          const yaw = side * (0.65 + sr() * 1.1) + (outZ > 0 ? 0 : Math.PI * 0.65);
          const roll = (sr() - 0.5) * 0.55;
          E.set(pitch, yaw, roll, 'YXZ');
          Q.setFromEuler(E);
          P.copy(nd.p).add(S.set(side * 0.024, 0.01 + sr() * 0.02, outZ));
          M4.compose(P, Q, S.set(sz, sz, sz));
          leafMesh.setMatrixAt(li, M4);

          // Rich layered foliage colours with subtle per-leaf variation
          C.copy(PALETTE.leafYoung).lerp(sr() < 0.45 ? PALETTE.leafDeep : PALETTE.leafMid, clamp(mature * 1.05));
          if (k >= activeNodes - 2 && st.wood < 0.4) C.lerp(PALETTE.leafBronze, 0.25);
          C.multiplyScalar(0.84 + sr() * 0.32);
          if (st.autumn > 0) {
            const aPick = sr();
            C2.copy(aPick < 0.38 && isNoir ? PALETTE.autumnRusset : (aPick < 0.65 ? PALETTE.autumnGold : PALETTE.autumnAmber));
            C.lerp(C2, clamp(st.autumn * (0.72 + sr() * 0.45)));
          }
          leafMesh.setColorAt(li++, C);
        }
      }

      // Helical curling tendril on primary shoots (upper node)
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

      // Clusters: peduncle, floral panicles (BBCH 53-69), OR packed berries (BBCH 71-89).
      // ZERO berries during flowering; ZERO berries on/after harvest!
      if (sh.fruit) {
        for (const k of [2, 3]) {
          const nd = nodes[k];
          const showPed = nd && (st.hasFlowers || st.hasBerries);
          if (showPed) {
            const sideZ = k === 2 ? 0.085 : -0.075;
            const cAnchor = new THREE.Vector3(nd.p.x + (k === 2 ? -0.032 : 0.032), nd.p.y - 0.015, nd.p.z + sideZ);
            M4.compose(cAnchor, Q.identity(), S.set(1, 0.75 + 0.35 * Math.max(st.inflorescence, st.berrySize), 1));
            pedMesh.setMatrixAt(pi, M4);
            C.copy(PALETTE.shootGreen).lerp(PALETTE.caneBrown, st.wood * 0.8);
            pedMesh.setColorAt(pi++, C);

            // Floral panicle florets (strictly flowering / inflorescence emergence)
            for (let f = 0; f < FLORETS_PER_PANICLE; f++) {
              if (!st.hasFlowers) {
                floretMesh.setMatrixAt(fi++, HIDE);
                continue;
              }
              const fp = floretShape[f];
              const fRad = 0.0022 + 0.0018 * st.bloom;
              const fScale = 0.55 + 0.45 * st.inflorescence;
              P.set(cAnchor.x + fp.x * fScale, cAnchor.y + fp.y * fScale, cAnchor.z + fp.z * fScale);
              M4.compose(P, Q.identity(), S.set(fRad, fRad, fRad));
              floretMesh.setMatrixAt(fi, M4);
              C.copy(PALETTE.floretClosed).lerp(PALETTE.floretOpen, st.bloom * (0.75 + 0.25 * ((f * 13) % 7) / 6));
              floretMesh.setColorAt(fi++, C);
            }

            // Packed grape berries (strictly fruit set -> harvest, never flowering, never post-harvest!)
            for (let b = 0; b < BERRIES_PER_BUNCH; b++) {
              if (!st.hasBerries) {
                berryMesh.setMatrixAt(bi++, HIDE);
                continue;
              }
              const bp = berryShape[b];
              const bScale = 0.56 + 0.44 * st.berrySize;
              const bRad = 0.0048 + 0.0080 * st.berrySize; // plump touching berries in tight shouldered bunch
              P.set(cAnchor.x + bp.x * bScale, cAnchor.y + bp.y * bScale, cAnchor.z + bp.z * bScale);
              M4.compose(P, Q.identity(), S.set(bRad, bRad * 1.12, bRad));
              berryMesh.setMatrixAt(bi, M4);

              // Accurate per-berry colour change mosaic at véraison (verProgress = 0.50 on véraison day!)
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
      C.copy(isNoir && fr() < 0.35 ? PALETTE.autumnRusset : (fr() < 0.55 ? PALETTE.autumnAmber : PALETTE.autumnGold)).multiplyScalar(0.82 + fr() * 0.22);
      fallenMesh.setColorAt(i, C);
    }

    // 4. Depth rows seasonal canopy puffs
    let dci = 0;
    const depthShow = !st.pruned && st.shootGrow > 0.12 && st.leafFall < 0.96;
    const depthDensity = depthShow ? clamp(st.shootGrow) * (1 - st.leafFall * 0.72) : 0;
    for (let i = 0; i < depthCanopyAnchors.length; i++) {
      const dc = depthCanopyAnchors[i];
      for (let j = 0; j < 2; j++) {
        if (!depthShow || (j === 1 && st.leafFall > 0.55)) {
          dCanopyMesh.setMatrixAt(dci++, HIDE);
          continue;
        }
        const dr2 = rng(dc.seed + j * 97);
        const sx = dc.scale * (0.95 + 0.3 * depthDensity);
        const sy = dc.scale * (0.72 + 0.42 * depthDensity);
        const sz = 0.28 + 0.16 * depthDensity;
        M4.compose(P.set(dc.x + (j ? 0.26 : -0.22), dc.y + (j ? 0.08 : -0.05) + (dr2() - 0.5) * 0.12, dc.z + (dr2() - 0.5) * 0.08), Q.identity(), S.set(sx, sy, sz));
        dCanopyMesh.setMatrixAt(dci, M4);
        C.copy(PALETTE.leafMid).multiplyScalar(0.86 + dr2() * 0.28);
        if (st.autumn > 0) {
          C2.copy(isNoir && dr2() < 0.32 ? PALETTE.autumnRusset : PALETTE.autumnGold);
          C.lerp(C2, clamp(st.autumn * 0.95));
        }
        dCanopyMesh.setColorAt(dci++, C);
      }
    }

    for (const m of [segMesh, leafMesh, fallenMesh, tendrilMesh, pedMesh, floretMesh, berryMesh, dCanopyMesh]) {
      m.instanceMatrix.needsUpdate = true;
      if (m.instanceColor) m.instanceColor.needsUpdate = true;
    }

    // Count active instances for automated gate assertions
    stats.activeShoots = countVisible(segMesh);
    stats.activeLeaves = countVisible(leafMesh);
    stats.activeFallen = fCount;
    stats.activeTendrils = countVisible(tendrilMesh);
    stats.activeFlorets = countVisible(floretMesh);
    stats.activeBerries = countVisible(berryMesh);
    return stats;
  }

  function dispose() {
    scene.traverse(obj => {
      if (obj.geometry) obj.geometry.dispose();
      if (obj.material) {
        if (Array.isArray(obj.material)) obj.material.forEach(mt => { mt.map?.dispose?.(); mt.dispose?.(); });
        else { obj.material.map?.dispose?.(); obj.material.dispose?.(); }
      }
    });
  }

  return { scene, update, dispose, stats, groundY: (x, z) => groundY(x, z, slopeDeg) };
}

function rDir(r) { return r() < 0.5 ? -1 : 1; }

function countVisible(instMesh) {
  const arr = instMesh.instanceMatrix.array;
  let n = 0;
  for (let i = 0; i < instMesh.count; i++) {
    const o = i * 16;
    if (Math.abs(arr[o]) + Math.abs(arr[o + 5]) + Math.abs(arr[o + 10]) > 1e-6) n++;
  }
  return n;
}
