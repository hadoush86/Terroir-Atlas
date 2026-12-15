// Live light: where the sun is over a region right now, and the sky colours that go with it.
// Sun position: the low-precision solar formulas of the US Naval Observatory / Astronomical Almanac (good to about
// 0.1 degree between 1950 and 2050), enough to place the light and the shadows.
import * as THREE from 'three';

const RAD = Math.PI / 180;
/** Sun altitude and azimuth (radians; azimuth clockwise from north) at lon/lat for a Date. */
export function solar(lon, lat, date = new Date()) {
  const d = date.getTime() / 86400000 + 2440587.5 - 2451545.0;            // days since J2000.0
  const g = (357.529 + 0.98560028 * d) * RAD, q = 280.459 + 0.98564736 * d;
  const L = (q + 1.915 * Math.sin(g) + 0.020 * Math.sin(2 * g)) * RAD, e = (23.439 - 0.00000036 * d) * RAD;
  const ra = Math.atan2(Math.cos(e) * Math.sin(L), Math.cos(L)), dec = Math.asin(Math.sin(e) * Math.sin(L));
  const gmst = ((18.697374558 + 24.06570982441908 * d) % 24 + 24) % 24;
  const H = gmst * 15 * RAD + lon * RAD - ra, la = lat * RAD;
  const alt = Math.asin(Math.sin(la) * Math.sin(dec) + Math.cos(la) * Math.cos(dec) * Math.cos(H));
  const az = Math.atan2(-Math.sin(H), Math.tan(dec) * Math.cos(la) - Math.sin(la) * Math.cos(H));
  return { alt, az: (az + 2 * Math.PI) % (2 * Math.PI) };
}
/** Scene direction towards the sun (x east, y up, z south). */
export function sunVector(alt, az) {
  return new THREE.Vector3(Math.sin(az) * Math.cos(alt), Math.sin(alt), -Math.cos(az) * Math.cos(alt)).normalize();
}

// key moments of the day; colours are blended by sun altitude
const P = {
  night:  { zenith: 0x03050c, horizon: 0x141b2c, glow: 0x2c3a5c, floor: 0x07080d, sun: 0x9fb4e6, sunI: 0.5, sky: 0x26304a, gnd: 0x0b0a0e, hemiI: 0.42, exp: 1.25, stars: 1 },
  blue:   { zenith: 0x0e1630, horizon: 0x4a4e6a, glow: 0x9a6e78, floor: 0x15141c, sun: 0xd9a6a0, sunI: 0.9, sky: 0x55607e, gnd: 0x221c1c, hemiI: 0.62, exp: 1.25, stars: 0.35 },
  golden: { zenith: 0x1b2a4c, horizon: 0xd49a6c, glow: 0xffb36b, floor: 0x2a2026, sun: 0xffc184, sunI: 2.6, sky: 0x8fa4c8, gnd: 0x4a3626, hemiI: 1.0, exp: 1.25, stars: 0 },
  day:    { zenith: 0x4f86cf, horizon: 0xd9e4ee, glow: 0xfff1d6, floor: 0xb9b2a6, sun: 0xfff0dc, sunI: 2.8, sky: 0xb9d2f0, gnd: 0x6b5a46, hemiI: 1.15, exp: 1.2, stars: 0 },
};
const stops = [[-12, P.night], [-3, P.blue], [6, P.golden], [22, P.day]];
const C1 = new THREE.Color(), C2 = new THREE.Color();
const mixHex = (a, b, k) => C1.setHex(a).lerp(C2.setHex(b), k).getHex();
/** Palette for a sun altitude (radians), smoothly blended between night, blue hour, golden hour and day. */
export function todPalette(alt) {
  const a = alt / RAD;
  if (a <= stops[0][0]) return { ...stops[0][1] };
  for (let i = 1; i < stops.length; i++) {
    if (a <= stops[i][0]) {
      const [a0, p0] = stops[i - 1], [a1, p1] = stops[i], k = (a - a0) / (a1 - a0), o = {};
      for (const key in p0) o[key] = typeof p0[key] === 'number' && key !== 'sunI' && key !== 'hemiI' && key !== 'exp' && key !== 'stars'
        ? mixHex(p0[key], p1[key], k) : p0[key] + (p1[key] - p0[key]) * k;
      return o;
    }
  }
  return { ...P.day };
}
/** Name of the moment, for the caption. */
export function moment(alt) {
  const a = alt / RAD;
  return a < -12 ? 'Night' : a < -3 ? 'Blue hour' : a < 0 ? 'Dusk light' : a < 8 ? 'Golden hour' : a < 25 ? 'Soft light' : 'Daylight';
}

// time zones of the wine countries; countries that span several zones are split by longitude / latitude
const TZ = { AR: 'America/Argentina/Mendoza', AT: 'Europe/Vienna', BE: 'Europe/Brussels', BG: 'Europe/Sofia', BR: 'America/Sao_Paulo',
  CH: 'Europe/Zurich', CL: 'America/Santiago', CY: 'Asia/Nicosia', CZ: 'Europe/Prague', DE: 'Europe/Berlin', DK: 'Europe/Copenhagen',
  ES: 'Europe/Madrid', FR: 'Europe/Paris', GB: 'Europe/London', GE: 'Asia/Tbilisi', GR: 'Europe/Athens', HR: 'Europe/Zagreb',
  HU: 'Europe/Budapest', IT: 'Europe/Rome', LU: 'Europe/Luxembourg', MD: 'Europe/Chisinau', MT: 'Europe/Malta', NL: 'Europe/Amsterdam',
  NZ: 'Pacific/Auckland', PT: 'Europe/Lisbon', RO: 'Europe/Bucharest', SI: 'Europe/Ljubljana', SK: 'Europe/Bratislava', ZA: 'Africa/Johannesburg',
  UY: 'America/Montevideo', CA: 'America/Toronto', CN: 'Asia/Shanghai', JP: 'Asia/Tokyo', LB: 'Asia/Beirut', TR: 'Europe/Istanbul',
  RS: 'Europe/Belgrade', MK: 'Europe/Skopje', ME: 'Europe/Podgorica', BA: 'Europe/Sarajevo', AL: 'Europe/Tirane', UA: 'Europe/Kyiv',
  AM: 'Asia/Yerevan', AZ: 'Asia/Baku', MA: 'Africa/Casablanca', TN: 'Africa/Tunis', MX: 'America/Mexico_City', PE: 'America/Lima', BO: 'America/La_Paz' };
export function timeZone(c, lon, lat) {
  if (c === 'US') return lon < -140 ? 'Pacific/Honolulu' : lon < -114.6 ? 'America/Los_Angeles'
    : lon < -109 && lat < 37 ? 'America/Phoenix' : lon < -101 ? 'America/Denver' : lon < -87.5 ? 'America/Chicago' : 'America/New_York';
  if (c === 'AU') return lon < 129 ? 'Australia/Perth' : lon < 141 ? 'Australia/Adelaide' : lat < -39.5 ? 'Australia/Hobart'
    : lat > -28.2 ? 'Australia/Brisbane' : 'Australia/Sydney';
  if (c === 'PT') return lon < -24 ? 'Atlantic/Azores' : lon < -15 ? 'Atlantic/Madeira' : TZ.PT;
  if (c === 'ES' && lon < -13) return 'Atlantic/Canary';
  return TZ[c] || null;
}
/** "17:42" in the region's own time, or sun time when the zone is not known. */
export function localClock(c, lon, lat, date = new Date()) {
  const tz = timeZone(c, lon, lat);
  if (tz) {
    try { return { text: new Intl.DateTimeFormat('en-GB', { hour: '2-digit', minute: '2-digit', timeZone: tz }).format(date), exact: true }; } catch (e) { /* unknown zone */ }
  }
  const m = ((date.getUTCHours() * 60 + date.getUTCMinutes() + lon * 4) % 1440 + 1440) % 1440;
  return { text: `${String(Math.floor(m / 60)).padStart(2, '0')}:${String(Math.floor(m % 60)).padStart(2, '0')}`, exact: false };
}
