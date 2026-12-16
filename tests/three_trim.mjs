// Trimmed three.js (tools/trim_three.sh) against the full build: same exports, same classes, a small scene works.
const A = await import('../vendor/three/three.module.min.js');
const B = await import('../vendor/three/three.app.min.js');
const names = Object.keys(B); let bad = 0;
// every name the app and vendor add-ons take from 'three' must be in the trimmed build and match the full build
const fs = await import('node:fs'); const root = (await import('node:url')).fileURLToPath(new URL('..', import.meta.url));
const want = new Set();
for (const f of fs.readdirSync(root + 'app').filter((x) => x.endsWith('.js'))) for (const m of fs.readFileSync(root + 'app/' + f, 'utf8').matchAll(/THREE\.([A-Za-z_$][A-Za-z0-9_$]*)/g)) want.add(m[1]);
for (const f of ['vendor/three/OrbitControls.js', ...fs.readdirSync(root + 'vendor/three/lines').map((x) => 'vendor/three/lines/' + x)]) for (const m of fs.readFileSync(root + f, 'utf8').matchAll(/import\s*\{([^}]*)\}\s*from\s*'three'/g)) for (const n of m[1].split(',')) if (n.trim()) want.add(n.trim());
for (const n of [...want].sort()) {
  const a = A[n], b = B[n];
  if (b === undefined) { console.log('MISSING', n); bad++; continue; }
  if (typeof a !== typeof b) { console.log('TYPE', n); bad++; continue; }
  if (typeof a === 'function' && a.prototype) {
    const pa = Object.getOwnPropertyNames(a.prototype).sort().join(), pb = Object.getOwnPropertyNames(b.prototype).sort().join();
    if (pa !== pb) { console.log('PROTO', n); bad++; }
  } else if (typeof a === 'object') {
    const ka = Object.keys(a).sort().join(), kb = Object.keys(b).sort().join();
    if (ka !== kb) { console.log('KEYS', n); bad++; }
  } else if (a !== b) { console.log('VALUE', n, a, b); bad++; }
}
// smoke: build a small scene graph and raycast with the trimmed build
const { Scene, Mesh, SphereGeometry, MeshBasicMaterial, Raycaster, Vector3, PerspectiveCamera, ShaderMaterial, ShaderLib, UniformsUtils } = B;
const s = new Scene(); const m = new Mesh(new SphereGeometry(1, 16, 8), new MeshBasicMaterial()); s.add(m);
const r = new Raycaster(new Vector3(0, 0, 5), new Vector3(0, 0, -1)); const hits = r.intersectObject(m);
const cam = new PerspectiveCamera(50, 1, 0.1, 100); cam.updateProjectionMatrix();
const sm = new ShaderMaterial({ uniforms: UniformsUtils.clone(ShaderLib.basic.uniforms), vertexShader: ShaderLib.basic.vertexShader, fragmentShader: ShaderLib.basic.fragmentShader });
if (bad) process.exit(1);
console.log(`ok ${want.size} exports, ${bad} differences; raycast hits ${hits.length} at ${hits[0]?.distance.toFixed(3)}; shader ${sm.vertexShader.length} chars`);
