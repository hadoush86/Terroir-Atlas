#!/usr/bin/env python3
"""Group B mop-up (Residual 2: per-document malvasia-22968) + Group C depth re-syncs (ta-v10-436).

Idempotent SAFE step registered in tests/rebuild_gate.py right after group_b_grapes
and before build_country_grapes / sync_web_group_a.
"""
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]
DATA = ROOT / 'data'
CFG = ROOT / 'pipeline' / 'config' / 'group_c_specs.json'

ACCESSED = '2027-01-02'


def load_json(p):
    return json.loads(p.read_text('utf-8'))


def save_json(p, obj):
    if p.exists():
        raw = p.read_text('utf-8')
        nl = '\n' if raw.endswith('\n') else ''
        if '\n' not in raw.strip():
            p.write_text(json.dumps(obj, ensure_ascii=False, separators=(',', ':')) + nl, 'utf-8')
            return
        indent = 2 if raw.startswith('{\n  ') or raw.startswith('[\n  ') else 1
        p.write_text(json.dumps(obj, indent=indent, ensure_ascii=False) + nl, 'utf-8')
        return
    p.write_text(json.dumps(obj, indent=1, ensure_ascii=False), 'utf-8')


def ensure_arinto_dos_acores():
    """Create VIVC 25519 Arinto dos Açores (PRT50218) grape record if absent."""
    gp = DATA / 'grapes' / 'arinto-dos-acores.json'
    rec = {
        'id': 'arinto-dos-acores',
        'prime_name': 'ARINTO DOS ACORES',
        'display_name': 'Arinto dos Açores',
        'vivc': 25519,
        'berry_colour': 'blanc',
        'utilization': 'WINE GRAPE',
        'species': 'VITIS VINIFERA LINNÉ SUBSP. SATIVA (DE CANDOLLE) HEGI',
        'species_class': 'vinifera',
        'piwi': None,
        'synonyms': [
            {
                'name': 'TERRANTEZ DA TERCEIRA',
                'source': 'ivv',
                'search': True,
                'curated_note': 'Official IVV recognised synonym (PRT50218)'
            }
        ],
        'origin': {
            'country': 'PORTUGAL',
            'parents': [],
            'pedigree_confirmed_by_markers': None,
            'pedigree_as_given': None,
            'breeder': None,
            'year_crossed': None,
            'sources': [
                {
                    'url': 'https://www.vivc.de/index.php?r=passport%2Fview&id=25519',
                    'title': 'VIVC passport 25519 — ARINTO DOS ACORES',
                    'publisher': 'Vitis International Variety Catalogue (VIVC), JKI Geilweilerhof',
                    'accessed': ACCESSED,
                    'tier': 'scholarly'
                }
            ]
        },
        'identity_sources': [
            {
                'url': 'https://www.vivc.de/index.php?r=passport%2Fview&id=25519',
                'title': 'VIVC passport 25519 — ARINTO DOS ACORES',
                'publisher': 'Vitis International Variety Catalogue (VIVC), JKI Geilweilerhof',
                'accessed': ACCESSED,
                'tier': 'scholarly'
            },
            {
                'url': 'https://www.ivv.gov.pt/wp-content/uploads/2026/02/DO_Pico.pdf',
                'title': 'Caderno de Especificações DO Pico (PRT50218 Arinto dos Açores)',
                'publisher': 'Instituto da Vinha e do Vinho (IVV), Portugal',
                'accessed': ACCESSED,
                'tier': 'official'
            }
        ],
        'regions': ['pt-biscoitos', 'pt-pico'],
        'inclusion': {
            'reasons': ['named_in_appellation']
        },
        'completeness': {
            'phase': 'index',
            'expert_reviewed': False,
            'missing': [
                'commercial-use filter (VIVC area table / national catalogues)',
                'synonym curation',
                'viticulture',
                'wine',
                'regions',
                'area_by_country',
                'sommelier'
            ]
        }
    }
    if gp.exists():
        old = load_json(gp)
        rec['regions'] = old.get('regions', rec['regions'])
    save_json(gp, rec)

    idx_p = DATA / 'grapes' / 'index.json'
    idx = load_json(idx_p)
    if not any(x.get('id') == 'arinto-dos-acores' for x in idx):
        idx.append({
            'id': 'arinto-dos-acores',
            'prime': 'ARINTO DOS ACORES',
            'name': 'Arinto dos Açores',
            'vivc': 25519,
            'colour': 'blanc',
            'origin': 'PORTUGAL',
            'species': 'vinifera',
            'syn': ['TERRANTEZ DA TERCEIRA'],
            'n_regions': 2
        })
        idx.sort(key=lambda x: x['id'])
        save_json(idx_p, idx)


def fix_b_mopup_malvasia():
    """Remove malvasia-22968 (Malvasia de Colares) from it-cortona named_as & wines.
    pt-biscoitos & pt-pico are rebuilt in C4 below.
    pt-colares KEEPS malvasia-22968 (verified against PDO-PT-A1461 / DO_Colares.pdf + VIVC 22968).
    """
    rp = DATA / 'regions' / 'it-cortona.json'
    r = load_json(rp)
    named = (r.get('grapes') or {}).get('named_as')
    if isinstance(named, dict) and 'malvasia-22968' in named:
        del named['malvasia-22968']
        save_json(rp, r)

    wp = DATA / 'wines' / 'it-cortona.json'
    w = load_json(wp)
    mg = (w.get('styles') or {}).get('main_grapes')
    if isinstance(mg, list):
        new_mg = [x for x in mg if x.get('id') != 'malvasia-22968']
        if len(new_mg) != len(mg):
            w['styles']['main_grapes'] = new_mg
            save_json(wp, w)


def apply_region_grapes(rid, spec, src_obj, note, principal_src=None):
    rp = DATA / 'regions' / f'{rid}.json'
    r = load_json(rp)
    g = r.setdefault('grapes', {})
    g['permitted'] = list(spec['permitted'])
    g['principal'] = list(spec['principal'])
    g['spec_names'] = dict(spec['spec_names'])
    if spec['unresolved']:
        g['unresolved'] = list(spec['unresolved'])
    else:
        g.pop('unresolved', None)
    g['note'] = note
    g['sources'] = [src_obj]
    g['spec_names_source'] = src_obj['title']
    if principal_src:
        g['principal_source'] = principal_src
    else:
        g['principal_source'] = src_obj
    # Remove any stale named_as entries not in permitted
    if isinstance(g.get('named_as'), dict):
        g['named_as'] = {k: v for k, v in g['named_as'].items() if k in spec['permitted']}
        if not g['named_as']:
            g.pop('named_as', None)
    return r, rp


def resync_group_c():
    specs = load_json(CFG)

    # --- C1a: bg-dunavska-ravnina ---
    src_dun = {
        'url': 'https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=OJ:C_202503462',
        'title': 'PGI-BG-A1538 Dunavska ravnina — Single Document (11768) and Reg. (EU) 2025/2339 (OJ C/2025/3462)',
        'publisher': 'European Commission, eAmbrosia / EUR-Lex',
        'accessed': ACCESSED,
        'tier': 'official'
    }
    r, rp = apply_region_grapes(
        'bg-dunavska-ravnina', specs['bg-dunavska-ravnina'], src_dun,
        'Re-extracted from PGI-BG-A1538 (15 main §6a + 55 other §6c varieties, plus Gergana and Marselan under Reg. (EU) 2025/2339). Unmatched Bulgarian-bred varieties are kept in unresolved.'
    )
    st = r.setdefault('styles', {})
    st['eu_categories'] = ['Wine', 'Quality Sparkling Wine']
    st['colours'] = ['white', 'red', 'rose']
    st['rules'] = {
        'max_yield_kg_ha': 13000.0,
        'max_yield_hl_ha': 91.0,
        'note': 'Maximum yield 13,000 kg/ha and 70 l wine per 100 kg grapes (91 hl/ha); quality sparkling wine produced by traditional method with >= 6 months on lees (Reg. (EU) 2025/2339).'
    }
    st['sources'] = [src_dun]
    save_json(rp, r)

    wp = DATA / 'wines' / 'bg-dunavska-ravnina.json'
    w = load_json(wp)
    if not any('sparkling' in (x.get('kinds') or []) for x in w['styles']['list']):
        w['styles']['list'].append({
            'name': 'Качествено пенливо вино',
            'name_en': 'Quality sparkling wine (traditional method, >= 6 months on lees)',
            'colour': 'white',
            'kinds': ['sparkling'],
            'grapes': [],
            'grapes_rule': None
        })
    w['styles']['main_grapes'] = [
        {'id': gid, 'name': specs['bg-dunavska-ravnina']['spec_names'][gid]}
        for gid in specs['bg-dunavska-ravnina']['principal']
    ]
    save_json(wp, w)

    # --- C1b: bg-trakiyska-nizina ---
    src_trak = {
        'url': 'https://ec.europa.eu/geographical-indications-register/eambrosia-public-api/api/v1/attachments/46209',
        'title': 'PGI-BG-A1552 Trakiyska nizina — Single Document (Ares(2017)4663925 / 11830)',
        'publisher': 'European Commission, eAmbrosia (EU geographical indications register)',
        'accessed': ACCESSED,
        'tier': 'official'
    }
    r, rp = apply_region_grapes(
        'bg-trakiyska-nizina', specs['bg-trakiyska-nizina'], src_trak,
        'Re-extracted from PGI-BG-A1552 (15 main §6a + 50 other §6c varieties = 65). Unmatched Bulgarian-bred varieties are kept in unresolved.'
    )
    st = r.setdefault('styles', {})
    st['eu_categories'] = ['Wine']
    st['rules'] = {
        'max_yield_kg_ha': 13000.0,
        'max_yield_hl_ha': 91.0,
        'note': 'Maximum yield 13,000 kg/ha and 70 l wine per 100 kg grapes (91 hl/ha) verified in official eAmbrosia single document Ares(2017)4663925.'
    }
    st['sources'] = [src_trak]
    save_json(rp, r)

    wp = DATA / 'wines' / 'bg-trakiyska-nizina.json'
    w = load_json(wp)
    w['styles']['main_grapes'] = [
        {'id': gid, 'name': specs['bg-trakiyska-nizina']['spec_names'][gid]}
        for gid in specs['bg-trakiyska-nizina']['principal']
    ]
    save_json(wp, w)

    # --- C2: hu-nagy-somlo ---
    src_hu = {
        'url': 'https://ec.europa.eu/geographical-indications-register/eambrosia-public-api/api/v1/attachments/26340',
        'title': 'PDO-HU-A1501-AM01 Nagy-Somló — Single Document (Ares(2014)2157546)',
        'publisher': 'European Commission, eAmbrosia (EU geographical indications register)',
        'accessed': ACCESSED,
        'tier': 'official'
    }
    r, rp = apply_region_grapes(
        'hu-nagy-somlo', specs['hu-nagy-somlo'], src_hu,
        'Re-extracted from PDO-HU-A1501-AM01 (44 varieties: 16 MAIN + 28 OTHER; Juhfark is OTHER; Korona kept in unresolved).'
    )
    st = r.setdefault('styles', {})
    st['eu_categories'] = ['Wine', 'Quality Sparkling Wine']
    st['rules'] = {
        'max_yield_hl_ha': 100.0,
        'max_yield_kg_ha': 14000.0,
        'min_planting_density_vines_ha': 3300.0,
        'note': 'General max yield 100 hl/ha (14,000 kg/ha); single-vineyard dűlős bor max 50 hl/ha (7,700 kg/ha); min 3,300 vines/ha for vineyards planted after 1 Aug 2010 (PDO-HU-A1501-AM01).'
    }
    st['sources'] = [src_hu]
    save_json(rp, r)

    wp = DATA / 'wines' / 'hu-nagy-somlo.json'
    w = load_json(wp)
    w['styles']['main_grapes'] = [
        {'id': gid, 'name': specs['hu-nagy-somlo']['spec_names'][gid]}
        for gid in specs['hu-nagy-somlo']['principal']
    ]
    w['styles']['note'] = 'The single-vineyard white (dűlős bor) is hand-picked, dry and wood-aged (max 50 hl/ha); general wine and quality sparkling wine max 100 hl/ha. PDO-HU-A1501-AM01 lists 16 MAIN and 28 OTHER varieties (Juhfark is listed as OTHER).'
    save_json(wp, w)

    # --- C3a: es-sierra-norte-de-sevilla ---
    src_es1 = {
        'url': 'https://www.mapa.gob.es/dam/mapa/contenido/alimentacion/temas/calidad-agroalimentaria/2017-calidad-diferenciada/nuevo_denominaciones/pliegos-de-condiciones/pliego-condiciones-vinos/igps/sierra_norte_de_sevilla_2014_27_06.pdf',
        'title': 'Pliego de Condiciones IGP Vino de la Tierra Sierra Norte de Sevilla (MAPA / PGI-ES-A1415)',
        'publisher': 'Ministerio de Agricultura, Pesca y Alimentación (MAPA), Spain',
        'accessed': ACCESSED,
        'tier': 'official'
    }
    r, rp = apply_region_grapes(
        'es-sierra-norte-de-sevilla', specs['es-sierra-norte-de-sevilla'], src_es1,
        'Re-extracted from MAPA Pliego de Condiciones (16 varieties: 7 white + 9 red, including Viognier and Tintilla de Rota).'
    )
    st = r.setdefault('styles', {})
    st['eu_categories'] = ['Wine']
    st['rules'] = {
        'max_yield_kg_ha': 14000.0,
        'note': 'Maximum yield 11,500 kg/ha for red varieties and 14,000 kg/ha for white varieties (MAPA Pliego de Condiciones, PGI-ES-A1415).'
    }
    st['sources'] = [src_es1]
    save_json(rp, r)

    wp = DATA / 'wines' / 'es-sierra-norte-de-sevilla.json'
    w = load_json(wp)
    w['styles']['main_grapes'] = [
        {'id': gid, 'name': specs['es-sierra-norte-de-sevilla']['spec_names'][gid]}
        for gid in specs['es-sierra-norte-de-sevilla']['principal']
    ]
    save_json(wp, w)

    # --- C3b: es-serra-de-tramuntana-costa-nord ---
    src_es2 = {
        'url': 'https://www.caib.es/sites/qualitatagroalimentaria/es/vino_de_la_tierra_serra_tramuntana_-_costa_nord-676/archivopub.do?ctrl=MCRST63ZI120162&id=120162',
        'title': 'Pliego de Condiciones IGP Serra de Tramuntana-Costa Nord (CAIB / PGI-ES-A0103)',
        'publisher': 'Govern de les Illes Balears (CAIB), Spain',
        'accessed': ACCESSED,
        'tier': 'official'
    }
    r, rp = apply_region_grapes(
        'es-serra-de-tramuntana-costa-nord', specs['es-serra-de-tramuntana-costa-nord'], src_es2,
        'Re-extracted from CAIB Pliego de Condiciones (15 varieties: 7 red + 8 white; generic Malvasía kept unresolved per X2 and Prensal Blanca VIVC 7900 kept in unresolved).'
    )
    st = r.setdefault('styles', {})
    st['eu_categories'] = ['Wine']
    st['rules'] = {
        'max_yield_kg_ha': 9000.0,
        'max_yield_hl_ha': 63.0,
        'max_planting_density_vines_ha': 5500.0,
        'note': 'Maximum yield 9,000 kg/ha and 63 hl/ha (max 70 l/100 kg); maximum planting density 5,500 vines/ha (CAIB Pliego de Condiciones, PGI-ES-A0103).'
    }
    st['sources'] = [src_es2]
    save_json(rp, r)

    wp = DATA / 'wines' / 'es-serra-de-tramuntana-costa-nord.json'
    w = load_json(wp)
    w['styles']['main_grapes'] = [
        {'id': gid, 'name': specs['es-serra-de-tramuntana-costa-nord']['spec_names'][gid]}
        for gid in specs['es-serra-de-tramuntana-costa-nord']['principal']
    ]
    save_json(wp, w)

    # --- C4a: pt-biscoitos & pt-pico (IVV AM01) ---
    az_meta = {
        'pt-biscoitos': (
            'https://www.ivv.gov.pt/wp-content/uploads/2026/02/DO_Biscoitos.pdf',
            'Caderno de Especificações DO Biscoitos (IVV AM01 / PDO-PT-A1444-AM01, Reg. (EU) 2024/1817)',
            'PDO-PT-A1444-AM01',
            'DO Biscoitos'
        ),
        'pt-pico': (
            'https://www.ivv.gov.pt/wp-content/uploads/2026/02/DO_Pico.pdf',
            'Caderno de Especificações DO Pico (IVV AM01 / PDO-PT-A1445-AM01, Reg. (EU) 2024/2792)',
            'PDO-PT-A1445-AM01',
            'DO Pico'
        ),
    }
    for rid, (url, title, reg_id, label) in az_meta.items():
        src_az = {
            'url': url,
            'title': title,
            'publisher': 'Instituto da Vinha e do Vinho (IVV), Portugal',
            'accessed': ACCESSED,
            'tier': 'official'
        }
        r, rp = apply_region_grapes(
            rid, specs[rid], src_az,
            f'Re-extracted from current IVV AM01 Caderno de Especificações ({reg_id}): 3 principal varieties (>= 85%: Arinto dos Açores PRT50218, Verdelho PRT50317, Terrantez do Pico PRT50216) and 2 secondary varieties (<= 15%: Galego Dourado PRT52913, Malvasia Fina PRT52512).'
        )
        st = r.setdefault('styles', {})
        st['eu_categories'] = ['Wine', 'Sparkling Wine', 'Liqueur Wine', 'Wine of Overripe Grapes']
        st['colours'] = ['white']
        st['rules'] = {
            'max_yield_hl_ha': 70.0,
            'note': f'Maximum yield 70 hl/ha across all four categories (Wine, Sparkling Wine, Liqueur Wine, Wine of Overripe Grapes); min 36 months ageing before bottling for Liqueur Wine and Overripe-Grape Wine ({reg_id}).'
        }
        st['sources'] = [src_az]
        if rid == 'pt-pico':
            r['classification']['year_created'] = {
                'value': 1994,
                'unit': 'year',
                'sources': [
                    {
                        'url': 'https://diariodarepublica.pt/dr/detalhe/decreto-lei/17-1994-496135',
                        'title': 'Decreto-Lei n.º 17/94, de 25 de janeiro: Regiões Vitivinícolas dos Açores (Biscoitos, Graciosa, Pico)',
                        'publisher': 'Diário da República, Portugal',
                        'accessed': ACCESSED,
                        'tier': 'official'
                    }
                ],
                'note': 'Recognised by Decreto-Lei n.º 17/94 of 25 January 1994 (EU PDO-PT-A1445; UNESCO World Heritage landscape inscribed in 2004).'
            }
        save_json(rp, r)

        az_main_grapes = [
            {'id': 'arinto-dos-acores', 'name': 'Arinto dos Açores'},
            {'id': 'verdelho-branco', 'name': 'Verdelho'},
            {'id': 'terrantez-do-pico', 'name': 'Terrantez do Pico'}
        ]
        wp = DATA / 'wines' / f'{rid}.json'
        w = load_json(wp)
        w['styles']['list'] = [
            {'name': 'Vinho branco', 'name_en': 'Still white wine (min 11% vol)', 'colour': 'white', 'kinds': ['still'], 'grapes': [], 'grapes_rule': 'At least 85% Arinto dos Açores, Verdelho and/or Terrantez do Pico; up to 15% Galego Dourado and/or Malvasia Fina.'},
            {'name': 'Vinho espumante branco', 'name_en': 'White sparkling wine (min 11.5% vol)', 'colour': 'white', 'kinds': ['sparkling'], 'grapes': [], 'grapes_rule': 'At least 85% principal varieties; up to 15% secondary varieties.'},
            {'name': 'Vinho licoroso branco', 'name_en': 'White liqueur wine (min 16% vol; at least 36 months ageing before bottling)', 'colour': 'white', 'kinds': ['fortified'], 'grapes': [], 'grapes_rule': 'At least 85% principal varieties; up to 15% secondary varieties.'},
            {'name': 'Vinho de uvas sobreamadurecidas branco', 'name_en': 'White wine of overripe grapes (min 12% vol; at least 36 months ageing before bottling)', 'colour': 'white', 'kinds': ['sweet'], 'grapes': [], 'grapes_rule': 'At least 85% principal varieties; up to 15% secondary varieties.'}
        ]
        w['styles']['main_grapes'] = az_main_grapes
        w['styles']['note'] = f'All four white wine categories are authorised under current IVV AM01 ({reg_id}), with a 70 hl/ha maximum yield and >= 85% principal varieties (Arinto dos Açores, Verdelho, Terrantez do Pico) + <= 15% secondary (Galego Dourado, Malvasia Fina).'
        w['styles']['sources'] = [src_az]
        save_json(wp, w)

        sp = DATA / 'somm' / f'{rid}.json'
        if sp.exists():
            sm = load_json(sp)
            sm['source'] = {'url': url, 'publisher': 'Instituto da Vinha e do Vinho (IVV), Portugal', 'title': title, 'register_id': reg_id}
            sm['summary'] = f'Volcanic basalt-soil {label} white wines across four categories: crisp saline still whites, fine-bubbled sparkling whites, 36-month-aged fortified liqueur wines and overripe-grape whites from Arinto dos Açores, Verdelho and Terrantez do Pico (max 70 hl/ha).'
            sm['notes'] = f'Current IVV AM01 ({reg_id}): max yield 70 hl/ha; >= 85% Arinto dos Açores (PRT50218), Verdelho (PRT50317) and Terrantez do Pico (PRT50216), <= 15% Galego Dourado (PRT52913) and Malvasia Fina (PRT52512); min 36 months ageing before bottling for liqueur and overripe-grape wines.'
            save_json(sp, sm)

    # --- C4b: bg-melnik (Reg. (EU) 2023/2536) ---
    src_mel = {
        'url': 'https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=uriserv:OJ.C_.2023.272.01.0009.01.ENG',
        'title': 'PDO-BG-A1472 Melnik — Single Document amended by Reg. (EU) 2023/2536 (OJ C 272, 1.8.2023)',
        'publisher': 'European Commission, EUR-Lex / eAmbrosia',
        'accessed': ACCESSED,
        'tier': 'official'
    }
    r, rp = apply_region_grapes(
        'bg-melnik', specs['bg-melnik'], src_mel,
        'Re-extracted from Reg. (EU) 2023/2536 (OJ C 272): 22 varieties (8 white + 14 red); Misket Sandanski, Melnik Yubileen 1300 and Ruen kept in unresolved.'
    )
    st = r.setdefault('styles', {})
    st['eu_categories'] = ['Wine']
    st['colours'] = ['white', 'rose', 'red']
    st['rules'] = {
        'max_yield_kg_ha': 9000.0,
        'max_planting_density_vines_ha': 5000.0,
        'note': 'Max 9,000 kg/ha (65 l/100 kg red, 60 l/100 kg white/rosé); max 5,000 vines/ha; 4 municipalities (Sandanski, Petrich, Strumyani, Kresna) per Reg. (EU) 2023/2536.'
    }
    st['sources'] = [src_mel]
    save_json(rp, r)

    wp = DATA / 'wines' / 'bg-melnik.json'
    w = load_json(wp)
    w['styles']['list'] = [
        {'name': 'Бяло вино', 'name_en': 'White wine (min 10.5% vol)', 'colour': 'white', 'kinds': ['still'], 'grapes': [], 'grapes_rule': 'Single-varietal or blend from the 8 authorised white varieties (Misket Sandanski, Keratsuda, Tamyanka, Muscat Ottonel, Chardonnay, Sauvignon Blanc, Viognier, Pinot Gris).'},
        {'name': 'Червено вино', 'name_en': 'Red wine (min 11.5% vol)', 'colour': 'red', 'kinds': ['still'], 'grapes': [], 'grapes_rule': 'Single-varietal or blend from the 14 authorised red varieties (Shiroka Melnishka Loza, Ranna Melnishka Loza, Melnik 82, Melnik 1300, Rubin, Ruen, Melnishki Rubin, Merlot, Cabernet Sauvignon, Syrah, Mourvèdre, Cabernet Franc, Pinot Noir, Grenache).'},
        {'name': 'Розе', 'name_en': 'Rosé wine (min 10.5% vol)', 'colour': 'rose', 'kinds': ['still'], 'grapes': [], 'grapes_rule': 'Single-varietal or blend from the 14 authorised red varieties.'}
    ]
    w['styles']['main_grapes'] = [
        {'id': gid, 'name': specs['bg-melnik']['spec_names'][gid]}
        for gid in specs['bg-melnik']['principal']
    ]
    w['styles']['note'] = 'Amended by Reg. (EU) 2023/2536 (OJ C 272): covers white, red and rosé still wines across 22 varieties in 4 municipalities (Sandanski, Petrich, Strumyani, Kresna); max 9,000 kg/ha and max 5,000 vines/ha.'
    w['styles']['sources'] = [src_mel]
    save_json(wp, w)

    sp = DATA / 'somm' / 'bg-melnik.json'
    if sp.exists():
        sm = load_json(sp)
        sm['source'] = {'url': src_mel['url'], 'publisher': src_mel['publisher'], 'title': src_mel['title'], 'register_id': 'PDO-BG-A1472'}
        sm['summary'] = 'White wines are full-bodied with white flowers, citrus, quince jam and peach; reds are ruby to dark red with forest fruits, cloves, cinnamon and dry herbs and long ageing potential; rosés show ripe strawberry, raspberry and mineral citrus (Reg. (EU) 2023/2536).'
        sm['wines'] = [
            {'name': 'Бяло вино', 'name_en': 'White wine', 'colour': 'white', 'kind': 'still', 'appearance': 'clear straw to vibrant golden', 'nose': 'white flowers, delicate citrus, quince jam, cherry and peach', 'palate': 'full-bodied', 'min_total_alcohol': 10.5},
            {'name': 'Червено вино', 'name_en': 'Red wine', 'colour': 'red', 'kind': 'still', 'appearance': 'ruby to dark red', 'nose': 'forest fruits, cloves, cinnamon and dry herbs', 'palate': 'tannin and extract-rich, full-bodied with long ageing potential', 'min_total_alcohol': 11.5},
            {'name': 'Розе', 'name_en': 'Rosé wine', 'colour': 'rose', 'kind': 'still', 'appearance': 'delicate pale to raspberry', 'nose': 'ripe strawberries, juicy raspberries and mineral citrus', 'palate': 'tender freshness, strong strawberry flavour and long fruity finish', 'min_total_alcohol': 10.5}
        ]
        sm['notes'] = 'Amended single document Reg. (EU) 2023/2536 (OJ C 272): 22 varieties (8 white, 14 red), 4 municipalities (Sandanski, Petrich, Strumyani, Kresna), max yield 9,000 kg/ha (65% red, 60% white/rosé), max planting density 5,000 vines/ha.'
        save_json(sp, sm)

    # --- C4c: pt-tejo (IVV Caderno IG Tejo) ---
    src_tejo = {
        'url': 'https://www.ivv.gov.pt/wp-content/uploads/2026/02/IG_Tejo.pdf',
        'title': 'Caderno de Especificações IG Tejo (IVV / PGI-PT-A1547)',
        'publisher': 'Instituto da Vinha e do Vinho (IVV), Portugal',
        'accessed': ACCESSED,
        'tier': 'official'
    }
    r, rp = apply_region_grapes(
        'pt-tejo', specs['pt-tejo'], src_tejo,
        'Re-extracted from current IVV Caderno de Especificações IG Tejo (155 varieties with PRT codes; unmatched and generic PRT52714 Malvasia kept in unresolved per X2).'
    )
    st = r.setdefault('styles', {})
    st['eu_categories'] = ['Wine', 'Sparkling Wine', 'Semi-sparkling wine', 'Aerated semi-sparkling wine']
    st['rules'] = {
        'max_yield_hl_ha': 225.0,
        'note': 'Maximum yield 225 hl/ha across Wine, Sparkling Wine, Semi-sparkling wine and Aerated semi-sparkling wine (IVV Caderno de Especificações IG Tejo).'
    }
    st['sources'] = [src_tejo]
    save_json(rp, r)

    wp = DATA / 'wines' / 'pt-tejo.json'
    w = load_json(wp)
    if not any('sparkling' in (x.get('kinds') or []) for x in w['styles']['list']):
        w['styles']['list'].append({
            'name': 'Vinho espumante',
            'name_en': 'Sparkling wine (white, rosé or red)',
            'colour': None,
            'kinds': ['sparkling'],
            'grapes': [],
            'grapes_rule': None
        })
    w['styles']['sources'] = [src_tejo]
    save_json(wp, w)

    # --- C4d: pt-tavora-varosa (IVV Caderno DO Távora-Varosa) ---
    src_tv = {
        'url': 'https://www.ivv.gov.pt/wp-content/uploads/2026/02/DO_Tavora-Varosa.pdf',
        'title': 'Caderno de Especificações DO Távora-Varosa (IVV / PDO-PT-A1541)',
        'publisher': 'Instituto da Vinha e do Vinho (IVV), Portugal',
        'accessed': ACCESSED,
        'tier': 'official'
    }
    r, rp = apply_region_grapes(
        'pt-tavora-varosa', specs['pt-tavora-varosa'], src_tv,
        'Re-extracted from current IVV Caderno de Especificações DO Távora-Varosa (37 authorised varieties with PRT codes).'
    )
    st = r.setdefault('styles', {})
    st['eu_categories'] = ['Sparkling Wine', 'Wine']
    st['rules'] = {
        'max_yield_hl_ha': 90.0,
        'note': 'Maximum yield 80 hl/ha for red wines and 90 hl/ha for white and rosé wines (IVV Caderno de Especificações DO Távora-Varosa).'
    }
    st['sources'] = [src_tv]
    save_json(rp, r)

    wp = DATA / 'wines' / 'pt-tavora-varosa.json'
    w = load_json(wp)
    w['styles']['main_grapes'] = [
        {'id': gid, 'name': specs['pt-tavora-varosa']['spec_names'][gid]}
        for gid in specs['pt-tavora-varosa']['principal']
    ]
    w['styles']['sources'] = [src_tv]
    save_json(wp, w)


def sync_grape_reverse_index():
    """Keep data/grapes/*.json regions arrays and index.json n_regions synced with data/regions/*.json."""
    by_grape = {}
    for rp in sorted((DATA / 'regions').glob('*.json')):
        if rp.name == 'index.json':
            continue
        r = load_json(rp)
        rid = r['id']
        g = r.get('grapes') or {}
        seen = set()
        for gid in (g.get('permitted') or []) + (g.get('principal') or []):
            if gid not in seen:
                seen.add(gid)
                by_grape.setdefault(gid, []).append(rid)

    idx_p = DATA / 'grapes' / 'index.json'
    idx = load_json(idx_p)
    idx_by_id = {x['id']: x for x in idx}
    idx_changed = False

    for gp in sorted((DATA / 'grapes').glob('*.json')):
        if gp.name == 'index.json':
            continue
        g = load_json(gp)
        gid = g['id']
        new_regs = sorted(by_grape.get(gid, []))
        if g.get('regions', []) != new_regs:
            g['regions'] = new_regs
            save_json(gp, g)
        if gid in idx_by_id and idx_by_id[gid].get('n_regions') != len(new_regs):
            idx_by_id[gid]['n_regions'] = len(new_regs)
            idx_changed = True

    if idx_changed:
        save_json(idx_p, idx)




SKIN_BUCKET = {'noir': 'black', 'blanc': 'white', 'gris': 'grey/pink', 'rose': 'grey/pink', 'rouge': 'black'}

def sync_web_indexes():
    """Incrementally sync data/web/grapes.json, search.json, families.json, facets.json, and wines.json."""
    web_dir = DATA / 'web'
    web_grapes = load_json(web_dir / 'grapes.json')
    fam = load_json(web_dir / 'families.json')
    fac = load_json(web_dir / 'facets.json')
    search = load_json(web_dir / 'search.json')

    # Ensure arinto-dos-acores exists in data/web/grapes.json and data/web/search.json
    if 'arinto-dos-acores' not in web_grapes:
        web_grapes['arinto-dos-acores'] = ['Arinto dos Açores', 'blanc', 2]
        web_grapes = dict(sorted(web_grapes.items()))

    find_g = {e['id']: e for e in search if e.get('k') == 'grape'}
    if 'arinto-dos-acores' not in find_g:
        entry = {
            'k': 'grape',
            'id': 'arinto-dos-acores',
            't': 'Arinto dos Açores',
            's': 'grape · blanc · Portugal',
            'n': ['arinto dos acores'],
            'w': 2
        }
        search.append(entry)
        find_g['arinto-dos-acores'] = entry

    # Sync grape region counts from data/grapes/*.json
    by_grape = {}
    for gp in sorted((DATA / 'grapes').glob('*.json')):
        if gp.name == 'index.json':
            continue
        gd = load_json(gp)
        gid = gd['id']
        regs = gd.get('regions') or []
        by_grape[gid] = regs
        if gid in web_grapes and web_grapes[gid][2] != len(regs):
            web_grapes[gid][2] = len(regs)
        if gid in find_g and 'w' in find_g[gid] and find_g[gid]['w'] != len(regs):
            find_g[gid]['w'] = len(regs)

    for f in fam.get('families') or []:
        for m in f.get('members') or []:
            gid = m.get('id')
            if gid in by_grape and m.get('regions') != by_grape[gid]:
                m['regions'] = by_grape[gid]

    # Sync facets for touched Group C regions
    for rid in [
        'bg-dunavska-ravnina', 'bg-trakiyska-nizina', 'bg-melnik',
        'hu-nagy-somlo', 'es-sierra-norte-de-sevilla',
        'es-serra-de-tramuntana-costa-nord', 'pt-biscoitos', 'pt-pico',
        'pt-tejo', 'pt-tavora-varosa',
    ]:
        if rid not in fac:
            continue
        r = load_json(DATA / 'regions' / f'{rid}.json')
        perm = sorted(set((r.get('grapes') or {}).get('permitted') or []))
        fac[rid]['g'] = perm
        fac[rid]['sk'] = sorted({SKIN_BUCKET[web_grapes[g][1]] for g in perm if g in web_grapes and web_grapes[g][1] in SKIN_BUCKET})
        eu_cats = (r.get('styles') or {}).get('eu_categories')
        if eu_cats and 'cat' in fac[rid]:
            fac[rid]['cat'] = eu_cats

    for name, obj in (('grapes', web_grapes), ('families', fam), ('facets', fac), ('search', search)):
        (web_dir / f'{name}.json').write_text(json.dumps(obj, ensure_ascii=False, separators=(',', ':')), 'utf8')


def sync_web_wines_index():
    """Keep data/web/wines.json style/producer counts synced for touched Group C regions."""
    ix_p = DATA / 'web' / 'wines.json'
    ix = load_json(ix_p)
    changed = False
    for rid in [
        'bg-dunavska-ravnina', 'bg-trakiyska-nizina', 'bg-melnik',
        'hu-nagy-somlo', 'es-sierra-norte-de-sevilla',
        'es-serra-de-tramuntana-costa-nord', 'pt-biscoitos', 'pt-pico',
        'pt-tejo', 'pt-tavora-varosa', 'it-cortona',
    ]:
        wp = DATA / 'wines' / f'{rid}.json'
        if not wp.exists():
            continue
        w = load_json(wp)
        s = len((w.get('styles') or {}).get('list') or [])
        pr = len((w.get('producers') or {}).get('list') or [])
        cur = ix.get(rid)
        if cur != {'s': s, 'p': pr}:
            ix[rid] = {'s': s, 'p': pr}
            changed = True
    if changed:
        ix_p.write_text(json.dumps(dict(sorted(ix.items())), ensure_ascii=False, separators=(',', ':')), 'utf8')


def main():
    ensure_arinto_dos_acores()
    fix_b_mopup_malvasia()
    resync_group_c()
    sync_grape_reverse_index()
    sync_web_indexes()
    sync_web_wines_index()
    print('group_c_resync: complete')


if __name__ == '__main__':
    main()
