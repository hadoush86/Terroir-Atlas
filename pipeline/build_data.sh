#!/usr/bin/env bash
# Rebuild all derived data in the required order (raw downloads must already exist; see README).
# build_regions.py rewrites every region file, so every later step must run after it.
set -euo pipefail
cd "$(dirname "$0")/.."
# Stopped by default (24 Dec 2026): the later passes corrected these files, and this order does not run them again.
# See pipeline/src/published.py for the routine rebuild and for how to run this one on purpose.
[ "${TERROIR_FULL_REBUILD:-}" = "1" ] || { echo "stopped, nothing was changed: a full rebuild would put older text back on published pages; see pipeline/src/published.py" >&2; exit 1; }
PY=.venv/bin/python
$PY pipeline/src/build_countries.py
$PY pipeline/src/build_regions.py          # EU eAmbrosia + NZ IPONZ + UK register (third countries)
$PY pipeline/src/build_boundaries.py       # EU PDO municipal reconstruction + NZ official
$PY pipeline/src/boundary_overrides.py      # boundary decisions (pipeline/config/boundary_overrides.json)
$PY pipeline/src/build_fr_boundaries.py    # France: official INAO parcel delimitation (+ DGC children)
$PY pipeline/src/fr_tiers.py              # France: premier/grand cru climat tier, Chablis climat list (INAO register)
$PY pipeline/src/it_tiers.py              # Italy: DOCG / DOC tier (MASAF list of DOP wines)
$PY pipeline/src/pt_tiers.py              # Portugal: DOC for every PDO (IVV glossary)
$PY pipeline/src/at_dac.py                # Austria: the 18 DAC areas (DAC regulations in force, RIS)
$PY pipeline/src/cl_terms.py              # Chile: label terms Andes / Entre Cordilleras / Costa (Decreto 464 art. 5 bis)
$PY pipeline/src/extract_specs.py          # sourced facts from product specifications (creation decree, spec version)
$PY pipeline/src/build_grapes.py
$PY pipeline/src/link_eu_grapes.py --verify  # permitted grapes + rules (homonyms checked in VIVC, curated names applied)
$PY pipeline/src/build_grapes.py           # again: adds region back-links and appellation-named grapes
$PY pipeline/src/ge_styles.py             # Georgia: wine types, sugar, yields (NWA specs + UK GI register)
$PY pipeline/src/fr_cahier_rules.py        # France: base/ceiling yields, grape roles, irrigation (cahiers; fetch_fr_cahiers.py first)
$PY pipeline/src/rule_notes.py            # conditions on yields and density from single documents
$PY pipeline/src/apply_content.py           # reviewed expert content (pipeline/content/*.json)
$PY pipeline/src/add_es_us_au.py          # USA (UC Davis AVAs), Spain (eAmbrosia, Candiago, single documents), Australia (Wine Australia register)
$PY pipeline/src/audit_fixes.py            # December 2026 audit: grape-name matches, text scraps, AVA hierarchy, impossible yields (pipeline/config/audit_fixes.json)
$PY pipeline/src/fr_basins.py              # French wine basins from the annex of Décret n° 2008-1359 (pipeline/config/fr_basins.json)
$PY pipeline/src/it_disciplinari.py        # Italian DOC/DOCG grapes trimmed to article 2 of each disciplinare (pipeline/raw/it_disciplinari/art2.json)
$PY pipeline/src/hr_wine_texts.py          # Croatia: wine descriptions from section 4 of the single documents (pipeline/raw/hr_sd)
$PY pipeline/src/sd_grape_lists.py         # grape lists read from section 6 of EU single documents where none was loaded (pipeline/raw/specs)
$PY pipeline/src/unresolved_synonyms.py    # unmatched grape names linked through VIVC synonyms when only one variety fits
$PY pipeline/src/relink_grapes.py          # grape pages: region back-links rebuilt from the region files
$PY pipeline/src/build_wines.py            # wine types and producers per region (pipeline/raw/wines)
$PY pipeline/src/data_gaps.py              # 'Missing or unusual, and why' notes per region (needs data/wines)
$PY pipeline/src/spec_sommelier.py        # sommelier layer read from the official specifications (pipeline/content/spec_layer -> data/somm)
$PY pipeline/src/official_colours.py       # full colour list where the tasting notes describe only some colours
$PY pipeline/src/grape_families.py         # grape families grouped by shared VIVC name (data/web/families.json)
$PY pipeline/src/vintage_notes.py          # vintage ratings published by official bodies (pipeline/content/vintages.json)
$PY pipeline/src/plan_tiles.py
$PY pipeline/src/build_web.py
$PY pipeline/src/climate_vineyards.py      # climate over the vineyards only for 80 areas (pipeline/content/climate_vineyards.json)
$PY pipeline/checks/run_checks.py
