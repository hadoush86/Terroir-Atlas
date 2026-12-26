// Terrain tile gate: every tile a region points to resolves to exactly one site, with every file its meta.json names.
//   main site    pipeline/config/main_site_tiles.json, files in data/web/tiles
//   second and third site  data/web/tile_sites.json, files in pipeline/config/tile_site_manifest.json (tools/tile_sites.py --manifest)
// Usage: node tests/tile_gate.mjs            offline checks and self-tests
//        node tests/tile_gate.mjs --online   also asks the tile sites for every tile's meta.json, and for every file of
//                                            tiles that are also in this checkout (sizes compared); run by deploy_pages.sh
//        --online=third (or second) asks that site alone; run by deploy_tiles.sh second before it drops moved tiles
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const TILES = path.join(ROOT, 'data/web/tiles');
const json = p => JSON.parse(fs.readFileSync(path.join(ROOT, p), 'utf8'));

/** Files on disk for a tile: {name: bytes}, or null when the tile is not here. */
const onDisk = id => fs.existsSync(path.join(TILES, id, 'meta.json'))
  ? Object.fromEntries(fs.readdirSync(path.join(TILES, id)).map(f => [f, fs.statSync(path.join(TILES, id, f)).size])) : null;
// null when meta.json is not valid JSON (NaN, for instance): the browser could not open the tile
const metaFiles = id => { try { return Object.values(JSON.parse(fs.readFileSync(path.join(TILES, id, 'meta.json'), 'utf8')).files || {}); } catch { return null; } };

export function check({ refs, main, remote, third, manifest, disk, named }) {
  const bad = [], m = new Set(main), r = new Set(remote), t = new Set(third);
  if (!refs || !refs.size) bad.push('no referenced tiles found in data/web/regions.json');
  for (const id of refs || []) if (!m.has(id) && !r.has(id) && !t.has(id)) bad.push(`${id}: referenced by a region but on no site`);
  for (const id of m) {
    if (r.has(id) || t.has(id)) bad.push(`${id}: listed for the main site and a tile site`);
    const d = disk(id);
    if (!d) { bad.push(`${id}: main-site tile missing from data/web/tiles`); continue; }
    const want = named(id);
    if (!want || !want.length) { bad.push(`${id}: meta.json is missing files or not valid JSON`); continue; }
    const required = ['meta.json', 'image.webp', ...(id.startsWith('s-') ? [] : ['height.webp', 'soil.png'])];
    for (const f of new Set([...want, ...required])) if (!(d[f] > 0)) bad.push(`${id}: ${f} missing on the main site`);
  }
  for (const id of r) if (t.has(id)) bad.push(`${id}: listed for the second and the third site`);
  for (const [site, ids] of [['second', r], ['third', t]]) for (const id of ids) {
    const f = manifest[id];
    if (!f) { bad.push(`${id}: listed for the ${site} site but not in the manifest`); continue; }
    // terrain tiles need heights, picture and soil; flat satellite views (s-*) only the picture
    for (const n of ['meta.json', 'image.webp', ...(id.startsWith('s-') ? [] : ['height.webp', 'soil.png'])]) if (!(f[n] > 0)) bad.push(`${id}: ${n} missing on the ${site} site`);
  }
  return bad;
}

const regs = json('data/web/regions.json'), sites = json('data/web/tile_sites.json');
const manifest = json('pipeline/config/tile_site_manifest.json');
const state = { refs: new Set(regs.flatMap(r => [r.tile, r.sat].filter(Boolean))), main: json('pipeline/config/main_site_tiles.json').tiles,
  remote: sites.remote, third: sites.third, manifest, disk: onDisk, named: metaFiles };
const bad = check(state);

// Fail closed on unknown CLI flags (e.g. a typo like --online=fourth must never silently skip online checks)
const cliArgs = process.argv.slice(2);
for (const a of cliArgs) {
  if (!/^--online(=(second|third))?$/.test(a)) bad.push(`unknown argument: ${a} (expected --online, --online=second, or --online=third)`);
}

// self-tests: each kind of breakage must be caught
const [rm] = state.remote, [mm] = state.main, [tm] = state.third;
const { [rm]: _gone, ...lessManifest } = manifest, { [tm]: _gone3, ...lessThird } = manifest;
const breaks = {
  'empty tile references': { refs: new Set() },
  'a second-site tile lost from its site': { manifest: lessManifest },
  'a second-site tile without its picture': { manifest: { ...manifest, [rm]: { ...manifest[rm], 'image.webp': undefined } } },
  'a third-site tile lost from its site': { manifest: lessThird },
  'a third-site tile dropped from every list': { third: state.third.slice(1) },
  'a tile listed for the second and the third site': { third: [...state.third, rm] },
  'a tile listed for the main and the third site': { third: [...state.third, mm] },
  'a tile dropped from both lists': { remote: state.remote.slice(1) },
  'a main-site tile missing on disk': { disk: id => id === mm ? null : onDisk(id) },
  'a main-site file missing': { disk: id => id === mm ? { 'meta.json': 1 } : onDisk(id) },
  'a meta.json the browser cannot read': { named: id => id === mm ? null : metaFiles(id) },
  'a meta.json with an empty files map': { named: id => id === mm ? [] : metaFiles(id) },
  'a tile listed twice': { remote: [...state.remote, mm] },
};
for (const [what, change] of Object.entries(breaks)) if (!check({ ...state, ...change }).length) bad.push(`self-test FAILED to catch ${what}`);

let online = '';
const onlineArg = cliArgs.find(a => /^--online(=(second|third))?$/.test(a));
if (onlineArg && !bad.length) {
  const SITES = { second: { base: sites.remote_base, tiles: state.remote }, third: { base: sites.third_base, tiles: state.third } };
  const names = onlineArg.includes('=') ? [onlineArg.split('=')[1]] : Object.keys(SITES);
  const jobs = names.flatMap(s => SITES[s].tiles.flatMap(id => (onDisk(id) ? Object.keys(manifest[id]) : ['meta.json']).map(f => [id, f, s])));
  if (!jobs.length) bad.push(`online check resolved 0 files for ${names.join(', ')}`);
  const probe = async (id, f, want, site) => {
    let lastErr = 'no answer';
    for (let k = 0; k < 3; k++) {
      try {
        const res = await fetch(`${SITES[site].base}${id}/${f}`, { headers: { 'accept-encoding': 'identity' } });
        if (res.status === 404) return `${id}/${f}: HTTP 404 on the ${site} site`;
        if (res.ok) { const n = (await res.arrayBuffer()).byteLength; return n === want ? null : `${id}/${f}: ${n} bytes online, ${want} expected`; }
        lastErr = `HTTP ${res.status}`;
      } catch (e) { lastErr = e?.message || 'network error'; }
      await new Promise(r => setTimeout(r, 1500 * (k + 1)));
    }
    return `${id}/${f}: ${lastErr} from the ${site} site`;
  };
  for (const s of names) if (!/HTTP 404/.test(await probe('no-such-tile', 'meta.json', 1, s))) bad.push(`self-test FAILED: a tile that does not exist did not answer 404 on the ${s} site`);
  let i = 0;
  await Promise.all(Array.from({ length: 12 }, async () => { while (i < jobs.length) { const [id, f, s] = jobs[i++]; const e = await probe(id, f, manifest[id][f], s); if (e) bad.push(e); } }));
  online = `; ${jobs.length} files answered online (${names.join(', ')})`;
}
if (bad.length) { console.error(`Tile gate: ${bad.length} problem(s):\n` + bad.slice(0, 40).join('\n')); process.exit(1); }
console.log(`Tile gate: passed (${state.refs.size} referenced tiles: ${state.main.length} on the main site, ${state.remote.length} on the second, ${state.third.length} on the third${online}; ${Object.keys(breaks).length} self-tests).`);
