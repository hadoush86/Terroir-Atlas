"""Tier 13, South Africa Pack 5 — All 14 Cape South Coast & 8 Klein Karoo WO Wards,
group 174 (31 Dec 2026): +22 curated guides (1,902 curated total; ZA now 135/153 curated —
Cape South Coast and Klein Karoo 100% complete).

Covers all 14 remaining Cape South Coast WO Wards (February 2026 SAWIS/WOSA list):
  Overberg (5): Elandskloof (Kaaimansgat), Greyton, Klein River (Kleinrivier), Shaw’s Mountain, Theewater
  Still Bay (1): Goukou River Valley
  Swellendam (3): Buffeljags, Malgas, Stormsvlei
  Walker Bay (3): Springfontein Rim, Stanford Foothills (Stanford Voetheuwels), Sunday's Glen (Sondagkloof)
  Standalone Cape South Coast (2): Herbertsdale, Napier

And all 8 remaining Klein Karoo WO Wards (February 2026 SAWIS/WOSA list):
  Calitzdorp (1): Groenfontein
  Standalone Klein Karoo (7): Cango Valley (Kango Vallei), Koo Plateau, Montagu, Outeniqua,
                              Tradouw, Tradouw Highlands (Tradouw Hoogland), Upper Langkloof (Bo Langkloof)

Sources (official only, accessed 2026-12-30 / 2026-12-31):
  - Production areas defined in terms of the Wine of Origin Scheme (February 2026),
    Wine Certification Authority / SAWIS (via WOSA)
  - Wine Law: Liquor Products Act 60 of 1989, Regulations & Wine of Origin Scheme, SAWIS
  - Wine of Origin scheme & Winelands of South Africa, Wines of South Africa (WOSA)

Run after t13_za4_g173.py, before build_curated.py. Safe to run again: idempotent.
"""
import json

import batch11_spain_italy as b11
from batch9_usa import ROOT
from t13_za1_g170 import NO_SINGLE_GRAPE_LIST, SRCS_BASE, SRCS_WL, WO_RULE_BASE
from t13_za3_g172 import WARD_DEF

# Each entry:
#   id, local, region_name, parent_name, alt_afr, style_override, area_override, try_list, aliases, use_wl
ZA_PACK5 = [
    # Cape South Coast — Overberg (5)
    (
        'za-elandskloof', 'Elandskloof', 'Cape South Coast', 'Overberg district', 'Kaaimansgat',
        None, None,
        [
            {'id': 'za-overberg', 'why': 'Parent Overberg WO district'},
            {'id': 'za-theewater', 'why': 'Fellow Overberg WO ward'},
            {'id': 'za-elgin', 'why': 'Adjacent cool-climate Cape South Coast district'},
        ],
        ['Elandskloof', 'Elandskloof WO', 'Kaaimansgat', 'Elandskloof/Kaaimansgat'], False,
    ),
    (
        'za-greyton', 'Greyton', 'Cape South Coast', 'Overberg district', None,
        None, None,
        [
            {'id': 'za-overberg', 'why': 'Parent Overberg WO district'},
            {'id': 'za-theewater', 'why': 'Fellow Overberg WO ward'},
            {'id': 'za-shaws-mountain', 'why': 'Fellow Overberg WO ward'},
        ],
        ['Greyton', 'Greyton WO'], False,
    ),
    (
        'za-klein-river', 'Klein River', 'Cape South Coast', 'Overberg district', 'Kleinrivier',
        'Southerly Overberg Wine of Origin ward near Stanford noted by WOSA as a newer viticultural area; WO law sets no single wine style or colour.',
        'Klein River (Afrikaans: Kleinrivier) ward near Stanford within the Overberg district, Cape South Coast, Western Cape, South Africa (WOSA; February 2026 list).',
        [
            {'id': 'za-overberg', 'why': 'Parent Overberg WO district'},
            {'id': 'za-stanford-foothills', 'why': 'Neighbouring Walker Bay WO ward near Stanford'},
            {'id': 'za-walker-bay', 'why': 'Adjacent Cape South Coast WO district'},
        ],
        ['Klein River', 'Klein River WO', 'Kleinrivier'], True,
    ),
    (
        'za-shaws-mountain', 'Shaw’s Mountain', 'Cape South Coast', 'Overberg district', None,
        None, None,
        [
            {'id': 'za-overberg', 'why': 'Parent Overberg WO district'},
            {'id': 'za-greyton', 'why': 'Fellow Overberg WO ward'},
            {'id': 'za-klein-river', 'why': 'Fellow Overberg WO ward'},
        ],
        ['Shaw’s Mountain', "Shaw's Mountain", 'Shaws Mountain', 'Shaw’s Mountain WO'], False,
    ),
    (
        'za-theewater', 'Theewater', 'Cape South Coast', 'Overberg district', None,
        None, None,
        [
            {'id': 'za-overberg', 'why': 'Parent Overberg WO district'},
            {'id': 'za-elandskloof', 'why': 'Fellow Overberg WO ward'},
            {'id': 'za-greyton', 'why': 'Fellow Overberg WO ward'},
        ],
        ['Theewater', 'Theewater WO'], False,
    ),
    # Cape South Coast — Still Bay (1)
    (
        'za-goukou-river-valley', 'Goukou River Valley', 'Cape South Coast', 'Still Bay district', None,
        None, None,
        [
            {'id': 'za-still-bay', 'why': 'Parent Still Bay WO district'},
            {'id': 'za-cape-south-coast', 'why': 'Encompassing Cape South Coast WO region'},
            {'id': 'za-lower-duivenhoks-river', 'why': 'Adjacent Cape South Coast WO district'},
        ],
        ['Goukou River Valley', 'Goukou River Valley WO'], False,
    ),
    # Cape South Coast — Swellendam (3)
    (
        'za-buffeljags', 'Buffeljags', 'Cape South Coast', 'Swellendam district', None,
        None, None,
        [
            {'id': 'za-swellendam', 'why': 'Parent Swellendam WO district'},
            {'id': 'za-malgas', 'why': 'Fellow Swellendam WO ward'},
            {'id': 'za-stormsvlei', 'why': 'Fellow Swellendam WO ward'},
        ],
        ['Buffeljags', 'Buffeljags WO'], False,
    ),
    (
        'za-malgas', 'Malgas', 'Cape South Coast', 'Swellendam district', None,
        'Pioneering Swellendam ward on a stony plateau ~70 m above the Breede River with a warm, dry climate (~350 mm annual rainfall) moderated by sea breezes ~15 km from the coast; WOSA notes plantings focus mainly on drought-resistant Mediterranean varieties (WO law sets no single mandatory style).',
        'Malgas ward on a stony plateau 80 km east of Cape Agulhas and ~70 m above the Breede River, 15 km from the coast, within the Swellendam district, Cape South Coast, Western Cape (WOSA; February 2026 list).',
        [
            {'id': 'za-swellendam', 'why': 'Parent Swellendam WO district'},
            {'id': 'za-buffeljags', 'why': 'Fellow Swellendam WO ward'},
            {'id': 'za-cape-agulhas', 'why': 'Coastal Cape South Coast district 80 km west'},
        ],
        ['Malgas', 'Malgas WO'], True,
    ),
    (
        'za-stormsvlei', 'Stormsvlei', 'Cape South Coast', 'Swellendam district', None,
        None, None,
        [
            {'id': 'za-swellendam', 'why': 'Parent Swellendam WO district'},
            {'id': 'za-buffeljags', 'why': 'Fellow Swellendam WO ward'},
            {'id': 'za-malgas', 'why': 'Fellow Swellendam WO ward'},
        ],
        ['Stormsvlei', 'Stormsvlei WO'], False,
    ),
    # Cape South Coast — Walker Bay (3)
    (
        'za-springfontein-rim', 'Springfontein Rim', 'Cape South Coast', 'Walker Bay district', None,
        None, None,
        [
            {'id': 'za-walker-bay', 'why': 'Parent Walker Bay WO district'},
            {'id': 'za-stanford-foothills', 'why': 'Fellow Walker Bay WO ward'},
            {'id': 'za-sunday-s-glen', 'why': 'Fellow Walker Bay WO ward'},
        ],
        ['Springfontein Rim', 'Springfontein Rim WO'], True,
    ),
    (
        'za-stanford-foothills', 'Stanford Foothills', 'Cape South Coast', 'Walker Bay district', 'Stanford Voetheuwels',
        None, None,
        [
            {'id': 'za-walker-bay', 'why': 'Parent Walker Bay WO district'},
            {'id': 'za-springfontein-rim', 'why': 'Fellow Walker Bay WO ward'},
            {'id': 'za-klein-river', 'why': 'Neighbouring Overberg WO ward near Stanford'},
        ],
        ['Stanford Foothills', 'Stanford Foothills WO', 'Stanford Voetheuwels'], True,
    ),
    (
        'za-sunday-s-glen', "Sunday's Glen", 'Cape South Coast', 'Walker Bay district', 'Sondagkloof',
        None, None,
        [
            {'id': 'za-walker-bay', 'why': 'Parent Walker Bay WO district'},
            {'id': 'za-springfontein-rim', 'why': 'Fellow Walker Bay WO ward'},
            {'id': 'za-stanford-foothills', 'why': 'Fellow Walker Bay WO ward'},
        ],
        ["Sunday's Glen", 'Sunday’s Glen', 'Sundays Glen', "Sunday's Glen WO", 'Sondagkloof'], True,
    ),
    # Cape South Coast — Standalone (2)
    (
        'za-herbertsdale', 'Herbertsdale', 'Cape South Coast', 'Cape South Coast (standalone ward)', None,
        None, None,
        [
            {'id': 'za-cape-south-coast', 'why': 'Parent Cape South Coast WO region'},
            {'id': 'za-still-bay', 'why': 'Neighbouring Cape South Coast WO district'},
            {'id': 'za-klein-karoo', 'why': 'Adjacent Klein Karoo WO region inland'},
        ],
        ['Herbertsdale', 'Herbertsdale WO'], False,
    ),
    (
        'za-napier', 'Napier', 'Cape South Coast', 'Cape South Coast (standalone ward)', None,
        None, None,
        [
            {'id': 'za-cape-south-coast', 'why': 'Parent Cape South Coast WO region'},
            {'id': 'za-cape-agulhas', 'why': 'Neighbouring southern Cape South Coast WO district'},
            {'id': 'za-overberg', 'why': 'Neighbouring Overberg WO district'},
        ],
        ['Napier', 'Napier WO', 'Napier South Africa'], False,
    ),
    # Klein Karoo — Calitzdorp (1)
    (
        'za-groenfontein', 'Groenfontein', 'Klein Karoo', 'Calitzdorp district', None,
        None, None,
        [
            {'id': 'za-calitzdorp', 'why': 'Parent Calitzdorp WO district'},
            {'id': 'za-klein-karoo', 'why': 'Encompassing Klein Karoo WO region'},
            {'id': 'za-cango-valley', 'why': 'Fellow Klein Karoo WO ward'},
        ],
        ['Groenfontein', 'Groenfontein WO'], False,
    ),
    # Klein Karoo — Standalone (7)
    (
        'za-cango-valley', 'Cango Valley', 'Klein Karoo', 'Klein Karoo (standalone ward)', 'Kango Vallei',
        None, None,
        [
            {'id': 'za-klein-karoo', 'why': 'Parent Klein Karoo WO region'},
            {'id': 'za-calitzdorp', 'why': 'Neighbouring Klein Karoo WO district'},
            {'id': 'za-outeniqua', 'why': 'Fellow Klein Karoo WO ward'},
        ],
        ['Cango Valley', 'Cango Valley WO', 'Kango Vallei'], False,
    ),
    (
        'za-koo-plateau', 'Koo Plateau', 'Klein Karoo', 'Klein Karoo (standalone ward)', None,
        None, None,
        [
            {'id': 'za-klein-karoo', 'why': 'Parent Klein Karoo WO region'},
            {'id': 'za-montagu', 'why': 'Adjacent western Klein Karoo WO ward'},
            {'id': 'za-robertson', 'why': 'Neighbouring Breede River Valley WO district'},
        ],
        ['Koo Plateau', 'Koo Plateau WO'], False,
    ),
    (
        'za-montagu', 'Montagu', 'Klein Karoo', 'Klein Karoo (standalone ward)', None,
        None, None,
        [
            {'id': 'za-klein-karoo', 'why': 'Parent Klein Karoo WO region'},
            {'id': 'za-koo-plateau', 'why': 'Adjacent Klein Karoo WO ward'},
            {'id': 'za-tradouw', 'why': 'Fellow Klein Karoo WO ward along Route 62'},
        ],
        ['Montagu', 'Montagu WO'], True,
    ),
    (
        'za-outeniqua', 'Outeniqua', 'Klein Karoo', 'Klein Karoo (standalone ward)', None,
        None, None,
        [
            {'id': 'za-klein-karoo', 'why': 'Parent Klein Karoo WO region'},
            {'id': 'za-upper-langkloof', 'why': 'Fellow eastern Klein Karoo WO ward'},
            {'id': 'za-cango-valley', 'why': 'Fellow Klein Karoo WO ward'},
        ],
        ['Outeniqua', 'Outeniqua WO'], False,
    ),
    (
        'za-tradouw', 'Tradouw', 'Klein Karoo', 'Klein Karoo (standalone ward)', None,
        None, None,
        [
            {'id': 'za-klein-karoo', 'why': 'Parent Klein Karoo WO region'},
            {'id': 'za-tradouw-highlands', 'why': 'Adjacent elevated Klein Karoo WO ward'},
            {'id': 'za-montagu', 'why': 'Fellow western Klein Karoo WO ward'},
        ],
        ['Tradouw', 'Tradouw WO'], False,
    ),
    (
        'za-tradouw-highlands', 'Tradouw Highlands', 'Klein Karoo', 'Klein Karoo (standalone ward)', 'Tradouw Hoogland',
        None, None,
        [
            {'id': 'za-klein-karoo', 'why': 'Parent Klein Karoo WO region'},
            {'id': 'za-tradouw', 'why': 'Adjacent Klein Karoo WO ward'},
            {'id': 'za-montagu', 'why': 'Fellow Klein Karoo WO ward'},
        ],
        ['Tradouw Highlands', 'Tradouw Highlands WO', 'Tradouw Hoogland'], False,
    ),
    (
        'za-upper-langkloof', 'Upper Langkloof', 'Klein Karoo', 'Klein Karoo (standalone ward)', 'Bo Langkloof',
        None, None,
        [
            {'id': 'za-klein-karoo', 'why': 'Parent Klein Karoo WO region'},
            {'id': 'za-outeniqua', 'why': 'Fellow eastern Klein Karoo WO ward'},
            {'id': 'za-cango-valley', 'why': 'Fellow Klein Karoo WO ward'},
        ],
        ['Upper Langkloof', 'Upper Langkloof WO', 'Bo Langkloof'], True,
    ),
]


def apply_regions_and_search():
    sp = ROOT / 'data/web/search.json'
    sj = json.loads(sp.read_text('utf8'))
    by_s = {(x['k'], x['id']): x for x in sj}

    for (rid, local, region_name, parent_name, alt_afr, _st_ov, _ar_ov, _trylist, aliases, use_wl) in ZA_PACK5:
        srcs = SRCS_WL if use_wl else SRCS_BASE
        p = ROOT / f'data/regions/{rid}.json'
        d = json.loads(p.read_text('utf8'))
        yc = d.setdefault('classification', {}).setdefault('year_created', {})
        yc['value'] = None
        yc['note'] = (
            'Exact demarcation date not stated in the February 2026 SAWIS/WOSA production areas list '
            '(South Africa’s Wine of Origin Scheme was instituted in 1973 under the Liquor Products Act).'
        )
        yc['sources'] = srcs
        afr_part = f' (Afrikaans: {alt_afr})' if alt_afr and alt_afr not in local else ''
        d['history'] = {
            'text': (
                f'{local}{afr_part} is a demarcated Wine of Origin ward in {parent_name} '
                f'({region_name}, Western Cape) under South Africa’s Liquor Products Act 60 of 1989 '
                f'(February 2026 SAWIS/WOSA official production areas list).'
            ),
            'key_dates': [
                {'year': 1973, 'event': 'South African Wine of Origin Scheme instituted'},
            ],
            'sources': srcs,
        }
        p.write_text(json.dumps(d, ensure_ascii=False, indent=1), 'utf8')

        if ('region', rid) in by_s:
            se = by_s['region', rid]
            norms = list(se.get('n', []))
            for a in aliases:
                na = b11.norm(a)
                if na not in norms:
                    norms.append(na)
            se['n'] = norms

    sp.write_text(json.dumps(sj, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    apply_regions_and_search()
    print(f'{len(ZA_PACK5)} ZA Cape South Coast & Klein Karoo WO Wards updated')
