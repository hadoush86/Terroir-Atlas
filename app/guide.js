// First-run tour (five cards) and the full guide (#/help), rewritten for v10.16 (16 Dec 2026, owner request: more polished,
// more informative, "as a wine master and a developer"). The tour shows once per device (localStorage 'ta-onboarded') and
// can be replayed from Settings. Every statement about the data matches what the app actually does; general viticulture
// is stated only where it is textbook knowledge, and the climate thresholds are the ones panel.js uses.
import { esc } from './util.js';

const fine = () => matchMedia('(pointer: fine)').matches; // mouse/trackpad vs touch wording

// line icons in the same stroke style as the tool rail
const I = {
  globe: '<circle cx="12" cy="12" r="8.5"/><path d="M3.5 12h17M12 3.5c2.6 2.4 3.9 5.2 3.9 8.5s-1.3 6.1-3.9 8.5c-2.6-2.4-3.9-5.2-3.9-8.5S9.4 5.9 12 3.5z"/>',
  terrain: '<path d="M2.5 19l6-9 4 5.5 2.6-3.5 6.4 7z"/><path d="M8.5 10l1.6 2.4"/><circle cx="17" cy="6" r="1.8"/>',
  search: '<circle cx="10.5" cy="10.5" r="6"/><path d="M15 15l5.5 5.5"/>',
  glass: '<path d="M7 3h10l-1 7a4 4 0 0 1-8 0z"/><path d="M12 14v6M8.5 20.5h7"/>',
  hand: '<path d="M8 13V5.5a1.5 1.5 0 0 1 3 0V11m0-1.5V4a1.5 1.5 0 0 1 3 0v6m0-1a1.5 1.5 0 0 1 3 0v2m0-.5a1.5 1.5 0 0 1 3 0V15a6 6 0 0 1-6 6h-1.5a6 6 0 0 1-4.7-2.3L5 15.5a1.6 1.6 0 0 1 2.4-2.1L8 14"/>',
};
const icon = k => `<svg viewBox="0 0 24 24" width="30" height="30" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">${I[k]}</svg>`;

function steps() {
  const t = !fine(), tap = t ? 'Tap' : 'Click';
  return [
    { ill: 'glass', kicker: 'Welcome', title: 'Terroir Atlas',
      body: `<p class="pts">Every wine region on the ground it comes from: satellite imagery over measured elevation, with the climate,
        soils and wine law behind each name.</p>` },
    { ill: 'globe', kicker: 'The map', title: 'One map, from the globe to the vineyard',
      body: `<ul class="pts">
        <li><b>Drag</b> to move, <b>${t ? 'pinch' : 'scroll'}</b> to come closer${t ? ', and two fingers to tilt and turn' : '; right-drag tilts and turns'}. ${tap} a country, a name or an area to open it.</li>
        <li>Each area is marked with a pin. In <b>Expert</b>, the <b>Borders</b> button draws the outlines, with a key saying which are official maps and which are estimated.</li>
        <li>The relief is real everywhere: tilt the map and the slopes stand up.</li>
        <li>The photo strip at the bottom lists every country, then every area inside it.</li></ul>` },
    { ill: 'terrain', kicker: 'The land', title: 'Read the terrain',
      body: `<ul class="pts beginner-only">
        <li>Tilt the map and the hills stand up, so you can see which vineyards sit on a slope and which on flat land.</li>
        <li>Each region page describes the place and its weather in plain words.</li>
        <li>Switch to <b>Expert</b> when you want the soil, slope and aspect maps.</li></ul>
      <ul class="pts expert-only">
        <li>In <b>Expert</b> mode, every region opens a <b>3D study</b>: a human-scale vineyard row moving through the seven principal BBCH growing-season stages (00–97), plus terrain layers where elevation data exist.</li>
        <li>Its terrain layers show <b>vineyards</b>, <b>soil</b>, <b>slope</b> and <b>aspect</b>, the four things a grower reads first.</li>
        <li><b>Profile</b> cuts a cross-section between two points; <b>Window</b> shows the terrain at eye level, in its own light (Expert).</li></ul>` },
    { ill: 'search', kicker: 'Find', title: 'Search, filter, compare',
      body: `<ul class="pts">
        <li>Search knows regions, villages and grapes under all their names: try Spätburgunder, Cannonau or Bekaa.</li>
        <li>Filter by grape, soil, warmth, altitude or classification, then sort the list or save it as a spreadsheet.</li>
        <li>The <b>Explore</b> menu at the top opens countries, wine styles, grape families and the glossary.</li>
        <li>Put regions side by side with <b>Compare</b>: climate, terrain and the grapes each one allows.</li></ul>` },
    { ill: 'hand', kicker: 'Yours', title: 'Make room for the map',
      body: `<ul class="pts">
        <li>${tap} the <b>‹</b> on any panel to fold it into a small pill; ${tap.toLowerCase()} the pill to open it again. The atlas remembers.</li>
        <li><b>Beginner</b> keeps pages short; <b>Expert</b> adds rule texts, raw values and sources.</li>
        <li>Add it to your Home Screen to use it like an app. Places you save for offline work with no signal.</li></ul>` },
  ];
}

let dlg, i = 0;
function render() {
  const s = steps(), st = s[i];
  dlg.innerHTML = `<div class="ill" aria-hidden="true">${icon(st.ill)}</div><p class="kick">${esc(st.kicker)}</p><h2 id="tour-title" class="dt">${esc(st.title)}</h2>${st.body}
    <div class="dots" aria-hidden="true">${s.map((_, k) => `<i class="${k === i ? 'on' : ''}"></i>`).join('')}</div>
    <p class="sr-only" aria-live="polite">Step ${i + 1} of ${s.length}</p>
    <div class="nav"><button class="btn" data-t="skip">${i === s.length - 1 ? 'Close' : 'Skip'}</button>
    <span>${i > 0 ? '<button class="btn" data-t="prev">Back</button> ' : ''}<button class="btn primary" data-t="next">${i === s.length - 1 ? 'Start exploring' : 'Continue'}</button></span></div>`;
  dlg.querySelector('[data-t="next"]').focus();
}
function done() { try { localStorage.setItem('ta-onboarded', '1'); } catch {} dlg.close(); }

export function startTour() {
  dlg = document.getElementById('tour');
  i = 0; render();
  if (!dlg.open) dlg.showModal();
  dlg.querySelector('[data-t="next"]').focus();
}
export function maybeTour() {
  if (location.hash && location.hash !== '#' && location.hash !== '#/') return;
  let seen = false; try { seen = !!localStorage.getItem('ta-onboarded'); } catch {}
  if (!seen) startTour();
}
document.addEventListener('click', e => {
  const b = e.target.closest('#tour [data-t]'); if (!b) return;
  const n = steps().length, a = b.dataset.t;
  if (a === 'skip' || (a === 'next' && i === n - 1)) return done();
  i = Math.max(0, Math.min(n - 1, i + (a === 'next' ? 1 : -1))); render();
});
document.addEventListener('keydown', e => {
  if (!dlg?.open) return;
  if (e.key === 'ArrowRight') dlg.querySelector('[data-t="next"]').click();
  if (e.key === 'ArrowLeft') dlg.querySelector('[data-t="prev"]')?.click();
});
document.addEventListener('close', e => { if (e.target.id === 'tour') { try { localStorage.setItem('ta-onboarded', '1'); } catch {} } }, true);

/** Full guide, shown in the sheet at #/help. Sections fold, like the panels on the map. */
export function guideHTML() {
  const t = !fine();
  const tap = t ? 'Tap' : 'Click';
  const sec = (title, body, open = false) => `<details class="fold guide"${open ? ' open' : ''}><summary>${title}</summary>${body}</details>`;
  return `<h2 class="dt">The Terroir Atlas guide</h2>
  <p class="sub">How to read a wine region from its land, and how this atlas is made.</p>
  <p><button class="rowbtn" data-guide="tour">▶︎ Replay the quick tour</button></p>

  ${sec('Why terrain', `
  <p>A wine name is a promise about a place. Behind every appellation is a combination of sun, warmth, water and rock that a
  grower learns over decades, and most of it can be read from the land itself: how high the vines sit, which way the slope
  faces, how fast water and cold air run off it, and what the soil underneath can hold.</p>
  <p>The atlas puts each region on its real ground so you can see those things directly, then backs them with numbers:
  climate indices used in viticulture, soil groups, and the region's legal rules. You can open a region as a sommelier
  would, through its grapes and its official wine description, or as a grower would, through its slopes.</p>`, true)}

  ${sec('Moving around', `
  <dl>
    <dt>Globe</dt><dd>${t ? 'Drag with one finger to turn; pinch to zoom' : 'Drag to turn; scroll or pinch the trackpad to zoom'}.
      The globe turns more slowly as you come closer, so you can aim.</dd>
    <dt>Terrain</dt><dd>${t ? 'One finger orbits; two fingers move the map; pinch zooms towards your fingers'
      : 'Drag orbits; right-drag or Shift-drag moves the map; scroll zooms towards the pointer'}. The camera stays above the horizon.</dd>
    <dt>Back</dt><dd>The <b>‹</b> button goes up one level. Every view has its own address, so the browser's back button,
      bookmarks and shared links all work.</dd>
    <dt>Panels</dt><dd>${tap} the <b>‹</b> on the photo strip, the layer bar, the map key or the side panel to fold it into a small pill,
      and ${tap.toLowerCase()} the pill to bring it back. ${tap} the large title to shorten it. On small screens the layers and the key start folded.
      Your choices are kept on this device.</dd>
    <dt>Keyboard</dt><dd>Tab reaches every control, Esc closes dialogs, and the arrow keys step through the tour.
      The map's places are also listed for screen readers.</dd>
  </dl>`)}

  ${sec('Reading the map', `
  <ul class="list">
    <li>It is one continuous map. From space only the 46 wine countries are named; come closer and each wine area’s name appears.
      Larger areas are named first, sub-regions and villages when there is room, single climats when you are close.</li>
    <li>Borders are off at first: each area has a pin. In <b>Expert</b>, the <b>Borders</b> button draws the outlines. A <b>solid line</b> is an
      official map, a <b>dashed line</b> is drawn from the area’s official list of villages, and a <b>dotted line</b> is an estimated position.
      Sea and lakes are drawn over the lines, so no border cuts across water.</li>
    <li>Names in <b>bold</b> have an official outline; names in <i>italics</i> have only a position (a register's centre point or an approximate
      place), because no reliable outline exists. The atlas does not draw borders it cannot source.</li>
    <li>Rivers, towns and roads come in quietly as you zoom, so the land and the appellations lead.</li>
    <li>The photo strip lists all countries, each with a landmark photo; inside a country, each area shows its own satellite image.</li>
    <li>${tap} the ☆ on any page to keep it in your favourites. They stay on this device.</li>
  </ul>`)}

  ${sec('Reading the land like a grower', `
  <p class="beginner-only">Open a region and tilt the map to see its slopes. These are the things a grower looks at first.</p>
  <p class="expert-only">Open a region and tilt the map to see its slopes. Every region also opens a <b>3D study</b> with the human-scale vineyard growing season (BBCH 00–97) and, where elevation data exist, terrain layers showing the four things a viticulturist looks at first.</p>
  <dl>
    <dt>Slope</dt><dd>Steeper ground drains water quickly and lets cold night air flow away downhill, so slopes escape the frost
      that settles in valley floors. Steep sites are worked by hand, and the steepest are terraced.</dd>
    <dt>Aspect</dt><dd>The direction a slope faces decides how much sun it gets. In the northern hemisphere south- and south-east-facing
      slopes are the warmest; in the southern hemisphere it is north and north-east. East-facing sites catch the gentle morning sun;
      west-facing sites take the hottest part of the afternoon.</dd>
    <dt>Elevation</dt><dd>Air cools by roughly 0.6 °C for every 100 m of height. Higher vineyards ripen later and keep more acidity,
      which is why growers in warm countries climb.</dd>
    <dt>Soil</dt><dd>What matters most to the vine is how much water the soil holds and how freely it drains. The soil layer shows the
      most probable soil group from ISRIC SoilGrids, a 250 m model: good for the broad picture, too coarse to show terraces or the
      parent rock that defines many crus.</dd>
    <dt>Vineyards</dt><dd>Mapped vineyard parcels from OpenStreetMap, highlighted on the imagery. The topography figures on the page
      (altitude band, slope, main aspects) are measured inside these parcels, where they exist.</dd>
    <dt>Profile</dt><dd>${tap} two points to draw the elevation cross-section between them: the quickest way to see a hillside's shape.</dd>
  </dl>
  <p class="note">The relief is exaggerated so that gentle slopes stay readable; the badge "Vertical ×" says by how much. White outlines are the
  sub-zones of the region you opened; thin light outlines are neighbouring appellations on the same terrain.</p>`)}

  ${sec('Climate numbers', `
  <p>Each region's climate is summarised with the indices wine science uses, calculated for the growing season (April to October
  in the northern hemisphere, October to April in the southern).</p>
  <dl>
    <dt>Growing-season temperature</dt><dd>The average temperature of those seven months (Jones 2006). Cool: 13–15 °C, intermediate: 15–17 °C,
      warm: 17–19 °C, hot: 19–21 °C. Each band suits different grapes: Pinot Noir and Riesling sit in the cool bands, Grenache and Shiraz in the warm ones.</dd>
    <dt>Winkler degree-days</dt><dd>The sum of each day's warmth above 10 °C, the point below which the vine barely grows. The page names the
      Winkler region, from Ia (very cool) to V (hot).</dd>
    <dt>Huglin index</dt><dd>A heat sum that weights daytime temperatures and day length, so it separates sunny high-latitude sites better (Expert mode).</dd>
    <dt>Rain</dt><dd>Annual and growing-season rainfall: a guide to disease pressure and to whether vines need irrigation.</dd>
  </dl>
  <p class="note">Climate values come from TerraClimate (about 4 km grid) and CHELSA (about 1 km), averaged over the region, or over its mapped vineyards where the region
  takes in mountains. They describe the region, not a single slope. Expert mode says how each figure was checked.</p>`)}

  ${sec('Wine law, in plain words', `
  <p>Each region page starts with its legal standing. In the European Union a <b>PDO</b> (protected designation of origin) requires
  every grape to come from the named area and the wine to be made there; a <b>PGI</b> (protected geographical indication) needs at
  least 85% of the grapes from the area and allows more freedom. National names sit on top: AOC/AOP in France, DOC and DOCG in Italy,
  DO and DOCa in Spain, and their equivalents elsewhere. Outside the EU the atlas follows each country's own register, such as US AVAs,
  Australian GIs or South Africa's Wine of Origin scheme.</p>
  <p>Every protected name has a <b>product specification</b> (cahier des charges, disciplinare, pliego de condiciones): the permitted grapes,
  yields, ageing and labelling terms. <b>Beginner</b> mode summarises it; <b>Expert</b> mode shows the rule texts, register numbers and dates.</p>`)}

  ${sec('The sommelier’s view', `
  <ul class="list">
    <li><b>From the official specification</b>: the wine descriptions written into the law (colour, aroma, structure), the share each grape may take
      in the blend, and the ageing ladder (for example Crianza, Reserva, Gran Reserva) with the minimum time for each step.
      These are read from the official text and keep the words they rest on. Where the text describes no wine, nothing is shown.</li>
    <li><b>Vintages</b>: ratings appear only where an official body publishes them (for example Rioja's Consejo Regulador), with the source.</li>
    <li><b>Grapes</b>: origin, colour, parentage and synonyms from VIVC, the international grape catalogue, and every region that permits the grape.
      Grape families (Muscat, Malvasia, Pinot and others) gather the related varieties.</li>
    <li><b>Compare</b> puts regions side by side: climate, terrain, grapes and their shares.</li>
  </ul>`)}

  ${sec('Window view and Stand view', `
  <p><span class="expert-only"><b>Window</b> lowers you to eye level over the terrain block, lit by the sun for the region's own time of day (or a classic golden hour), with a soft ambient sound made in the browser; its leaf button opens the human-scale <b>3D study</b> vineyard season. </span>On a foldable held half open like a small laptop, <b>Stand view</b> puts the map on the upright half and the region's local time and details on the flat half. In Settings choose On, Off or Auto; Auto needs the browser to report the fold, which Safari does not, so on iPhone choose On. Opening a foldable plays a short reveal of the place you are looking at.</p>`)}

  ${sec('How the atlas is made', `
  <p><b>The map</b> is one MapLibre GL map drawn in your browser:</p>
  <ul class="list">
    <li><b>Imagery</b>: EOxCloudless 2016, a cloud-free Sentinel-2 mosaic of the whole Earth at 10 m. In France and the United States the
      national aerial photographs take over as you come close (IGN BD ORTHO at 20 cm; USGS National Map), sharp enough to see the vine rows.</li>
    <li><b>Relief</b>: AWS Terrain Tiles (SRTM, GMTED, ETOPO1 and national elevation models), shaded, and raised wherever you tilt.</li>
    <li><b>Borders</b>: every official outline in the atlas in one layer, simplified for each zoom and loaded in one-degree squares as you move,
      so neighbouring appellations meet along the same line.</li>
    <li><b>Context</b>: rivers, towns, roads and country borders from OpenStreetMap, served by OpenFreeMap.</li>
  </ul>
  <p><span class="beginner-only">The figures for each region come from open data:</span><span class="expert-only">Each <b>3D study</b> is a terrain block baked from open data:</span></p>
  <ul class="list">
    <li><b>Elevation</b>: Copernicus DEM GLO-30 (30 m), or GLO-90 where needed, stored losslessly so no height is rounded away.</li>
    <li><b>Imagery</b>: a median of the least cloudy Sentinel-2 L2A scenes from the last five growing seasons. Clouds, cloud shadows and thin cirrus are masked
      pixel by pixel with the scene classification layer, so the image shows the vineyards in leaf, not one particular day.</li>
    <li><b>Soil</b>: ISRIC SoilGrids 2.0. <b>Vineyards</b>: OpenStreetMap. <b>Boundaries</b>: official registers and published boundary data;
      boundaries that are reconstructed or approximate are labelled as such.</li>
    <li><b>Satellite views</b> for areas without an outline use the same imagery method, up to 1,536 pixels across at 10–31 m per pixel.</li>
  </ul>
  <p>The app is a web app built to behave like a native one: WebGL terrain (three.js), shadows baked once per region, and a service worker that
  keeps the app available offline. A place you have opened stays available until the next update; one you save for offline stays until you remove it. Add it to your Home Screen (on iPhone: Share, then Add to Home Screen) and it opens full screen.
  There are no accounts and no tracking: favourites and settings stay in this browser. Grape photos load from Wikimedia when you open a grape.</p>
  <p>Light, Dark or System appearance, Reduce Motion and Reduce Transparency are all respected.</p>`)}

  ${sec('Limits of the data', `
  <p class="note">Climate grids are 1–4 km and the soil model 250 m, so neither can describe a single vineyard parcel.</p>`)}`;
}
