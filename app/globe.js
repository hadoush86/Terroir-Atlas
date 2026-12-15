// Level 1-2: world globe (NASA Blue Marble true colour) with in-scope country outlines and region points.
import * as THREE from 'three';
import { getJSON } from './util.js';
import { sceneBg } from './theme.js';

const R = 1;
export function ll2v(lon, lat, r = R) {
  const la = lat * Math.PI / 180, lo = lon * Math.PI / 180;
  return new THREE.Vector3(r * Math.cos(la) * Math.cos(lo), r * Math.sin(la), -r * Math.cos(la) * Math.sin(lo));
}
export function v2ll(v) {
  const n = v.clone().normalize();
  return [Math.atan2(-n.z, n.x) * 180 / Math.PI, Math.asin(n.y) * 180 / Math.PI];
}

const STATUS_COL = { wine: 0xf2c862, wine_unverified: 0xd8b06a, historical_wine: 0x9aa7b4, viticulture_only: 0x7f8b97 };

/** countries.q.json (build_web.countries_q): rings as integer deltas in 1/q degree. Returns GeoJSON-shaped features
 *  with the same coordinates as countries.geojson (audit item 12: smaller first load, nothing lost). */
export function decodeCountries(d) {
  const q = d.q;
  return d.f.map(f => ({ properties: f.p, geometry: { type: 'MultiPolygon', coordinates: f.g.map(poly => poly.map(r => {
    const ring = []; let x = 0, y = 0;
    for (let i = 0; i < r.length; i += 2) { x += r[i]; y += r[i + 1]; ring.push([x / q, y / q]); }
    return ring;
  })) } }));
}

export class Globe {
  constructor(renderer, onChange) {
    this.scene = new THREE.Scene();
    this.scene.background = new THREE.Color(sceneBg());
    this.onChange = onChange;
    this.renderer = renderer;
    this.group = new THREE.Group();
    this.scene.add(this.group);
    this.scene.add(new THREE.HemisphereLight(0xffffff, 0x223344, 1.25));
    const sun = new THREE.DirectionalLight(0xffffff, 1.15); sun.position.set(3, 2, 4); this.scene.add(sun);
    this.sun = sun;
    this.countries = [];
    this.regions = [];
    this.dots = null;
    this.highlight = null;
  }

  async init() {
    const maxTex = this.renderer.capabilities.maxTextureSize;
    const w = maxTex >= 4096 && Math.min(screen.width, screen.height) * devicePixelRatio > 900 ? 4096 : 2048;
    const tex = await new THREE.TextureLoader().loadAsync(`data/web/globe/bmng-july-${w}.jpg`);
    tex.colorSpace = THREE.SRGBColorSpace; tex.anisotropy = Math.min(8, this.renderer.capabilities.getMaxAnisotropy());
    const sphere = new THREE.Mesh(new THREE.SphereGeometry(R, 128, 64), new THREE.MeshStandardMaterial({ map: tex, roughness: 1, metalness: 0 }));
    this.group.add(sphere);
    this.sphere = sphere;
    // soft atmosphere rim
    const atm = new THREE.Mesh(new THREE.SphereGeometry(R * 1.025, 64, 32), new THREE.ShaderMaterial({
      transparent: true, side: THREE.BackSide, depthWrite: false,
      vertexShader: 'varying vec3 n; void main(){ n = normalize(normalMatrix*normal); gl_Position = projectionMatrix*modelViewMatrix*vec4(position,1.); }',
      fragmentShader: 'varying vec3 n; void main(){ float i = pow(0.75 - dot(n, vec3(0,0,1.)), 3.); gl_FragColor = vec4(.56,.68,.95,1.)*i*.8; }' }));
    this.group.add(atm);
    // stars behind the globe (dark appearance only): fixed random field, tiny and dim so the globe stays the subject
    const N = 1600, sp = new Float32Array(N * 3), sz = new Float32Array(N);
    let seed = 7; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
    for (let i = 0; i < N; i++) {
      const u = rnd() * 2 - 1, t = rnd() * Math.PI * 2, r = 40, q = Math.sqrt(1 - u * u);
      sp.set([r * q * Math.cos(t), r * u, r * q * Math.sin(t)], i * 3); sz[i] = 0.6 + rnd() ** 3 * 2.2;
    }
    const sg = new THREE.BufferGeometry(); sg.setAttribute('position', new THREE.BufferAttribute(sp, 3)); sg.setAttribute('size', new THREE.BufferAttribute(sz, 1));
    this.stars = new THREE.Points(sg, new THREE.ShaderMaterial({ transparent: true, depthWrite: false,
      uniforms: { pr: { value: this.renderer.getPixelRatio() } },
      vertexShader: 'attribute float size; uniform float pr; varying float b; void main(){ b = size/2.8; gl_PointSize = size*pr; gl_Position = projectionMatrix*modelViewMatrix*vec4(position,1.); }',
      fragmentShader: 'varying float b; void main(){ float d = length(gl_PointCoord-.5)*2.; gl_FragColor = vec4(vec3(.85,.9,1.), (1.-d*d)*(.35+.5*b)); }' }));
    this.scene.add(this.stars);

    const [geo, regs] = await Promise.all([getJSON('data/web/countries.q.json'), getJSON('data/web/regions.json')]);
    this.countries = decodeCountries(geo);
    this.regions = regs;
    this.buildOutlines();
    this.buildDots();
  }

  buildOutlines() {
    const byCol = new Map();
    for (const f of this.countries) {
      const col = STATUS_COL[f.properties.status] ?? 0xffffff;
      const arr = byCol.get(col) || []; byCol.set(col, arr);
      const polys = f.geometry.type === 'Polygon' ? [f.geometry.coordinates] : f.geometry.coordinates;
      for (const poly of polys) for (const ring of poly) {
        for (let i = 0; i < ring.length - 1; i++) {
          const a = ll2v(ring[i][0], ring[i][1], R * 1.0015), b = ll2v(ring[i + 1][0], ring[i + 1][1], R * 1.0015);
          arr.push(a.x, a.y, a.z, b.x, b.y, b.z);
        }
      }
    }
    for (const [col, arr] of byCol) {
      const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(arr, 3));
      this.group.add(new THREE.LineSegments(g, new THREE.LineBasicMaterial({ color: col, transparent: true, opacity: 0.75 })));
    }
  }

  /** Region markers: small crisp "map pins" (a light ring around a coloured core, a faint dark halo for contrast on
   *  pale ground), no glow. From the whole-world view there are no markers at all, only a count beside each country
   *  name (main.js); markers fade in as you come closer. Top-level regions first, sub-regions as you zoom further in
   *  (depth 1 below ~1.9 R, depth 2+ below ~1.45 R), and markers that would sit on top of a more senior one are left
   *  out until there is room (declutter(), run when the camera moves), so the map never turns into a carpet of dots.
   *  Colours: champagne = opens in 3D, rose = protected designation of origin, silver = other. */
  buildDots() {
    const pts = this.regions.filter(r => r.xy);
    const byId = new Map(this.regions.map(r => [r.id, r]));
    // depth = legal parent chain, or for appellations with no legal parent, the chain of broader appellations whose
    // official area contains theirs (r.in; e.g. Pauillac in Haut-Médoc in Médoc in Bordeaux)
    const up = r => r.parent || r.in;
    const depthOf = r => { let n = 0, p = up(r); while (p && n < 4) { n++; p = up(byId.get(p) || {}); } return n; };
    const pos = new Float32Array(pts.length * 3), col = new Float32Array(pts.length * 3), size = new Float32Array(pts.length);
    const depth = new Float32Array(pts.length), hide = new Float32Array(pts.length);
    const cTile = new THREE.Color(0xf1d08e), cPdo = new THREE.Color(0xe07a96), cOther = new THREE.Color(0xc3cfdc);
    pts.forEach((r, i) => {
      const v = ll2v(r.xy[0], r.xy[1], R * 1.003); pos.set([v.x, v.y, v.z], i * 3);
      const c = r.tile ? cTile : (r.eu === 'PDO' || r.c === 'NZ') ? cPdo : cOther; col.set([c.r, c.g, c.b], i * 3);
      depth[i] = depthOf(r); size[i] = (r.tile ? 11 : 9) * (depth[i] > .5 ? .82 : 1);
    });
    this.dotDepth = depth;
    // declutter priority: senior (shallower) first, then 3D-ready, then regions with more sub-regions, then by name
    this.dotOrder = pts.map((r, i) => i).sort((a, b) => depth[a] - depth[b] || (pts[a].rk ?? 1e9) - (pts[b].rk ?? 1e9) || (pts[b].tile ? 1 : 0) - (pts[a].tile ? 1 : 0)
      || (pts[b].kids?.length || 0) - (pts[a].kids?.length || 0) || (pts[a].tr || pts[a].local).localeCompare(pts[b].tr || pts[b].local));
    const g = new THREE.BufferGeometry();
    g.setAttribute('position', new THREE.BufferAttribute(pos, 3));
    g.setAttribute('color', new THREE.BufferAttribute(col, 3));
    g.setAttribute('size', new THREE.BufferAttribute(size, 1));
    g.setAttribute('depth', new THREE.BufferAttribute(depth, 1));
    g.setAttribute('hide', new THREE.BufferAttribute(hide, 1));
    this.dotUniforms = { pr: { value: this.renderer.getPixelRatio() }, dist: { value: 3 }, filtered: { value: 0 } };
    const mat = new THREE.ShaderMaterial({
      uniforms: this.dotUniforms,
      vertexColors: true, transparent: true, depthTest: true, depthWrite: false,
      vertexShader: `attribute float size; attribute float depth; attribute float hide; uniform float pr; uniform float dist; uniform float filtered;
        varying vec3 vC; varying float vA;
        void main(){ vC = color; vec4 mv = modelViewMatrix*vec4(position,1.);
          vec3 wp = (modelMatrix*vec4(position,1.)).xyz;
          float face = dot(normalize(wp), normalize(cameraPosition - wp));
          float lod = filtered > .5 ? 1. : (depth < .5 ? smoothstep(2.75, 2.4, dist) : depth < 1.5 ? smoothstep(2.0, 1.75, dist) : smoothstep(1.5, 1.35, dist));
          vA = smoothstep(.05, .25, face) * lod * (1. - hide);
          float zoom = clamp(.5/(dist-.95), .7, 1.25);
          gl_PointSize = size*pr*zoom*step(.001, vA); gl_Position = projectionMatrix*mv; }`,
      fragmentShader: `varying vec3 vC; varying float vA;
        void main(){ vec2 p = gl_PointCoord-.5; float d = length(p)*2.; if (d > 1.) discard;
          float aa = fwidth(d) * 1.2;
          float core = 1. - smoothstep(.46 - aa, .46 + aa, d);
          float ring = (1. - smoothstep(.70 - aa, .70 + aa, d)) - core;
          float halo = (1. - smoothstep(.86, 1., d)) - core - ring;
          vec3 col = vC*core + vec3(1.)*ring*.96 + vec3(.04,.03,.06)*max(halo, 0.);
          float a = core + ring*.95 + max(halo, 0.)*.38;
          gl_FragColor = vec4(col/max(a,.001), a*vA); }` });
    this.dots = new THREE.Points(g, mat);
    this.dots.renderOrder = 2;
    this.dotRegions = pts;
    this.baseCol = col.slice(); this.baseSize = size.slice();
    this.group.add(this.dots);
  }

  /** Called every frame before rendering: level of detail and marker size follow the camera altitude. */
  tick(camera) {
    if (this.stars) this.stars.visible = document.documentElement.dataset.theme !== 'light';
    if (this.dotUniforms) {
      this.dotUniforms.dist.value = camera.position.length(); this.dotUniforms.pr.value = this.renderer.getPixelRatio();
      this.dotUniforms.filtered.value = this.filterIds ? 1 : 0;
    }
    // keep the sun over the viewer's shoulder so the side you look at is always lit
    this.sun.position.copy(camera.position).normalize().multiplyScalar(5).add(new THREE.Vector3(0, 1.2, 0));
    this.declutter(camera);
  }

  /** Hide markers that would overlap a more senior one on screen (greedy, in dotOrder; 11 CSS px apart). */
  declutter(camera) {
    if (!this.dots) return;
    const key = camera.position.toArray().map(x => x.toFixed(4)).join() + (this._fv || 0)
      + this.renderer.domElement.clientWidth;
    if (key === this._dkey) return;
    this._dkey = key;
    const pos = this.dots.geometry.attributes.position, hide = this.dots.geometry.attributes.hide;
    const W = this.renderer.domElement.clientWidth, H = this.renderer.domElement.clientHeight, dist = camera.position.length();
    const camDir = camera.position.clone().normalize(), v = new THREE.Vector3(), cell = 11, grid = new Map();
    const zoom = THREE.MathUtils.clamp(.5 / (dist - .95), .7, 1.25);
    for (const i of this.dotOrder) {
      hide.array[i] = 1;
      if (this.filterIds ? !this.filterIds.has(this.dotRegions[i].id) : !this.dotShown(i, dist)) continue;
      v.fromBufferAttribute(pos, i);
      if (v.x * camDir.x + v.y * camDir.y + v.z * camDir.z < 0.05) continue;
      v.project(camera);
      const x = (v.x + 1) / 2 * W, y = (1 - v.y) / 2 * H;
      if (x < -20 || y < -20 || x > W + 20 || y > H + 20) continue;
      const gx = Math.floor(x / cell), gy = Math.floor(y / cell), rad = this.baseSize[i] * zoom * .5 + 4;
      let clash = false;
      for (let a = gx - 2; a <= gx + 2 && !clash; a++) for (let b = gy - 2; b <= gy + 2 && !clash; b++) {
        for (const q of grid.get(a * 100003 + b) || []) if (Math.hypot(q[0] - x, q[1] - y) < rad + q[2]) { clash = true; break; }
      }
      if (clash) continue;
      hide.array[i] = 0;
      const k = gx * 100003 + gy; (grid.get(k) || grid.set(k, []).get(k)).push([x, y, rad]);
    }
    hide.needsUpdate = true;
  }

  /** Same level-of-detail rule as the shader: is marker i shown at this altitude? */
  dotShown(i, dist) { const d = this.dotDepth[i]; return d < .5 ? dist < 2.6 : d < 1.5 ? dist < 1.9 : dist < 1.45; }
  /** Shown and not hidden by the declutter pass (what the reader actually sees). */
  dotVisible(i) { return this.dots && this.dots.geometry.attributes.hide.array[i] === 0; }

  /** Pick a region dot (screen distance) or a country (point-in-polygon on the hit lon/lat). */
  pick(ndc, camera, px) {
    const ray = new THREE.Raycaster(); ray.setFromCamera(ndc, camera);
    const hit = ray.intersectObject(this.sphere)[0];
    // dots: nearest projected within 22 px, on the visible hemisphere
    let best = null, bd = 22 * px;
    const v = new THREE.Vector3(), camDir = camera.position.clone().normalize();
    const pos = this.dots.geometry.attributes.position;
    const W = this.renderer.domElement.clientWidth, H = this.renderer.domElement.clientHeight;
    const sx = (ndc.x + 1) / 2 * W, sy = (1 - ndc.y) / 2 * H;
    for (let i = 0; i < pos.count; i++) {
      v.fromBufferAttribute(pos, i);
      if (v.clone().normalize().dot(camDir) < 0.15) continue;
      if (this.filterIds && !this.filterIds.has(this.dotRegions[i].id)) continue;
      if (!this.dotVisible(i)) continue;
      v.project(camera);
      const dx = (v.x + 1) / 2 * W - sx, dy = (1 - v.y) / 2 * H - sy, d = Math.hypot(dx, dy);
      if (d < bd) { bd = d; best = this.dotRegions[i]; }
    }
    if (best) return { kind: 'region', id: best.id };
    if (!hit) return null;
    const [lon, lat] = v2ll(hit.point);
    for (const f of this.countries) if (inGeom(lon, lat, f.geometry)) return { kind: 'country', id: f.properties.iso };
    return null;
  }

  /** Filter view: matching dots keep colour and grow slightly, the rest shrink to faint grey. null = no filter. */
  setFilter(ids) {
    if (!this.dots) return;
    const c = this.dots.geometry.attributes.color, s = this.dots.geometry.attributes.size;
    this.dotRegions.forEach((r, i) => {
      const on = !ids || ids.has(r.id);
      for (let k = 0; k < 3; k++) c.array[i * 3 + k] = on ? this.baseCol[i * 3 + k] : 0.32;
      s.array[i] = !ids ? this.baseSize[i] : on ? Math.max(9, this.baseSize[i]) : 0;
    });
    c.needsUpdate = s.needsUpdate = true;
    this.filterIds = ids; this._fv = (this._fv || 0) + 1;
    this.onChange?.();
  }

  countryBBox(iso) {
    const f = this.countries.find(x => x.properties.iso === iso);
    let pts = [];
    const wine = this.regions.filter(r => r.c === iso && r.xy).map(r => r.xy);
    if (wine.length >= 3) {
      // frame where the wine is (e.g. the Cape winelands rather than the middle of South Africa), padded
      // 5th-95th percentile, so a few outlying units do not pull the view away from where most of the wine is
      const lons = wine.map(p => p[0]).sort((a, b) => a - b), lats = wine.map(p => p[1]).sort((a, b) => a - b);
      const q = (a, f) => a[Math.min(a.length - 1, Math.max(0, Math.round((a.length - 1) * f)))];
      const b = [q(lons, .05), q(lats, .05), q(lons, .95), q(lats, .95)];
      const pad = Math.max(1.2, (b[2] - b[0]) * 0.12, (b[3] - b[1]) * 0.12);
      return [b[0] - pad, b[1] - pad, b[2] + pad, b[3] + pad];
    }
    if (f) {
      // use the largest polygon (ignores far-away overseas islands for framing)
      const polys = f.geometry.type === 'Polygon' ? [f.geometry.coordinates] : f.geometry.coordinates;
      const big = polys.map(p => [p, ringArea(p[0])]).sort((a, b) => b[1] - a[1])[0][0];
      pts = big[0];
    } else {
      pts = this.regions.filter(r => r.c === iso && r.xy).map(r => r.xy);
    }
    if (!pts.length) return null;
    const lons = pts.map(p => p[0]), lats = pts.map(p => p[1]);
    return [Math.min(...lons), Math.min(...lats), Math.max(...lons), Math.max(...lats)];
  }

  setHighlight(iso) {
    if (this.highlight) { this.group.remove(this.highlight); this.highlight.geometry.dispose(); this.highlight = null; }
    const f = this.countries.find(x => x.properties.iso === iso);
    if (!f) return;
    const arr = [];
    const polys = f.geometry.type === 'Polygon' ? [f.geometry.coordinates] : f.geometry.coordinates;
    for (const poly of polys) for (const ring of poly) for (let i = 0; i < ring.length - 1; i++) {
      const a = ll2v(ring[i][0], ring[i][1], R * 1.002), b = ll2v(ring[i + 1][0], ring[i + 1][1], R * 1.002);
      arr.push(a.x, a.y, a.z, b.x, b.y, b.z);
    }
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(arr, 3));
    this.highlight = new THREE.LineSegments(g, new THREE.LineBasicMaterial({ color: 0xffffff }));
    this.group.add(this.highlight);
  }
}

function ringArea(r) { let a = 0; for (let i = 0; i < r.length - 1; i++) a += r[i][0] * r[i + 1][1] - r[i + 1][0] * r[i][1]; return Math.abs(a / 2); }
function inRing(x, y, r) {
  let inside = false;
  for (let i = 0, j = r.length - 1; i < r.length; j = i++) {
    const [xi, yi] = r[i], [xj, yj] = r[j];
    if (((yi > y) !== (yj > y)) && x < (xj - xi) * (y - yi) / (yj - yi) + xi) inside = !inside;
  }
  return inside;
}
function inGeom(x, y, g) {
  const polys = g.type === 'Polygon' ? [g.coordinates] : g.coordinates;
  return polys.some(p => inRing(x, y, p[0]) && !p.slice(1).some(h => inRing(x, y, h)));
}
