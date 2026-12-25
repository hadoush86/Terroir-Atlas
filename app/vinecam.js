// Moving around the 3D vineyard (ta-v10-151): the four preset views, the limits that keep the visitor inside the
// vineyard and above ground, and the soft steps of the wheel, the buttons and the arrow keys. Only camera arithmetic:
// no page elements and no renderer, so tests/vineyard_gate.mjs checks the same code the visitor uses.
import * as THREE from 'three';

/** The preset views, in the order of the buttons. `drag` is what one finger (or the left mouse button) does there. */
export const VIEWS = [
  { id: 'aerial', label: 'Aerial', title: 'From above: the whole vineyard', drag: 'move' },
  { id: 'rows', label: 'Rows', title: 'At eye level in front of the row', drag: 'turn' },
  { id: 'hillside', label: 'Hillside', title: 'From the side: the slope and all the rows', drag: 'turn' },
  { id: 'close', label: 'Close vine', title: 'One vine: buds, leaves and bunches', drag: 'turn' },
];
export const viewOf = id => VIEWS.find(v => v.id === id) || VIEWS[1];

/** The planted block, in metres: the detailed front row on z = 0 and the rows behind it (kept in step with vines.js). */
export const BLOCK = { heroHalf: 4.35, half: 12.2, front: 0, back: -10 };
/** The vine of the Close vine view (metres along the front row): the exact middle vine, 1.8 m clear of both posts. */
export const CLOSE_X = 0;
export const LIMITS = { minDistance: 0.55, minPhi: 0.05, maxPhi: Math.PI * 0.6 };

const clamp = THREE.MathUtils.clamp, lerp = THREE.MathUtils.lerp;
const ramp = (a, b, v) => { const t = clamp((v - a) / (b - a), 0, 1); return t * t * (3 - 2 * t); };
const V = (x, y, z) => new THREE.Vector3(x, y, z);

/** Lowest height allowed for the camera at (x, z): just above the soil, and above the leaves over the planted rows. */
export function floorAt(x, z, groundY) {
  const ax = Math.abs(x);
  const hero = (1 - ramp(BLOCK.heroHalf, 5.1, ax)) * (1 - ramp(0.2, 0.75, z)) * ramp(-2.4, -1.7, z);
  const rest = (1 - ramp(BLOCK.half, 13.2, ax)) * (1 - ramp(-1.7, -1.2, z)) * ramp(-11, -10.4, z);
  return groundY(x, z) + 0.3 + 2.1 * Math.max(hero, rest);
}

/** The band of the picture left free by the panels: the view centre moves by `dy` px to its middle (see frameVisible). */
export const centreShift = (h, top, bottom) => clamp((bottom - top) / 2, -h * 0.28, h * 0.36);

/** Fit a view along one direction so that every point stays inside the free band between the panels. */
function fit(dir, target, pts, fov, w, h, top, bottom, groundY) {
  const fwd = dir.clone().negate(), right = V(0, 1, 0).cross(dir).normalize(), up = dir.clone().cross(right).normalize();
  const ty = Math.tan(THREE.MathUtils.degToRad(fov / 2)), tx = ty * (w / h);
  const free = Math.max(0.3, (h - top - bottom) / h) * 0.94, side = 0.95;
  const tgt = target.clone();
  const box = d => {
    const eye = tgt.clone().addScaledVector(dir, d), b = [1e9, -1e9, 1e9, -1e9];
    for (const p of pts) {
      const o = p.clone().sub(eye), z = o.dot(fwd);
      if (z < 0.3) return null;
      const x = o.dot(right) / (z * tx), y = o.dot(up) / (z * ty);
      b[0] = Math.min(b[0], x); b[1] = Math.max(b[1], x); b[2] = Math.min(b[2], y); b[3] = Math.max(b[3], y);
    }
    return b;
  };
  let d = 20;
  for (let round = 0; round < 6; round++) {
    let lo = 1, hi = 80;
    for (let i = 0; i < 30; i++) {
      const mid = (lo + hi) / 2, b = box(mid);
      if (b && b[1] - b[0] <= 2 * side && b[3] - b[2] <= 2 * free) hi = mid; else lo = mid;
    }
    d = hi;
    const b = box(d);
    tgt.addScaledVector(right, ((b[0] + b[1]) / 2) * tx * d).addScaledVector(up, ((b[2] + b[3]) / 2) * ty * d);
  }
  // turn round the spot of vineyard in the middle of the picture, not a point in the air or under the soil
  const eye = tgt.clone().addScaledVector(dir, d);
  let a = d * 0.4, b = d * 1.8;
  for (let i = 0; i < 30; i++) {
    const m = (a + b) / 2, p = eye.clone().addScaledVector(fwd, m);
    if (p.y > groundY(p.x, p.z) + 0.8) a = m; else b = m;
  }
  return { fov, toPos: eye, toTgt: eye.clone().addScaledVector(fwd, a) };
}

/** Step back in small steps until the feet of the front-row vines sit visibly clear of the bottom panel (including on narrow screens). */
function standBack(pose, w, h, top, bottom, groundY) {
  const cam = new THREE.PerspectiveCamera(pose.fov, w / h, 0.08, 240), p = V(0, 0, 0);
  const dy = Math.round(centreShift(h, top, bottom));
  for (let i = 0; i < 30; i++) {
    cam.position.copy(pose.toPos); cam.lookAt(pose.toTgt); cam.updateMatrixWorld(true);
    if (Math.abs(dy) >= 2) cam.setViewOffset(w, h, 0, dy, w, h); else cam.clearViewOffset();
    cam.updateProjectionMatrix();
    const clear = [-1.2, 0, 1.2].every(x => {
      p.set(x, groundY(x, 0), 0).project(cam);
      const sy = ((1 - p.y) / 2) * h;
      return Math.abs(p.x) > 1 || (p.z < 1 && sy > top + 8 && sy < h - bottom - 16);
    });
    if (clear) break;
    pose.toPos.sub(pose.toTgt).multiplyScalar(1.045).add(pose.toTgt);
  }
  return pose;
}

/**
 * Where a preset view puts the camera, for this canvas size, slope and panel heights.
 * `rows` stands at eye level by the front row; `close` isolates and centres one vine at every width;
 * `hillside` frames a true side slope profile across all rows; `aerial` fits the block from above.
 */
export function vineCameraPose(view, { w, h, slopeDeg = 0, groundY = () => 0, top = 0, bottom = 0 }) {
  const aspect = w / Math.max(1, h);
  const phonePortrait = aspect < 0.78;
  const midAspect = aspect >= 0.78 && aspect < 1.15;
  const narrowMid = midAspect && w < 720;
  const shortLandscape = h <= 500 && aspect > 1.3;
  if (view === 'aerial') {
    // a narrow screen shows the middle of the long rows at a useful size instead of a thin strip of all of them
    const half = clamp(aspect * 9.5, 5, BLOCK.half);
    const pts = [];
    for (const x of [-half, 0, half]) for (const z of [-2, BLOCK.back - 0.4]) pts.push(V(x, groundY(x, z), z), V(x, groundY(x, z) + 1.9, z));
    for (const x of [-Math.min(half, 4.6), Math.min(half, 4.6)]) pts.push(V(x, groundY(x, 0.6), 0.6), V(x, groundY(x, 0) + 1.9, 0));
    const mid = V(0, groundY(0, -5) + 0.8, -5);
    return fit(V(0, Math.cos(0.16), Math.sin(0.16)), mid, pts, 40, w, h, top, bottom, groundY);
  }
  if (view === 'hillside') {
    // True side slope profile: stand at low eye-level outside the lower (-x) flank looking straight across
    // the 6 rows (z = 0 to -10 m) so the slope angle, stepped dry-stone terraces, and horizon/sky read in
    // true cross-section profile (level on flat land, climbing uphill on steep sites like Mosel).
    const zSpan = 11.4; // z = +0.5 to -10.9 m across all 6 rows
    const fov = phonePortrait ? 46 : 40;
    const ty = Math.tan(THREE.MathUtils.degToRad(fov / 2)), tx = ty * aspect;
    const freeV = Math.max(0.32, (h - top - bottom) / h);
    const climb = Math.abs(groundY(0, BLOCK.back) - groundY(0, 0));
    const dH = (zSpan * 0.54) / (tx * 0.90);
    const dV = ((climb + 2.6) * 0.56) / (ty * freeV * 0.90);
    const d = clamp(Math.max(dH, dV), 19.5, 34);
    const tgt = V(0, groundY(0, -5) + 1.05, -5);
    const px = -d * Math.cos(0.08), pz = tgt.z + d * Math.sin(0.08);
    // Low side-elevation eye height: ~2.1 m above local slope on steep sites (looking across/up the hillside),
    // and ~2.8 m on flat sites so every row behind stays legible.
    const eyeAbove = slopeDeg >= 8 ? 2.1 : 2.9;
    const py = Math.max(floorAt(px, pz, groundY) + 1.1, groundY(px, pz) + eyeAbove);
    // Clamp polar angle cleanly within LIMITS.maxPhi so keepInBounds leaves the preset untouched
    const off = V(px - tgt.x, py - tgt.y, pz - tgt.z);
    const sp = new THREE.Spherical().setFromVector3(off);
    sp.phi = clamp(sp.phi, LIMITS.minPhi + 0.05, LIMITS.maxPhi - 0.04);
    const toPos = new THREE.Vector3().setFromSpherical(sp).add(tgt);
    return { fov, toPos, toTgt: tgt };
  }
  if (view === 'close') {
    // Exact centre vine (x = 0, 1.8 m clear of both posts): straight-on, isolated and centred at every width.
    const vx = CLOSE_X, g = groundY(vx, 0);
    const fov = phonePortrait ? 44 : 38;
    const ty = Math.tan(THREE.MathUtils.degToRad(fov / 2)), tx = ty * aspect;
    const freeV = Math.max(0.32, (h - top - bottom) / h);
    // Fit the full bilateral cordon + bunches (±0.60 m) inside the horizontal width, and trunk/fruiting/canopy vertically
    const dH = 0.60 / (tx * 0.90);
    const dV = 0.36 / (ty * freeV * 0.90);
    const d = clamp(Math.max(dH, dV), 1.55, 3.35);
    return { fov, toPos: V(vx, g + 0.98, d), toTgt: V(vx, g + 0.88, 0.03) };
  }
  if (slopeDeg >= 8) {
    const pose = {
      fov: phonePortrait ? 50 : narrowMid ? 46 : midAspect ? 44 : shortLandscape ? 48 : 44,
      toPos: phonePortrait ? V(-0.75, 1.40, 5.60) : midAspect ? V(-1.00, 1.32, 5.30) : shortLandscape ? V(-1.10, 1.25, 6.40) : V(-1.15, 1.28, 5.80),
      toTgt: phonePortrait ? V(0.10, 0.78, -1.20) : midAspect ? V(0.15, 0.78, -1.40) : shortLandscape ? V(0.20, 0.76, -1.40) : V(0.20, 0.80, -1.50),
    };
    pose.toTgt.y = Math.max(pose.toTgt.y, groundY(pose.toTgt.x, pose.toTgt.z) + 0.15); // the steepest slopes rise past it
    return standBack(pose, w, h, top, bottom, groundY);
  }
  return standBack({
    fov: phonePortrait ? 47 : narrowMid ? 43 : midAspect ? 40 : shortLandscape ? 44 : 40,
    toPos: phonePortrait ? V(-0.60, 1.34, 4.90) : midAspect ? V(-0.80, 1.28, 4.35) : shortLandscape ? V(-0.90, 1.20, 5.25) : V(-0.90, 1.24, 4.65),
    toTgt: phonePortrait ? V(0, 0.80, -0.40) : midAspect ? V(0, 0.82, -0.45) : shortLandscape ? V(0, 0.80, -0.45) : V(0, 0.82, -0.45),
  }, w, h, top, bottom, groundY);
}

/** Furthest distance from the point looked at: a little beyond the widest preset of this screen. */
export const maxDistanceFor = o => clamp(Math.max(...['aerial', 'hillside'].map(v => { const p = vineCameraPose(v, o); return p.toPos.distanceTo(p.toTgt); })) * 1.3, 24, 60);

const off = new THREE.Vector3(), sph = new THREE.Spherical(), tryP = new THREE.Vector3();
/**
 * Keep the visitor in the vineyard: the point looked at stays on the parcel, and the camera stays out of the soil and
 * the leaves (a zoom stops in front of the row; an orbit rises over it). Changes `pos` and `target` in place.
 * `last.r` is the distance of the frame before; returns true when something had to be corrected.
 */
export function keepInBounds(pos, target, groundY, maxDistance, last = null) {
  const x = clamp(target.x, -BLOCK.half, BLOCK.half), z = clamp(target.z, BLOCK.back - 0.8, 2.2);
  const g = groundY(x, z), y = clamp(target.y, g + 0.1, g + 2.6);
  let moved = false;
  if (x !== target.x || y !== target.y || z !== target.z) {
    pos.x += x - target.x; pos.y += y - target.y; pos.z += z - target.z;
    target.set(x, y, z); moved = true;
  }
  sph.setFromVector3(off.subVectors(pos, target));
  const r0 = sph.radius, phi0 = sph.phi;
  sph.radius = clamp(sph.radius, LIMITS.minDistance, maxDistance);
  sph.phi = clamp(sph.phi, LIMITS.minPhi, LIMITS.maxPhi);
  const free = (r, phi) => { tryP.setFromSphericalCoords(r, phi, sph.theta).add(target); return tryP.y >= floorAt(tryP.x, tryP.z, groundY) - 1e-4; };
  if (!free(sph.radius, sph.phi)) {
    if (last && last.r > sph.radius && free(last.r, sph.phi)) {
      let lo = sph.radius, hi = Math.min(last.r, maxDistance);
      for (let i = 0; i < 14; i++) { const m = (lo + hi) / 2; if (free(m, sph.phi)) hi = m; else lo = m; }
      sph.radius = hi;
    } else {
      let bad = sph.phi, good = bad;
      while (good > LIMITS.minPhi && !free(sph.radius, good)) { bad = good; good = Math.max(LIMITS.minPhi, good - 0.03); }
      if (free(sph.radius, good)) for (let i = 0; i < 10; i++) { const m = (good + bad) / 2; if (free(sph.radius, m)) good = m; else bad = m; }
      else while (sph.radius < maxDistance && !free(sph.radius, good)) sph.radius += 0.05;
      sph.phi = good;
    }
  }
  if (Math.abs(sph.radius - r0) > 1e-6 || Math.abs(sph.phi - phi0) > 1e-6) { pos.setFromSpherical(sph).add(target); moved = true; }
  if (last) last.r = sph.radius;
  return moved;
}

/** Haze starts behind the vineyard, however far back the visitor stands. */
export function setHaze(fog, distance) { fog.near = Math.max(18, distance * 1.25); fog.far = fog.near + 104; }

/** One smooth flight between two places: it turns and zooms round the vineyard instead of cutting through the rows. */
export function vineFlight(p0, t0, p1, t1) {
  const a = new THREE.Spherical().setFromVector3(p0.clone().sub(t0)), b = new THREE.Spherical().setFromVector3(p1.clone().sub(t1));
  let dTheta = b.theta - a.theta;
  if (dTheta > Math.PI) dTheta -= 2 * Math.PI; else if (dTheta < -Math.PI) dTheta += 2 * Math.PI;
  return (e, pos, target) => {
    target.lerpVectors(t0, t1, e);
    pos.setFromSphericalCoords(Math.exp(lerp(Math.log(a.radius), Math.log(b.radius), e)), lerp(a.phi, b.phi, e), a.theta + dTheta * e).add(target);
  };
}

/** Soft steps for the wheel, the + and − buttons and the arrow keys: each press adds to what is left to travel. */
export function createMotion() {
  const left = { zoom: 0, theta: 0, phi: 0, x: 0, z: 0 };
  const s = new THREE.Spherical(), o = new THREE.Vector3();
  return {
    left,
    add(d) { for (const k in d) left[k] += d[k]; left.zoom = clamp(left.zoom, -2.2, 2.2); },
    clear() { for (const k in left) left[k] = 0; },
    get busy() { return Object.values(left).some(v => Math.abs(v) > 1e-4); },
    /** Move for `dt` ms; `instant` (reduced motion) does the whole step at once. */
    step(dt, pos, target, instant = false) {
      if (!this.busy) { this.clear(); return false; }
      const k = instant ? 1 : 1 - Math.exp(-dt / 95), d = {};
      for (const n in left) { d[n] = left[n] * k; left[n] -= d[n]; }
      s.setFromVector3(o.subVectors(pos, target));
      // forward and sideways follow the direction the visitor is facing
      const fx = -Math.sin(s.theta), fz = -Math.cos(s.theta), m = Math.min(s.radius, 14);
      target.x += (-fz * d.x + fx * d.z) * m; target.z += (fx * d.x + fz * d.z) * m;
      s.radius *= Math.exp(d.zoom); s.theta += d.theta; s.phi = clamp(s.phi + d.phi, LIMITS.minPhi, LIMITS.maxPhi);
      pos.setFromSpherical(s).add(target);
      return true;
    },
  };
}

/** Wheel or trackpad: the same soft zoom whatever unit the browser reports; a trackpad pinch arrives with ctrlKey. */
export function wheelStep(e) {
  const px = e.deltaY * (e.deltaMode === 1 ? 33 : e.deltaMode === 2 ? 400 : 1);
  return clamp(px * (e.ctrlKey ? 0.0085 : 0.0016), -0.35, 0.35);
}
