// Release check: the version shown in Settings (app/panel.js APP_VERSION) equals the service worker's cache VERSION,
// and the page reloads itself when a new service worker takes control. Run: node tests/version.mjs
import { readFile } from 'node:fs/promises';
const root = new URL('..', import.meta.url);
const sw = await readFile(new URL('sw.js', root), 'utf8'), panel = await readFile(new URL('app/panel.js', root), 'utf8'),
  main = await readFile(new URL('app/main.js', root), 'utf8');
const a = sw.match(/const VERSION = '([^']+)'/)?.[1], b = panel.match(/APP_VERSION = '([^']+)'/)?.[1];
const fail = [];
let file = null; try { file = JSON.parse(await readFile(new URL('version.json', root), 'utf8')).version; } catch (e) { /* missing */ }
if (file !== a) fail.push(`version.json ${file} differs from sw.js VERSION ${a} (returning visitors compare it to the running release)`);
if (!a || a !== b) fail.push(`sw.js VERSION ${a} differs from APP_VERSION ${b}`);
if (!/skipWaiting\(\)/.test(sw) || !/clients\.claim\(\)/.test(sw)) fail.push('sw.js must skipWaiting and clients.claim');
if (!/controllerchange/.test(main)) fail.push('main.js must reload on controllerchange');
if (!/checkRelease\(\)/.test(sw) || !/update-bar/.test(main)) fail.push('a new release must reach the first load (sw.js checkRelease) and offer Reload on an open page (main.js)');
if (fail.length) { console.error('FAIL', fail.join('; ')); process.exit(1); }
console.log('ok version', a);
