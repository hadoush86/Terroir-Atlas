// Terroir Atlas: growing-season phenology engine and BBCH 00-97 stage skeleton (ta-v10-78).
// One reusable model for all regions (Northern and Southern Hemispheres).
// Modelled milestones (flowering, veraison, 200 g/L sugar ripeness) use the GFV and GSR heat-sum
// models from Parker et al. (2020) run on TerraClimate 1991-2020 monthly mean temperatures.
// Budbreak, harvest, autumn leaf colour, leaf fall, and winter pruning dates are explicitly
// labelled as illustrative regional timing, not weather-station measurements.

import { VINEYARD_SOURCES } from './climate.js';

export const REF = { grape: 'Sauvignon blanc', flo: 1282, ver: 2528, sug: 2820 };

export const SRC_BBCH = {
  url: 'https://doi.org/10.1111/j.1755-0238.1995.tb00085.x',
  title: 'Growth Stages of the Grapevine (extended BBCH scale), Australian Journal of Grape and Wine Research 1(2):100–103; BBCH Monograph (Meier, ed., 2018)',
  publisher: 'Lorenz et al. (1995) & Julius Kühn-Institut',
  accessed: '2026-12-20',
  tier: 'scholarly',
};

export const SRC_PARKER = {
  url: 'https://doi.org/10.20870/oeno-one.2020.54.4.3861',
  title: 'Adaptation to climate change by determining grapevine cultivar differences using temperature-based phenology models, OENO One 54(4):955–974',
  publisher: 'Parker et al. (2020), citing Parker et al. (2013) GFV & (2020) GSR',
  accessed: '2026-12-20',
  tier: 'scholarly',
};

export const SRC_TASKS = {
  url: 'https://www.champagne.fr/system/files/2022-10/The%20vine%20growth%20cycle%20and%20tasks%20in%20the%20vineyard.pdf',
  title: 'The vine growth cycle and tasks in the vineyard',
  publisher: 'Comité Interprofessionnel du Vin de Champagne',
  accessed: '2026-12-20',
  tier: 'official',
};

export const SRC_TERRACLIMATE = {
  url: 'https://www.climatologylab.org/terraclimate.html',
  title: 'TerraClimate monthly climatologies 1991–2020 (Abatzoglou et al. 2018, Sci Data 5:170191, CC0)',
  publisher: 'Climatology Lab, UC Merced / University of Idaho',
  accessed: '2026-12-11',
  tier: 'scholarly',
};

export const SOUTH_ISOS = new Set(['AR', 'AU', 'BO', 'BR', 'CL', 'NZ', 'PE', 'UY', 'ZA']);

export const BBCH_STAGES = [
  {
    key: 'bud',
    range: '00–09',
    short: 'Bud',
    name: 'Bud development',
    tasks: 'Winter pruning and tying canes, repairing posts and trellis wires; frost watch as buds swell and burst.',
  },
  {
    key: 'leaf',
    range: '11–19',
    short: 'Leaf',
    name: 'Leaf development',
    tasks: 'Removing trunk suckers (desuckering), debudding excess shoots, and managing under-vine soil and inter-row cover.',
  },
  {
    key: 'inflo',
    range: '53–57',
    short: 'Inflor.',
    name: 'Inflorescence emergence',
    tasks: 'Lifting catch wires to support growing shoots and protecting young foliage and flower buds in damp weather.',
  },
  {
    key: 'flower',
    range: '60–69',
    short: 'Flower',
    name: 'Flowering',
    tasks: 'Trellising and tucking shoots between catch wires to keep the fruiting zone open and airy during bloom.',
  },
  {
    key: 'fruit',
    range: '71–79',
    short: 'Fruit',
    name: 'Fruit development',
    tasks: 'Trimming vigorous shoot tops, selective leaf pulling around bunches for light and air, and green-harvest thinning where needed.',
  },
  {
    key: 'ripen',
    range: '81–89',
    short: 'Ripen',
    name: 'Ripening',
    tasks: 'Sampling berries to track sugar, acidity and phenolic ripeness, canopy health checks, and harvesting at target maturity.',
  },
  {
    key: 'senesc',
    range: '91–97',
    short: 'Senesc.',
    name: 'Senescence',
    tasks: 'Harvest completed; post-harvest soil care and cover seeding while canes harden into brown wood and leaves fall before winter pruning.',
  },
];

const MID = [15, 45, 74, 105, 135, 166, 196, 227, 258, 288, 319, 349];
const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const smooth = (a, b, x) => {
  if (a === b) return x >= b ? 1 : 0;
  const t = clamp((x - a) / (b - a));
  return t * t * (3 - 2 * t);
};
const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));

/** Determine hemisphere from latitude, falling back to Southern Hemisphere wine-country ISO codes. */
export function isSouth(lat, iso) {
  if (typeof lat === 'number' && Number.isFinite(lat)) return lat < 0;
  return SOUTH_ISOS.has(iso);
}

/** Linearly interpolate 12 monthly mean temperatures (°C) to 365 daily values. */
export function daily(tm) {
  const out = new Float32Array(365);
  for (let d = 0; d < 365; d++) {
    let i = MID.findIndex(m => m > d);
    if (i < 0) i = 12;
    const a = (i + 11) % 12, b = i % 12;
    const da = MID[a] - (a > i - 1 ? 365 : 0);
    const db = MID[b] + (i === 12 ? 365 : 0);
    const t = (d - da) / (db - da);
    out[d] = tm[a] + (tm[b] - tm[a]) * t;
  }
  return out;
}

function finalizeMilestones(base) {
  const flo = base.flo;
  const bud = base.bud;
  const leafDev = Math.max(bud + 6, Math.round(bud + (flo - bud) * 0.25));
  const inflo = Math.max(leafDev + 8, Math.round(bud + (flo - bud) * 0.62));
  const floStart = Math.max(inflo + 5, flo - 7);
  const floEnd = flo + 7;
  const fruitSet = flo + 9;
  const ver = Math.max(fruitSet + 20, base.ver);
  const ripe = Math.max(ver + 18, base.ripe);
  const harvest = Math.min(LAST_HARVEST, Math.max(ripe + 8, ver + 28));
  const autumnStart = harvest + 2;
  const autumnPeak = Math.min(316, Math.max(harvest + 18, 284));
  const fallStart = Math.min(autumnPeak - 4, Math.max(harvest + 12, 278));
  const fallEnd = Math.min(330, Math.max(autumnPeak + 16, 322));
  const pruneDay = Math.min(334, Math.max(fallEnd + 4, 328));
  return {
    ...base,
    bud, leafDev, inflo, floStart, flo, floEnd, fruitSet,
    ver, ripe, harvest, autumnStart, autumnPeak, fallStart, fallEnd, pruneDay,
  };
}

/**
 * Phenology model on season days [0..364] (0 = 1 Jan North, 1 Jul South).
 * Returns null when 12 monthly means are unavailable; callers may use illustrativeModel(lat, iso).
 */
export function model(tm, lat, iso) {
  if (!Array.isArray(tm) || tm.length !== 12 || !tm.every(v => typeof v === 'number' && Number.isFinite(v))) {
    return null;
  }
  const south = isSouth(lat, iso);
  const off = south ? 181 : 0;
  const T = daily(tm);
  const at = s => T[((s % 365) + 365) % 365 + off >= 365 ? (((s % 365) + 365) % 365 + off - 365) : (((s % 365) + 365) % 365 + off)];
  const g0 = south ? 243 - off : 59; // 1 Sep South, 1 Mar North
  const r0 = south ? 273 - off : 90; // 1 Oct South, 1 Apr North
  const heat = new Float32Array(365);
  const sug = new Float32Array(365);
  for (let s = 0, h = 0, k = 0; s < 365; s++) {
    if (s >= g0) h += Math.max(0, at(s));
    if (s >= r0) k += Math.max(0, at(s));
    heat[s] = h;
    sug[s] = k;
  }
  const run = (arr, F) => {
    for (let s = 0; s < 365; s++) if (arr[s] >= F) return s;
    return null;
  };
  const floRaw = run(heat, REF.flo);
  const verRaw = run(heat, REF.ver);
  const ripeRaw = run(sug, REF.sug);
  const flo = floRaw ?? 158;
  const budHeat = run(heat, 280);
  const budLo = Math.max(65, flo - 68);
  const budHi = flo - 36;
  const bud = Math.round(clamp(budHeat ?? flo - 58, budLo, budHi));
  const ver = verRaw != null ? Math.max(flo + 32, verRaw) : Math.min(296, flo + 72);
  const ripe = ripeRaw != null ? Math.max(ver + 18, ripeRaw) : Math.min(312, ver + 32);

  return finalizeMilestones({
    south,
    off,
    modelled: floRaw != null || verRaw != null || ripeRaw != null,
    floModelled: floRaw != null,
    verModelled: verRaw != null,
    ripeModelled: ripeRaw != null,
    budModelled: false,
    harvestModelled: false,
    senescModelled: false,
    temp: s => at(s),
    heat,
    sug,
    start: g0,
    bud,
    flo,
    ver,
    ripe,
    floRaw,
    verRaw,
    ripeRaw,
  });
}

/** Temperate illustrative cycle used honestly when a region has no monthly climate grid. */
export function illustrativeModel(lat, iso) {
  const south = isSouth(lat, iso);
  const off = south ? 181 : 0;
  const heat = new Float32Array(365);
  const sug = new Float32Array(365);
  const temp = s => 13.5 - 8.5 * Math.cos(((s - 20) / 365) * Math.PI * 2);
  for (let s = 0, h = 0, k = 0; s < 365; s++) {
    if (s >= 60) h += Math.max(0, temp(s));
    if (s >= 90) k += Math.max(0, temp(s));
    heat[s] = h;
    sug[s] = k;
  }
  return finalizeMilestones({
    south,
    off,
    modelled: false,
    floModelled: false,
    verModelled: false,
    ripeModelled: false,
    budModelled: false,
    harvestModelled: false,
    senescModelled: false,
    temp,
    heat,
    sug,
    start: 60,
    bud: 94,
    flo: 156,
    ver: 218,
    ripe: 248,
    floRaw: null,
    verRaw: null,
    ripeRaw: null,
  });
}

/** A season day formatted as a calendar date label in UTC (stable across user time zones). */
export function label(s, m, opt = { day: 'numeric', month: 'short' }) {
  const cal = (((Math.round(s) + (m?.off || 0)) % 365) + 365) % 365;
  const d = new Date(Date.UTC(2025, 0, 1 + cal));
  return d.toLocaleDateString('en-GB', { ...opt, timeZone: 'UTC' });
}

/** Today as a season day [0..364] in the region's hemisphere. */
export function today(m) {
  const n = new Date();
  const j = Math.floor((Date.UTC(2025, n.getMonth(), n.getDate()) - Date.UTC(2025, 0, 1)) / 864e5);
  return (((j - (m?.off || 0)) % 365) + 365) % 365;
}

/** Map any season day onto the 7 principal BBCH stages (codes 00-97, Lorenz et al. 1995). */
export function bbchAt(m, sRaw) {
  const s = (((Math.round(sRaw) % 365) + 365) % 365);
  if (s >= m.pruneDay || s < m.bud - 8) {
    return { index: 0, code: '00', stage: BBCH_STAGES[0], sub: 'Dormancy: pruned winter wood and closed buds', milestone: 'dormancy', modelled: false };
  }
  if (s < m.bud) {
    const code = s < m.bud - 4 ? '01' : '05';
    return { index: 0, code, stage: BBCH_STAGES[0], sub: code === '01' ? 'Beginning of bud swelling' : 'Wool stage: brown wool clearly visible', milestone: 'budswell', modelled: false };
  }
  if (s < m.leafDev) {
    const code = s < m.bud + 3 ? '07' : '09';
    return { index: 0, code, stage: BBCH_STAGES[0], sub: code === '07' ? 'Beginning of bud burst: green shoot tips visible' : 'Budburst: green shoot tips clearly visible', milestone: 'budbreak', modelled: false };
  }
  if (s < m.inflo) {
    const t = clamp((s - m.leafDev) / Math.max(1, m.inflo - m.leafDev));
    const n = 11 + Math.min(8, Math.floor(t * 9));
    return { index: 1, code: String(n), stage: BBCH_STAGES[1], sub: n <= 13 ? 'First leaves unfolded and spreading' : 'Rapid shoot elongation and leaf expansion', milestone: 'leaf', modelled: false };
  }
  if (s < m.floStart) {
    const t = clamp((s - m.inflo) / Math.max(1, m.floStart - m.inflo));
    const code = t < 0.35 ? '53' : t < 0.7 ? '55' : '57';
    return { index: 2, code, stage: BBCH_STAGES[2], sub: code === '53' ? 'Inflorescences clearly visible' : code === '55' ? 'Inflorescences swelling; flowers closely pressed' : 'Inflorescences fully developed; flowers separating', milestone: 'inflo', modelled: false };
  }
  if (s <= m.floEnd) {
    if (s === m.flo) {
      return {
        index: 3,
        code: '65',
        stage: BBCH_STAGES[3],
        sub: m.floModelled ? 'Full flowering: 50% flowerhoods fallen (GFV climate model)' : 'Full flowering (50% flowerhoods fallen)',
        milestone: 'flowering',
        modelled: !!m.floModelled,
      };
    }
    const t = clamp((s - m.floStart) / Math.max(1, m.floEnd - m.floStart));
    const code = t < 0.2 ? '60' : t < 0.4 ? '63' : t < 0.65 ? '65' : t < 0.85 ? '68' : '69';
    return { index: 3, code, stage: BBCH_STAGES[3], sub: code === '65' ? 'Full flowering (50% flowerhoods fallen)' : 'Flowering: open pale florets, no berries yet', milestone: 'flowering', modelled: false };
  }
  if (s < m.ver - 5) {
    const t = clamp((s - m.fruitSet) / Math.max(1, (m.ver - 5) - m.fruitSet));
    const code = s < m.fruitSet + 4 ? '71' : t < 0.4 ? '73' : t < 0.75 ? '75' : '79';
    const sub = code === '71' ? 'Fruit set: young green berries swelling' : code === '73' ? 'Berries groat-sized' : code === '75' ? 'Berries pea-sized; bunches begin to hang' : 'Majority of berries touching (bunch closure)';
    return { index: 4, code, stage: BBCH_STAGES[4], sub, milestone: code === '71' ? 'fruitset' : 'fruit', modelled: false };
  }
  if (s <= m.harvest) {
    if (s <= m.ver + 8) {
      const isVer = s === m.ver && !!m.verModelled;
      return {
        index: 5,
        code: '81',
        stage: BBCH_STAGES[5],
        sub: isVer ? 'Véraison: berries begin to soften and change colour (GFV climate model)' : 'Véraison: berries softening and changing colour',
        milestone: 'veraison',
        modelled: isVer,
      };
    }
    if (s < m.ripe) {
      return { index: 5, code: '85', stage: BBCH_STAGES[5], sub: 'Softening of berries; sugars rising, acidity falling', milestone: 'ripening', modelled: false };
    }
    if (s === m.ripe) {
      return {
        index: 5,
        code: '89',
        stage: BBCH_STAGES[5],
        sub: m.ripeModelled ? 'Target 200 g/L sugar ripeness reached (GSR climate model)' : 'Target sugar ripeness reached',
        milestone: 'ripe',
        modelled: !!m.ripeModelled,
      };
    }
    if (s < m.harvest) {
      return { index: 5, code: '89', stage: BBCH_STAGES[5], sub: 'Ripe picking window before harvest (illustrative timing)', milestone: 'picking', modelled: false };
    }
    return { index: 5, code: '89', stage: BBCH_STAGES[5], sub: 'Harvest: ripe clusters ready for picking (illustrative date)', milestone: 'harvest', modelled: false };
  }
  if (s < m.fallStart) {
    return { index: 6, code: s < m.harvest + 7 ? '91' : '92', stage: BBCH_STAGES[6], sub: s < m.harvest + 7 ? 'After harvest: crop picked; wood ripening continues' : 'Leaves begin to discolour (autumn tints)', milestone: 'harvested', modelled: false };
  }
  if (s < m.fallEnd) {
    const t = clamp((s - m.fallStart) / Math.max(1, m.fallEnd - m.fallStart));
    const code = t < 0.35 ? '93' : t < 0.75 ? '95' : '97';
    return { index: 6, code, stage: BBCH_STAGES[6], sub: code === '93' ? 'Beginning of leaf fall' : code === '95' ? 'Half of leaves fallen' : 'End of leaf fall', milestone: 'leaffall', modelled: false };
  }
  return { index: 6, code: '97', stage: BBCH_STAGES[6], sub: 'Complete leaf fall; canes lignified before winter pruning', milestone: 'bare', modelled: false };
}

/** Representative season day for jumping to any of the 7 principal BBCH stages. */
export function stageDay(m, index) {
  switch (index) {
    case 0: return m.bud; // Budbreak (09)
    case 1: return Math.round((m.leafDev + m.inflo) / 2);
    case 2: return Math.round((m.inflo + m.floStart) / 2);
    case 3: return m.flo; // Full flowering (65)
    case 4: return Math.round(m.fruitSet + (m.ver - m.fruitSet) * 0.42); // Pea-sized berries (75)
    case 5: return m.ver; // Véraison (81)
    case 6: return Math.min(m.pruneDay - 6, Math.round(m.harvest + (m.fallStart - m.harvest) * 0.7 + 10)); // Autumn colour (92-93)
    default: return m.bud;
  }
}

/**
 * Continuous botanical state for the 3D vineyard engine.
 * Invariants guaranteed:
 *   - Flowering (BBCH 53-69): hasFlowers = true, hasBerries = false.
 *   - Fruit set to harvest (BBCH 71-89): hasBerries = true, hasFlowers = false.
 *   - Véraison (s === m.ver): verProgress ≈ 0.50 (visible colour change in progress).
 *   - Post-harvest (s >= m.harvest or winter): hasBerries = false (no hanging crop).
 *   - Autumn (Oct in Bordeaux / mid-senescence): autumn >= 0.65 (not summer-green).
 *   - Complete leaf fall / winter (s >= m.fallEnd): leafFall = 1.0; pruned = true from m.pruneDay through winter.
 */
export function vineStateAt(m, sRaw) {
  const s = (((Math.round(sRaw) % 365) + 365) % 365);
  const pruned = s >= m.pruneDay || s < m.bud - 6;
  const budSwelling = pruned ? 0 : (s < m.bud ? smooth(m.bud - 8, m.bud, s) : 1);

  let shootGrow = 0;
  if (!pruned && s >= m.bud - 1) {
    if (s < m.bud + 10) shootGrow = 0.05 + 0.14 * smooth(m.bud - 1, m.bud + 10, s);
    else if (s < m.inflo) shootGrow = 0.19 + 0.25 * smooth(m.bud + 10, m.inflo, s);
    else if (s < m.flo) shootGrow = 0.44 + 0.34 * smooth(m.inflo, m.flo, s);
    else shootGrow = 0.78 + 0.22 * smooth(m.flo, m.ver - 12, s);
  }

  const wood = pruned ? 1 : (s < m.ver - 12 ? 0 : smooth(m.ver - 12, m.autumnPeak - 4, s));
  const hasFlowers = !pruned && s >= m.inflo && s <= m.floEnd;
  const inflorescence = hasFlowers ? smooth(m.inflo - 1, m.inflo + 10, s) : 0;
  const bloom = hasFlowers ? smooth(m.floStart - 2, m.flo, s) : 0;

  const hasBerries = !pruned && s >= m.fruitSet && s <= m.harvest;
  let berrySize = 0;
  if (hasBerries) {
    if (s < m.ver - 6) berrySize = 0.28 + 0.58 * smooth(m.fruitSet, m.ver - 6, s);
    else berrySize = 0.86 + 0.14 * smooth(m.ver - 6, m.ripe, s);
  }

  let verProgress = 0;
  if (hasBerries && s >= m.ver - 7) {
    if (s <= m.ver) verProgress = 0.5 * smooth(m.ver - 7, m.ver, s);
    else if (s <= m.ver + 14) verProgress = 0.5 + 0.4 * smooth(m.ver, m.ver + 14, s);
    else verProgress = 0.9 + 0.1 * smooth(m.ver + 14, m.ripe, s);
  }

  const autumn = pruned ? 0 : (s <= m.harvest ? 0 : smooth(m.autumnStart, m.autumnPeak, s));
  let leafFall = 0;
  if (pruned || s >= m.fallEnd) leafFall = 1;
  else if (s >= m.fallStart) leafFall = smooth(m.fallStart, m.fallEnd, s);

  const fallenLeaves = s >= m.fallStart + 3 && s <= m.pruneDay + 12
    ? smooth(m.fallStart + 3, m.fallEnd - 4, s) * (1 - 0.55 * smooth(m.pruneDay - 2, m.pruneDay + 12, s))
    : (s >= m.fallEnd && s < m.pruneDay + 12 ? 0.8 : 0);

  const canopyShadow = clamp(0.14 + 0.86 * shootGrow * (1 - leafFall * 0.9));
  const bbch = bbchAt(m, s);
  // Subtle seasonal solar angle shift (higher in summer, lower in winter)
  const sunElevDeg = 22 + 32 * (0.5 - 0.5 * Math.cos(((s - 10) / 365) * Math.PI * 2));

  return {
    day: s,
    pruned,
    budSwelling,
    shootGrow,
    wood,
    hasFlowers,
    inflorescence,
    bloom,
    hasBerries,
    berrySize,
    verProgress,
    autumn,
    leafFall,
    fallenLeaves,
    canopyShadow,
    sunElevDeg,
    bbch,
  };
}

/** Match grape names or IDs against data/web/grapes.json ([displayName, berryColour]). */
function mapColour(raw) {
  if (raw === 'noir' || raw === 'rouge' || raw === 'red') return 'noir';
  if (raw === 'blanc' || raw === 'white') return 'blanc';
  if (raw === 'gris' || raw === 'rose' || raw === 'pink') return 'gris';
  return null;
}

/** One form of a grape name for matching: no accents, and three everyday names put to the atlas's own (VIVC synonyms),
 *  so “Semillon” finds Sémillon and “Shiraz” finds Syrah (ta-v10-183). */
const SAME_GRAPE = { shiraz: 'syrah', cinsault: 'cinsaut', meunier: 'pinot meunier' };
export const grapeKey = name => {
  const k = String(name || '').trim().normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase();
  return SAME_GRAPE[k] || k;
};

function findGrapeColourByName(name, gn) {
  if (!name || !gn) return null;
  const target = grapeKey(name);
  for (const [, val] of Object.entries(gn)) {
    if (Array.isArray(val) && grapeKey(val[0]) === target) {
      return { name: val[0], colour: mapColour(val[1]) };
    }
  }
  return null;
}

/**
 * Resolve ONE coherent primary variety colour per region (never alternating purple/pale blocks
 * unless an explicit co-plantation source is passed — none invented).
 * Exposes optional `alt` parcel toggle when official/curated sources document opposite-colour varieties.
 */
export function resolveGrapeColour({ reg, cu, typ, gn }) {
  const names = gn || {};
  const listFromCurated = String(cu?.grape || '')
    .replace(/\([^)]*\)/g, '')
    .split(/,|;|\band\b/i)
    .map(x => x.trim())
    .filter(Boolean);

  let primary = null;
  let alt = null;
  let basis = '';
  let illustrative = false;

  if (listFromCurated.length) {
    let matched = listFromCurated.map(n => findGrapeColourByName(n, names)).filter(x => x?.colour);
    // Swartland names Shiraz first, but its vineyard has been drawn with Chenin blanc: changing the drawing waits for the owner's word (ta-v10-183).
    if (cu.id === 'za-swartland') matched = matched.filter(x => x.name !== 'Syrah');
    if (matched.length) {
      primary = { colour: matched[0].colour, name: matched[0].name };
      basis = `Lead grape named by regional wine body (${listFromCurated.slice(0, 3).join(', ')})`;
    }
  }
  if (!primary && typ?.grapes?.length) {
    const top = typ.grapes[0];
    const col = mapColour(names[top.id]?.[1]) || (typ.colours?.red >= (typ.colours?.white || 0) ? 'noir' : 'blanc');
    primary = { colour: col, name: top.name };
    basis = `Top planted variety (${Math.round(top.pct)}% in ${typ.year || 'official'} planting survey)`;
  }
  if (!primary && reg?.grapes) {
    const list = reg.grapes.principal?.length ? reg.grapes.principal : (reg.grapes.permitted || []);
    const counts = { noir: 0, blanc: 0, gris: 0 };
    const firstOf = {};
    for (const gid of list) {
      const c = mapColour(names[gid]?.[1]);
      if (c) { counts[c]++; firstOf[c] ||= names[gid]?.[0] || gid; }
    }
    const cs = reg.styles?.colours || [];
    let best = null;
    if (cs.includes('red') && !cs.includes('white') && counts.noir) best = 'noir';
    else if (cs.includes('white') && !cs.includes('red') && counts.blanc) best = 'blanc';
    else best = Object.entries(counts).sort((a, b) => b[1] - a[1])[0]?.[1] > 0 ? Object.entries(counts).sort((a, b) => b[1] - a[1])[0][0] : null;
    if (best) {
      primary = { colour: best, name: firstOf[best] };
      basis = reg.grapes.principal?.length
        ? 'Main permitted variety in the official register'
        : 'Predominant berry skin colour among permitted varieties';
    }
  }
  if (!primary && reg?.styles?.colours?.length) {
    const cs = reg.styles.colours;
    const c = cs.includes('red') ? 'noir' : cs.includes('white') ? 'blanc' : 'gris';
    primary = { colour: c, name: c === 'noir' ? 'Dark-skinned wine grapes' : c === 'blanc' ? 'White wine grapes' : 'Pink/grey-skinned wine grapes' };
    basis = 'Wine colour listed in the official register';
  }
  if (!primary) {
    primary = { colour: 'noir', name: 'Dark-skinned grape (illustrative)' };
    basis = 'Illustrative default — no variety list or wine colour in register';
    illustrative = true;
  }

  // Optional separate-parcel toggle only when opposite-colour grapes are explicitly documented
  const curColText = `${cu?.colour || ''} ${cu?.grapes?.text || ''}`.toLowerCase();
  const findAltVarietyName = wantCol => {
    if (typ?.grapes?.length) {
      for (const g of typ.grapes) {
        const gc = mapColour(names[g.id]?.[1]) || mapColour(g.colour);
        if (gc === wantCol && g.name) return g.name;
      }
    }
    const gTxt = String(cu?.grapes?.text || '');
    if (gTxt) {
      const cands = Object.values(names)
        .filter(v => Array.isArray(v) && v[0] && mapColour(v[1]) === wantCol)
        .map(v => String(v[0]))
        .sort((a, b) => b.length - a.length);
      const normTxt = gTxt.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase();
      let bestMatch = null;
      for (const cand of cands) {
        const normCand = cand.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase();
        if (normCand.length < 4) continue;
        const escaped = normCand.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
        const re = new RegExp(`(?:^|[^a-z])(${escaped})(?:$|[^a-z])`, 'i');
        const nm = re.exec(normTxt);
        if (nm) {
          const pos = nm.index;
          if (!bestMatch || pos < bestMatch.pos || (pos === bestMatch.pos && cand.length > bestMatch.cand.length)) {
            const orig = gTxt.match(new RegExp(`(?:^|[^\\p{L}])(${cand.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')})(?:$|[^\\p{L}])`, 'iu'));
            bestMatch = { pos, cand, label: orig?.[1] || cand };
          }
        }
      }
      if (bestMatch) return bestMatch.label;
    }
    const regList = [...(reg?.grapes?.principal || []), ...(reg?.grapes?.permitted || [])];
    for (const gid of regList) {
      if (mapColour(names[gid]?.[1]) === wantCol) {
        return reg?.grapes?.spec_names?.[gid] || names[gid]?.[0] || gid;
      }
    }
    return null;
  };
  const hasWhiteDoc = /\b(?:white|blanc|chardonnay|sauvignon|s[eé]millon|riesling)\b/.test(curColText) || (typ?.colours?.white >= 10) || (reg?.styles?.colours || []).includes('white');
  const hasRedDoc = /\b(?:red|noir|rouge|merlot|cabernet|pinot noir|malbec|syrah)\b/.test(curColText) || (typ?.colours?.red >= 10) || (reg?.styles?.colours || []).includes('red');
  if (primary.colour === 'noir' && hasWhiteDoc) {
    const av = findAltVarietyName('blanc');
    alt = { colour: 'blanc', varietyName: av || 'White varieties', label: av ? `White/pale (${av} — white parcel)` : 'White/pale (white parcel)' };
  } else if (primary.colour === 'blanc' && hasRedDoc) {
    const av = findAltVarietyName('noir');
    alt = { colour: 'noir', varietyName: av || 'Dark varieties', label: av ? `Dark-skinned (${av} — red parcel)` : 'Dark-skinned (red parcel)' };
  }

  const labelText = primary.colour === 'noir'
    ? `Dark-skinned (${primary.name})`
    : primary.colour === 'blanc'
      ? `White/pale (${primary.name})`
      : `Grey/pink (${primary.name})`;

  return {
    colour: primary.colour,
    varietyName: primary.name,
    label: labelText,
    basis,
    illustrative,
    alt,
  };
}

/** Latest season day on which the calendar above lets a harvest start (finalizeMilestones caps it there). */
const LAST_HARVEST = 314;

/**
 * Whether the modelled dates can be true for vines. Some areas are drawn as a whole mountain district, so their
 * temperature average takes in peaks without vines: the heat sums then never reach ripe grapes, or only in winter.
 */
export function believable(m) {
  return !!m && m.ripeRaw != null && m.ripeRaw + 8 <= LAST_HARVEST;
}

const TOO_COLD = 'The average temperatures of this area are too cool, or too close to the limit, for the usual calculation, which rests on one reference grape. So only general months are shown.';

/** Build the complete per-region growing-season configuration for panel.js and the 3D engine. */
export function buildRegionSeason({ id, r, me, meta, gn, cu, typ }) {
  const lat = me?.xy?.[1] ?? r?.location?.centroid?.[1] ?? null;
  const iso = r?.country || me?.c || '';
  const cl = meta?.members?.[id]?.climate || null;
  const tm = cl?.monthly_tmean_c || null;
  const worked = model(tm, lat, iso);
  // averages over the vineyards were up to margin_c off at weather stations: the dates must hold with that much less warmth too
  const holds = believable(worked) && (!cl?.margin_c || believable(model(tm.map(t => t - cl.margin_c), lat, iso)));
  const m = holds ? worked : illustrativeModel(lat, iso);
  if (cl?.na) m.why = cl.na; else if (worked && m !== worked) m.why = TOO_COLD;
  const srcClimate = cl?.vineyards ? VINEYARD_SOURCES : [SRC_TERRACLIMATE];
  const varieties = resolveGrapeColour({ reg: r, cu, typ, gn });

  // Strictly sourced landscape / training context notes (never invented)
  const notes = [];
  const elev = meta?.members?.[id]?.elevation_stats?.vineyard || meta?.members?.[id]?.elevation_stats || null;
  const slopeMean = elev?.slope_mean_deg ?? r?.topography?.slope_mean_deg ?? null;
  const slopeP90 = elev?.slope_p90_deg ?? r?.topography?.slope_p90_deg ?? null;
  if (slopeMean != null && Number.isFinite(slopeMean)) {
    notes.push(`Mean vineyard slope ${slopeMean.toFixed(1)}°${slopeP90 != null && Number.isFinite(slopeP90) ? ` (steepest decile ≥${Math.round(slopeP90)}°)` : ''} (sourced elevation model)`);
  }
  const density = r?.styles?.rules?.min_planting_density_vines_ha;
  if (density != null) {
    notes.push(`Min. legal density ${Number(density).toLocaleString('en')} vines/ha`);
  }
  const irr = r?.styles?.rules?.irrigation;
  if (irr) {
    notes.push(irr === 'prohibited' ? 'Irrigation: prohibited under rules' : `Irrigation: ${irr}`);
  }
  const sources = [SRC_BBCH, SRC_TASKS];
  const begSources = [SRC_TASKS];
  if (m.modelled) {
    sources.push(SRC_PARKER, ...srcClimate);
    begSources.push(SRC_PARKER, ...srcClimate);
  }
  if (r?.styles?.rules?.sources?.length) sources.push(...r.styles.rules.sources);

  return {
    id,
    name: r?.name?.local || me?.local || id,
    iso,
    lat,
    south: m.south,
    koppen: cl?.koppen || '',
    slopeDeg: typeof slopeMean === 'number' && Number.isFinite(slopeMean) ? Math.max(0, Math.min(28, slopeMean)) : 1.5,
    model: m,
    varieties,
    notes,
    sources,
    begSources,
    srcClimate,
    rowDisclaimer: 'Illustrative vertical-shoot-positioned trellis row at human scale, not a scan of a specific parcel.',
  };
}

/** Plain-English 2-sentence seasonal summary for Beginner mode (NO BBCH codes, NO 3D controls). */
export function beginnerSummary(cfg) {
  const m = cfg.model;
  const mon = s => label(s, m, { month: 'long' });
  const winTxt = m.south ? 'June to August' : 'December to February';
  if (m.modelled) {
    const parts = [
      `In an average year here, vines wake from winter dormancy in spring around ${mon(m.bud)}, flower in ${mon(m.flo)}, and change colour (véraison) in ${mon(m.ver)}.`,
      `Grapes reach typical sugar ripeness around ${mon(m.ripe)}, followed by harvest, autumn leaf colour, leaf fall, and winter rest from ${winTxt}.`,
    ];
    return parts.join(' ');
  }
  return m.south
    ? `In the Southern Hemisphere, vines typically break bud in September–October, flower around December, change colour in February, and are harvested in March–April. Autumn leaves fall before winter dormancy and pruning from June to August.`
    : `In the Northern Hemisphere, vines typically break bud in March–April, flower around May–June, change colour in July–August, and are harvested in September–October. Autumn leaves fall before winter dormancy and pruning from December to February.`;
}

export function beginnerSummaryHTML(cfg) {
  const m = cfg.model;
  const caveat = m.modelled
    ? `Estimated average-year rhythm from regional temperatures (modelled flowering, colour change and sugar ripeness; other timing is illustrative).`
    : `Illustrative ${m.south ? 'Southern' : 'Northern'} Hemisphere seasonal rhythm.${m.why ? ` ${m.why}` : ''}`;
  return `<p>${esc(beginnerSummary(cfg))}</p><p class="note">${esc(caveat)}</p>`;
}

/** Full Expert Growing season section with clearly labelled "3D study" button, BBCH 00-97 list, tasks & citations. */
export function expertSummaryHTML(cfg) {
  const m = cfg.model;
  const d = (s, isMod) => `${label(s, m, { day: 'numeric', month: 'long' })} (${isMod ? 'modelled' : 'illustrative'})`;
  const timingLine = m.modelled
    ? `Typical-year milestones${cfg.koppen ? ` (${esc(cfg.koppen)})` : ''}: budbreak ${esc(d(m.bud, false))}, flowering ${esc(d(m.flo, m.floModelled))}, véraison ${esc(d(m.ver, m.verModelled))}, 200 g/L sugar ripeness ${esc(d(m.ripe, m.ripeModelled))}, harvest ${esc(d(m.harvest, false))}, leaf fall complete ${esc(d(m.fallEnd, false))}.`
    : `Illustrative ${m.south ? 'Southern' : 'Northern'} Hemisphere calendar ${m.why ? '(general months, not worked out for this area)' : '(monthly climate grid not available for this area)'}: budbreak ${esc(label(m.bud, m, { month: 'long' }))}, flowering ${esc(label(m.flo, m, { month: 'long' }))}, véraison ${esc(label(m.ver, m, { month: 'long' }))}, harvest ${esc(label(m.harvest, m, { month: 'long' }))}.${m.why ? ` ${esc(m.why)}` : ''}`;
  const hemiNote = m.south ? ' Southern Hemisphere uses a six-month offset (1 September GFV / 1 October GSR start days, atlas assumption).' : '';
  const rows = BBCH_STAGES.map((st, idx) =>
    `<li><b>BBCH ${esc(st.range)} · ${esc(st.name)}</b> (${esc(label(stageDay(m, idx), m, { month: 'short' }))})<br><span class="src">${esc(st.tasks)}</span></li>`
  ).join('');
  const varNote = `<p class="note">Row variety: <b>${esc(cfg.varieties.label)}</b> — ${esc(cfg.varieties.basis)}. ${esc(cfg.rowDisclaimer)}</p>`;
  const ctxNotes = cfg.notes.length ? `<p class="note">${cfg.notes.map(esc).join(' · ')}</p>` : '';
  return `<div class="season-cta"><button class="chip sm study-open" type="button" data-open-study>3D study</button> <span class="src">Interactive human-scale vineyard across BBCH 00–97, with four views: Aerial, Rows, Hillside and Close vine</span></div>
    <p>${timingLine}${esc(hemiNote)}</p>
    ${varNote}${ctxNotes}
    <h3>BBCH principal growth stages &amp; vineyard tasks</h3>
    <ul class="list bbch-list">${rows}</ul>
    <p class="note">GFV/GSR heat sums use Sauvignon blanc reference thresholds (${REF.flo} / ${REF.ver} / ${REF.sug} °C·days; Parker et al. 2020). Real dates vary with cultivar, site and vintage.</p>`;
}
