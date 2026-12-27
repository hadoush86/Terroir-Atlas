// Terroir Atlas service worker: precache the app shell and the first view; cache viewed regions (tiles, region JSON) on first use.
const VERSION = 'ta-v10-268';
// Code is fetched with cache: 'reload' so an update never stores stale files. Data files for the first view are added
// from the HTTP cache, but data files are first checked with the server ('no-cache': an unchanged file is not downloaded
// again), so a new release never stores the area list or photos of the one before (10.148 review, 23 Dec).
const SHELL = ['./', 'index.html', 'app/init-theme.js', 'app/app.css', 'app/main.js', 'app/map.js', 'vendor/maplibre/maplibre-gl.css', 'app/terrain.js', 'app/panel.js', 'app/search.js',
  'app/util.js', 'app/offline.js', 'app/fx.js', 'app/immersive.js', 'app/light.js', 'app/ambient.js', 'app/season.js', 'app/climate.js', 'app/vines.js', 'app/vinecam.js', 'vendor/three/lines/LineSegments2.js', 'vendor/three/lines/LineSegmentsGeometry.js', 'vendor/three/lines/LineMaterial.js', 'app/entry.js', 'app/explore.js', 'app/styles.js', 'app/pages.js', 'app/favs.js', 'app/theme.js', 'app/guide.js', 'app/look.js', 'app/look.css', 'app/plate.js', 'app/somm.js', 'app/nav.js', 'data/web/villages.json', 'data/web/planted.json', 'data/web/grape_guides.json', 'data/web/vitaceae.json', 'app/fonts/cormorant-garamond-500-latin.woff2', 'app/fonts/cormorant-garamond-500i-latin.woff2', 'manifest.webmanifest'];
// three.js and the icon never change between releases, so they take the HTTP-cache path too.
const FIRST_VIEW = ['vendor/three/three.app.min.js', 'vendor/three/OrbitControls.js', 'icons/icon-192.png', 'data/web/countries.json', 'data/web/regions.json', 'vendor/maplibre/maplibre-gl.js', 'data/web/countries.geojson', 'data/web/borders/labels.json', 'data/web/banks.json', 'data/web/climate.json', 'data/web/search.json', 'data/web/curated.json', 'data/web/facets.json', 'data/web/curated_facets.json', 'data/web/styles.json', 'data/web/wines.json'];
// the globe's own picture (Blue Marble, zoom 0-3 of the shipped 0-4, 85 tiles): stored at install, so the globe is whole
// from the start; zoom 4 is stored when first seen
const EARTH = [0, 1, 2, 3].flatMap(z => Array.from({ length: (1 << z) ** 2 }, (_, i) => `app/img/earth/${z}/${Math.floor(i / (1 << z))}/${i % (1 << z)}.jpg`));
FIRST_VIEW.push(...EARTH);
// Each file is stored on its own, and a file that fails is skipped (it is fetched when first used): one bad download
// used to fail the whole install, and the visitor then stayed on the old release (device test, 15 Dec).
self.addEventListener('install', e => e.waitUntil(caches.open(VERSION).then(c => Promise.all([
  ...SHELL.map(u => c.add(new Request(u, { cache: 'reload' })).catch(() => {})),
  ...FIRST_VIEW.map(u => c.add(/^data\//.test(u) ? new Request(u, { cache: 'no-cache' }) : u).catch(() => {}))])).then(() => self.skipWaiting())));
// Map pictures from the tile services (satellite, relief, street map, aerial photos) are kept in their own store, which
// survives app updates, so places already seen or saved for offline still show without a connection. The store keeps
// the most recent TILE_MAX tiles (about 150 MB at most) and drops the oldest beyond that.
const TILES = 'ta-tiles-1', TILE_MAX = 6000;
const TILE_HOSTS = ['tiles.maps.eox.at', 's3.amazonaws.com', 'tiles.openfreemap.org', 'data.geopf.fr', 'basemap.nationalmap.gov'];
// Areas saved for offline (app/offline.js): their page files and the list of their pictures. Updates never clear it, and
// the pictures on those lists are not dropped to make room (10.163).
const SAVED = 'ta-saved-1';
const savedPics = () => caches.open(SAVED).then(async c => new Set((await Promise.all((await c.keys()).filter(k => k.url.includes('/saved-area/'))
  .map(k => c.match(k).then(r => r.json())))).flatMap(m => m.pics || []))).catch(() => new Set());
let trimming = null;
const trim = () => trimming || (trimming = caches.open(TILES).then(async c => {
  const ks = await c.keys();
  if (ks.length <= TILE_MAX) return;
  const keep = await savedPics();
  await Promise.all(ks.filter(k => !keep.has(k.url)).slice(0, ks.length - TILE_MAX).map(k => c.delete(k)));
}).finally(() => { trimming = null; }));
let puts = 0;
// A visit must not run the code of the previous release (reviewer, 22 Dec). When a page opens, version.json is read
// from the network; if it names another release than this worker's, the code of that visit comes from the network too
// (checked against the server, not the HTTP cache). Offline, or with no answer in 2.5 s, the stored copy is used.
let behind = Promise.resolve(false);
const checkRelease = () => Promise.race([
  fetch('version.json', { cache: 'no-store' }).then(r => r.ok ? r.json() : null).then(v => !!v?.version && v.version !== VERSION).catch(() => false),
  new Promise(done => setTimeout(done, 2500, false))]);
const isCode = p => /\/(?:app|vendor)\/.*\.(?:js|css)$/.test(p);
self.addEventListener('activate', e => e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== VERSION && k !== TILES && k !== SAVED).map(k => caches.delete(k))))
  .then(() => self.clients.claim())));
// This release's copy first, then the copy of a saved area. (caches.match looks in the oldest store first, which would
// show a saved area's older text although a newer one is stored.)
const stored = req => caches.open(VERSION).then(c => c.match(req)).then(hit => hit || caches.open(SAVED).then(c => c.match(req, { ignoreVary: true })));
// A file read from the network is kept for this release; if a saved area holds it, that copy gets the new text too.
function store(req, r) {
  const copy = r.clone();
  caches.open(VERSION).then(async c => {
    await c.put(req, copy);
    const s = await caches.open(SAVED);
    if (await s.match(req, { ignoreVary: true })) { const now = await c.match(req); if (now) await s.put(req.url, now); }
  }).catch(() => {});
}
// The street map's addresses carry the date of its last update. With no signal, a stored piece of an earlier date is used.
let streets = null, streetsAt = 0;
const piece = u => u.match(/^https:\/\/tiles\.openfreemap\.org\/.*(\/\d+\/\d+\/\d+\.pbf)$/)?.[1];
function olderStreet(req) {
  const want = piece(req.url); if (!want) return Promise.resolve();
  if (!streets || Date.now() - streetsAt > 60000) { streetsAt = Date.now(); streets = caches.open(TILES).then(c => c.keys()).then(ks => new Map(ks.map(k => [piece(k.url), k.url]).filter(x => x[0]))); }
  return streets.then(m => m.get(want) && caches.open(TILES).then(c => c.match(m.get(want), { ignoreVary: true })));
}
self.addEventListener('fetch', e => {
  const url = new URL(e.request.url);
  if (e.request.method !== 'GET') return;
  if (e.request.headers.has('X-Ta-Save')) return; // app/offline.js wants the server's own answer, never a stored one
  if (url.origin !== location.origin) {
    if (!TILE_HOSTS.includes(url.hostname) || (url.hostname === 's3.amazonaws.com' && !url.pathname.startsWith('/elevation-tiles-prod/'))) return;
    // a tile list (no file ending, or .json) changes with each map release: the network first, the stored copy offline
    if (!/\.\w{2,5}$/.test(url.pathname) || url.pathname.endsWith('.json')) {
      e.respondWith(fetch(e.request).then(r => { if (r.ok) { const copy = r.clone(); caches.open(TILES).then(c => c.put(e.request, copy)); } return r; })
        .catch(() => caches.open(TILES).then(c => c.match(e.request, { ignoreVary: true })).then(hit => hit || Response.error())));
      return;
    }
    e.respondWith(caches.open(TILES).then(c => c.match(e.request, { ignoreVary: true }).then(hit => hit || fetch(e.request).then(r => {
      if (r.ok && r.type === 'cors') { c.put(e.request, r.clone()); if (++puts % 200 === 0) trim(); }
      return r;
    }, () => olderStreet(e.request).then(old => old || Response.error())))));
    return;
  }
  // pages and JSON data (region lists, facets, region files) change with each data release: network first, cache offline
  const isDoc = e.request.mode === 'navigate' || url.pathname.endsWith('.json');
  if (e.request.mode === 'navigate') behind = checkRelease();
  if (isDoc) { // network first for the page, fall back to cache offline
    e.respondWith((url.pathname.endsWith('.json') ? fetch(e.request, { cache: 'no-cache' }) : fetch(e.request)).then(r => { if (r.ok) store(e.request, r); return r; })
      .catch(() => stored(e.request).then(hit => hit || (e.request.mode === 'navigate' ? caches.match('index.html') : Response.error()))));
    return;
  }
  if (isCode(url.pathname)) {
    e.respondWith(behind.then(old => old ? fetch(e.request.url, { cache: 'no-cache' }).then(r => r.ok ? r : Promise.reject(r)).catch(() => caches.match(e.request).then(hit => hit || Response.error())) : fromCache(e.request)));
    return;
  }
  // cache first for everything else; viewed tiles and region files are stored on first fetch
  e.respondWith(fromCache(e.request));
});
function fromCache(req) {
  return caches.open(VERSION).then(c => c.match(req)).then(hit => hit || fetch(req, /\/data\/web\/thumbs\//.test(req.url) ? { cache: 'no-cache' } : {}).then(r => {
    if (r.ok) store(req, r);
    return r;
  }, err => stored(req).then(old => old || Promise.reject(err))));
}
