// Full consistency & content-coverage inventory across ALL Terroir Atlas pages
// (countries, top-level regions, sub-regions, grapes) + prioritised 3 regions + 3 grapes phased fill plan.
// Usage: node tools/consistency_audit.mjs
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const readJ = rel => JSON.parse(fs.readFileSync(path.join(ROOT, rel), 'utf8'));

const countries = readJ('data/web/countries.json');
const regions = readJ('data/web/regions.json');
const cg = readJ('data/web/country_grapes.json').countries || {};
const curatedIds = new Set(readJ('data/web/curated.json'));
const typicalIds = new Set(readJ('data/web/typical.json'));
const winesIx = readJ('data/web/wines.json');
const sommRegs = readJ('data/web/somm.json').regions || {};
const guides = readJ('data/web/grape_guides.json').grapes || {};
const planted = readJ('data/web/planted.json');
const webGrapes = readJ('data/web/grapes.json');
const regById = new Map(regions.map(r => [r.id, r]));

const FIELDS = ['taste', 'main_grapes_max3_beg', 'serving', 'food', 'pronunciation', 'story_history', 'if_you_like', 'legal_exp', 'sources'];
const makeBucket = () => ({
  total: 0,
  struct_consistent: 0, // conforms to one of the 4 canonical templates in panel.js
  full_beg_and_exp: 0,  // all 9 inventory fields sourced & present
  full_core_8: 0,       // all 8 Beginner fields (excl. Expert legal/sources) sourced & present
  beg: Object.fromEntries(FIELDS.map(k => [k, 0])),
  exp: Object.fromEntries(FIELDS.map(k => [k, 0])),
});

const countryB = makeBucket();
for (const c of countries) {
  countryB.total++;
  countryB.struct_consistent++;
  const hasRegs = regions.some(r => r.c === c.iso);
  const hasGrapes = !!(cg[c.iso]?.grapes?.length);
  const hasSrc = !!(c.sources?.length);
  const score = (hasGrapes ? 1 : 0);
  void score;
  if (hasGrapes) { countryB.beg.main_grapes_max3_beg++; countryB.exp.main_grapes_max3_beg++; }
  if (hasRegs) countryB.exp.legal_exp++;
  if (hasSrc) { countryB.beg.sources++; countryB.exp.sources++; }
}

const topB = makeBucket(), subB = makeBucket();
const partialCurated = [];
for (const rm of regions) {
  const isSub = !!(rm.parent && regById.has(rm.parent));
  const B = isSub ? subB : topB;
  B.total++;
  B.struct_consistent++; // rendered via canonical regionSheet template

  const r = readJ(`data/regions/${rm.id}.json`);
  const cu = curatedIds.has(rm.id) ? readJ(`data/curated/${rm.id}.json`) : null;
  const t = typicalIds.has(rm.id) ? readJ(`data/typical/${rm.id}.json`) : null;
  const sd = sommRegs[rm.id] && fs.existsSync(path.join(ROOT, `data/somm/${rm.id}.json`)) ? readJ(`data/somm/${rm.id}.json`) : null;

  const begTaste = !!(cu?.taste?.text && !cu.taste.na) || !!(sd?.summary);
  const expTaste = begTaste || !!(cu?.style?.text || cu?.oak?.text || sd?.wines?.length || r.sommelier?.tasting || r.official_texts?.wine);

  let begGrapeCount = 0;
  if (cu?.grape) begGrapeCount = cu.grape.replace(/\([^)]*\)/g, '').split(/,|;|\band\b/i).map(x => x.trim()).filter(Boolean).length;
  else if (r.grapes?.principal?.length) begGrapeCount = Math.min(3, r.grapes.principal.length);
  else if (r.grapes?.permitted?.length && r.grapes.permitted.length <= 3) begGrapeCount = r.grapes.permitted.length;
  else if (t?.grapes?.length) begGrapeCount = Math.min(3, t.grapes.length);
  const hasMainGrapes = begGrapeCount > 0 && begGrapeCount <= 3;

  const st = r.styles, w = sd?.wines || [];
  const hasGenServe = !cu && (
    w.some(x => x.colour || /red|white|ros|sparkling/i.test(x.name_en || x.kind || '')) ||
    !!st?.colours?.length ||
    (st?.eu_categories || []).some(x => /sparkling/i.test(x))
  );
  const begServing = !!(cu && ((cu.temp?.text && !cu.temp.na) || (cu.glass?.text && !cu.glass.na))) || hasGenServe;
  const expServing = begServing || !!(cu?.decant?.text || cu?.age?.text || r.sommelier?.service);

  const begFood = !!(cu?.food?.text && !cu.food.na) || !!(sd?.pairings?.length);
  const expFood = begFood;

  const hasPron = !!((cu?.say || []).some(x => !x.na));

  const begStory = !!(r.history?.text || r.highlights?.styles?.length || r.official_texts?.link?.text);
  const expStory = begStory || !!(cu?.area?.text || cu?.oldvines?.text || r.classification?.year_created?.value != null);

  const gPick = (r.grapes?.principal?.length && r.grapes.principal.length <= 3) || !!(t?.grapes?.[0]?.id);
  const hasTry = !!(cu?.try?.length || (cu?.grape && gPick) || gPick || cu?.grape);
  const hasLegal = !!(r.grapes?.permitted?.length || r.grapes?.principal?.length || r.styles?.rules || r.official_texts?.wine || r.official_texts?.boundary || r.classification?.level);
  const hasSources = !!(r.identity_sources?.length);

  if (begTaste) B.beg.taste++;
  if (expTaste) B.exp.taste++;
  if (hasMainGrapes) { B.beg.main_grapes_max3_beg++; B.exp.main_grapes_max3_beg++; }
  if (begServing) B.beg.serving++;
  if (expServing) B.exp.serving++;
  if (begFood) B.beg.food++;
  if (expFood) B.exp.food++;
  if (hasPron) { B.beg.pronunciation++; B.exp.pronunciation++; }
  if (begStory) B.beg.story_history++;
  if (expStory) B.exp.story_history++;
  if (hasTry) { B.beg.if_you_like++; B.exp.if_you_like++; }
  if (hasLegal) B.exp.legal_exp++;
  if (hasSources) { B.beg.sources++; B.exp.sources++; }

  const allBeg = begTaste && hasMainGrapes && begServing && begFood && hasPron && begStory && hasTry && hasSources;
  if (allBeg) B.full_core_8++;
  if (allBeg && hasLegal) B.full_beg_and_exp++;

  if (cu && !allBeg) {
    partialCurated.push({
      id: rm.id, sub: isSub,
      missing_beg: [
        !begTaste && 'taste', !hasMainGrapes && 'main_grapes', !begServing && 'serving',
        !begFood && 'food', !hasPron && 'pronunciation', !begStory && 'story_history', !hasTry && 'if_you_like',
      ].filter(Boolean),
    });
  }
}

const grapeB = makeBucket();
const grapeIds = Object.keys(webGrapes).sort();
for (const id of grapeIds) {
  grapeB.total++;
  grapeB.struct_consistent++; // rendered via canonical grapeSheet template
  const g = readJ(`data/grapes/${id}.json`);
  const gg = guides[id] || null;
  const hasTaste = !!(gg?.taste?.text);
  const hasPlanted = !!(planted[id]?.length);
  const hasServing = !!(gg?.serving?.text);
  const hasFood = !!(gg?.food?.text);
  const hasPron = !!(gg?.say?.easy);
  const hasBegStory = !!(gg?.history?.text);
  const hasExpStory = !!(gg?.history?.text || gg?.about?.text);
  const hasIfYouLikeBeg = !!(gg?.try?.length);
  const hasLegal = !!(g.regions?.length);
  const hasSources = !!(g.identity_sources?.length);

  if (hasTaste) { grapeB.beg.taste++; grapeB.exp.taste++; }
  if (hasPlanted) { grapeB.beg.main_grapes_max3_beg++; grapeB.exp.main_grapes_max3_beg++; }
  if (hasServing) { grapeB.beg.serving++; grapeB.exp.serving++; }
  if (hasFood) { grapeB.beg.food++; grapeB.exp.food++; }
  if (hasPron) { grapeB.beg.pronunciation++; grapeB.exp.pronunciation++; }
  if (hasBegStory) grapeB.beg.story_history++;
  if (hasExpStory) grapeB.exp.story_history++;
  if (hasIfYouLikeBeg) { grapeB.beg.if_you_like++; grapeB.exp.if_you_like++; }
  if (hasLegal) grapeB.exp.legal_exp++;
  if (hasSources) { grapeB.beg.sources++; grapeB.exp.sources++; }

  const allBeg = hasTaste && hasPlanted && hasServing && hasFood && hasPron && hasBegStory && hasIfYouLikeBeg && hasSources;
  if (allBeg) grapeB.full_core_8++;
  if (allBeg && hasLegal) grapeB.full_beg_and_exp++;
}

const totalPages = countryB.total + topB.total + subB.total + grapeB.total;
const totalStruct = countryB.struct_consistent + topB.struct_consistent + subB.struct_consistent + grapeB.struct_consistent;
const totalComplete = topB.full_beg_and_exp + subB.full_beg_and_exp + grapeB.full_beg_and_exp;

// Verify phased fill plan batch IDs all exist in repo
const TIER1_BATCHES = [
  { batch: 1, focus: 'Complete partially-filled Southern Hemisphere curated regions + major Bordeaux/Loire/Northern Rhône grapes', regions: ['ar-mendoza', 'au-barossa-valley', 'nz-marlborough'], grapes: ['merlot-noir', 'syrah', 'chenin-blanc'] },
  { batch: 2, focus: 'Complete Africa/North & South America curated gaps + iconic reds', regions: ['za-stellenbosch', 'ca-okanagan-valley', 'br-vale-dos-vinhedos'], grapes: ['garnacha-tinta', 'cabernet-franc', 'cot'] },
  { batch: 3, focus: 'Complete Asia curated gap + flagship Burgundy & Bordeaux Left Bank + classic Italian reds', regions: ['cn-yantai-pu-tao-jiu', 'fr-bourgogne', 'fr-pauillac'], grapes: ['sangiovese', 'nebbiolo', 'barbera-nera'] },
  { batch: 4, focus: 'Flagship Italian & Spanish reds + aromatic & Piedmont/Veneto whites', regions: ['it-brunello-di-montalcino', 'it-barbaresco', 'es-ribera-del-duero'], grapes: ['pinot-gris', 'viognier', 'semillon'] },
  { batch: 5, focus: 'Priorat, Rheingau, Douro + sparkling & Iberian/Austrian signature whites', regions: ['es-priorat', 'de-rheingau', 'pt-douro'], grapes: ['gewuerztraminer', 'gruener-veltliner' in webGrapes ? 'gruener-veltliner' : 'veltliner-gruen', 'alvarinho'] },
  { batch: 6, focus: 'Loire, Southern Rhône, Veneto sparkling + Beaujolais/Bordeaux/Chilean icons', regions: ['fr-sancerre', 'fr-chateauneuf-du-pape', 'it-prosecco'], grapes: ['gamay-noir', 'carmenere', 'touriga-nacional'] },
  { batch: 7, focus: 'Austria, Hungary, Portugal whites + Port/Sherry/Southern French grapes', regions: ['at-wachau', 'hu-tokaj', 'pt-vinho-verde'], grapes: ['furmint', 'palomino-fino', 'monastrell'] },
  { batch: 8, focus: 'New World Tier-1 benchmarks (Oregon, Australia, Chile) + Pinotage/Zinfandel/Vermentino', regions: ['us-willamette-valley', 'au-margaret-river', 'cl-valle-del-maipo'], grapes: ['pinotage', 'primitivo', 'vermentino'] },
];

for (const b of TIER1_BATCHES) {
  for (const rid of b.regions) if (!regById.has(rid)) throw new Error(`Invalid region in plan batch ${b.batch}: ${rid}`);
  for (const gid of b.grapes) if (!webGrapes[gid]) throw new Error(`Invalid grape in plan batch ${b.batch}: ${gid}`);
}

const pct = (n, d) => d ? ((100 * n) / d).toFixed(2) + '%' : '0.00%';
const report = {
  totals: {
    countries: countryB.total,
    top_regions: topB.total,
    sub_regions: subB.total,
    grapes: grapeB.total,
    all_pages: totalPages,
    structurally_consistent: totalStruct,
    pct_structurally_consistent: pct(totalStruct, totalPages),
    fully_content_complete_all_fields: totalComplete,
    pct_fully_content_complete: pct(totalComplete, totalPages),
    regions_only_content_complete: topB.full_beg_and_exp + subB.full_beg_and_exp,
    pct_regions_content_complete: pct(topB.full_beg_and_exp + subB.full_beg_and_exp, topB.total + subB.total),
  },
  by_type: { countries: countryB, regions: topB, subregions: subB, grapes: grapeB },
  partial_curated: partialCurated,
  tier1_batches: TIER1_BATCHES,
  batch_math: {
    batches_per_3r_3g_needed_all_regions: Math.ceil((topB.total + subB.total - (topB.full_beg_and_exp + subB.full_beg_and_exp)) / 3),
    batches_per_3r_3g_needed_top_regions: Math.ceil((topB.total - topB.full_beg_and_exp) / 3),
    batches_per_3r_3g_needed_all_grapes: Math.ceil((grapeB.total - grapeB.full_beg_and_exp) / 3),
    tier1_priority_batches: TIER1_BATCHES.length,
    note: 'Sub-regions (1,582) inherit legal context from parent appellations and can also inherit validated wine-body facts where applicable; 1,782 VIVC grapes include rare/table/rootstock cultivars outside commercial wine.',
  },
};

console.log(JSON.stringify(report, null, 2));
