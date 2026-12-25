// Climate figures of an area, for the panel and the growing season. Most areas carry them in the meta.json of their terrain
// tile. For the areas in data/web/climate.json those older averages took in mountains or cold land without vines, so their
// figures are replaced here by averages over the mapped vineyards, or left off with the reason (10.182).
// Built by pipeline/src/climate_vineyards.py. The old figures are never shown when the new ones can't be read.
import { getJSON, tileBase } from './util.js';

const READ = '2026-12-24';
const TERRACLIMATE_11 = { url: 'https://doi.org/10.5281/zenodo.23961197', title: 'TerraClimate v1.1 (Abatzoglou, Hegewisch, Yin and Kalashnikov 2026, Scientific Data; CC BY 4.0)', publisher: 'University of California Merced', accessed: READ };
export const VINEYARD_SOURCES = [TERRACLIMATE_11,
  { url: 'https://chelsa-climate.org/', title: 'CHELSA V2.1 monthly climatologies 1981–2010 (Karger et al. 2017, Sci Data 4:170122; CC BY 4.0)', publisher: 'WSL', accessed: READ },
  { url: 'https://www.openstreetmap.org/copyright', title: 'Vineyard parcels © OpenStreetMap contributors (ODbL 1.0), as released by Overture Maps on 16 December 2026', publisher: 'OpenStreetMap', accessed: READ }];
const STATIONS = { url: 'https://www.meteoswiss.admin.ch/services-and-publications/applications/ext/climate-climsheet.html', title: 'Climate normals per station 1991–2020', publisher: 'MeteoSwiss', accessed: READ };
const n = x => Number(x).toLocaleString('en-US');
const NA = { none: 'no vineyard is mapped inside its official outline on the open map', few: (p, ha) => `only ${p === 1 ? 'one small vineyard is' : `${p} small vineyards are`} mapped inside its official outline (${n(ha)} ha), too few for a fair average` };

/** The yearly rain an official wine body gives for an area, where the climate maps say something else (10.185). */
export function officialRain(id, all) {
  const r = all.rain_official?.[id];
  return r ? { text: `${r[0]}, as given by ${r[1]}`, source: { url: r[3], title: r[2], publisher: r[1], accessed: r[4] } } : null;
}

/** The climate record of one area in the shape the panel and the season read. Exported for the checks. */
export function vineyardClimate(id, all) {
  const off = all.off[id], a = all.areas[id];
  if (off) return { na: `The climate figures are left off: ${off[0] ? NA.few(off[0], off[1]) : NA.none}. An average over the whole area would describe land without vines.` };
  if (!a) return null;
  const [gst, gdd, hi] = a.v, s = all.stations, rain = officialRain(id, all);
  return {
    vineyards: true, margin_c: s.max, period: '1991–2020', dataset: 'TerraClimate v1.1, squares of about 4 km, moved to the height of the vineyards with CHELSA V2.1, squares of about 1 km',
    gst_c: gst[0], gdd_winkler: gdd[0], huglin: hi[0], koppen: a.k,
    interannual_sd: { gst_c: gst[1], gdd_winkler: gdd[1], huglin: hi[1] },
    monthly_tmean_c: a.t,
    rain_official: rain,
    rain_na: `${rain ? 'No figure from climate maps is shown' : 'Not available'}. Checked against official weather stations, the same method gave ${all.rain.map(([p, x]) => `${x}% too much rain in ${p}`).join(' and ')}${rain ? '' : ', so no rain figure is shown here'}`,
    koppen_na: 'Not available. A little more or less rain or winter warmth would change the type here, and neither could be confirmed',
    method: { gdd: 'Sum over the seven growing-season months of max(0, monthly mean − 10 °C) × days, worked out for each year', weighting: `averaged over the ${n(a.n)} vineyards mapped inside the official outline (${n(a.ha)} ha, ${n(a.m[0])} to ${n(a.m[2])} m, on average ${n(a.m[1])} m), larger vineyards counting more` },
    check: `the same method was compared with ${s.n} weather stations in and around the Swiss Alps: every season mean was within ${s.max} °C, and the heat sums within ${s.gdd} %.${/^ch-/.test(id) ? '' : ' No station in this area was checked.'} The two climate maps named under Dataset can’t confirm each other, because the first is built on the second`,
    sources: [...VINEYARD_SOURCES, STATIONS, ...(rain ? [rain.source] : [])],
  };
}

/** The sources of a terrain tile, without the older climate maps where this area no longer shows their figures. */
export const tileSources = (meta, id) => {
  const cl = meta.members?.[id]?.climate;
  return cl?.vineyards || cl?.na ? meta.sources.filter(s => !/climatologylab\.org|chelsa-climate\.org/.test(s.url)) : meta.sources;
};

/** meta.json of a terrain tile, with the climate of the listed areas replaced. */
export async function tileMeta(tile) {
  const [meta, all] = await Promise.all([tileBase(tile).then(b => getJSON(`${b}meta.json`)), getJSON('data/web/climate.json').catch(() => null)]);
  if (!meta?.members) return meta;
  const members = {};
  for (const [id, m] of Object.entries(meta.members)) {
    const cl = !m.climate ? null : all ? vineyardClimate(id, all) : { na: 'The climate figures could not be loaded. Check your connection, then open this page again.' };
    if (!cl) {
      const rain = all && m.climate && officialRain(id, all);
      members[id] = rain ? { ...m, climate: { ...m.climate, rain_official: rain, sources: [...m.climate.sources, rain.source] } } : m;
      continue;
    }
    members[id] = { ...m, climate: cl };
    const st = m.elevation_stats;
    if (st?.vineyard && st.vineyard.alt_min_m == null) members[id].elevation_stats = { ...st, vineyard: { ...st.vineyard, note: `These heights describe the whole area inside the outline${cl.vineyards ? '. The heights of the vineyards are given with the climate above' : ', not its vineyards'}.` } };
  }
  return { ...meta, members };
}
