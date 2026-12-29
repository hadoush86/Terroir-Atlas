// Terroir Atlas: the look of the 3D terrain (v9.9, 13 Dec 2026). Everything here is drawn once per region and is static,
// so the map still renders only when something moves (no battery cost while it sits still on a phone).
//  - region borders: thick screen-space lines draped on the terrain (dark casing, gold core, soft glow), crisp at any zoom
//  - sky dome, distance haze and a floor, so the terrain stands in a landscape instead of floating on a flat colour
//  - a diorama base: soil-coloured side walls under the terrain block
//  - low golden-hour sun with real cast shadows from the terrain, baked once per region on the CPU (no shadow-map pass)
//  - contour lines (optional layer), drawn in the terrain shader
//  - the terrain rises out of the ground when a region opens (off with reduced motion)
// Ideas taken from Holo Atlas (owner's other app): sky gradient + sun direction, contour lines with fwidth(), adaptive
// resolution. Left out on purpose: bloom and shadow maps (extra full-screen passes, too costly at iPhone pixel density).
import * as THREE from 'three';
import { LineSegments2 } from '../vendor/three/lines/LineSegments2.js';
import { LineSegmentsGeometry } from '../vendor/three/lines/LineSegmentsGeometry.js';
import { LineMaterial } from '../vendor/three/lines/LineMaterial.js';
import { makeUTM } from './util.js';

const lineMats = new Set();
const anims = new Set();
let resW = 1, resH = 1;

export function setResolution(w, h) { resW = w; resH = h; for (const m of lineMats) m.resolution.set(w, h); }
/** Step running effect animations; true while any is running (the render loop then draws a frame). */
export function tick(t) { for (const a of anims) if (a(t)) anims.delete(a); return anims.size > 0; }
export function reset() { for (const m of lineMats) m.dispose(); lineMats.clear(); anims.clear(); }

/** Sun for a region: low, warm, from the equator side and the west (late afternoon). Direction points towards the sun. */
export function sunDir(south) { return new THREE.Vector3(-0.72, 0.6, south ? 0.69 : -0.69).normalize(); }

/** Scene palette per appearance. Dark keeps the cellar mood (dusk); light is a pale morning haze. */
export function palette(dark) {
  return dark
    ? { zenith: 0x0a0d16, horizon: 0x5b4a44, glow: 0xc99567, floor: 0x16131a, sun: 0xffd9a8, sunI: 2.6, sky: 0x9fb4d8, gnd: 0x3b2e24, hemiI: 0.85, exp: 1.22 }
    : { zenith: 0x9cbbe0, horizon: 0xeee4d6, glow: 0xf6d7ae, floor: 0xd6cbbb, sun: 0xffe6c2, sunI: 2.7, sky: 0xc6daf2, gnd: 0x6b5a46, hemiI: 1.1, exp: 1.3 };
}

// ---------------------------------------------------------------- borders
/** Lon/lat GeoJSON -> draped segment list [x,y,z, x,y,z, ...] in scene units, simplified to about one grid cell
 *  and densified so long edges follow the ground instead of cutting through hills. Tiny rings (single vineyard parcels
 *  smaller than ~3 cells) are dropped: at this scale they read as noise, and the gold fill already shows them. */
function drape(tile, geom, lift) {
  const utm = makeUTM(tile.meta.crs), res = tile.meta.grid.res_m, tol = res * 1.2, minExt = res * 3;
  const polys = geom.type === 'Polygon' ? [geom.coordinates] : geom.coordinates, out = [];
  for (const p of polys) for (const ring of p) {
    const pts = ring.map(q => utm(q[0], q[1]));
    let x0 = Infinity, y0 = Infinity, x1 = -Infinity, y1 = -Infinity;
    for (const [e, n] of pts) { if (e < x0) x0 = e; if (e > x1) x1 = e; if (n < y0) y0 = n; if (n > y1) y1 = n; }
    if (Math.max(x1 - x0, y1 - y0) < minExt) continue;
    const keep = [pts[0]];
    for (let i = 1; i < pts.length; i++) { const l = keep[keep.length - 1]; if (Math.hypot(pts[i][0] - l[0], pts[i][1] - l[1]) >= tol || i === pts.length - 1) keep.push(pts[i]); }
    let prev = null;
    for (let i = 0; i < keep.length; i++) {
      const [e, n] = keep[i];
      if (prev) {
        const steps = Math.max(1, Math.ceil(Math.hypot(e - prev[0], n - prev[1]) / (res * 1.5)));
        let a = tile.toScene(prev[0], prev[1], lift);
        for (let s = 1; s <= steps; s++) {
          const b = tile.toScene(prev[0] + (e - prev[0]) * s / steps, prev[1] + (n - prev[1]) * s / steps, lift);
          out.push(a.x, a.y, a.z, b.x, b.y, b.z); a = b;
        }
      }
      prev = [e, n];
    }
  }
  return out;
}

function lineLayer(pos, color, width, opacity, order) {
  const g = new LineSegmentsGeometry(); g.setPositions(pos);
  const m = new LineMaterial({ color, linewidth: width, transparent: true, opacity, depthWrite: false });
  m.polygonOffset = true; m.polygonOffsetFactor = -2; m.polygonOffsetUnits = -6;
  m.resolution.set(resW, resH); m.userData.base = opacity; lineMats.add(m);
  const l = new LineSegments2(g, m); l.renderOrder = order; l.frustumCulled = false;
  return l;
}

// ---- generalised outline for fragmented boundaries (parcel-level areas such as Bordeaux: thousands of vineyard blocks)
/** Rasterise lon/lat polygons to an N-pixel mask over the tile. */
function rasterise(tile, geom, cw, ch) {
  const c = Object.assign(document.createElement('canvas'), { width: cw, height: ch });
  const g = c.getContext('2d', { willReadFrequently: true });
  const utm = makeUTM(tile.meta.crs), [x0, y0, x1, y1] = tile.meta.bounds_utm;
  g.fillStyle = '#fff'; g.beginPath();
  const polys = geom.type === 'Polygon' ? [geom.coordinates] : geom.coordinates;
  for (const p of polys) for (const ring of p) ring.forEach((pt, i) => {
    const [E, N] = utm(pt[0], pt[1]); const px = (E - x0) / (x1 - x0) * cw, py = (y1 - N) / (y1 - y0) * ch;
    i ? g.lineTo(px, py) : g.moveTo(px, py);
  });
  g.fill('evenodd');
  const d = g.getImageData(0, 0, cw, ch).data, m = new Float32Array(cw * ch);
  for (let i = 0; i < m.length; i++) m[i] = d[i * 4] / 255;
  return m;
}
/** Separable running max (grow) or min (shrink) over a square window of radius r. */
function morph(a, w, h, r, grow) {
  const t = new Float32Array(a.length), o = new Float32Array(a.length), f = grow ? Math.max : Math.min;
  for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) { let v = a[y * w + x]; for (let k = -r; k <= r; k++) { const xx = x + k; if (xx >= 0 && xx < w) v = f(v, a[y * w + xx]); } t[y * w + x] = v; }
  for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) { let v = t[y * w + x]; for (let k = -r; k <= r; k++) { const yy = y + k; if (yy >= 0 && yy < h) v = f(v, t[yy * w + x]); } o[y * w + x] = v; }
  return o;
}
function blur(a, w, h, r) {
  const t = new Float32Array(a.length), o = new Float32Array(a.length), n = 2 * r + 1;
  for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) { let s = 0; for (let k = -r; k <= r; k++) s += a[y * w + Math.min(w - 1, Math.max(0, x + k))]; t[y * w + x] = s / n; }
  for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) { let s = 0; for (let k = -r; k <= r; k++) s += t[Math.min(h - 1, Math.max(0, y + k)) * w + x]; o[y * w + x] = s / n; }
  return o;
}
/** Drop filled islands smaller than minPx (after closing, these are lone parcels far from the main area). */
function dropSpecks(a, w, h, minPx) {
  const lab = new Int32Array(a.length), stack = [];
  for (let i = 0; i < a.length; i++) {
    if (a[i] < 0.5 || lab[i]) continue;
    const comp = []; stack.push(i); lab[i] = 1;
    while (stack.length) { const j = stack.pop(); comp.push(j); const x = j % w, y = (j / w) | 0;
      for (const [dx, dy] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) { const xx = x + dx, yy = y + dy; if (xx < 0 || yy < 0 || xx >= w || yy >= h) continue;
        const k = yy * w + xx; if (!lab[k] && a[k] >= 0.5) { lab[k] = 1; stack.push(k); } } }
    if (comp.length < minPx) for (const j of comp) a[j] = 0;
  }
}
/** Marching squares at iso 0.5 -> segment list in pixel coordinates (interpolated, so the line is smooth). */
function contour(a, w, h) {
  const seg = [], iso = 0.5;
  const ip = (x0, y0, v0, x1, y1, v1) => { const t = (iso - v0) / (v1 - v0); return [x0 + (x1 - x0) * t, y0 + (y1 - y0) * t]; };
  for (let y = 0; y < h - 1; y++) for (let x = 0; x < w - 1; x++) {
    const a0 = a[y * w + x], a1 = a[y * w + x + 1], a2 = a[(y + 1) * w + x + 1], a3 = a[(y + 1) * w + x];
    const c = (a0 > iso) | ((a1 > iso) << 1) | ((a2 > iso) << 2) | ((a3 > iso) << 3);
    if (c === 0 || c === 15) continue;
    const T = () => ip(x, y, a0, x + 1, y, a1), R = () => ip(x + 1, y, a1, x + 1, y + 1, a2), B = () => ip(x, y + 1, a3, x + 1, y + 1, a2), L = () => ip(x, y, a0, x, y + 1, a3);
    const add = (p, q) => seg.push(p, q);
    switch (c) {
      case 1: case 14: add(L(), T()); break; case 2: case 13: add(T(), R()); break; case 3: case 12: add(L(), R()); break;
      case 4: case 11: add(R(), B()); break; case 6: case 9: add(T(), B()); break; case 7: case 8: add(L(), B()); break;
      case 5: add(L(), T()); add(R(), B()); break; case 10: add(T(), R()); add(L(), B()); break;
    }
  }
  return seg;
}
/** A clean envelope around a fragmented area: rasterise, close the gaps between parcels, drop lone specks, smooth, trace. */
function envelope(tile, geom, lift) {
  const [x0, y0, x1, y1] = tile.meta.bounds_utm, N = 640, asp = (x1 - x0) / (y1 - y0);
  const w = asp >= 1 ? N : Math.round(N * asp), h = asp >= 1 ? Math.round(N / asp) : N, r = Math.max(2, Math.round(N * 0.008));
  let m = rasterise(tile, geom, w, h);
  m = morph(morph(m, w, h, r, true), w, h, r, false);
  dropSpecks(m, w, h, (r * 2) * (r * 2) * 3);
  m = blur(m, w, h, 2);
  const seg = contour(m, w, h), out = [];
  for (const [px, py] of seg) {
    const v = tile.toScene(x0 + px / w * (x1 - x0), y1 - py / h * (y1 - y0), lift);
    out.push(v.x, v.y, v.z);
  }
  return out;
}
const fragmented = geom => { const polys = geom.type === 'Polygon' ? [geom.coordinates] : geom.coordinates;
  let rings = 0, pts = 0; for (const p of polys) for (const r of p) { rings++; pts += r.length; } return rings > 40 || pts > 30000; };

/** kind: 'main' (the open appellation), 'kid' (its sub-areas), 'other' (neighbours on the same tile).
 *  Fragmented boundaries (parcel-level delimitations) get a generalised envelope; the parcels themselves still show
 *  as the lit area inside it. A fragmented neighbour is left out: dozens of parcel outlines would only be noise. */
export function border(tile, geom, kind) {
  const lift = kind === 'main' ? 10 : 6, grp = new THREE.Group(), frag = fragmented(geom);
  if (frag && kind === 'other') return grp;
  const pos = frag ? envelope(tile, geom, lift) : drape(tile, geom, lift);
  if (!pos.length) return grp;
  grp.userData.generalised = frag;
  if (kind === 'main') {
    grp.add(lineLayer(pos, 0x0d0905, 5, 0.55, 11));          // dark casing: reads on bright and dark ground
    grp.add(lineLayer(pos, 0xf4f1ec, 2.4, 1, 12));           // crisp ivory core
  } else if (kind === 'kid') {
    grp.add(lineLayer(pos, 0x0c0a08, 3.4, 0.4, 8));
    grp.add(lineLayer(pos, 0xfffaf0, 1.6, 0.92, 9));
  } else {
    grp.add(lineLayer(pos, 0x0c0a08, 2.6, 0.18, 6));
    grp.add(lineLayer(pos, 0xf1f3f6, 1.2, 0.46, 7));
  }
  return grp;
}

/** Fade a group's line layers in over ms (after the terrain has risen). */
export function fadeIn(grp, ms = 450, delay = 0) {
  const mats = []; grp.traverse(o => { if (o.material?.userData?.base != null) { mats.push(o.material); o.material.opacity = 0; } });
  let t0 = null;
  anims.add(t => { t0 ??= t; const k = Math.min(1, Math.max(0, (t - t0 - delay) / ms)); for (const m of mats) m.opacity = m.userData.base * k; return k >= 1; });
}

// ---------------------------------------------------------------- terrain shadows (baked once per region)
/** Soft cast shadows for the sun direction, ray-marched over the exaggerated heightfield at up to 512 px.
 *  Returns an R8 DataTexture in the colour texture's orientation (row 0 = south edge, like the normal map). */
export function bakeShadow(tile, dir) {
  const { W, H, h, meta } = tile, ex = meta.exaggeration, res = meta.grid.res_m;
  const s = Math.max(1, Math.ceil(Math.max(W, H) / 512)), w = Math.ceil(W / s), hh = Math.ceil(H / s), cell = res * s;
  const z = new Float32Array(w * hh); let zmax = -Infinity;
  for (let y = 0; y < hh; y++) for (let x = 0; x < w; x++) { const v = h[Math.min(H - 1, y * s) * W + Math.min(W - 1, x * s)] * ex; z[y * w + x] = v; if (v > zmax) zmax = v; }
  const hl = Math.hypot(dir.x, dir.z), dx = dir.x / hl, dy = dir.z / hl, rise = dir.y / hl * cell; // grid y grows south = scene +z
  const soft = cell * 2.5, out = new Uint8Array(w * hh);
  for (let y = 0; y < hh; y++) for (let x = 0; x < w; x++) {
    const z0 = z[y * w + x]; let m = 1, px = x, py = y, zr = z0;
    for (let k = 0; k < 400; k++) {
      px += dx; py += dy; zr += rise;
      if (zr > zmax || px < 0 || py < 0 || px > w - 1 || py > hh - 1) break;
      const d = zr - z[(py | 0) * w + (px | 0)];
      if (d < soft) { m = Math.min(m, Math.max(0, d / soft)); if (m <= 0) break; }
    }
    out[(hh - 1 - y) * w + x] = 255 * (0.12 + 0.88 * m); // a little sky light still reaches into shadow
  }
  const tex = new THREE.DataTexture(out, w, hh, THREE.RedFormat, THREE.UnsignedByteType);
  tex.magFilter = THREE.LinearFilter; tex.minFilter = THREE.LinearFilter; tex.needsUpdate = true;
  return tex;
}

// ---------------------------------------------------------------- terrain shader additions
/** Patch the terrain material: sun shadows, contour lines, the slope layer's lift out of shade. Uniforms live on material.userData.u. */
export function patchTerrain(mat, shadowTex, ex, zRange) {
  const relief = Math.max(1, zRange[1] - zRange[0]);
  const step = [5, 10, 20, 25, 50, 100, 200, 250, 500].find(v => relief / v <= 24) || 1000;
  const u = { uShadow: { value: shadowTex }, uUseShadow: { value: shadowTex ? 1 : 0 }, uContour: { value: 0 }, uStep: { value: step * ex }, uLift: { value: 0 } };
  mat.userData.u = u; mat.userData.contourStep = step;
  mat.onBeforeCompile = sh => {
    Object.assign(sh.uniforms, u);
    sh.vertexShader = sh.vertexShader.replace('#include <common>', '#include <common>\nvarying float vH;')
      .replace('#include <begin_vertex>', '#include <begin_vertex>\nvH = transformed.z;');
    sh.fragmentShader = sh.fragmentShader.replace('#include <common>', '#include <common>\nvarying float vH;\nuniform sampler2D uShadow;\nuniform float uUseShadow, uContour, uStep, uLift;')
      .replace('#include <map_fragment>', `#include <map_fragment>
if (uContour > .5) {
  float q = vH / uStep, w = fwidth(q), d = abs(fract(q - .5) - .5);
  float ln = 1. - smoothstep(w * .6, w * 1.6, d), major = step(mod(floor(q + .5), 5.), .5);
  ln *= 1. - smoothstep(.22, .5, w);
  diffuseColor.rgb = mix(diffuseColor.rgb, mix(vec3(1., .93, .78), vec3(.07, .05, .03), .55), ln * (.38 + .4 * major));
}`)
      .replace('#include <lights_fragment_end>', `#include <lights_fragment_end>
{ float shd = mix(1., texture2D(uShadow, vMapUv).r, uUseShadow);
#if NUM_DIR_LIGHTS > 0
  // slope colours are a chart: soften shade and self-shadow so the same slope reads the same on both sides of a hill
  shd = mix(shd, max(shd, .7), uLift);
  reflectedLight.directDiffuse = mix(reflectedLight.directDiffuse, .5 * reflectedLight.directDiffuse + .36 * directionalLights[0].color * BRDF_Lambert(material.diffuseColor), uLift);
#endif
  reflectedLight.directDiffuse *= shd; reflectedLight.directSpecular *= shd; }`);
  };
  mat.customProgramCacheKey = () => 'ta-terrain-v2';
  mat.needsUpdate = true;
}

// ---------------------------------------------------------------- stage: sky, haze, floor, diorama base
export function stage(scene, tile, mesh, pal, span) {
  const ex = tile.meta.exaggeration, zmin = tile.meta.z_range_m[0] * ex, base = zmin - span * 0.022;
  const grp = new THREE.Group();
  // sky dome: zenith to a warm horizon band, the floor colour below
  const sky = new THREE.Mesh(new THREE.SphereGeometry(span * 5, 48, 24), new THREE.ShaderMaterial({
    side: THREE.BackSide, depthWrite: false, fog: false,
    uniforms: { uZ: { value: new THREE.Color(pal.zenith) }, uH: { value: new THREE.Color(pal.horizon) }, uG: { value: new THREE.Color(pal.glow) },
      uF: { value: new THREE.Color(pal.floor) }, uSun: { value: new THREE.Vector3() }, uStars: { value: pal.stars || 0 } },
    vertexShader: 'varying vec3 vD; void main(){ vD = position; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.); }',
    fragmentShader: `uniform vec3 uZ, uH, uG, uF, uSun; uniform float uStars; varying vec3 vD;
      float hs(vec3 p){ p = fract(p * .3183099 + .1); p *= 17.; return fract(p.x * p.y * p.z * (p.x + p.y + p.z)); }
      void main(){ vec3 d = normalize(vD); float y = d.y;
        vec3 c = y > 0. ? mix(uH, uZ, pow(clamp(y, 0., 1.), .55)) : mix(uH, uF, smoothstep(0., .08, -y));
        float s = max(dot(d, normalize(uSun)), 0.); c += uG * (pow(s, 6.) * .35 + pow(s, 64.) * .5) * smoothstep(-.05, .2, y + .1);
        if (uStars > 0. && y > 0.) { vec3 q = d * 260.; vec3 i = floor(q); float r = hs(i);
          float st = step(.9965, r) * smoothstep(.5, .1, length(fract(q) - .5)) * (.4 + .6 * hs(i + 7.));
          c += vec3(.92, .95, 1.) * st * uStars * smoothstep(0., .25, y); }
        gl_FragColor = vec4(c, 1.);
        #include <tonemapping_fragment>
        #include <colorspace_fragment>
      }` }));
  sky.renderOrder = -10; sky.userData.sky = true; scene.add(sky);
  scene.fog = new THREE.Fog(pal.horizon, span * 1.3, span * 5.2);
  // floor: a wide plane under the block with a soft contact shadow, fading into the haze
  const c = document.createElement('canvas'); c.width = c.height = 256;
  const g = c.getContext('2d'), gr = g.createRadialGradient(128, 128, 30, 128, 128, 128);
  gr.addColorStop(0, 'rgba(0,0,0,.55)'); gr.addColorStop(.55, 'rgba(0,0,0,.22)'); gr.addColorStop(1, 'rgba(0,0,0,0)');
  g.fillStyle = gr; g.fillRect(0, 0, 256, 256);
  const floor = new THREE.Mesh(new THREE.PlaneGeometry(span * 14, span * 14), new THREE.MeshBasicMaterial({ color: pal.floor }));
  floor.rotation.x = -Math.PI / 2; floor.position.y = base - span * 0.002; scene.add(floor);
  const wE = tile.W * tile.meta.grid.res_m, hN = tile.H * tile.meta.grid.res_m;
  const shadow = new THREE.Mesh(new THREE.PlaneGeometry(wE * 1.5, hN * 1.5), new THREE.MeshBasicMaterial({ map: new THREE.CanvasTexture(c), transparent: true, depthWrite: false }));
  shadow.rotation.x = -Math.PI / 2; shadow.position.y = base - span * 0.001; shadow.renderOrder = -1; scene.add(shadow);
  // diorama base: walls from the terrain's edge down to the base, earth-coloured with faint strata
  const pos = mesh.geometry.attributes.position, p = mesh.geometry.parameters, sx = p.widthSegments, sy = p.heightSegments;
  const edge = [];
  for (let i = 0; i <= sx; i++) edge.push(i);                                // north edge (plane top row)
  for (let j = 1; j <= sy; j++) edge.push(j * (sx + 1) + sx);                // east
  for (let i = sx - 1; i >= 0; i--) edge.push(sy * (sx + 1) + i);            // south
  for (let j = sy - 1; j >= 0; j--) edge.push(j * (sx + 1));                 // west
  const wv = [], col = [], top = new THREE.Color(0x6b5139), bot = new THREE.Color(0x24190f);
  for (const k of edge) {
    const x = pos.getX(k), zs = -pos.getY(k), y = pos.getZ(k);                // plane local -> scene (rotation.x = -90°)
    wv.push(x, y, zs, x, base, zs); col.push(top.r, top.g, top.b, bot.r, bot.g, bot.b);
  }
  const idx = [];
  for (let i = 0; i < edge.length - 1; i++) { const a = i * 2; idx.push(a, a + 1, a + 2, a + 1, a + 3, a + 2); }
  const wg = new THREE.BufferGeometry(); wg.setAttribute('position', new THREE.Float32BufferAttribute(wv, 3));
  wg.setAttribute('color', new THREE.Float32BufferAttribute(col, 3)); wg.setIndex(idx); wg.computeVertexNormals();
  const wm = new THREE.MeshStandardMaterial({ vertexColors: true, roughness: .95, side: THREE.DoubleSide });
  wm.onBeforeCompile = sh => {
    sh.vertexShader = sh.vertexShader.replace('#include <common>', '#include <common>\nvarying float vY;').replace('#include <begin_vertex>', '#include <begin_vertex>\nvY = position.y;');
    sh.fragmentShader = sh.fragmentShader.replace('#include <common>', `#include <common>\nvarying float vY;\nuniform float uB;`)
      .replace('#include <color_fragment>', `#include <color_fragment>
diffuseColor.rgb *= .86 + .14 * sin(vY / uB * 6.283 * 7.) * sin(vY / uB * 6.283 * 2.3 + 1.);`);
    sh.uniforms.uB = { value: Math.max(1, span * 0.05) };
  };
  const walls = new THREE.Mesh(wg, wm); grp.add(walls);
  return { grp, sky, base, floor, shadow };
}

/** The terrain block rises out of the ground (scale.y 0 -> 1) with an ease-out; then onDone. */
export function rise(obj, ms, onDone) {
  let t0 = null; obj.scale.y = 0.001;
  anims.add(t => { t0 ??= t; const k = Math.min(1, (t - t0) / ms), e = 1 - Math.pow(1 - k, 3); obj.scale.y = Math.max(0.001, e); if (k >= 1) onDone?.(); return k >= 1; });
}
