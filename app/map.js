// Terroir Atlas: the map (v10.17). One continuous MapLibre GL map, from the globe down to single vineyards, instead
// of a globe photo with a separate baked block per region. Everything on it is free to use and credited in Settings:
//   imagery   EOxCloudless 2024 (Sentinel-2, CC BY 4.0) from EOX's tile service
//   relief    AWS Terrain Tiles (Mapzen terrarium encoding; SRTM, GMTED, ETOPO1 and national models)
//   context   rivers, towns, roads and country borders from OpenStreetMap (ODbL) via OpenFreeMap vector tiles
//   borders   every official appellation outline in the atlas, one layer (pipeline/src/build_borders.py)
// The style below is our own: colours, line weights and type follow the app, not any other wine map.
/* global maplibregl */
import { getJSON } from './util.js';

const EARTH = new URL('app/img/earth/{z}/{y}/{x}.jpg', document.baseURI).href.replace('%7Bz%7D', '{z}').replace('%7By%7D', '{y}').replace('%7Bx%7D', '{x}');
const EOX = 'https://tiles.maps.eox.at/wmts/1.0.0/s2cloudless-2024_3857/default/g/{z}/{y}/{x}.jpg';
const DEM = 'https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{z}/{x}/{y}.png';
const OFM = 'https://tiles.openfreemap.org/planet';
// sharper national aerial photography where it is open data and safe to overlay (it returns nothing outside its
// country): France, IGN BD ORTHO 20 cm (Licence Ouverte 2.0); United States, USGS National Map orthoimagery (public
// domain). Spain's PNOA was left out: it returns dark filler tiles over Portugal.
const IGN = 'https://data.geopf.fr/wmts?SERVICE=WMTS&REQUEST=GetTile&VERSION=1.0.0&LAYER=ORTHOIMAGERY.ORTHOPHOTOS&STYLE=normal&TILEMATRIXSET=PM&FORMAT=image/jpeg&TILEMATRIX={z}&TILEROW={y}&TILECOL={x}';
const USGS = 'https://basemap.nationalmap.gov/arcgis/rest/services/USGSImageryOnly/MapServer/tile/{z}/{y}/{x}';
const CREDIT = {
  earth: '<a href="https://science.nasa.gov/earth/earth-observatory/blue-marble-next-generation/" target="_blank" rel="noopener">Blue Marble: Next Generation</a> with shaded relief and bathymetry, NASA Earth Observatory (Reto Stöckli), via NASA GIBS',
  sat: '<a href="https://cloudless.eox.at" target="_blank" rel="noopener">EOxCloudless 2024</a> by EOX IT Services GmbH (contains modified Copernicus Sentinel data 2016)',
  dem: 'Elevation: <a href="https://registry.opendata.aws/terrain-tiles/" target="_blank" rel="noopener">AWS Terrain Tiles</a>',
  ign: 'Aerial photos of France: <a href="https://geoservices.ign.fr/bdortho" target="_blank" rel="noopener">IGN BD ORTHO</a> (Licence Ouverte 2.0)',
  usgs: 'Aerial photos of the US: <a href="https://www.usgs.gov/programs/national-geospatial-program/national-map" target="_blank" rel="noopener">USGS The National Map</a>',
  ofm: '<a href="https://openfreemap.org" target="_blank" rel="noopener">OpenFreeMap</a> © <a href="https://www.openmaptiles.org/" target="_blank" rel="noopener">OpenMapTiles</a> © <a href="https://www.openstreetmap.org/copyright" target="_blank" rel="noopener">OpenStreetMap contributors</a>',
};
const FONT = ['Noto Sans Regular'], FONT_I = ['Noto Sans Italic'], FONT_B = ['Noto Sans Bold'];
const EMPTY = { type: 'FeatureCollection', features: [] };
const CELL_ZOOM = 7; // from here the detailed outlines (1-degree squares) replace the world overview

let map = null, ready = null, sel = { id: null, kids: [], country: null }, onPick = () => {}, padRaw = () => ({});
/** Padding for the glass around the map; always four finite numbers (one NaN stops MapLibre's render loop for good). */
const padFn = () => {
  let p = {}; try { p = padRaw() || {}; } catch (e) { /* layout not ready */ }
  const n = v => (Number.isFinite(v) && v > 0 ? Math.round(v) : 0);
  return { top: n(p.top), bottom: n(p.bottom), left: n(p.left), right: n(p.right) };
};
const cells = new Map(); let cellIndex = null, cellTimer = 0;

const ink = dark => dark
  ? { l0: '#e9e1d2', l1: '#bdb5a7', l2: '#948d81', line: 'rgba(255,248,236,0.78)', casing: 'rgba(10,8,6,0.55)', label: '#fbf5ea', halo: 'rgba(12,10,8,0.94)', sel: '#d95b7a', kid: 'rgba(255,248,236,0.9)', town: '#efe8dc', river: '#8fc3e8' }
  : { l0: '#f4ede0', l1: '#cdc5b6', l2: '#a39b8e', line: 'rgba(255,250,242,0.86)', casing: 'rgba(20,14,8,0.5)', label: '#fffaf2', halo: 'rgba(20,14,8,0.94)', sel: '#8e223d', kid: 'rgba(255,250,242,0.95)', town: '#fffaf2', river: '#a6d3f0' };

function style(dark) {
  const c = ink(dark);
  const nameEn = ['coalesce', ['get', 'name:en'], ['get', 'name_en'], ['get', 'name']];
  // area names appear from the zoom stored with each one (larger areas first); one layer per zoom band, because a
  // style filter cannot compare a feature property with the zoom
  const bands = [];
  for (let z = 3; z <= 13; z++) {
    bands.push({ id: `area-name-${z}`, type: 'symbol', source: 'labels', minzoom: z,
      filter: bandFilter(z),
      layout: { 'text-field': ['get', 'n'], 'text-font': ['match', ['get', 'o'], 1, ['literal', FONT_B], ['literal', FONT_I]],
        'text-size': ['interpolate', ['linear'], ['zoom'], 3, 13, 9, 14.5, 14, 16],
        'text-letter-spacing': 0.03, 'text-max-width': 9, 'symbol-sort-key': ['+', ['*', ['get', 'd'], 1000], ['get', 'z']],
        'text-padding': 6, 'text-variable-anchor': ['center', 'top', 'bottom'], 'text-radial-offset': 0.4 },
      paint: { 'text-color': c.label, 'text-halo-color': c.halo, 'text-halo-width': 2.2, 'text-halo-blur': 0.2,
        'text-opacity': ['interpolate', ['linear'], ['zoom'], z, 0, z + 0.4, 1] } });
  }
  // a small wine country (Lebanon, Luxembourg…): once it is open, every one of its areas is named, whatever the zoom
  bands.push({ id: 'area-name-all', type: 'symbol', source: 'labels', filter: ['==', ['get', 'id'], '\u0000'],
    layout: { 'text-field': ['get', 'n'], 'text-font': ['literal', FONT_B], 'text-size': 14, 'text-letter-spacing': 0.03, 'text-max-width': 9,
      'text-padding': 5, 'text-variable-anchor': ['center', 'top', 'bottom', 'left', 'right'], 'text-radial-offset': 0.5 },
    paint: { 'text-color': c.label, 'text-halo-color': c.halo, 'text-halo-width': 2.2, 'text-halo-blur': 0.2 } });
  return {
    version: 8,
    glyphs: 'https://tiles.openfreemap.org/fonts/{fontstack}/{range}.pbf',
    projection: { type: 'globe' },
    sky: { 'sky-color': dark ? '#0b1626' : '#bcd3ea', 'horizon-color': dark ? '#24324a' : '#e8eef4', 'fog-color': dark ? '#0d1522' : '#dfe7ef',
      'sky-horizon-blend': 0.6, 'horizon-fog-blend': 0.3, 'fog-ground-blend': 1, 'atmosphere-blend': ['interpolate', ['linear'], ['zoom'], 0, 0.55, 6, 0.35, 9, 0] },
    // the atmosphere is lit from straight in front of the viewer, so no part of the globe's edge falls into shade (review: a dark
    // crescent on one side read as a cut disc)
    light: { anchor: 'viewport', position: [1.5, 0, 0], intensity: 0.2 },
    sources: {
      // the globe's own picture, shipped with the app: NASA Blue Marble Next Generation with shaded relief and bathymetry (zoom 0-4, 341 tiles, 3.7 MB).
      // One seamless cloud-free mosaic: the 2016 EOX picture has light scene stripes over China and India at globe
      // size, and its tiles loading in turn showed as black slices
      // drawn at tileSize 128 so each view uses tiles one step finer than 256 would pick
      marks: { type: 'geojson', data: { type: 'FeatureCollection', features: [] } },
      earth: { type: 'raster', tiles: [EARTH], tileSize: 128, maxzoom: 4, attribution: CREDIT.earth },
      // the four whole-world tiles alone: every one of them is on screen at globe zoom, so they are always loaded and
      // the far side is already there when the globe turns
      earth1: { type: 'raster', tiles: [EARTH], tileSize: 256, maxzoom: 1 },
      // drawn at tileSize 128: on a Retina screen each view gets tiles one step finer, so close views are sharp (review: Napa)
      sat: { type: 'raster', tiles: [EOX], tileSize: 128, maxzoom: 16, attribution: CREDIT.sat },
      // the same pictures at low detail (zoom 8 at most: few tiles, quick to arrive and kept): laid under the detailed ones,
      // so ground still loading shows a soft picture of itself, never a flat patch or the blue world map (device report)
      satlo: { type: 'raster', tiles: [EOX], tileSize: 256, maxzoom: 8 },
      dem: { type: 'raster-dem', tiles: [DEM], tileSize: 256, maxzoom: 15, encoding: 'terrarium', attribution: CREDIT.dem },
      ign: { type: 'raster', tiles: [IGN], tileSize: 256, minzoom: 12, maxzoom: 19, bounds: [-5.3, 41.3, 9.65, 51.15], attribution: CREDIT.ign },
      usgs: { type: 'raster', tiles: [USGS], tileSize: 256, minzoom: 12, maxzoom: 16, bounds: [-124.9, 24.4, -66.8, 49.4], attribution: CREDIT.usgs },
      shade: { type: 'raster-dem', tiles: [DEM], tileSize: 256, maxzoom: 15, encoding: 'terrarium' },
      ofm: { type: 'vector', url: OFM, attribution: CREDIT.ofm },
      countries: { type: 'geojson', data: 'data/web/countries.geojson' },
      world: { type: 'geojson', data: 'data/web/borders/world.json', tolerance: 0.6 },
      detail: { type: 'geojson', data: EMPTY, tolerance: 0.3 },
      labels: { type: 'geojson', data: 'data/web/borders/labels.json' },
      wineland: { type: 'geojson', data: EMPTY },
      banks: { type: 'geojson', data: EMPTY },
    },
    layers: [
      // the globe's own surface: the imagery's ocean colour, so a gap reads as sea and the sphere stays round
      // close in, a tile still on its way (a slow phone connection, far from the last view) shows an earth tone, not a black
      // hole in the land (device report: Barossa, Brazil)
      { id: 'bg', type: 'background', paint: { 'background-color': ['interpolate', ['linear'], ['zoom'], 4, dark ? '#0f1a2c' : '#2b4a6b', 6, dark ? '#3a382c' : '#6b6450'] } },
      { id: 'earth1', type: 'raster', source: 'earth1', paint: { 'raster-saturation': -0.08, 'raster-contrast': 0.06,
        'raster-brightness-max': dark ? 0.86 : 1, 'raster-fade-duration': 0, 'raster-resampling': 'linear' } },
      { id: 'earth', type: 'raster', source: 'earth', paint: { 'raster-saturation': -0.08, 'raster-contrast': 0.06,
        'raster-brightness-max': dark ? 0.86 : 1, 'raster-fade-duration': 0, 'raster-resampling': 'linear' } },
      // the detailed EOX tiles fade in smoothly across 4.4–5.8 so there is no abrupt seam from NASA Blue Marble
      { id: 'sat-lo', type: 'raster', source: 'satlo', minzoom: 4.4,
        paint: { 'raster-opacity': ['interpolate', ['linear'], ['zoom'], 4.4, 0, 5.8, 1], 'raster-saturation': -0.08, 'raster-contrast': 0.06,
          'raster-brightness-max': dark ? 0.86 : 1, 'raster-fade-duration': 260, 'raster-resampling': 'linear' } },
      { id: 'sat', type: 'raster', source: 'sat', minzoom: 4.4,
        paint: { 'raster-opacity': ['interpolate', ['linear'], ['zoom'], 4.4, 0, 5.8, 1],
          'raster-saturation': -0.08, 'raster-contrast': 0.06, 'raster-brightness-max': dark ? 0.86 : 1, 'raster-fade-duration': 350, // sharper tiles blend in, no square edges while they load (review: faint seams)
          'raster-resampling': 'linear' } },
      ...['ign', 'usgs'].map(id => ({ id: `${id}-photo`, type: 'raster', source: id, minzoom: 11.6,
        paint: { 'raster-opacity': ['interpolate', ['linear'], ['zoom'], 11.6, 0, 12.8, 1], 'raster-fade-duration': 280, 'raster-saturation': -0.05,
          'raster-brightness-max': dark ? 0.88 : 1, 'raster-resampling': 'linear' } })),
      { id: 'relief', type: 'hillshade', source: 'shade', minzoom: 5,
        paint: { 'hillshade-exaggeration': 0.2, 'hillshade-shadow-color': 'rgba(10,8,20,0.35)', 'hillshade-highlight-color': 'rgba(255,250,235,0.08)',
          'hillshade-illumination-direction': 315, 'hillshade-accent-color': 'rgba(0,0,0,0)' } },
      // context from OpenStreetMap, kept quiet so the land and the appellations lead
      // lakes and reservoirs: a soft water tint over the satellite picture, where dark water read as a black hole
      // in the tilted view (review: Lake Berryessa)
      { id: 'lakes', type: 'fill', source: 'ofm', 'source-layer': 'water', minzoom: 8, filter: ['!=', ['get', 'class'], 'ocean'],
        paint: { 'fill-color': dark ? '#2d5f86' : '#5b8fb8', 'fill-opacity': ['interpolate', ['linear'], ['zoom'], 8, 0, 9, 0.55] } },
      // the sea in one even colour: the satellite mosaic's sea is stitched from scenes of different days, which showed as
      // darker patches and straight seams offshore (review: Marlborough)
      { id: 'ocean', type: 'fill', source: 'ofm', 'source-layer': 'water', minzoom: 4.6, filter: ['==', ['get', 'class'], 'ocean'],
        paint: { 'fill-color': dark ? '#0b2036' : '#123456', 'fill-antialias': true,
          'fill-opacity': ['interpolate', ['linear'], ['zoom'], 4.6, 0, 5.6, 0.9] } },
      { id: 'rivers', type: 'line', source: 'ofm', 'source-layer': 'waterway', minzoom: 7, filter: ['in', ['get', 'class'], ['literal', ['river', 'canal']]],
        paint: { 'line-color': c.river, 'line-opacity': ['interpolate', ['linear'], ['zoom'], 7, 0.25, 11, 0.55], 'line-width': ['interpolate', ['linear'], ['zoom'], 7, 0.6, 13, 2.2] } },
      { id: 'roads', type: 'line', source: 'ofm', 'source-layer': 'transportation', minzoom: 10,
        filter: ['in', ['get', 'class'], ['literal', ['motorway', 'trunk', 'primary', 'secondary', 'tertiary', 'minor']]],
        paint: { 'line-color': 'rgba(255,248,236,0.5)', 'line-opacity': ['interpolate', ['linear'], ['zoom'], 10, 0.2, 14, 0.5],
          'line-width': ['interpolate', ['linear'], ['zoom'], 10, ['match', ['get', 'class'], ['motorway', 'trunk'], 1.2, 0.4], 15, ['match', ['get', 'class'], ['motorway', 'trunk'], 3, 1.2]] } },
      { id: 'nations', type: 'line', source: 'ofm', 'source-layer': 'boundary', filter: ['all', ['==', ['get', 'admin_level'], 2], ['!=', ['get', 'maritime'], 1]],
        paint: { 'line-color': 'rgba(255,255,255,0.55)', 'line-width': ['interpolate', ['linear'], ['zoom'], 1, 0.5, 6, 1.1, 10, 1.6],
          'line-dasharray': [3, 2] } },
      { id: 'country-hit', type: 'fill', source: 'countries', maxzoom: 7, paint: { 'fill-color': '#000', 'fill-opacity': 0 } },
      { id: 'country-sel', type: 'line', source: 'countries', filter: ['==', ['get', 'iso'], ''],
        paint: { 'line-color': c.sel, 'line-opacity': ['interpolate', ['linear'], ['zoom'], 3, 0.95, 8, 0.7], 'line-width': ['interpolate', ['linear'], ['zoom'], 2, 1.2, 6, 2.6] } },
      // appellations: overview below CELL_ZOOM, detailed squares above; fills only for taps and the selection
      { id: 'area-hit-w', type: 'fill', source: 'world', maxzoom: CELL_ZOOM + 0.5, paint: { 'fill-color': '#000', 'fill-opacity': 0 } },
      { id: 'area-hit-d', type: 'fill', source: 'detail', minzoom: CELL_ZOOM, filter: ['!', ['has', 'b']], paint: { 'fill-color': '#000', 'fill-opacity': 0 } },
      { id: 'area-sel-fill', type: 'fill', source: 'detail', minzoom: CELL_ZOOM, filter: ['==', ['get', 'id'], ''],
        paint: { 'fill-color': '#f4e6ea', 'fill-opacity': ['interpolate', ['linear'], ['zoom'], 7, 0.26, 13, 0.14] } },
      { id: 'area-sel-fill-w', type: 'fill', source: 'world', maxzoom: CELL_ZOOM + 0.5, filter: ['==', ['get', 'id'], ''], paint: { 'fill-color': '#f4e6ea', 'fill-opacity': 0.26 } },
      // borders: hairlines whose weight and brightness carry the hierarchy (appellation, sub-region, climat), a faint
      // shadow for the bright imagery instead of a heavy casing, round joins so parcel-built outlines read as one line
      { id: 'area-line-w', type: 'line', source: 'world', minzoom: 5.6, maxzoom: CELL_ZOOM + 0.5, layout: { 'line-join': 'round', 'line-cap': 'butt' },
        paint: { 'line-color': c.line, 'line-width': 0.6, 'line-dasharray': ['match', ['get', 't'], 'a', ['literal', [0.6, 2.2]], 'm', ['literal', [3, 2]], ['literal', [1, 0]]], 'line-opacity': 0.35 } },
      { id: 'area-casing', type: 'line', source: 'detail', minzoom: CELL_ZOOM, filter: ['all', ['has', 'b'], ['<=', ['get', 'd'], 1]], layout: { 'line-join': 'round', 'line-cap': 'round' }, 
        paint: { 'line-color': c.casing, 'line-width': ['interpolate', ['linear'], ['zoom'], 7, 1.8, 14, 3.2], 'line-blur': 1.6,
          'line-opacity': levelOpacity(0.3, CELL_ZOOM) } },
      { id: 'area-line', type: 'line', source: 'detail', minzoom: CELL_ZOOM, filter: ['has', 'b'], layout: { 'line-join': 'round', 'line-cap': 'round' }, 
        // solid tones, not transparency: where several appellations share a border the lines would stack into a thick one
        paint: { 'line-color': c.line, 'line-dasharray': ['match', ['get', 't'], 'a', ['literal', [0.6, 2.2]], 'm', ['literal', [3, 2]], ['literal', [1, 0]]],
          'line-width': ['interpolate', ['exponential', 1.4], ['zoom'], 7, 0.5, 14, 0.8],
          'line-opacity': ['interpolate', ['linear'], ['zoom'], 7, 0.18, 12, 0.3] } },
      { id: 'area-hover', type: 'line', source: 'detail', minzoom: CELL_ZOOM, filter: ['all', ['has', 'b'], ['==', ['get', 'id'], '']], layout: { 'line-join': 'round', 'line-cap': 'round' }, 
        paint: { 'line-color': '#ffffff', 'line-width': ['interpolate', ['linear'], ['zoom'], 7, 1.2, 14, 2] } },
      { id: 'area-sel-glow', type: 'line', source: 'detail', minzoom: CELL_ZOOM, filter: ['all', ['has', 'b'], ['==', ['get', 'id'], '']], layout: { 'line-join': 'round', 'line-cap': 'round' }, 
        paint: { 'line-color': c.sel, 'line-width': 1, 'line-opacity': 0 } },
      // the open area's border: a dark casing under a brighter, wider gold line, so it reads over pale chalk (Champagne),
      // dry hills (Napa) and dark forest alike
      { id: 'area-sel-case', type: 'line', source: 'detail', minzoom: CELL_ZOOM, filter: ['all', ['has', 'b'], ['==', ['get', 'id'], '']], layout: { 'line-join': 'round', 'line-cap': 'round' },
        paint: { 'line-color': 'rgba(12,9,5,0.5)', 'line-width': ['interpolate', ['exponential', 1.4], ['zoom'], 7, 3.4, 14, 4.6] } },
      { id: 'area-sel', type: 'line', source: 'detail', minzoom: CELL_ZOOM, filter: ['all', ['has', 'b'], ['==', ['get', 'id'], '']], layout: { 'line-join': 'round', 'line-cap': 'round' },
        paint: { 'line-color': c.l0, 'line-dasharray': ['match', ['get', 't'], 'a', ['literal', [0.6, 2.2]], 'm', ['literal', [3, 2]], ['literal', [1, 0]]], 'line-width': ['interpolate', ['exponential', 1.4], ['zoom'], 7, 1.8, 14, 2.6] } },
      { id: 'area-sel-w', type: 'line', source: 'world', minzoom: 5.6, maxzoom: CELL_ZOOM + 0.5, filter: ['==', ['get', 'id'], ''], layout: { 'line-join': 'round', 'line-cap': 'butt' }, paint: { 'line-color': c.l0, 'line-width': 1.8, 'line-dasharray': ['match', ['get', 't'], 'a', ['literal', [0.6, 2.2]], 'm', ['literal', [3, 2]], ['literal', [1, 0]]] } },
      { id: 'area-kid', type: 'line', source: 'detail', minzoom: CELL_ZOOM, filter: ['all', ['has', 'b'], ['in', ['get', 'id'], ['literal', []]]], layout: { 'line-join': 'round', 'line-cap': 'round' }, 
        // white, not the selection's gold: in gold the sub-regions vanished inside the open area's own border (review, v10.55)
        paint: { 'line-color': '#ffffff', 'line-width': ['interpolate', ['exponential', 1.4], ['zoom'], 6, 0.8, 14, 1.4], 'line-opacity': 0.7, 'line-dasharray': ['literal', [2, 2]] } },
      // the sea and inland water painted over the borders, so no outline runs across a bay, a caldera or an estuary
      { id: 'sea-mask', type: 'fill', source: 'ofm', 'source-layer': 'water', minzoom: 5.6, filter: ['in', ['get', 'class'], ['literal', ['ocean', 'lake', 'river']]],
        layout: { visibility: 'none' }, paint: { 'fill-color': ['match', ['get', 'class'], 'ocean', dark ? '#0b2036' : '#123456', dark ? '#2d5f86' : '#5b8fb8'], 'fill-antialias': true } },
      { id: 'towns', type: 'symbol', source: 'ofm', 'source-layer': 'place', minzoom: 8,
        filter: ['in', ['get', 'class'], ['literal', ['city', 'town', 'village']]],
        layout: { 'text-field': nameEn, 'text-font': FONT, 'text-size': ['interpolate', ['linear'], ['zoom'], 8, 11, 14, 14], 'text-max-width': 8,
          'text-padding': 6, 'symbol-sort-key': ['match', ['get', 'class'], 'city', 0, 'town', 1, 2] },
        paint: { 'text-color': c.town, 'text-opacity': 0.95, 'text-halo-color': c.halo, 'text-halo-width': 2 } },
      // the areas a list page shows (a wine style, the filter), outlined at every zoom: no dots (review, 17 Dec)
      // v10.56 (review: a filter over France drew hundreds of outlines across Europe): from afar only the top-most matching
      // areas (no matching area around them) are tinted and outlined; every matching outline fades in from zoom 6.5
      { id: 'area-only-fill', type: 'fill', source: 'world', filter: pinFilter(),
        paint: { 'fill-color': c.sel, 'fill-opacity': ['interpolate', ['linear'], ['zoom'], 2, 0.2, 7, 0.08] } },
      { id: 'area-only-top', type: 'line', source: 'world', filter: topFilter(), layout: { 'line-join': 'round', 'line-cap': 'round' },
        paint: { 'line-color': c.l0, 'line-opacity': 0.85, 'line-width': ['interpolate', ['linear'], ['zoom'], 1, 0.6, 6, 1.2, 9, 1.8] } },
      { id: 'area-only-w', type: 'line', source: 'world', filter: pinFilter(), layout: { 'line-join': 'round', 'line-cap': 'round' },
        paint: { 'line-color': c.l0, 'line-opacity': ['interpolate', ['linear'], ['zoom'], 6.5, 0, 7.2, 0.8], 'line-width': ['interpolate', ['linear'], ['zoom'], 6, 0.8, 9, 1.6] } },
      ...bands,
      // Bordeaux's three ensembles (Bordeaux AOC specification), named across the land between zooms 7 and 10.5
      { id: 'bank-name', type: 'symbol', source: 'banks', minzoom: 7, maxzoom: 10.5,
        layout: { 'text-field': ['format', ['upcase', ['get', 'name']], { 'font-scale': 1 }, '\n', {}, ['get', 'fr'], { 'font-scale': 0.62, 'text-font': ['literal', FONT_I] }],
          'text-font': FONT_B, 'text-size': ['interpolate', ['linear'], ['zoom'], 7, 11.5, 10, 17], 'text-letter-spacing': 0.3,
          'text-padding': 6, 'text-pitch-alignment': 'viewport' },
        paint: { 'text-color': 'rgba(248,244,240,.88)', 'text-halo-color': 'rgba(20,16,10,.88)', 'text-halo-width': 1.8,
          'text-opacity': ['interpolate', ['linear'], ['zoom'], 7, 0, 7.6, 1, 9.8, 1, 10.5, 0] } },
      // only the 46 wine countries of the atlas are named on the globe (all 200 were clutter), larger ones first
      { id: 'country-name', type: 'symbol', source: 'wineland', maxzoom: 6.5,
        layout: { 'text-field': ['upcase', ['get', 'name']], 'text-font': FONT_B, 'text-size': ['interpolate', ['linear'], ['zoom'], 1, ['max', 11, ['-', 13, ['get', 'r']]], 5, 14], // never under 11 px (review: small labels)
          'symbol-sort-key': ['get', 'r'], 'text-padding': ['interpolate', ['linear'], ['zoom'], 1, 14, 4, 10, 6, 6],
          'text-letter-spacing': 0.14, 'text-max-width': 7 },
        paint: { 'text-color': 'rgba(255,252,246,0.92)', 'text-halo-color': 'rgba(10,8,6,0.9)', 'text-halo-width': 1.6,
          'text-opacity': ['interpolate', ['linear'], ['zoom'], 5.5, 1, 6.5, 0] } },
      // pins: drawn last, so every other name gives way to a pin and to the open area's name instead of sitting under it
      { id: 'marks', type: 'symbol', source: 'marks',
        layout: { 'icon-image': ['get', 'img'], 'icon-anchor': 'bottom', // badges stand above their place, so the country or area name under it stays readable (review: FRANCE)
          'icon-offset': ['interpolate', ['linear'], ['zoom'], 1, ['case', ['==', ['get', 's'], 1], ['literal', [0, 0]], ['literal', [0, -12]]],
            4, ['case', ['==', ['get', 's'], 1], ['literal', [0, 0]], ['literal', [0, -4]]], 6, ['literal', [0, 0]]],
          'icon-allow-overlap': true, 'icon-padding': 1, 'symbol-sort-key': ['-', 0, ['get', 's']],
          'text-field': ['get', 'n'], 'text-font': FONT_B, 'text-size': 14, 'text-max-width': 10, 'text-allow-overlap': true,
          'text-variable-anchor-offset': ['literal', ['left', [1.3, -1.6]]] },
        paint: { 'text-color': '#1e1b18', 'text-halo-color': '#fffaf2', 'text-halo-width': 2.4 } },
    ],
  };
}

/** The 1-degree squares of detailed outlines that are in view are loaded (and kept, up to 80) as the map moves. */
async function loadCells() {
  if (!map || map.getZoom() < CELL_ZOOM - 0.3) return;
  cellIndex ??= new Set(await getJSON('data/web/borders/cells.json').catch(() => []));
  if (!map) return;
  const b = map.getBounds();
  const want = [];
  for (let x = Math.floor(b.getWest()); x <= Math.floor(b.getEast()); x++)
    for (let y = Math.floor(b.getSouth()); y <= Math.floor(b.getNorth()); y++) {
      const k = `${((x + 180) % 360 + 360) % 360 - 180}_${y}`;
      if (cellIndex.has(k)) want.push(k);
    }
  if (want.length > 40) return; // too far out for detail (the overview layer shows)
  const fresh = want.filter(k => !cells.has(k));
  if (fresh.length) {
    const got = await Promise.all(fresh.map(k => fetch(`data/web/borders/cells/${k}.json`).then(r => r.ok ? r.json() : EMPTY).catch(() => EMPTY)));
    fresh.forEach((k, i) => cells.set(k, got[i].features));
    while (cells.size > 80) cells.delete(cells.keys().next().value);
  }
  for (const k of want) { const v = cells.get(k); cells.delete(k); cells.set(k, v); } // most recent last
  if (!map) return;
  const keep = [...cells.keys()].slice(-Math.max(want.length, 24));
  map.getSource('detail')?.setData({ type: 'FeatureCollection', features: keep.flatMap(k => cells.get(k) || []) });
}

let only = null; // ids kept by the filter page; other area names are hidden
let onlyTop = null;
const topFilter = () => onlyTop ? ['in', ['get', 'id'], ['literal', onlyTop]] : ['==', ['get', 'id'], '\u0000'];
const pinFilter = () => only ? ['in', ['get', 'id'], ['literal', only]] : ['==', ['get', 'id'], '\u0000'];
function bandFilter(z) {
  // the open area's own name is written by its pin, never twice (review: "Champagne" twice on iPhone)
  const f = ['all', ['>=', ['get', 'z'], z], ['<', ['get', 'z'], z + 1], ['!=', ['get', 'id'], sel?.id || '\u0000']];
  return only ? [...f, ['in', ['get', 'id'], ['literal', only]]] : f;
}
export function setFilter(ids, tops) {
  // a long result (France: 1,356) is only tinted from afar; a short one is also outlined, so a few small areas stay easy to find
  only = ids ? [...ids] : null; const t = ids ? [...(tops || ids)] : null; onlyTop = t && t.length <= 60 ? t : null;
  if (map?.getLayer('area-name-3')) for (let z = 3; z <= 13; z++) map.setFilter(`area-name-${z}`, bandFilter(z));
  if (map?.getLayer('area-only-w')) map.setFilter('area-only-w', pinFilter());
  if (map?.getLayer('area-only-fill')) map.setFilter('area-only-fill', pinFilter());
  if (map?.getLayer('area-only-top')) map.setFilter('area-only-top', topFilter());
}

// v10.51 border declutter (review: France's 1,356 outlines drawn at once read as spaghetti). By default the map draws the
// country outline and the open area's own border only; the outlines of every other appellation and of the open
// area's sub-regions appear only with the Sub-regions switch (Expert)
// Phase 5 (review: "I do not like the borders"): Beginner shows the open area's pin only; Expert has one Borders switch,
// off by default. On: a soft fill, the open area's outline drawn last and strongest, neighbours as faint lines with no
// casing, sub-regions dashed, every line styled by how the boundary was drawn (solid legal, dashed delimited from
// municipalities, dotted estimated), and the sea painted over them all.
let subOn = false;
const SUB = ['area-line-w', 'area-line', 'area-kid', 'area-sel-fill', 'area-sel-fill-w', 'area-sel-case', 'area-sel', 'area-sel-w', 'area-hover', 'sea-mask'];
function applyBorders() {
  for (const id of SUB) if (map?.getLayer(id)) map.setLayoutProperty(id, 'visibility', subOn ? 'visible' : 'none');
  for (const id of ['area-casing', 'area-sel-glow']) if (map?.getLayer(id)) map.setLayoutProperty(id, 'visibility', 'none');
  const lg = document.getElementById('border-legend'); if (lg) lg.hidden = !subOn;
}
export function setSubBorders(on) { subOn = !!on; applyBorders(); }
export const subBorders = () => subOn;

function applySelection() {
  if (!map?.getLayer('area-sel')) return; // (isStyleLoaded() also waits for every source, so it said no for seconds)
  applyBorders();
  for (let z = 3; z <= 13; z++) map.setFilter(`area-name-${z}`, bandFilter(z));
  const id = sel.id || '';
  map.setFilter('area-name-all', sel.labelAll?.length ? ['in', ['get', 'id'], ['literal', sel.labelAll]] : ['==', ['get', 'id'], '\u0000']);
  map.setFilter('area-sel', ['all', ['has', 'b'], ['==', ['get', 'id'], id]]);
  map.setFilter('area-sel-glow', ['all', ['has', 'b'], ['==', ['get', 'id'], id]]);
  map.setFilter('area-sel-case', ['all', ['has', 'b'], ['==', ['get', 'id'], id]]);
  map.setFilter('area-sel-fill', ['all', ['!', ['has', 'b']], ['==', ['get', 'id'], id]]);
  map.setFilter('area-sel-w', ['==', ['get', 'id'], id]);
  map.setFilter('area-sel-fill-w', ['==', ['get', 'id'], id]);
  map.setFilter('area-kid', ['all', ['has', 'b'], ['in', ['get', 'id'], ['literal', sel.kids]]]);
  map.setFilter('country-sel', ['==', ['get', 'iso'], sel.id ? '' : sel.country || '']); // only on a country page: its coarse outline cut across the sea at area zoom (review)
}

/** The area under a tap: a name first, then the most specific outline whose name would already show at this zoom
 *  (so a tap on Burgundy from afar opens Burgundy, not a single climat), else the country. */
function pick(pt) {
  const z = map.getZoom();
  const box = [[pt.x - 8, pt.y - 8], [pt.x + 8, pt.y + 8]];
  const pin = map.getLayer('marks') && map.queryRenderedFeatures([[pt.x - 14, pt.y - 14], [pt.x + 14, pt.y + 14]], { layers: ['marks'] })[0];
  if (pin) return { kind: 'region', id: pin.properties.id };
  const names = map.queryRenderedFeatures(box, { layers: map.getStyle().layers.filter(l => l.id.startsWith('area-name-')).map(l => l.id) });
  if (names.length) return { kind: 'region', id: names[0].properties.id };
  const cn = map.queryRenderedFeatures(box, { layers: ['country-name'] })[0];
  if (cn) return { kind: 'country', id: cn.properties.iso };
  const areas = map.queryRenderedFeatures(pt, { layers: ['area-hit-d', 'area-hit-w'] })
    .map(f => f.properties).filter(p => p.id);
  if (areas.length) {
    const zOf = id => labelZ.get(id) ?? 99;
    const fit = areas.filter(p => zOf(p.id) <= z + 1.2);
    const best = (fit.length ? fit : areas).sort((a, b) => (fit.length ? b.d - a.d || zOf(b.id) - zOf(a.id) : zOf(a.id) - zOf(b.id)))[0];
    return { kind: 'region', id: best.id };
  }
  const c = map.queryRenderedFeatures(pt, { layers: ['country-hit'] })[0];
  return c ? { kind: 'country', id: c.properties.iso } : null;
}
const labelZ = new Map();

// ---------------------------------------------------------------- pins with meaning (review): never dots
// the open area: one teardrop pin with its name; favourites: a star; compare: numbered 1, 2, 3
const pts = new Map(); // area id -> [[lon, lat], name]
let favIds = [], cmpIds = [];
// v10.51: the pins are drawn by the map itself (one symbol per area), not as page elements laid over it, so
//  - a pin on the far side of the globe or outside the view is not drawn (page pins leaked through the globe and over the toolbar)
//  - the map's own label placement keeps other names out from under a pin instead of drawing them beneath it
//  - one area that is open, a favourite and in Compare gets ONE pin: the star and the number sit side by side above the
//    teardrop, never stacked on each other
const TEAR = 'M14 36.5C14 36.5 2.5 22 2.5 13.5a11.5 11.5 0 0 1 23 0C25.5 22 14 36.5 14 36.5z';
const STARP = 'M12 3.2l2.6 5.6 6.1.7-4.5 4.2 1.2 6L12 16.8l-5.4 2.9 1.2-6-4.5-4.2 6.1-.7z';
/** The picture for one combination of roles: 's' open area, 'f' favourite, a digit the compare number. */
function markImage(key) {
  const name = 'mk-' + key; if (map.hasImage(name)) return name;
  const R = 2, D = 24, G = 4, M = 2, GP = 9; // GP: room between the badges and the pin (review: a number touched it) // pixel ratio, badge size, gap, margin for the white ring (CSS px)
  const badges = [...key.replace('s', '')];
  const bw = badges.length ? badges.length * D + (badges.length - 1) * G : 0, s = key.includes('s');
  const W = Math.max(s ? 28 : 0, bw) + 2 * M, H = (s ? 38 : 0) + (s && bw ? D + GP : bw ? D : 0) + 2 * M;
  const cv = document.createElement('canvas'); cv.width = W * R; cv.height = H * R;
  const g = cv.getContext('2d'); g.scale(R, R);
  let x = (W - bw) / 2;
  for (const b of badges) {
    g.beginPath(); g.arc(x + D / 2, M + D / 2, D / 2 - 1, 0, Math.PI * 2);
    g.fillStyle = b === 'f' ? '#2b2724' : '#1f3a5f'; g.fill(); g.lineWidth = 2; g.strokeStyle = '#fff'; g.stroke();
    if (b === 'f') { g.save(); g.translate(x + D / 2 - 7.5, M + D / 2 - 7.8); g.scale(0.62, 0.62); g.fillStyle = '#fff'; g.fill(new Path2D(STARP)); g.restore(); }
    else { g.fillStyle = '#fff'; g.font = '700 13px -apple-system, system-ui, sans-serif'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(b, x + D / 2, M + D / 2 + 0.5); }
    x += D + G;
  }
  if (s) {
    g.save(); g.translate((W - 28) / 2, H - M - 38); g.fillStyle = '#7d2440'; g.strokeStyle = '#fff'; g.lineWidth = 2;
    const t = new Path2D(TEAR); g.fill(t); g.stroke(t);
    g.beginPath(); g.arc(14, 13.5, 4.2, 0, Math.PI * 2); g.fillStyle = '#fff'; g.fill(); g.restore();
  }
  map.addImage(name, g.getImageData(0, 0, cv.width, cv.height), { pixelRatio: R });
  return name;
}
/** Degrees of arc between two [lon, lat] points (over 90: on the far side of the globe from the other). */
function arc(a, b) {
  const r = Math.PI / 180, x = Math.sin(a[1] * r) * Math.sin(b[1] * r) + Math.cos(a[1] * r) * Math.cos(b[1] * r) * Math.cos((a[0] - b[0]) * r);
  return Math.acos(Math.max(-1, Math.min(1, x))) / r;
}
// v10.56 (review: compare pins 1 and 2 lay on each other at globe zoom, and a number touched the open area's pin):
// marks closer than 40 px on screen join into one mark, the open area's pin with every badge of the group above it
function drawMarks() {
  const src = map?.getSource('marks'); if (!src) return;
  const ids = [...new Set([...(sel.id ? [sel.id] : []), ...cmpIds, ...favIds])].filter(id => pts.get(id)); // the open area first
  const c = map.getCenter().toArray(), groups = [];
  for (const id of ids) {
    const p = pts.get(id)[0], far = arc(c, p) > 88, xy = far ? null : map.project(p);
    const g = xy && groups.find(g => g.xy && Math.hypot(g.xy.x - xy.x, g.xy.y - xy.y) < 40);
    if (g) g.ids.push(id); else groups.push({ ids: [id], xy, p });
  }
  const features = groups.map(g => {
    const s = g.ids.includes(sel.id), f = g.ids.some(id => favIds.includes(id));
    const nums = g.ids.map(id => cmpIds.indexOf(id)).filter(n => n >= 0).sort().map(n => String(n + 1)).join('');
    const key = (s ? 's' : '') + (f ? 'f' : '') + nums, main = s ? sel.id : g.ids[0];
    return { type: 'Feature', geometry: { type: 'Point', coordinates: g.p },
      properties: { id: main, img: markImage(key), s: s ? 1 : 0, n: s ? pts.get(sel.id)[1] : '' } };
  });
  src.setData({ type: 'FeatureCollection', features });
}
// country names: none within 18 degrees of the globe's edge, where the curve clipped them (review)
let isoPts = null;
function limbNames() {
  if (!map?.getLayer('country-name') || !isoPts) return;
  const c = map.getCenter().toArray(), z = map.getZoom();
  const keep = z >= 4 ? null : isoPts.filter(([, p]) => arc(c, p) < 72).map(([i]) => i);
  map.setFilter('country-name', keep ? ['in', ['get', 'iso'], ['literal', keep]] : null);
}
export function setMarks({ favs = favIds, cmp = cmpIds } = {}) { favIds = favs; cmpIds = cmp; drawMarks(); }
/** Opacity for a border by zoom: shown from just before its name's zoom (z) to 4.5 zooms past it, faded at both ends,
 *  so one level of detail shows at a time (regional outlines from afar, villages, then climats close up). Outlines
 *  built before z existed show at every zoom. */
function levelOpacity(full, from = 2) {
  const stops = [];
  for (let s = from; s <= 17; s++) {
    stops.push(s, ['case', ['!', ['has', 'z']], full,
      ['all', ['<=', ['get', 'z'], s + 1.0], ['>=', ['get', 'z'], s - 4.5]], full,
      ['all', ['<=', ['get', 'z'], s + 1.6], ['>=', ['get', 'z'], s - 5.2]], ['*', full, 0.35], 0]);
  }
  return ['interpolate', ['linear'], ['zoom'], ...stops];
}
let hoverId = '';
// the box a region page opens on, where far-off exclaves would shrink the view (build_borders.py frame_box)
const frames = new Map();
let labelsP = null;

let containerEl = null, initOpts = null, mapContextLost = false, reviveP = null, curDark = false;
export function init(el, opts) {
  containerEl = el; initOpts = opts; mapContextLost = false; curDark = !!opts.dark;
  onPick = opts.onPick || onPick; padRaw = opts.padding || padRaw;
  if (!window.maplibregl) return Promise.reject(new Error('MapLibre not loaded'));
  map = new maplibregl.Map({
    container: el, style: style(curDark), center: opts.center || [10, 35], zoom: opts.zoom ?? 1.6,
    pitch: opts.pitch ?? 0, bearing: opts.bearing ?? 0,
    attributionControl: { compact: true }, maxPitch: 78, renderWorldCopies: false, fadeDuration: 180,
    pixelRatio: sharpness(), cooperativeGestures: false, dragRotate: true, pitchWithRotate: true,
    canvasContextAttributes: { antialias: true }, maxTileCacheZoomLevels: 6, localIdeographFontFamily: 'sans-serif',
  });
  const mcv = map.getCanvas?.();
  if (mcv) {
    mcv.addEventListener('webglcontextlost', e => { e.preventDefault(); mapContextLost = true; });
    mcv.addEventListener('webglcontextrestored', () => { mapContextLost = false; map?.triggerRepaint?.(); });
  }
  map.touchZoomRotate.enableRotation();
  // Phase 5 (audit: "home scroll ends on Antarctica"): no wine grows south of about 46° S, so at world scale a drag or
  // scroll that leaves the globe looking at the pole eases back to the southern wine belt
  // at world scale a scroll zooms on the middle of the screen, not toward the pointer (which, low on the screen, is the pole)
  let aroundCentre = null;
  const scrollMode = () => { const c = map.getZoom() < 4; if (c === aroundCentre) return; aroundCentre = c;
    map.scrollZoom.disable(); map.scrollZoom.enable(c ? { around: 'center' } : undefined); };
  scrollMode(); map.on('zoomend', scrollMode);
  map.on('moveend', e => {
    if (!e.originalEvent || map.getZoom() > 4) return;
    const c = map.getCenter();
    if (c.lat < -38) map.easeTo({ center: [c.lng, -30], duration: 500 });
    else if (c.lat > 62) map.easeTo({ center: [c.lng, 52], duration: 500 });
  });
  map.on('pitchend', () => { if (map.getLayer('ign-photo')) photos(); });
  // a compass: shows which way north is whenever the map is turned or tilted; a tap turns it back to north
  map.addControl(new maplibregl.NavigationControl({ showZoom: false, showCompass: true, visualizePitch: false }), 'bottom-right');
  // the credit stays folded to its (i) button (open, it covered the bottom of the map on phones): MapLibre opens it by
  // itself whenever the credits arrive or the map changes size, so it is closed again unless the (i) was just tapped
  const fold = () => {
    const at = map.getContainer().querySelector('.maplibregl-ctrl-attrib');
    if (!at || at.dataset.fold) return;
    at.dataset.fold = '1';
    let tapped = 0;
    at.addEventListener('click', () => { tapped = Date.now(); }, true);
    const shut = () => { if (at.classList.contains('maplibregl-compact-show') && Date.now() - tapped > 600) at.classList.remove('maplibregl-compact-show'); };
    new MutationObserver(shut).observe(at, { attributes: true, attributeFilter: ['class'] });
    shut();
  };
  fold(); map.once('load', fold);
  ready = new Promise((res, rej) => {
    // the style is enough to start moving: 'load' also waits for every tile and file in view (15-30 s on a slow line)
    map.once('style.load', res);
    map.once('error', e => { if (!map.loaded()) console.warn('Map', e?.error || e); });
    setTimeout(() => rej(new Error('map load timeout')), 30000);
  });
  ready.then(() => {
    applySaver();
    applySelection();
    getJSON('data/web/countries.geojson').then(fc => { isoPts = fc.features.filter(f => f.properties.lbl).map(f => [f.properties.iso, f.properties.lbl.slice(0, 2)]); limbNames(); return fc; })
      .then(fc => map?.getSource('wineland')?.setData({ type: 'FeatureCollection',
      features: fc.features.filter(f => f.properties.lbl).map(f => ({ type: 'Feature', properties: { iso: f.properties.iso, name: f.properties.name, r: f.properties.lbl[2] || 3 },
        geometry: { type: 'Point', coordinates: f.properties.lbl.slice(0, 2) } })) })).catch(() => {});
    getJSON('data/web/banks.json').then(b => map?.getSource('banks')?.setData({ type: 'FeatureCollection',
      features: Object.values(b.zones).map(z => ({ type: 'Feature', properties: { name: z.name, fr: z.fr }, geometry: { type: 'Point', coordinates: z.xy } })) })).catch(() => {});
    labelsP = getJSON('data/web/borders/labels.json').then(fc => fc.features.forEach(f => {
      labelZ.set(f.properties.id, f.properties.z); pts.set(f.properties.id, [f.geometry.coordinates, f.properties.n]);
      if (f.properties.f) frames.set(f.properties.id, f.properties.f);
    })).catch(() => {});
    loadCells();
    labelsP.then(drawMarks);
  }).catch(() => {});
  // far out, the title's shading would only darken empty space round the globe: it fades away there
  const far = () => { if (map) document.body.classList.toggle('map-far', map.getZoom() < 2.6); };
  map.on('zoom', far); map.on('load', far);
  map.on('moveend', () => { clearTimeout(cellTimer); cellTimer = setTimeout(loadCells, 120); drawMarks(); limbNames(); opts.onMove?.(); });
  map.on('click', e => { const hit = pick(e.point); if (hit) onPick(hit); });
  // a pointer over an area or name shows it is tappable
  map.on('mousemove', e => {
    const f = map.queryRenderedFeatures(e.point, { layers: ['area-hit-d', 'area-hit-w', 'country-hit'] });
    map.getCanvas().style.cursor = f.length ? 'pointer' : '';
    // the outline under the pointer lights up (desktop and trackpads; a phone has no hover)
    const h = pick(e.point), hid = h?.kind === 'region' ? h.id : '';
    if (hid !== hoverId && map.getLayer('area-hover')) { hoverId = hid; map.setFilter('area-hover', ['all', ['has', 'b'], ['==', ['get', 'id'], hid]]); }
  });
  return ready;
}

export const get = () => map;
export const whenReady = () => ready || Promise.reject(new Error('no map'));

export function setTheme(dark) {
  curDark = !!dark;
  if (!map) return;
  const keep = map.getSource('detail')?._data;
  map.setStyle(style(curDark), { diff: true });
  map.once('idle', drawMarks); // a new look rebuilds the map's pictures; the pins are drawn again once it settles
  map.once('styledata', () => { if (keep) map.getSource('detail')?.setData(keep); applySaver(); applySelection(); });
}

// Data saver: no 3D relief, no close-up aerial photos, no hill shading, and the map drawn at normal (not Retina)
// sharpness. The satellite picture, outlines and names stay. Set in Settings; Auto follows the browser's own saver.
let saver = false;
function applySaver() {
  if (!map || !map.getStyle()) return;
  map.setTerrain(saver ? null : { source: 'dem', exaggeration: 1.4 });
  if (map.getLayer('relief')) map.setLayoutProperty('relief', 'visibility', saver ? 'none' : 'visible');
  photosOn = null; photos();
  map.setPixelRatio?.(sharpness());
}
// While the 3D study covers the map, release MapLibre's WebGL context completely (ta-v10-191) so the browser never holds
// two simultaneous WebGL contexts and never runs MapLibre's buggy dynamic setPixelRatio() resize. exitStudy() releases
// Three.js first, then calls rest(false) + ensureAlive(mv) to remount the map directly at the saved view.
let resting = false;
function sharpness() { return saver ? 1 : Math.min(devicePixelRatio || 1, 2); }
export function rest(on) {
  const next = !!on;
  if (resting === next && (!next || !map)) return;
  resting = next;
  if (resting && map) {
    try { map.stop?.(); } catch {}
    try { map.remove?.(); } catch (e) { console.warn('Map rest remove', e); }
    map = null;
    mapContextLost = false;
  }
}
// the close-up aerial photos (IGN, USGS) only in a flat or gently tilted view: tilted, they covered only the near part of
// the view in different colours, a sharp horizontal slice across the land (review: Napa, Champagne)
let photosOn = null;
function photos() {
  const on = !saver && map.getPitch() < 30;
  if (on === photosOn) return; photosOn = on;
  for (const id of ['ign-photo', 'usgs-photo']) if (map.getLayer(id)) map.setLayoutProperty(id, 'visibility', on ? 'visible' : 'none');
}
export function setSaver(on) { saver = !!on; if (map && map.isStyleLoaded()) applySaver(); }

// Save an area for offline use: the satellite, relief and street-map tiles that cover it, from the zoom that shows the
// whole area to two steps closer, are fetched once so the service worker keeps them. At most `cap` tiles per source.
function tileRange(b, z) {
  const n = 2 ** z, x = lon => Math.floor((lon + 180) / 360 * n),
    y = lat => { const r = lat * Math.PI / 180; return Math.floor((1 - Math.log(Math.tan(r) + 1 / Math.cos(r)) / Math.PI) / 2 * n); };
  const out = [];
  for (let i = Math.max(0, x(b[0])); i <= Math.min(n - 1, x(b[2])); i++)
    for (let j = Math.max(0, y(b[3])); j <= Math.min(n - 1, y(b[1])); j++) out.push([z, i, j]);
  return out;
}
/** The map pictures that cover an area at the zooms its page uses (the zoom it opens at, one less, two more). */
function areaUrls(bbox, cap = 160) {
  let z0 = 8;
  try { z0 = Math.floor(map.cameraForBounds([[bbox[0], bbox[1]], [bbox[2], bbox[3]]], { padding: 8 })?.zoom ?? 8); } catch (e) { /* default */ }
  const srcs = ['satlo', 'sat', 'dem', 'ofm'].map(id => ({ id, src: map.getSource(id) })).filter(o => o.src?.tiles?.[0]);
  const urls = [];
  for (const { src } of srcs) {
    const max = src.maxzoom ?? 14; let list = [];
    for (let z = Math.max(0, z0 - 1); z <= Math.min(max, z0 + 2); z++) { const t = tileRange(bbox, z); if (list.length + t.length > cap) break; list = list.concat(t); }
    for (const [z, x, y] of list) urls.push(src.tiles[0].replace('{z}', z).replace('{x}', x).replace('{y}', y));
  }
  return [...new Set(urls)];
}
/** Removes the map pictures of an area saved before lists were written (10.163), but none in `keep`. */
export async function unsaveArea(bbox, keep = new Set()) {
  if (!map) return;
  const store = await caches.open('ta-tiles-1');
  await Promise.all(areaUrls(bbox).filter(u => !keep.has(u)).map(u => store.delete(u, { ignoreVary: true })));
}
/** Fetches the map pictures of an area into the picture store: { urls, failed }. Without a map on this device there are
 *  none to fetch. The street map's own list and its letters are saved too: without them its pieces cannot be drawn. */
export async function saveArea(bbox, onStep = () => {}, cap = 160) {
  if (!map) return { urls: [], failed: 0 };
  // the street map's address is known only once its list has been read, so wait for it rather than save without it
  for (let i = 0; i < 40 && !['satlo', 'sat', 'dem', 'ofm'].every(id => map.getSource(id)?.tiles?.[0]); i++) await new Promise(r => setTimeout(r, 200));
  const urls = [...new Set([OFM, ...[FONT, FONT_I, FONT_B].flatMap(f => ['0-255', '256-511'].map(n => `https://tiles.openfreemap.org/fonts/${encodeURIComponent(f[0])}/${n}.pbf`)), ...areaUrls(bbox, cap)])];
  const jobs = [...urls];
  // stored straight into the service worker's picture store (the same name as in sw.js), so it works even on the
  // first visit, before the service worker has taken charge of the page
  const store = await caches.open('ta-tiles-1');
  let done = 0, failed = 0; const total = jobs.length;
  const run = async () => { while (jobs.length) { const u = jobs.pop();
    try {
      if (!(await store.match(u, { ignoreVary: true }))) {
        const r = await fetch(u, { mode: 'cors' });
        if (r.ok) await store.put(u, r); else failed++;
      }
    } catch (e) { failed++; }
    onStep(++done, total); } };
  await Promise.all(Array.from({ length: 6 }, run));
  return { urls, failed };
}

export function select({ id = null, kids = [], country = null, labelAll = null } = {}) {
  sel = { id, kids, country, labelAll };
  if (reviveP) {
    reviveP.then(() => {
      drawMarks();
      if (map) (map.getLayer('area-sel') ? applySelection() : map.once('style.load', applySelection));
    }).catch(() => {});
    return;
  }
  drawMarks();
  if (map) (map.getLayer('area-sel') ? applySelection() : map.once('style.load', applySelection));
}

const motion = () => !matchMedia('(prefers-reduced-motion: reduce)').matches;
/** The map's own padding always equals the glass around it, so its centre is the middle of what you can see and every
 *  framing below uses that one rule (passing padding to each call as well counted it twice). */
// setPadding is a jumpTo, which cancels a flight: while the camera moves (Safari resizes the page as its toolbar settles
// and the title loads), keep the change for when it stops, or every flight ended halfway
let padLater = false;
export function syncPad(now) {
  if (!map) return;
  if (!now && map.isMoving()) {
    if (!padLater) { padLater = true; map.once('moveend', () => { padLater = false; if (map) syncPad(); }); }
    return;
  }
  const p = padFn(), c = map.getPadding();
  map.getContainer().style.setProperty('--pad-b', p.bottom + 'px');
  placeCredit(p);
  if (['top', 'bottom', 'left', 'right'].some(k => Math.abs((c[k] || 0) - p[k]) > 1)) map.setPadding(p);
}
// the credit (i) button sits in the corner of the map you can see: left of a side panel, above a bottom sheet, and above
// the strip of place photos where the two meet (it used to sit under the panel, or on top of the strip)
function placeCredit(p = padFn()) {
  if (!map) return;
  const box = map.getContainer(), W = box.clientWidth, H = box.clientHeight;
  let b = Math.max(0, p.bottom - 14);
  const pl = document.querySelector('#places'), r = pl && pl.getBoundingClientRect(), m = box.getBoundingClientRect();
  if (r && r.width && getComputedStyle(pl).visibility !== 'hidden' && r.right > m.left + W - p.right - 116 && r.bottom > m.top + H - b - 52)
    b = Math.max(b, m.bottom - r.top + 8);
  box.style.setProperty('--attr-b', Math.round(b) + 'px');
  box.style.setProperty('--attr-r', p.right + 'px');
}
export function refreshCredit() { if (map) placeCredit(); }
addEventListener('ta:dock', refreshCredit);
function go(cam, ms) {
  if (!map) return Promise.resolve();
  map.stop(); syncPad(true); // a new flight replaces the old one, so the padding can be set now
  return new Promise(res => {
    const done = () => { keepPin(); res(); };
    if (!motion()) { map.jumpTo(cam); keepPin(); return res(); }
    map.once('moveend', done);
    // never pass duration: undefined (it replaces MapLibre's default and the flight runs on NaN)
    map.flyTo({ ...cam, ...(ms ? { duration: ms } : { speed: 1.1 }), curve: 1.5 });
  });
}

/** After a flight, the open area's pin is moved into the clear part of the map if it landed under the photo strip, a
 *  bottom sheet or the title (review: on iPhone in portrait the Champagne pin sat behind the photo strip). */
function keepPin() {
  const p0 = sel.id && pts.get(sel.id); if (!p0 || !map) return;
  const box = map.getContainer().getBoundingClientRect(), pad = map.getPadding();
  let bottom = box.height - 8;
  for (const el of [document.getElementById('places'), document.getElementById('sheet')]) {
    const r = el?.getBoundingClientRect(); // only bars that run across the map from below: the photo strip, a bottom sheet
    if (r && r.height && r.width > box.width * 0.25 && r.top > box.top + box.height * 0.3) bottom = Math.min(bottom, r.top - box.top);
  }
  let top = pad.top; const left = pad.left, p = map.project(p0[0]);
  // the title card and the layer buttons under it stand over the map's top left (review: on iPhone the pin hid behind Layers)
  for (const id of ['hero', 'toolbar']) {
    const r = document.getElementById(id)?.getBoundingClientRect();
    if (r && r.height && !document.getElementById(id).hidden && r.top < box.top + box.height * 0.5) top = Math.max(top, r.bottom - box.top + 6);
  }
  let right = box.width - pad.right;
  const rail = document.getElementById('rail')?.getBoundingClientRect(); // the tool buttons stand on the map's right
  if (rail?.width && rail.left > box.left + box.width * 0.3) right = Math.min(right, rail.left - box.left - 8);
  const rightSheet = document.getElementById('sheet');
  const folded = document.body.classList.contains('side-mini') && getComputedStyle(document.getElementById('side-fold') || rightSheet).display !== 'none';
  if (rightSheet && !folded) {
    const sr = rightSheet.getBoundingClientRect();
    if (sr.width > 0 && sr.width < box.width * 0.65 && sr.left > box.left + box.width * 0.35) right = Math.min(right, sr.left - box.left - 8);
  }
  // the name is written to the right of the pin: keep room for it, so it never runs under the tool buttons or panel
  if (p.y > top + 46 && p.y < bottom - 12 && p.x > left + 30 && p.x < right - 180) return;
  map.panBy([p.x - ((left + right) / 2 - 70), p.y - Math.max(top + 60, (top + bottom) / 2 + 20)], { duration: motion() ? 400 : 0 });
}

/** The whole wine world, over Europe and the Mediterranean (the opening view sweeps in from the Atlantic). */
export async function toWorld(intro) {
  if (reviveP) await reviveP.catch(() => {});
  if (!map) return Promise.resolve();
  if (intro && motion()) map.jumpTo({ center: [-48, 18], zoom: 0.9, pitch: 0, bearing: 0 });
  syncPad(true);
  return go({ center: [12, 38], zoom: worldZoom(), pitch: 0, bearing: 0 }, intro ? 2800 : undefined);
}
/** The whole globe fits in the part of the map you can see (inside the glass), so no country name at its edge sits under
 *  the photo strip, the panel or the screen edge. The globe's radius is the world's width / 2π at a zoom. */
function worldZoom() {
  const p = map.getPadding(), el = map.getContainer();
  const d = Math.max(200, Math.min(el.clientWidth - p.left - p.right, el.clientHeight - p.top - p.bottom)) * 0.94;
  return Math.min(1.9, Math.max(0.5, Math.log2(Math.PI * d / 512)));
}

function fit(bbox, { pitch = 0, bearing = 0, maxZoom = 12 } = {}) {
  if (!map) return Promise.resolve();
  map.stop(); syncPad(true); // the bounds are fitted inside the map's padding
  let cam = null;
  try { cam = map.cameraForBounds([[bbox[0], bbox[1]], [bbox[2], bbox[3]]], { padding: 8, maxZoom, pitch, bearing }); } catch (e) { /* too small */ }
  if (!cam) return Promise.resolve();
  return go({ ...cam, pitch, bearing });
}

export async function toCountry(bbox) {
  if (reviveP) await reviveP.catch(() => {});
  return fit(bbox, { maxZoom: 7.5 });
}

/** An area: framed and tilted to show its relief, from the equator side as a grower would see the slopes. */
export async function toRegion(r) {
  if (reviveP) await reviveP.catch(() => {});
  if (labelsP) await Promise.race([labelsP, new Promise(res => setTimeout(res, 1500))]);
  const b = frames.get(r.id) || r.bbox || (r.xy && [r.xy[0] - 0.08, r.xy[1] - 0.06, r.xy[0] + 0.08, r.xy[1] + 0.06]);
  if (!b) return Promise.resolve();
  const span = Math.max(b[2] - b[0], b[3] - b[1]);
  const pitch = span > 3 ? 20 : span > 0.8 ? 42 : 58;
  // north stays up everywhere: southern regions used to open turned south-up (to look at the slopes from the equator side),
  // which read as a bug (review); exactly 0, so the compass needle opens pointing straight up
  const bearing = 0;
  return fit(b, { pitch, bearing, maxZoom: r.bsrc === 'approx' ? 11 : 14 });
}

export function resize() {
  if (!map) return;
  const c = map.getContainer();
  if (!c || !c.clientWidth || !c.clientHeight) return;
  try { map.resize(); } catch {}
  syncPad();
}
export async function ensureAlive(restoreViewObj) {
  if (reviveP) {
    const ok = await reviveP.catch(() => false);
    if (map && restoreViewObj) restoreView(restoreViewObj);
    if (map) { map.setPixelRatio?.(sharpness()); resize(); map.triggerRepaint?.(); }
    return !!ok;
  }
  const cv = map?.getCanvas?.();
  let gl = null;
  try { gl = map?.painter?.context?.gl || (cv && (cv.getContext('webgl2') || cv.getContext('webgl'))); } catch {}
  const dead = !map || mapContextLost || !!gl?.isContextLost?.();
  if (dead && containerEl && initOpts) {
    const prevSel = { ...sel };
    const nextOpts = {
      ...initOpts,
      dark: curDark,
      ...(restoreViewObj ? {
        center: restoreViewObj.center,
        zoom: restoreViewObj.zoom,
        pitch: restoreViewObj.pitch,
        bearing: restoreViewObj.bearing,
      } : {}),
    };
    reviveP = (async () => {
      try { map?.remove(); } catch {}
      map = null; mapContextLost = false;
      await init(containerEl, nextOpts);
      select(prevSel);
      if (restoreViewObj) restoreView(restoreViewObj);
      resize();
      map?.triggerRepaint?.();
      return true;
    })().catch(err => {
      console.warn('Map revive failed', err);
      return false;
    }).finally(() => { reviveP = null; });
    return reviveP;
  }
  if (map) {
    map.setPixelRatio?.(sharpness());
    resize();
    if (restoreViewObj) restoreView(restoreViewObj);
    map.triggerRepaint?.();
    requestAnimationFrame(() => {
      if (!map) return;
      resize();
      map.triggerRepaint?.();
      requestAnimationFrame(() => map?.triggerRepaint?.());
    });
  }
  return !dead;
}
/** The exact map view, kept while the 3D study covers the map and put back after (review: Napa came back wider). */
export function saveView() { return map ? { center: map.getCenter(), zoom: map.getZoom(), pitch: map.getPitch(), bearing: map.getBearing(), padding: map.getPadding() } : null; }
export function restoreView(v) { if (map && v) map.jumpTo(v); }
export function zoomBy(d) { map?.easeTo({ zoom: map.getZoom() + d, duration: motion() ? 250 : 0 }); }
export function panBy(dx, dy) { map?.panBy([dx, dy], { duration: motion() ? 200 : 0 }); }
export function rotateBy(d) { map?.easeTo({ bearing: map.getBearing() + d, duration: motion() ? 250 : 0 }); }
export function pickCentre() {
  if (!map) return null;
  const c = map.getCanvas();
  return pick({ x: c.clientWidth / 2, y: c.clientHeight / 2 });
}
