// The slope layer stays readable on dark land, and the terrain shader is whole.
// 1. every slope colour, lit as the app lights it (dark and light theme, in sun and in full shade), stays well above black
//    and apart from its neighbour; 2. the ground photo cannot pull it down; 3. the patched shader carries every uniform.
// `node tests/slope_gate.mjs --dump <dir>` also writes the assembled shader, for glslangValidator.
import fs from 'fs';
import path from 'path';
import { fileURLToPath } from 'url';
import { register } from 'module';
const ROOT = path.join(path.dirname(fileURLToPath(import.meta.url)), '..');
globalThis.document ||= { createElement: () => ({ style: {}, addEventListener() {}, getContext: () => null }), createElementNS: () => ({ style: {}, addEventListener() {} }) };
globalThis.self ||= globalThis; globalThis.window ||= globalThis;
const THREE_URL = new URL('../vendor/three/three.app.min.js', import.meta.url).href;
register('data:text/javascript,' + encodeURIComponent(`export async function resolve(s, c, n) { return s === 'three' ? { url: ${JSON.stringify(THREE_URL)}, shortCircuit: true } : n(s, c); }`));
const THREE = await import(THREE_URL);
const { SLOPE_STOPS, slopeLift, TerrainTile } = await import(`${ROOT}/app/terrain.js`);
const FX = await import(`${ROOT}/app/fx.js`);
const bad = [], ok = (c, m) => { if (!c) bad.push(m); };

const lin = c => { c /= 255; return c <= 0.04045 ? c / 12.92 : ((c + 0.055) / 1.055) ** 2.4; };
const lum = c => 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2];
const hex = h => { const c = new THREE.Color(h); return [c.r, c.g, c.b]; };
function aces(c, exp) {
  const m = (M, v) => M.map(r => r[0] * v[0] + r[1] * v[1] + r[2] * v[2]);
  let v = m([[0.59719, 0.35458, 0.04823], [0.076, 0.90834, 0.01566], [0.0284, 0.13383, 0.83777]], c.map(x => x * exp / 0.6));
  v = v.map(x => (x * (x + 0.0245786) - 0.000090537) / (x * (0.983729 * x + 0.432951) + 0.238081));
  return m([[1.60475, -0.53108, -0.07367], [-0.10208, 1.10813, -0.00605], [-0.00327, -0.07276, 1.07602]], v).map(x => Math.min(1, Math.max(0, x)));
}
/** What the eye gets from one texture colour: nl is how squarely the ground faces the sun, sh the baked shadow. */
function lit(rgb, dark, nl, sh, lift) {
  const p = FX.palette(dark), sun = hex(p.sun), sky = hex(p.sky), alb = rgb.map(lin);
  const s = sh + (Math.max(sh, 0.7) - sh) * lift, n = nl * (1 - 0.5 * lift) + 0.36 * lift;
  return aces(alb.map((a, k) => a * (sun[k] * p.sunI * n * s + sky[k] * p.hemiI * 0.9) / Math.PI), p.exp);
}
const contrast = (a, b) => (Math.max(a, b) + 0.05) / (Math.min(a, b) + 0.05);
const dist = (a, b) => Math.hypot(...a.map((v, k) => (v ** (1 / 2.2) - b[k] ** (1 / 2.2)) * 255));

// the real compose(), on one-pixel land: black lava, dark forest, pale limestone
function composed(deg, ground, inside, layers) {
  const px = new Uint8ClampedArray([...ground, 255]);
  const ctx = { drawImage() {}, getImageData: () => ({ data: px }), putImageData() {} };
  const t = Object.assign(new TerrainTile(), { img: { naturalWidth: 1, naturalHeight: 1 }, W: 1, H: 1, slope: new Float32Array([deg]), aspect: new Uint8Array([4]),
    canvas: { getContext: () => ctx }, colorTex: {}, _mask: new Uint8ClampedArray([inside ? 255 : 0, 0, 0, 0].map((v, i) => i ? 0 : v)) });
  t.compose(layers); return [px[0], px[1], px[2]];
}
const L = { slope: true }, lift = slopeLift(L);
ok(lift > 0 && slopeLift({}) === 0 && slopeLift({ slope: true, natural: true }) === 0, 'only the slope layer is lifted out of shade');
const rows = [];
for (const dark of [true, false]) for (const [land, g] of [['lava', [12, 12, 14]], ['forest', [24, 40, 22]], ['limestone', [205, 200, 190]]]) {
  const sunny = SLOPE_STOPS.map(([d]) => lit(composed(d, g, true, L), dark, 0.6, 1, lift));
  const shade = SLOPE_STOPS.map(([d]) => lit(composed(d, g, true, L), dark, 0.1, 0.12, lift));
  SLOPE_STOPS.forEach(([d], i) => {
    ok(contrast(lum(sunny[i]), 0) >= 3, `${land}, ${dark ? 'dark' : 'light'}: ${d}° in sun is only ${contrast(lum(sunny[i]), 0).toFixed(1)}:1 above black`);
    ok(contrast(lum(shade[i]), 0) >= 1.7, `${land}, ${dark ? 'dark' : 'light'}: ${d}° in full shade is only ${contrast(lum(shade[i]), 0).toFixed(1)}:1 above black`);
    if (i) ok(dist(sunny[i], sunny[i - 1]) >= 30, `${land}, ${dark ? 'dark' : 'light'}: ${d}° looks like ${SLOPE_STOPS[i - 1][0]}°`);
  });
  rows.push([land, dark ? 'dark' : 'light', 'least in sun', Math.min(...sunny.map(c => contrast(lum(c), 0))).toFixed(1), 'in shade', Math.min(...shade.map(c => contrast(lum(c), 0))).toFixed(1)].join(' '));
}
// the area still stands out from its surroundings
for (const [d] of SLOPE_STOPS) { const a = lum(composed(d, [24, 40, 22], true, L).map(lin)), b = lum(composed(d, [24, 40, 22], false, L).map(lin)); ok(a > b * 1.25, `${d}°: the area does not stand out from the land around it`); }

// the shader: assembled from the real three.js source by the real patch
const mat = new THREE.MeshStandardMaterial({ roughness: 1 });
FX.patchTerrain(mat, {}, 1, [0, 100]);
const std = THREE.ShaderLib.standard, sh = { uniforms: {}, vertexShader: std.vertexShader, fragmentShader: std.fragmentShader };
mat.onBeforeCompile(sh);
for (const u of ['uShadow', 'uUseShadow', 'uContour', 'uStep', 'uLift']) ok(sh.uniforms[u] && new RegExp(`uniform [^;]*\\b${u}\\b`).test(sh.fragmentShader), `shader uniform ${u} is not declared or not set`);
ok(/varying float vH;/.test(sh.vertexShader) && /vH = transformed\.z;/.test(sh.vertexShader) && /if \(uContour > \.5\)/.test(sh.fragmentShader) && /directDiffuse \*= shd/.test(sh.fragmentShader), 'a shader patch point is gone from three.js');
const di = process.argv.indexOf('--dump');
if (di > 0) fs.writeFileSync(path.join(process.argv[di + 1], 'terrain.json'), JSON.stringify(sh));

if (bad.length) { console.error(bad.join('\n')); process.exit(1); }
console.log('ok slope layer:', rows.join('; '));
