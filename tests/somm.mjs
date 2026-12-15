// Sommelier layer, grape families, vintages and the wider compare view (15 Dec 2026). WebKit, phone and desktop.
// Run: NODE_PATH=$(npm root -g) node tests/somm.mjs   (BASE_URL to test the live site)
import { createServer } from 'node:http';
import { readFile, mkdir } from 'node:fs/promises';
import { extname, join, normalize } from 'node:path';
import { createRequire } from 'node:module';
const require = createRequire(import.meta.url);
const { webkit } = require(require.resolve('playwright', { paths: [process.env.NODE_PATH || ''] }));
const root = new URL('..', import.meta.url).pathname;
const types = { '.html': 'text/html', '.js': 'text/javascript', '.json': 'application/json', '.css': 'text/css', '.svg': 'image/svg+xml',
  '.webmanifest': 'application/manifest+json', '.woff2': 'font/woff2', '.png': 'image/png', '.webp': 'image/webp', '.jpg': 'image/jpeg' };
const server = createServer(async (req, res) => {
  const p = normalize(join(root, decodeURIComponent(new URL(req.url, 'http://x').pathname)));
  if (!p.startsWith(root)) { res.writeHead(403); return res.end(); }
  try { const b = await readFile(p.endsWith('/') ? p + 'index.html' : p); res.writeHead(200, { 'content-type': types[extname(p)] || 'application/octet-stream' }); res.end(b); }
  catch { res.writeHead(404); res.end(); }
}).listen(0);
const base = process.env.BASE_URL || `http://127.0.0.1:${server.address().port}/`;
const out = process.env.SHOTS || join(root, 'tests', 'screenshots');
await mkdir(out, { recursive: true });
const fail = [];
const browser = await webkit.launch();
for (const [vp, w, h] of [['phone', 390, 844], ['desktop', 1280, 900]]) {
  const ctx = await browser.newContext({ viewport: { width: w, height: h }, serviceWorkers: 'block' });
  const page = await ctx.newPage();
  const errs = [];
  page.on('pageerror', e => errs.push(e.message));
  page.on('console', m => { if (m.type() === 'error' && !/WebGL|tiles\/|favicon/.test(m.text())) errs.push(m.text()); });
  await page.addInitScript(() => { try { localStorage.setItem('ta-toured', '1'); localStorage.setItem('ta-compare', JSON.stringify(['it-barolo', 'fr-pauillac'])); } catch {} });
  const sheet = async (hash, want, shot) => {
    await page.goto(base + hash);
    try { await page.waitForFunction(t => (document.querySelector('#sheet')?.innerText || '').includes(t), want, { timeout: 60000 }); }
    catch { fail.push(`${vp} ${hash}: "${want}" not shown`); }
    await page.screenshot({ path: join(out, `somm-${vp}-${shot}.png`) });
  };
  await sheet('#/r/it-capri', 'From the official specification', 'capri');
  await sheet('#/r/it-barolo', 'Ageing and ripeness ladder', 'barolo');
  await sheet('#/r/fr-cassis', 'From the official specification', 'cassis');
  await sheet('#/fam', 'Grape families', 'families');
  await sheet('#/fam/muscat', 'Muscat family', 'muscat');
  await sheet('#/g/malvasia-istriana', 'Family: Malvasia', 'grape');
  await sheet('#/x', 'Grape shares', 'compare');
  if (errs.length) fail.push(`${vp} errors: ${[...new Set(errs)].slice(0, 5).join(' | ')}`);
  await ctx.close();
}
await browser.close(); server.close();
if (fail.length) { console.error('FAIL\n' + fail.join('\n')); process.exit(1); }
console.log('ok somm', base);
