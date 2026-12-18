// Terroir Atlas: vines in the foreground of the window view, growing through the year (v10.23, Dec 2026).
// A short double row of trellised vines, drawn in 3D in the browser (no video: a few kilobytes of code). Their stage
// follows the season model in season.js; the shape of a vine, a leaf and a bunch is an illustration, not a scan.
import * as THREE from 'three';
import { REF } from './season.js';

const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), mix = (a, b, t) => a + (b - a) * t;
const smooth = (a, b, x) => { const t = clamp((x - a) / (b - a)); return t * t * (3 - 2 * t); };
function rng(seed) { let s = seed >>> 0 || 1; return () => ((s = (s * 1664525 + 1013904223) >>> 0) / 4294967296); }

let R = null, scene, cam, sun, hemi, parts = null, canvas = null;
const VINES = 7, ROWS = 2, SHOOTS = 12, NODES = 11, SPACING = 1.15, ROWGAP = 2.3;
const BERRIES = 34; // per bunch

/** A grape leaf: five lobes, toothed edge, as a flat shape. */
function leafGeometry() {
  const s = new THREE.Shape(), pts = [];
  for (let i = 0; i <= 60; i++) {
    const a = -Math.PI / 2 + (i / 60) * Math.PI * 2;
    const lobes = 0.78 + 0.22 * Math.cos(5 * (a + Math.PI / 2)), teeth = 1 + 0.045 * Math.sin(a * 23);
    const sinus = Math.abs(Math.sin((a + Math.PI / 2) / 2)) < 0.12 ? 0.55 : 1; // the notch where the stalk joins
    const r = 0.5 * lobes * teeth * sinus;
    pts.push(new THREE.Vector2(Math.cos(a) * r, Math.sin(a) * r + 0.42));
  }
  s.setFromPoints(pts);
  return new THREE.ShapeGeometry(s, 1);
}

function build(host) {
  canvas = document.createElement('canvas'); canvas.className = 'vines';
  host.prepend(canvas);
  R = new THREE.WebGLRenderer({ canvas, alpha: true, antialias: true, powerPreference: 'low-power' });
  R.setPixelRatio(Math.min(devicePixelRatio, 2)); R.outputColorSpace = THREE.SRGBColorSpace;
  scene = new THREE.Scene();
  cam = new THREE.PerspectiveCamera(32, 1, 0.1, 60);
  hemi = new THREE.HemisphereLight(0xdfe8ff, 0x5a4a30, 1.2); scene.add(hemi);
  sun = new THREE.DirectionalLight(0xfff1d6, 2.2); sun.position.set(-3, 6, 4); scene.add(sun);

  const wood = new THREE.MeshStandardMaterial({ color: 0x5b4632, roughness: 0.95 });
  const post = new THREE.MeshStandardMaterial({ color: 0x8a7a66, roughness: 0.9 });
  const wire = new THREE.LineBasicMaterial({ color: 0x9a968e, transparent: true, opacity: 0.55 });
  const fade = document.createElement('canvas'); fade.width = fade.height = 128;
  const fx = fade.getContext('2d'), gr = fx.createRadialGradient(64, 96, 6, 64, 96, 70);
  // an alpha map is read from the green channel: white is solid, black is clear
  gr.addColorStop(0, '#fff'); gr.addColorStop(0.55, '#d8d8d8'); gr.addColorStop(1, '#000');
  fx.fillStyle = '#000'; fx.fillRect(0, 0, 128, 128); fx.fillStyle = gr; fx.fillRect(0, 0, 128, 128);
  const soil = new THREE.MeshStandardMaterial({ color: 0x4f4a32, roughness: 1, transparent: true, alphaMap: new THREE.CanvasTexture(fade), depthWrite: false });
  const g = new THREE.Group(); scene.add(g);
  const r = rng(7);
  const shoots = [], bunches = [];
  for (let row = 0; row < ROWS; row++) {
    const z = -row * ROWGAP;
    for (let v = 0; v < VINES; v++) {
      const x = v * SPACING + (row ? SPACING * 0.4 : 0);
      // trunk: a slightly bent stem up to the cordon at 0.75 m
      const curve = new THREE.CatmullRomCurve3([new THREE.Vector3(x, 0, z), new THREE.Vector3(x + (r() - 0.5) * 0.08, 0.35, z + (r() - 0.5) * 0.05), new THREE.Vector3(x, 0.75, z)]);
      g.add(new THREE.Mesh(new THREE.TubeGeometry(curve, 8, 0.03, 6), wood));
      const arm = new THREE.Mesh(new THREE.CylinderGeometry(0.02, 0.025, SPACING * 0.9, 6), wood);
      arm.rotation.z = Math.PI / 2; arm.position.set(x, 0.76, z); g.add(arm);
      for (let k = 0; k < SHOOTS; k++) {
        const sx = x - SPACING * 0.4 + (k + 0.5) * (SPACING * 0.8 / SHOOTS);
        shoots.push({ vine: v + row, x: sx, z, lean: (r() - 0.5) * 0.35, side: r() < 0.5 ? -1 : 1, twist: r() * Math.PI * 2, len: 0.85 + r() * 0.35, fruit: k % 2 === 0 || r() < 0.4, seed: r() * 1e9 });
      }
    }
    // posts and wires along the row
    for (let p = row ? 0 : 3; p <= VINES; p += 3) {
      const m = new THREE.Mesh(new THREE.BoxGeometry(0.05, 1.7, 0.05), post); m.position.set(p * SPACING - SPACING * 0.5 + (row ? SPACING * 0.4 : 0), 0.85, z); g.add(m);
    }
    for (const h of [0.76, 1.1, 1.45]) {
      const a = new THREE.Vector3(-SPACING * 0.6 + (row ? SPACING * 0.4 : 0), h, z), b = new THREE.Vector3(VINES * SPACING + (row ? SPACING * 0.4 : 0), h, z);
      g.add(new THREE.Line(new THREE.BufferGeometry().setFromPoints([a, b]), wire));
    }
  }
  const ground = new THREE.Mesh(new THREE.PlaneGeometry(16, 12), soil); ground.rotation.x = -Math.PI / 2; ground.position.set(3.5, 0, -2.5); g.add(ground);

  // instanced parts, posed each time the day changes
  const segGeo = new THREE.CylinderGeometry(1, 1, 1, 5, 1, true); segGeo.translate(0, 0.5, 0);
  const seg = new THREE.InstancedMesh(segGeo, new THREE.MeshStandardMaterial({ roughness: 0.8 }), shoots.length * NODES);
  const leaf = new THREE.InstancedMesh(leafGeometry(), new THREE.MeshStandardMaterial({ side: THREE.DoubleSide, roughness: 0.75 }), shoots.length * NODES * 2);
  const nb = shoots.filter(s => s.fruit).length * 2;
  const berry = new THREE.InstancedMesh(new THREE.IcosahedronGeometry(1, 1), new THREE.MeshStandardMaterial({ roughness: 0.38, metalness: 0.0 }), nb * BERRIES);
  for (const m of [seg, leaf, berry]) { m.instanceMatrix.setUsage(THREE.DynamicDrawUsage); m.frustumCulled = false; g.add(m); }
  // bunch layout: berries in a cone hanging under the node
  const br = rng(11);
  const shape = Array.from({ length: BERRIES }, (_, i) => { const t = i / BERRIES, rad = (1 - t) * 0.034 + 0.006, a = i * 2.4 + br() * 0.6; return new THREE.Vector3(Math.cos(a) * rad, -t * 0.12, Math.sin(a) * rad); });
  parts = { g, seg, leaf, berry, shoots, shape, soil };
}

const M = new THREE.Matrix4(), Q = new THREE.Quaternion(), P = new THREE.Vector3(), S = new THREE.Vector3(), E = new THREE.Euler(), C = new THREE.Color(), Y = new THREE.Vector3(0, 1, 0);
const COL = {
  young: new THREE.Color(0x9cbd3f), leaf: new THREE.Color(0x3d6522), yellow: new THREE.Color(0xd9b13b), rust: new THREE.Color(0xb5532a),
  shootG: new THREE.Color(0x7fa24a), cane: new THREE.Color(0x7a5a3a), green: new THREE.Color(0x8fb04a), flower: new THREE.Color(0xe9e3b8),
  noir: new THREE.Color(0x3a1f3f), blanc: new THREE.Color(0xc9c46a),
};

/** The vine's state on a season day, from the model (stage dates) and the day's temperature. */
export function stateAt(m, s) {
  const h = m.heat[s], bud = REF.flo * 0.22, T = m.temp(s);
  const pruned = s < (m.start || 0) + 5 && h < bud; // winter rest: canes pruned back to the spurs
  const L = h < bud ? 0 : 1 - Math.pow(1 - clamp((h - bud) / (REF.ver - bud)), 2.2);
  const flo = m.flo != null ? smooth(REF.flo - 160, REF.flo + 40, h) : 0;
  const flowering = m.flo != null ? clamp(1 - Math.abs(h - REF.flo) / 110) : 0;
  const ver = m.ver != null ? smooth(REF.ver - 40, REF.ver + 200, h) : 0;
  const sugar = clamp(m.sug[s] / REF.sug);
  const past = m.ripe ?? m.ver ?? m.flo ?? 400, after = s > past;
  const autumn = after ? smooth(16, 12, T) : 0, fall = after ? smooth(12, 8.5, T) : 0;
  return { L, flo, flowering, ver, sugar, autumn, fall, pruned, wood: clamp(ver * 1.4) };
}

function pose(st, colour) {
  const { seg, leaf, berry, shoots, shape } = parts;
  let si = 0, li = 0, bi = 0;
  const hide = M.makeScale(0, 0, 0).clone();
  for (const sh of shoots) {
    const dark = colour === 'noir' || (colour === 'both' && sh.vine % 2 === 0);
    const r = rng(sh.seed), len = sh.len * st.L, n = Math.ceil(clamp(st.L) * NODES);
    let pos = new THREE.Vector3(sh.x, 0.78, sh.z); const nodes = [];
    for (let k = 0; k < NODES; k++) {
      const segLen = sh.len / NODES, have = clamp(len / segLen - k);
      if (k >= n || have <= 0 || st.pruned) { seg.setMatrixAt(si++, hide); nodes.push(null); continue; }
      // shoots climb between the wires, leaning a little and arching over at the top
      const bend = sh.lean * (k / NODES) + Math.sin(sh.twist + k * 0.9) * 0.12 + (k > 7 ? sh.side * 0.28 * (k - 7) : 0);
      const dir = new THREE.Vector3(Math.sin(bend), Math.cos(bend), Math.sin(sh.twist + k) * 0.08).normalize();
      Q.setFromUnitVectors(Y, dir); const thick = 0.0055 * (1 - k / NODES * 0.5);
      M.compose(pos, Q, S.set(thick, segLen * have, thick)); seg.setMatrixAt(si++, M);
      nodes.push({ p: pos.clone(), dir, age: clamp(len / segLen - k) });
      pos = pos.clone().addScaledVector(dir, segLen * have);
    }
    for (let k = 0; k < NODES; k++) {
      const nd = nodes[k], fallen = false;
      for (let j = 0; j < 2; j++) {
        const fallen2 = fallen || st.fall > (0.1 + 0.85 * r());
        if (!nd || fallen2 || (j === 1 && nd.age < 2.5)) { leaf.setMatrixAt(li++, hide); continue; }
        // a grape leaf is about 15-20 cm across; young leaves near the tip are small
        const size = (j ? 0.17 : 0.25) * (0.35 + 0.65 * smooth(0, 3.5, nd.age - j * 2.5)) * (k < 2 ? 0.7 : 1);
        const side = (k + j) % 2 ? 1 : -1;
        E.set(-0.5 + r() * 0.7, side * (0.7 + r() * 0.7), (r() - 0.5) * 0.7, 'YXZ');
        Q.setFromEuler(E);
        P.copy(nd.p).add(S.set(side * 0.03, -0.02, (0.05 + j * 0.04) * (r() < 0.5 ? -1 : 1)));
        M.compose(P, Q, S.set(size, size, size)); leaf.setMatrixAt(li, M);
        C.copy(COL.young).lerp(COL.leaf, smooth(0, 4, nd.age) * clamp(st.L * 1.6)).multiplyScalar(0.85 + r() * 0.3);
        if (st.autumn > 0) C.lerp(r() < 0.25 && dark ? COL.rust : COL.yellow, clamp(st.autumn * (0.7 + r() * 0.6)));
        leaf.setColorAt(li++, C);
      }
    }
    if (sh.fruit) for (const k of [2, 3]) {
      const nd = nodes[k], show = nd && st.L > 0.18 && st.fall < 0.85;
      const grow = 0.35 + 0.35 * st.flo + 0.3 * (st.ver * 0.4 + st.sugar * 0.6);
      const rad = 0.003 + 0.0055 * clamp(grow - 0.35) / 0.65;
      for (let b = 0; b < BERRIES; b++) {
        if (!show) { berry.setMatrixAt(bi++, hide); continue; }
        P.copy(nd.p).add(S.set(0.035 * (k === 2 ? -1 : 1), -0.03, 0.05)).add(shape[b].clone().multiplyScalar(0.55 + 0.45 * grow));
        M.compose(P, Q.identity(), S.set(rad, rad, rad)); berry.setMatrixAt(bi, M);
        C.copy(COL.green);
        if (st.flowering > 0 && b % 2 === 0) C.lerp(COL.flower, st.flowering * 0.85);
        C.lerp(dark ? COL.noir : COL.blanc, clamp(st.ver * (0.75 + 0.5 * ((b * 37) % 11) / 11)));
        berry.setColorAt(bi++, C);
      }
    }
    // shoots turn to brown wood from véraison on
    for (let k = 0; k < NODES; k++) seg.setColorAt(si - NODES + k, C.copy(COL.shootG).lerp(COL.cane, clamp(st.wood - (k / NODES) * 0.5)));
  }
  for (const m of [seg, leaf, berry]) { m.instanceMatrix.needsUpdate = true; if (m.instanceColor) m.instanceColor.needsUpdate = true; }
}

function size() {
  const w = canvas.clientWidth, h = canvas.clientHeight; if (!w || !h) return;
  R.setSize(w, h, false); cam.aspect = w / h;
  // a wide screen sees the row from the side; a tall one from closer behind the end of it
  const tall = cam.aspect < 1.2;
  cam.fov = tall ? 50 : 36;
  cam.position.set(tall ? -0.9 : -1.4, 1.05, tall ? 1.55 : 2.0);
  cam.lookAt(tall ? 1.6 : 2.6, 0.95, -0.9);
  cam.updateProjectionMatrix();
}

/** Draw the vines for a season state. `light`: the window view's sun and sky, so the vines sit in the same light. */
let want = null, raf = 0, tmo = 0;
export function draw(host, st, colour, light) {
  // drawn in the next animation frame, once, however often the day changes before it
  want = [host, st, colour, light];
  const go = () => { cancelAnimationFrame(raf); clearTimeout(tmo); raf = 0; tmo = 0; const w = want; want = null; if (w) paint(...w); };
  // a timer as well, for a page drawn in the background (where animation frames pause)
  if (!raf) { raf = requestAnimationFrame(go); tmo = setTimeout(go, 60); }
}
function paint(host, st, colour, light) {
  if (!R) build(host);
  if (canvas.parentNode !== host) host.prepend(canvas);
  size(); pose(st, colour);
  if (light) {
    sun.color.copy(light.sun.color); sun.intensity = light.sun.intensity * 1.1;
    hemi.color.copy(light.hemi.color); hemi.groundColor.copy(light.hemi.groundColor); hemi.intensity = light.hemi.intensity;
    scene.fog = new THREE.Fog(light.horizon, 9, 22);
  }
  R.render(scene, cam);
}
export function show(on) { if (canvas) canvas.hidden = !on; }
