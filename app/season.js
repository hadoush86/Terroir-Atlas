// Terroir Atlas: the growing season of a region (v10.23, Dec 2026).
// Stage dates come from published temperature models run on the region's own climate normals:
//   flowering and véraison: GFV model (Grapevine Flowering Véraison), heat sum of the daily mean temperature above
//     0 °C counted from the 60th day of the year (1 March);
//   sugar ripeness (200 g/L): GSR model (Grapevine Sugar Ripeness), the same heat sum counted from day 91 (1 April);
//   F* values for Sauvignon blanc: flowering 1282, véraison 2528, 200 g/L sugar 2820 °C·days.
// Source: Parker, García de Cortázar-Atauri, Trought, Destrac, Agnew, Sturman, van Leeuwen (2020), OENO One 54(4),
// doi 10.20870/oeno-one.2020.54.4.3861, citing Parker et al. 2013 (GFV values) and Parker et al. 2020 (GSR).
// Southern Hemisphere: the source gives only the northern start days; the atlas counts from 1 September and
// 1 October (six months later). That shift is the atlas's own assumption and is labelled as such.
// Daily temperatures: the 12 monthly means (TerraClimate 1991-2020) joined by straight lines through mid-month.
export const REF = { grape: 'Sauvignon blanc', flo: 1282, ver: 2528, sug: 2820 };
const MID = [15, 45, 74, 105, 135, 166, 196, 227, 258, 288, 319, 349]; // mid-month, day of year (from 0)
export function daily(tm) {
  const out = new Float32Array(365);
  for (let d = 0; d < 365; d++) {
    let i = MID.findIndex(m => m > d); if (i < 0) i = 12;
    const a = (i + 11) % 12, b = i % 12, da = MID[a] - (a > i - 1 ? 365 : 0), db = MID[b] + (i === 12 ? 365 : 0);
    const t = (d - da) / (db - da); out[d] = tm[a] + (tm[b] - tm[a]) * t;
  }
  return out;
}
/** Days counted from the season start (0 = 1 January in the north, 1 July in the south). */
export function model(tm, lat) {
  if (!tm || tm.length !== 12) return null;
  const south = lat < 0, T = daily(tm), off = south ? 181 : 0; // season day s is calendar day (s + off) % 365
  const at = s => T[(s + off) % 365];
  const run = (start, F) => { let h = 0; for (let s = start; s < 365; s++) { h += Math.max(0, at(s)); if (h >= F) return s; } return null; };
  const s0 = 59, s1 = 90; // 1 March and 1 April (north); with the offset, 29 August and 29 September... see below
  // in the south the start days are 1 September (day 243) and 1 October (day 273) of the calendar
  const g0 = south ? 243 - off : s0, r0 = south ? 273 - off : s1;
  const heat = new Float32Array(365), sug = new Float32Array(365);
  for (let s = 0, h = 0, k = 0; s < 365; s++) { if (s >= g0) h += Math.max(0, at(s)); if (s >= r0) k += Math.max(0, at(s)); heat[s] = h; sug[s] = k; }
  return { south, off, temp: s => at(((s % 365) + 365) % 365), heat, sug, start: g0, flo: run(g0, REF.flo), ver: run(g0, REF.ver), ripe: run(r0, REF.sug) };
}
/** A season day as a calendar date label. */
export function label(s, m, opt = { day: 'numeric', month: 'short' }) {
  const d = new Date(Date.UTC(2025, 0, 1 + ((s + m.off) % 365)));
  return d.toLocaleDateString(undefined, { ...opt, timeZone: 'UTC' });
}
/** Today as a season day. */
export function today(m) {
  const n = new Date(), j = Math.floor((Date.UTC(2025, n.getMonth(), n.getDate()) - Date.UTC(2025, 0, 1)) / 864e5);
  return ((j - m.off) % 365 + 365) % 365;
}
