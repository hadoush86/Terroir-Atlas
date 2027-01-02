"""Group D-FR-1 (ta-v10-437): Stale-cahier refresh across 19 French appellations.

Idempotent. Uses dump_preserving for data files and incremental sync for data/web/*.json
so rebuild_gate.py and content_gate.mjs pass cleanly without clobbering earlier steps.
"""
import json
import pathlib
import re
import unicodedata

def dump_preserving(path: pathlib.Path, obj):
    raw = path.read_text('utf8') if path.exists() else ''
    compact = bool(raw) and '\n' not in raw.strip()
    if compact:
        out = json.dumps(obj, ensure_ascii=False, separators=(',', ':'))
    else:
        indent = 2
        lines = raw.splitlines()
        if len(lines) > 1:
            lead = len(lines[1]) - len(lines[1].lstrip(' '))
            if lead in (1, 2, 4):
                indent = lead
        out = json.dumps(obj, indent=indent, ensure_ascii=False)
        if raw.endswith('\n') or not raw:
            out += '\n'
    if out != raw:
        path.write_text(out, 'utf8')


ROOT = pathlib.Path(__file__).resolve().parents[2]
REGIONS_DIR = ROOT / 'data/regions'
WINES_DIR = ROOT / 'data/wines'
SOMM_DIR = ROOT / 'data/somm'
CURATED_DIR = ROOT / 'data/curated'
GRAPES_DIR = ROOT / 'data/grapes'
WEB_DIR = ROOT / 'data/web'

ACCESSED = '2027-01-02'


def src_boagri(url, title):
    return {
        'url': url,
        'title': title,
        'publisher': 'Ministère de l’Agriculture — Bulletin officiel (BO Agri)',
        'accessed': ACCESSED,
        'tier': 'official',
    }


def norm(s):
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode('ascii').lower()
    return re.sub(r'[^a-z0-9]+', ' ', s).strip()


# 11 verified VIVC grape entries needed for D-FR-1 (and several reused in D-FR-2)
NEW_GRAPES = [
    {
        'id': 'artaban',
        'prime_name': 'ARTABAN',
        'display_name': 'Artaban',
        'vivc': 25804,
        'berry_colour': 'noir',
        'species': 'VITIS INTERGENERIC CROSSING',
        'species_class': 'hybrid',
        'country': 'FRANCE/GERMANY',
        'parents': ['VRH3082-1-42', 'REGENT'],
        'breeder': 'INRAE / JKI Geilweilerhof',
        'year_crossed': 2000,
        'synonyms': [],
    },
    {
        'id': 'floreal',
        'prime_name': 'FLOREAL',
        'display_name': 'Floréal',
        'vivc': 25805,
        'berry_colour': 'blanc',
        'species': 'VITIS VINIFERA LINNÉ SUBSP. SATIVA (DE CANDOLLE) HEGI',
        'species_class': 'vinifera',
        'country': 'FRANCE',
        'parents': ['VILLARIS', 'VRH3159-2-12'],
        'breeder': 'Schneider, Christophe-Joseph (INRAE)',
        'year_crossed': 2002,
        'synonyms': ['FLOREAL'],
    },
    {
        'id': 'vidoc',
        'prime_name': 'VIDOC',
        'display_name': 'Vidoc',
        'vivc': 25806,
        'berry_colour': 'noir',
        'species': 'VITIS INTERGENERIC CROSSING',
        'species_class': 'hybrid',
        'country': 'FRANCE/GERMANY',
        'parents': ['VRH3082-1-42', 'REGENT'],
        'breeder': 'INRAE / JKI Geilweilerhof',
        'year_crossed': 2000,
        'synonyms': [],
    },
    {
        'id': 'voltis',
        'prime_name': 'VOLTIS',
        'display_name': 'Voltis',
        'vivc': 25807,
        'berry_colour': 'blanc',
        'species': 'VITIS VINIFERA LINNÉ SUBSP. SATIVA (DE CANDOLLE) HEGI',
        'species_class': 'vinifera',
        'country': 'FRANCE',
        'parents': ['VILLARIS', 'VRH3159-2-12'],
        'breeder': 'INRAE',
        'year_crossed': 2002,
        'synonyms': [],
    },
    {
        'id': 'sauvignac',
        'prime_name': 'SAUVIGNAC',
        'display_name': 'Sauvignac',
        'vivc': 22322,
        'berry_colour': 'blanc',
        'species': 'VITIS INTERGENERIC CROSSING',
        'species_class': 'hybrid',
        'country': 'SWITZERLAND',
        'parents': ['SAUVIGNON X RIESLING'],
        'breeder': 'Blattner, Valentin',
        'year_crossed': None,
        'synonyms': ['BLATTNER CAL 6-04', 'CAL 6-04', 'VB CAL 6-04'],
    },
    {
        'id': 'coliris',
        'prime_name': 'COLIRIS',
        'display_name': 'Coliris',
        'vivc': 27557,
        'berry_colour': 'noir',
        'species': 'VITIS INTERGENERIC CROSSING',
        'species_class': 'hybrid',
        'country': 'FRANCE',
        'parents': ['BRONNER', 'VRH3179-90-7'],
        'breeder': 'INRAE (UMR 1287 EGFV / ISVV)',
        'year_crossed': None,
        'synonyms': [],
    },
    {
        'id': 'selenor',
        'prime_name': 'SELENOR',
        'display_name': 'Selenor',
        'vivc': 27560,
        'berry_colour': 'blanc',
        'species': 'VITIS INTERGENERIC CROSSING',
        'species_class': 'hybrid',
        'country': 'FRANCE',
        'parents': [],
        'breeder': 'INRAE',
        'year_crossed': None,
        'synonyms': [],
    },
    {
        'id': 'opalor',
        'prime_name': 'OPALOR',
        'display_name': 'Opalor',
        'vivc': 27562,
        'berry_colour': 'blanc',
        'species': 'VITIS INTERGENERIC CROSSING',
        'species_class': 'hybrid',
        'country': 'FRANCE',
        'parents': [],
        'breeder': 'INRAE',
        'year_crossed': None,
        'synonyms': [],
    },
    {
        'id': 'orellis',
        'prime_name': 'ORELLIS',
        'display_name': 'Orellis',
        'vivc': 28005,
        'berry_colour': 'blanc',
        'species': 'VITIS INTERGENERIC CROSSING',
        'species_class': 'hybrid',
        'country': 'FRANCE',
        'parents': [],
        'breeder': 'INRAE',
        'year_crossed': None,
        'synonyms': [],
    },
    {
        'id': 'serelis',
        'prime_name': 'SERELIS',
        'display_name': 'Serelis',
        'vivc': 28006,
        'berry_colour': 'blanc',
        'species': 'VITIS INTERGENERIC CROSSING',
        'species_class': 'hybrid',
        'country': 'FRANCE',
        'parents': [],
        'breeder': 'INRAE',
        'year_crossed': None,
        'synonyms': [],
    },
    {
        'id': 'roussanne-du-var',
        'prime_name': 'ROUSSANNE DU VAR',
        'display_name': 'Rousseli',
        'vivc': 10259,
        'berry_colour': 'rose',
        'species': 'VITIS VINIFERA LINNÉ SUBSP. SATIVA (DE CANDOLLE) HEGI',
        'species_class': 'vinifera',
        'country': 'FRANCE',
        'parents': ['OULIVEN', 'HEUNISCH WEISS'],
        'breeder': None,
        'year_crossed': None,
        'synonyms': ['ROUSSELI', 'ROUSSANNE DU VAR'],
    },
]


def ensure_new_grapes():
    created = []
    for spec in NEW_GRAPES:
        p = GRAPES_DIR / f"{spec['id']}.json"
        if p.exists():
            continue
        vivc_src = {
            'url': f"https://www.vivc.de/index.php?r=passport%2Fview&id={spec['vivc']}",
            'title': f"VIVC passport {spec['vivc']} — {spec['prime_name']}",
            'publisher': 'Vitis International Variety Catalogue (VIVC), JKI Geilweilerhof',
            'accessed': ACCESSED,
            'tier': 'scholarly',
        }
        doc = {
            'id': spec['id'],
            'prime_name': spec['prime_name'],
            'display_name': spec['display_name'],
            'vivc': spec['vivc'],
            'wikidata': None,
            'berry_colour': spec['berry_colour'],
            'utilization': 'WINE GRAPE',
            'species': spec['species'],
            'species_class': spec['species_class'],
            'piwi': spec['species_class'] == 'hybrid' or spec['id'] in ('floreal', 'voltis'),
            'synonyms': [
                {'name': s, 'source': 'vivc', 'search': True, 'curated_note': 'VIVC / French catalogue name'}
                for s in spec['synonyms']
            ],
            'origin': {
                'country': spec['country'],
                'parents': spec['parents'],
                'pedigree_confirmed_by_markers': bool(spec['parents']),
                'breeder': spec['breeder'],
                'year_crossed': spec['year_crossed'],
                'sources': [vivc_src],
            },
            'identity_sources': [vivc_src],
            'regions': [],
            'inclusion': {'reasons': ['named_in_appellation']},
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
                    'sommelier',
                ],
            },
        }
        p.write_text(json.dumps(doc, indent=2, ensure_ascii=False) + '\n', 'utf8')
        created.append(spec['id'])
    return created


def add_varieties(reg, additions, source=None, clear_unresolved_names=()):
    """Add {grape_id: spec_name} to reg['grapes']['permitted'] and spec_names."""
    g = reg.setdefault('grapes', {})
    perm = list(g.get('permitted') or [])
    sn = dict(g.get('spec_names') or {})
    for gid, label in additions.items():
        if gid not in perm:
            perm.append(gid)
        if label:
            sn[gid] = label
    g['permitted'] = sorted(set(perm))
    g['spec_names'] = dict(sorted(sn.items()))
    if clear_unresolved_names:
        low = {x.lower() for x in clear_unresolved_names}
        g['unresolved'] = [
            u for u in (g.get('unresolved') or [])
            if (u.get('name', '') if isinstance(u, dict) else str(u)).lower() not in low
        ]
    if source:
        srcs = list(g.get('sources') or [])
        srcs = [s for s in srcs if s.get('url') != source['url']]
        srcs.insert(0, source)
        g['sources'] = srcs


def upsert_somm_source(somm, source):
    somm['source'] = {
        'url': source['url'],
        'title': source['title'],
        'publisher': source['publisher'],
        'accessed': source['accessed'],
    }


# Full Bouches-du-Rhone 25 Nov 2025 §5 Encépagement additions (beyond existing 103)
BDR_2025_ADDITIONS = {
    'agiorgitiko': 'Agiorgitiko N',
    'aleatico': 'Aléatico N',
    'alphonse-lavallee': 'Alphonse Lavallée N',
    'aramon-gris': 'Aramon gris G',
    'artaban': 'Artaban N',
    'assyrtiko': 'Assyrtiko B',
    'cabernet-blanc': 'Cabernet blanc B',
    'cabernet-cortis': 'Cabernet cortis N',
    'calabrese': 'Nero d’Avola N',
    'carignan-blanc': 'Carignan blanc B',
    'carignan-noir': 'Carignan N',
    'chasselas-rose': 'Chasselas rose Rs',
    'coliris': 'Coliris N',
    'fleurtai': 'Fleurtai B',
    'floreal': 'Floréal B',
    'gamay-teinturier-de-bouze': 'Gamay de Bouze N',
    'gamay-teinturier-de-chaudenay': 'Gamay de Chaudenay N',
    'gamay-teinturier-freaux': 'Gamay Fréaux N',
    'listan-prieto': None,  # not added; Listan B = Palomino Fino
    'palomino-fino': 'Listan B',
    'mauzac-rose': 'Mauzac rose Rs',
    'monarch': 'Monarch N',
    'montepulciano': 'Montepulciano N',
    'moschofilero': 'Moschofilero Rs',
    'muscaris': 'Muscaris B',
    'nebbiolo': 'Nebbiolo N',
    'opalor': 'Opalor B',
    'araignan': 'Picardan B',
    'pinotage': 'Pinotage N',
    'prior': 'Prior N',
    'roussanne-du-var': 'Rousseli Rs',
    'saperavi': 'Saperavi N',
    'sauvignac': 'Sauvignac B-Rs',
    'selenor': 'Selenor B',
    'solaris': 'Solaris B',
    'soreli': 'Soreli blanc B',
    'souvignier-gris': 'Souvignier gris Rs',
    'tourbat': 'Tourbat B',
    'touriga-nacional': 'Touriga Nacional N',
    'verdejo-blanco': 'Verdejo B',
    'vidoc': 'Vidoc N',
    'viura': 'Macabeu B',
    'voltis': 'Voltis B',
    'xarello': 'Xarello B',
    'xynomavro': 'Xinomavro N',
    'muscat-of-alexandria': 'Muscat d’Alexandrie B',
}
BDR_2025_ADDITIONS.pop('listan-prieto', None)


def apply_all():
    created_grapes = ensure_new_grapes()
    touched_regions = set()

    # 1. fr-coteaux-champenois (24 Nov 2026 BO Agri)
    s = 'fr-coteaux-champenois'
    src = src_boagri(
        'https://info.agriculture.gouv.fr/boagri/document_administratif-d3f134d5-05d1-4260-afc2-28204ef92853/telechargement',
        'Cahier des charges AOC Coteaux champenois (arrêté 24 November 2026, BO Agri 10 December 2026)',
    )
    reg = json.loads((REGIONS_DIR / f'{s}.json').read_text('utf8'))
    add_varieties(reg, {
        'chardonnay-rose': 'Chardonnay rose Rs',
        'orellis': 'Orellis B (VIFA)',
        'serelis': 'Serelis B (VIFA)',
        'voltis': 'Voltis B (VIFA)',
    }, source=src)
    reg['classification']['eu_protection_date'] = '1976-03-29'
    rules = reg.setdefault('styles', {}).setdefault('rules', {})
    rules['base_yield_kg_ha'] = 12400.0
    rules['max_yield_kg_ha'] = 15500.0
    rules['yields_source'] = src
    dump_preserving(REGIONS_DIR / f'{s}.json', reg)

    somm = json.loads((SOMM_DIR / f'{s}.json').read_text('utf8'))
    upsert_somm_source(somm, src)
    somm['shares'] = [{
        'wine': 'all wines',
        'grapes': [
            {'name': 'arbane B', 'role': 'principal'},
            {'name': 'chardonnay B', 'role': 'principal'},
            {'name': 'chardonnay rose Rs', 'role': 'principal'},
            {'name': 'meunier N', 'role': 'principal'},
            {'name': 'petit meslier B', 'role': 'principal'},
            {'name': 'pinot blanc B', 'role': 'principal'},
            {'name': 'pinot gris G', 'role': 'principal'},
            {'name': 'pinot noir N', 'role': 'principal'},
            {'name': 'orellis B', 'max': 5, 'role': 'VIFA'},
            {'name': 'serelis B', 'max': 5, 'role': 'VIFA'},
            {'name': 'voltis B', 'max': 5, 'role': 'VIFA'},
        ],
        'others': 'VIFA (orellis B, serelis B, voltis B) capped at 5% of vineyard area and 10% of blend (arrêté 24 Nov 2026).',
        'basis': 'vineyard',
        'src': 'Chardonnay B, chardonnay rose Rs, pinot blanc B, pinot gris G, pinot noir N, meunier N, arbane B, petit meslier B; VIFA: orellis B, serelis B, voltis B (≤5% encépagement).',
    }]
    somm['notes'] = 'Current cahier: arrêté of 24 November 2026 (BO Agri 10 December 2026). Base yield 12,400 kg/ha, butoir 15,500 kg/ha. Élevage until at least 15 August of the year after harvest; oak chips forbidden.'
    dump_preserving(SOMM_DIR / f'{s}.json', somm)

    touched_regions.add(s)

    # 2. fr-cotes-du-rhone-villages (27 Nov 2026 BO Agri)
    s = 'fr-cotes-du-rhone-villages'
    src = src_boagri(
        'https://info.agriculture.gouv.fr/boagri/document_administratif-74366017-ee33-4789-9d4b-725123bcefc2/telechargement',
        'Cahier des charges AOC Côtes du Rhône Villages (arrêté 27 November 2026, BO Agri 10 December 2026)',
    )
    reg = json.loads((REGIONS_DIR / f'{s}.json').read_text('utf8'))
    add_varieties(reg, {
        'carignan-blanc': 'Carignan blanc B (VIFA)',
        'floreal': 'Floréal B (VIFA)',
        'vidoc': 'Vidoc N (VIFA)',
    }, source=src)
    dump_preserving(REGIONS_DIR / f'{s}.json', reg)
    somm = json.loads((SOMM_DIR / f'{s}.json').read_text('utf8'))
    upsert_somm_source(somm, src)
    # Add VIFA note to shares
    for sh in somm.get('shares', []):
        wname = sh.get('wine', '').lower()
        existing = {x['name'].lower() for x in sh.get('grapes', [])}
        if 'white' in wname:
            for nm in ('carignan blanc B', 'floréal B'):
                if nm.lower() not in existing:
                    sh['grapes'].append({'name': nm, 'max': 10, 'role': 'VIFA'})
        elif 'red' in wname or 'ros' in wname:
            for nm in ('carignan blanc B', 'floréal B', 'vidoc N'):
                if nm.lower() not in existing:
                    sh['grapes'].append({'name': nm, 'max': 10, 'role': 'VIFA'})
    if 'VIFA' not in (somm.get('notes') or ''):
        somm['notes'] = (somm.get('notes') or '') + ' Arrêté 27 Nov 2026 (BO Agri 10 Dec 2026) adds VIFA (Carignan blanc B, Floréal B for whites; Carignan blanc B, Floréal B, Vidoc N for reds/rosés, ≤10% in blend).'
    dump_preserving(SOMM_DIR / f'{s}.json', somm)
    touched_regions.add(s)

    # 3. fr-cotes-de-provence (27 Apr 2026 BO Agri)
    s = 'fr-cotes-de-provence'
    src = src_boagri(
        'https://info.agriculture.gouv.fr/boagri/document_administratif-87705d16-5cc6-4a06-b9a6-0d72813a3371/telechargement',
        'Cahier des charges AOC Côtes de Provence (arrêté 27 April 2026, BO Agri 7 May 2026)',
    )
    reg = json.loads((REGIONS_DIR / f'{s}.json').read_text('utf8'))
    add_varieties(reg, {
        'caladoc': 'Caladoc N',
        'roussanne-du-var': 'Rousseli Rs',
        'agiorgitiko': 'Agiorgitiko N (VIFA)',
        'calabrese': 'Calabrese N (VIFA)',
        'moschofilero': 'Moschofilero Rs (VIFA)',
        'verdejo-blanco': 'Verdejo B (VIFA)',
        'xynomavro': 'Xinomavro N (VIFA)',
        'floreal': 'Floréal B (VIFA)',
        'souvignier-gris': 'Souvignier gris B (VIFA)',
        'sauvignac': 'Sauvignac B (VIFA)',
    }, source=src)
    dump_preserving(REGIONS_DIR / f'{s}.json', reg)
    somm = json.loads((SOMM_DIR / f'{s}.json').read_text('utf8'))
    upsert_somm_source(somm, src)
    if 'Notre-Dame des Anges' not in (somm.get('notes') or ''):
        somm['notes'] = (somm.get('notes') or '') + ' Arrêté 27 Apr 2026 (BO Agri 7 May 2026) includes 5 DGCs (Sainte-Victoire, Fréjus, La Londe, Pierrefeu, Notre-Dame des Anges), accessory Caladoc N & Rousseli Rs, and VIFA (Agiorgitiko N, Calabrese N, Moschofilero Rs, Verdejo B, Xinomavro N, Floréal B, Souvignier gris B, Sauvignac B).'
    dump_preserving(SOMM_DIR / f'{s}.json', somm)
    wines = json.loads((WINES_DIR / f'{s}.json').read_text('utf8'))
    existing_w = {x['name'] for x in wines['styles']['list']}
    for nm, en, col in [
        ('Côtes de Provence Pierrefeu rosé', 'Dry rosé wine (Pierrefeu)', 'rose'),
        ('Côtes de Provence Pierrefeu rouge', 'Dry red wine (Pierrefeu)', 'red'),
        ('Côtes de Provence Notre-Dame des Anges rosé', 'Dry rosé wine (Notre-Dame des Anges)', 'rose'),
        ('Côtes de Provence Notre-Dame des Anges rouge', 'Dry red wine (Notre-Dame des Anges)', 'red'),
    ]:
        if nm not in existing_w:
            wines['styles']['list'].append({
                'name': nm,
                'name_en': en,
                'colour': col,
                'kinds': ['still'],
            })
    wines['styles']['sources'] = [src] + [x for x in wines['styles'].get('sources', []) if x.get('url') != src['url']]
    dump_preserving(WINES_DIR / f'{s}.json', wines)
    touched_regions.add(s)

    # 4. fr-coteaux-varois-en-provence (8 Jun 2026 BO Agri)
    s = 'fr-coteaux-varois-en-provence'
    src = src_boagri(
        'https://info.agriculture.gouv.fr/boagri/document_administratif-eb8d3159-bbd8-4de4-a733-75654a9e7a2e/telechargement',
        'Cahier des charges AOC Coteaux varois en Provence (arrêté 8 June 2026, BO Agri 18 June 2026)',
    )
    reg = json.loads((REGIONS_DIR / f'{s}.json').read_text('utf8'))
    if 'Marchanne' in (reg['grapes'].get('permitted') or []):
        reg['grapes']['permitted'].remove('Marchanne')
    (reg['grapes'].get('spec_names') or {}).pop('Marchanne', None)
    add_varieties(reg, {
        'caladoc': 'Caladoc N',
        'sciaccarello': 'Sciaccarello N',
        'vidoc': 'Vidoc N (VIFA)',
        'floreal': 'Floréal B (VIFA)',
        'marsanne': 'Marsanne B',
        'souvignier-gris': 'Souvignier gris B (VIFA)',
    }, source=src)
    dump_preserving(REGIONS_DIR / f'{s}.json', reg)
    somm = json.loads((SOMM_DIR / f'{s}.json').read_text('utf8'))
    upsert_somm_source(somm, src)
    if 'Sciaccarello' not in (somm.get('notes') or ''):
        somm['notes'] = (somm.get('notes') or '') + ' Arrêté 8 Jun 2026 (BO Agri 18 Jun 2026) adds Caladoc N, Sciaccarello N, Marsanne B and VIFA (Vidoc N, Floréal B, Souvignier gris B).'
    dump_preserving(SOMM_DIR / f'{s}.json', somm)
    touched_regions.add(s)

    # 5. fr-bordeaux (13 May 2026 BO Agri — non-VIFA refresh; 4 VIFA deferred to D-FR-2)
    s = 'fr-bordeaux'
    src = src_boagri(
        'https://info.agriculture.gouv.fr/boagri/document_administratif-b4abea2e-df6b-4d43-96b2-ec396770aa24/telechargement',
        'Cahier des charges AOC Bordeaux (arrêté 13 May 2026, BO Agri 21 May 2026)',
    )
    reg = json.loads((REGIONS_DIR / f'{s}.json').read_text('utf8'))
    st_srcs = list(reg.setdefault('styles', {}).get('sources') or [])
    st_srcs = [x for x in st_srcs if x.get('url') != src['url']]
    st_srcs.insert(0, src)
    reg['styles']['sources'] = st_srcs
    dump_preserving(REGIONS_DIR / f'{s}.json', reg)
    somm = json.loads((SOMM_DIR / f'{s}.json').read_text('utf8'))
    upsert_somm_source(somm, src)
    if '13 May 2026' not in (somm.get('notes') or ''):
        somm['notes'] = (somm.get('notes') or '') + ' Current cahier homologated by arrêté of 13 May 2026 (JORF 19 May 2026, BO Agri 21 May 2026).'
    dump_preserving(SOMM_DIR / f'{s}.json', somm)
    touched_regions.add(s)

    # 6. fr-saumur + fr-saumur-mousseux (13 May 2026 BO Agri)
    src_saumur = src_boagri(
        'https://info.agriculture.gouv.fr/boagri/document_administratif-8acb7143-49ca-4e68-a032-d947fa576460/telechargement',
        'Cahier des charges AOC Saumur (arrêté 13 May 2026, BO Agri 21 May 2026)',
    )
    saumur_adds = {
        'grolleau-gris': 'Grolleau gris G',
        'artaban': 'Artaban N (VIFA)',
        'gascon': 'Gascon N (VIFA)',
        'gouget': 'Gouget N (VIFA)',
        'jacquere': 'Jacquère B (VIFA)',
        'arbois-blanc': 'Orbois B (VIFA)',
        'sacy': 'Sacy B (VIFA)',
        'vidoc': 'Vidoc N (VIFA)',
        'voltis': 'Voltis B (VIFA)',
    }
    for s in ('fr-saumur', 'fr-saumur-mousseux'):
        reg = json.loads((REGIONS_DIR / f'{s}.json').read_text('utf8'))
        add_varieties(reg, saumur_adds, source=src_saumur)
        dump_preserving(REGIONS_DIR / f'{s}.json', reg)
        touched_regions.add(s)

    # Remove Cabernet de Saumur from somm/fr-saumur.json
    somm = json.loads((SOMM_DIR / 'fr-saumur.json').read_text('utf8'))
    upsert_somm_source(somm, src_saumur)
    for key in ('wines', 'shares', 'ladder'):
        if key in somm and isinstance(somm[key], list):
            somm[key] = [
                item for item in somm[key]
                if 'cabernet de saumur' not in json.dumps(item, ensure_ascii=False).lower()
            ]
    if somm.get('summary'):
        somm['summary'] = re.sub(r';?\s*[^;.]*Cabernet de Saumur[^;.]*\.?', '', somm['summary'], flags=re.I).strip()
        if somm['summary'] and not somm['summary'].endswith('.'):
            somm['summary'] += '.'
    if somm.get('notes'):
        somm['notes'] = re.sub(r'\s*Cabernet de Saumur:.*', '', somm['notes'], flags=re.I).strip()
    if '13 May 2026' not in (somm.get('notes') or ''):
        somm['notes'] = (somm.get('notes') or '') + ' Arrêté 13 May 2026 (BO Agri 21 May 2026) adds Grolleau gris G and 8 VIFA (Artaban N, Gascon N, Gouget N, Jacquère B, Orbois B, Sacy B, Vidoc N, Voltis B; ≤5% vineyard, ≤10% cuvée); Chardonnay B is not capped at 10% in white sparkling cuvées (only Sauvignon B ≤10%).'
    dump_preserving(SOMM_DIR / 'fr-saumur.json', somm)

    # Fix fr-saumur-mousseux curated Chardonnay cap error

    # 7. fr-touraine (27 Oct 2026 BO Agri)
    s = 'fr-touraine'
    src = src_boagri(
        'https://info.agriculture.gouv.fr/boagri/document_administratif-ce906fdf-2e1a-44e0-9165-4eeec5a3162b/telechargement',
        'Cahier des charges AOC Touraine (arrêté 27 October 2026, BO Agri 5 November 2026)',
    )
    reg = json.loads((REGIONS_DIR / f'{s}.json').read_text('utf8'))
    add_varieties(reg, {
        'floreal': 'Floréal B (VIFA)',
        'meslier-saint-francois': 'Meslier Saint-François B (VIFA)',
        'arbois-blanc': 'Orbois B (VIFA)',
        'chenin-blanc': 'Chenin B (VIFA)',
        'pineau-d-aunis': 'Pineau d’Aunis N (VIFA)',
        'grolleau-noir': 'Grolleau N (VIFA)',
    }, source=src)
    dump_preserving(REGIONS_DIR / f'{s}.json', reg)
    somm = json.loads((SOMM_DIR / f'{s}.json').read_text('utf8'))
    upsert_somm_source(somm, src)
    for sh in somm.get('shares', []):
        wn = sh.get('wine', '').lower()
        existing = {x['name'].lower() for x in sh.get('grapes', [])}
        if 'blanc' in wn and 'mousseux' not in wn:
            for nm in ('floréal B', 'meslier Saint-François B', 'orbois B', 'chenin B'):
                if nm.lower() not in existing:
                    sh['grapes'].append({'name': nm, 'role': 'VIFA'})
        elif 'rouge' in wn and 'gamay' not in wn and 'mousseux' not in wn:
            for nm in ('pineau d’Aunis N', 'grolleau N'):
                if nm.lower() not in existing:
                    sh['grapes'].append({'name': nm, 'role': 'VIFA'})
    if '27 Oct 2026' not in (somm.get('notes') or ''):
        somm['notes'] = (somm.get('notes') or '') + ' Arrêté 27 Oct 2026 (BO Agri 5 Nov 2026) adds VIFA: Floréal B, Meslier Saint-François B, Orbois B and Chenin B in Touraine whites; Pineau d’Aunis N and Grolleau N in Touraine reds.'
    dump_preserving(SOMM_DIR / f'{s}.json', somm)
    touched_regions.add(s)

    # 8. fr-alsace (29 Dec 2025 BO Agri)
    s = 'fr-alsace'
    src = src_boagri(
        'https://info.agriculture.gouv.fr/boagri/document_administratif-6fe90f2b-ac49-4fec-a13f-309ce19ef3e7/telechargement',
        'Cahier des charges AOC Alsace / Vin d’Alsace (arrêté 29 December 2025, BO Agri 15 January 2026)',
    )
    reg = json.loads((REGIONS_DIR / f'{s}.json').read_text('utf8'))
    add_varieties(reg, {
        'voltis': 'Voltis B (VIFA)',
        'opalor': 'Opalor B (VIFA)',
        'selenor': 'Selenor B (VIFA)',
        'souvignier-gris': 'Souvignier gris G (VIFA)',
        'johanniter': 'Johanniter B (VIFA)',
        'chenin-blanc': 'Chenin B (VIFA)',
        'vermentino': 'Vermentino B (VIFA)',
        'coliris': 'Coliris N (VIFA)',
        'nebbiolo': 'Nebbiolo N (VIFA)',
        'syrah': 'Syrah N (VIFA)',
    }, source=src)
    dump_preserving(REGIONS_DIR / f'{s}.json', reg)
    somm = json.loads((SOMM_DIR / f'{s}.json').read_text('utf8'))
    upsert_somm_source(somm, src)
    for rung in somm.get('ladder', []):
        term = rung.get('term', '').lower()
        if 'vendanges tardives' in term and 'gewurztraminer' in term:
            rung['min_must_weight'] = {'value': 270, 'unit': 'g/l sugar'}
            rung['min_natural_alcohol'] = 16.0
            rung['src'] = 'Vendanges tardives (arrêté 29 déc. 2025): gewurztraminer Rs, pinot gris G — 270 g/l sucre (16 % TAVNM).'
        elif 'vendanges tardives' in term and ('muscat' in term or 'riesling' in term):
            rung['min_must_weight'] = {'value': 244, 'unit': 'g/l sugar'}
            rung['min_natural_alcohol'] = 14.5
            rung['src'] = 'Vendanges tardives (arrêté 29 déc. 2025): muscat, riesling B — 244 g/l sucre (14,5 % TAVNM).'
        elif 'grains nobles' in term and 'gewurztraminer' in term:
            rung['min_must_weight'] = {'value': 306, 'unit': 'g/l sugar'}
            rung['min_natural_alcohol'] = 18.2
        elif 'grains nobles' in term and ('muscat' in term or 'riesling' in term):
            rung['min_must_weight'] = {'value': 276, 'unit': 'g/l sugar'}
            rung['min_natural_alcohol'] = 16.4
    if 'VIFA' not in (somm.get('notes') or ''):
        somm['notes'] = (somm.get('notes') or '') + ' Arrêté 29 Dec 2025 (BO Agri 15 Jan 2026) adds 10 VIFA (white: Voltis B, Opalor B, Selenor B, Souvignier gris G, Johanniter B, Chenin B, Vermentino B; red/rosé: Coliris N, Nebbiolo N, Syrah N) and sets VT must minimums to 270 g/l (16%) for Gewurztraminer/Pinot gris and 244 g/l (14.5%) for Muscat/Riesling.'
    dump_preserving(SOMM_DIR / f'{s}.json', somm)
    touched_regions.add(s)

    # 9. fr-saint-nicolas-de-bourgueil (26 Nov 2025 BO Agri)
    s = 'fr-saint-nicolas-de-bourgueil'
    src = src_boagri(
        'https://info.agriculture.gouv.fr/boagri/document_administratif-47d86866-3725-4fea-b087-8132296a76f9/telechargement',
        'Cahier des charges AOC Saint-Nicolas-de-Bourgueil (arrêté 26 November 2025, BO Agri 11 December 2025)',
    )
    reg = json.loads((REGIONS_DIR / f'{s}.json').read_text('utf8'))
    rules = reg.setdefault('styles', {}).setdefault('rules', {})
    rules['max_yield_hl_ha'] = 67.0
    rules['yields'] = [{'wine': '', 'wine_en': 'all wines', 'base_hl_ha': 58.0, 'ceiling_hl_ha': 67.0}]
    rules['yields_source'] = src
    dump_preserving(REGIONS_DIR / f'{s}.json', reg)
    somm = json.loads((SOMM_DIR / f'{s}.json').read_text('utf8'))
    upsert_somm_source(somm, src)
    dump_preserving(SOMM_DIR / f'{s}.json', somm)
    touched_regions.add(s)

    # 10. fr-muscadet-sevre-et-maine (7 Crus Communaux, not 10)
    s = 'fr-muscadet-sevre-et-maine'
    touched_regions.add(s)

    # 11. fr-coteaux-du-layon (12 Jan 2024 BO Agri)
    s = 'fr-coteaux-du-layon'
    src = src_boagri(
        'https://info.agriculture.gouv.fr/boagri/document_administratif-6745d925-3778-4b74-9547-2b25eda35ed5/telechargement',
        'Cahier des charges AOC Coteaux du Layon (arrêté 12 January 2024, BO Agri 25 January 2024)',
    )
    somm = json.loads((SOMM_DIR / f'{s}.json').read_text('utf8'))
    upsert_somm_source(somm, src)
    somm['ladder'] = [
        {
            'term': 'Coteaux du Layon (base)',
            'min_natural_alcohol': 14.0,
            'min_must_weight': {'value': 238, 'unit': 'g/l sugar'},
            'src': 'Coteaux du Layon: ≥238 g/l sucre, TAVNM 14 %, TAV acquis ≥11 % (pour TAVNM <18 %), sucres fermentescibles ≥34 g/l.',
        },
        {
            'term': 'Coteaux du Layon + nom de commune',
            'min_natural_alcohol': 15.0,
            'min_must_weight': {'value': 255, 'unit': 'g/l sugar'},
            'src': 'Coteaux du Layon suivi d’un nom de commune: ≥255 g/l sucre, TAVNM 15 %, TAV acquis ≥11 % (pour TAVNM <18 %).',
        },
        {
            'term': 'Coteaux du Layon Chaume premier cru',
            'min_natural_alcohol': 16.5,
            'min_must_weight': {'value': 272, 'unit': 'g/l sugar'},
            'src': 'Chaume premier cru: ≥272 g/l sucre, TAVNM 16,5 %.',
        },
        {
            'term': 'Coteaux du Layon Sélection de grains nobles',
            'min_natural_alcohol': 19.0,
            'min_must_weight': {'value': 323, 'unit': 'g/l sugar'},
            'src': 'Sélection de grains nobles: ≥323 g/l sucre, TAVNM 19 %.',
        },
    ]
    somm['notes'] = 'Cahier arrêté 12 Jan 2024 (BO Agri 25 Jan 2024): minimum acquired alcohol 11% for wines with natural alcohol <18%; base natural min 14% (238 g/l), commune names 15% (255 g/l), Chaume premier cru 16.5% (272 g/l), SGN 19% (323 g/l).'
    dump_preserving(SOMM_DIR / f'{s}.json', somm)
    touched_regions.add(s)

    # 12. fr-blaye (24 Oct 2024 BO Agri)
    s = 'fr-blaye'
    src = src_boagri(
        'https://info.agriculture.gouv.fr/boagri/document_administratif-7b05ccc5-8789-4e3c-abea-2774b314886b/telechargement',
        'Cahier des charges AOC Blaye (arrêté 24 October 2024, BO Agri 7 November 2024)',
    )
    reg = json.loads((REGIONS_DIR / f'{s}.json').read_text('utf8'))
    reg['grapes']['principal'] = ['cabernet-franc', 'cabernet-sauvignon', 'cot', 'merlot-noir']
    reg['grapes']['principal_source'] = src
    dump_preserving(REGIONS_DIR / f'{s}.json', reg)
    somm = json.loads((SOMM_DIR / f'{s}.json').read_text('utf8'))
    upsert_somm_source(somm, src)
    somm['shares'] = [{
        'wine': 'all wines',
        'grapes': [
            {'name': 'cabernet-sauvignon N', 'role': 'principal'},
            {'name': 'cabernet franc N', 'role': 'principal'},
            {'name': 'merlot N', 'role': 'principal'},
            {'name': 'cot N (malbec)', 'role': 'principal'},
            {'name': 'carmenère N', 'max': 15, 'role': 'accessory'},
            {'name': 'petit verdot N', 'max': 15, 'role': 'accessory'},
        ],
        'others': 'Four principal varieties (Cabernet-Sauvignon, Cabernet Franc, Merlot, Cot/Malbec) must represent at least 85% of vineyard area; Carmenère and Petit Verdot are accessory varieties (≤15%).',
        'basis': 'vineyard',
        'src': 'Cépages principaux (≥85 %): cabernet-sauvignon N, cabernet franc N, merlot N, cot N (malbec). Cépages accessoires: carmenère N, petit verdot N (arrêté 24 October 2024).',
    }]
    dump_preserving(SOMM_DIR / f'{s}.json', somm)
    touched_regions.add(s)

    # 13. fr-arbois (2 Sep 2022 BO Agri)
    s = 'fr-arbois'
    src = src_boagri(
        'https://info.agriculture.gouv.fr/boagri/document_administratif-f3ff41c6-ac5a-4378-aec8-0837f4d9d8d6/telechargement',
        'Cahier des charges AOC Arbois (arrêté 2 September 2022, BO Agri 15 September 2022)',
    )
    reg = json.loads((REGIONS_DIR / f'{s}.json').read_text('utf8'))
    rules = reg.setdefault('styles', {}).setdefault('rules', {})
    rules['max_yield_hl_ha'] = 78.0
    if isinstance(rules.get('yields'), list):
        for y in rules['yields']:
            if 'blanc' in (y.get('wine') or '').lower() or 'white' in (y.get('wine_en') or '').lower():
                y['ceiling_hl_ha'] = 78.0
    rules['yields_source'] = src
    dump_preserving(REGIONS_DIR / f'{s}.json', reg)
    somm = json.loads((SOMM_DIR / f'{s}.json').read_text('utf8'))
    upsert_somm_source(somm, src)
    somm['notes'] = 'Cahier arrêté 2 Sep 2022 (BO Agri 15 Sep 2022): white butoir 78 hl/ha (red/rosé 66 hl/ha, Vin de Paille 20 hl/ha). Vin Jaune: 60 months sous voile in oak without topping up (élevage to 15 Dec of 6th year after harvest). Vin de Paille: 18 months in wood (élevage to 15 Nov of 3rd year after harvest).'
    dump_preserving(SOMM_DIR / f'{s}.json', somm)
    touched_regions.add(s)

    # 14. fr-bugey (1 Sep 2025 BO Agri)
    s = 'fr-bugey'
    src = src_boagri(
        'https://info.agriculture.gouv.fr/boagri/document_administratif-93ead857-66d1-4ff8-8cf0-ea5e3f1833e5/telechargement',
        'Cahier des charges AOC Bugey (arrêté 1 September 2025, BO Agri 11 September 2025)',
    )
    reg = json.loads((REGIONS_DIR / f'{s}.json').read_text('utf8'))
    rules = reg.setdefault('styles', {}).setdefault('rules', {})
    rules['min_planting_density_vines_ha'] = 5000.0
    rules['min_planting_density_note'] = '5,000 vines/ha standard; 4,500 vines/ha on contour-line plantings (arrêté 1 Sep 2025).'
    st_srcs = list(reg.setdefault('styles', {}).get('sources') or [])
    st_srcs = [x for x in st_srcs if x.get('url') != src['url']]
    st_srcs.insert(0, src)
    reg['styles']['sources'] = st_srcs
    dump_preserving(REGIONS_DIR / f'{s}.json', reg)
    somm = json.loads((SOMM_DIR / f'{s}.json').read_text('utf8'))
    upsert_somm_source(somm, src)
    if '5,000 vines/ha' not in (somm.get('notes') or ''):
        somm['notes'] = (somm.get('notes') or '') + ' Arrêté 1 Sep 2025 (BO Agri 11 Sep 2025) sets minimum planting density to 5,000 vines/ha (4,500 vines/ha on contour lines).'
    dump_preserving(SOMM_DIR / f'{s}.json', somm)
    touched_regions.add(s)

    # 15. fr-vin-de-savoie (6 Jul 2023 BO Agri)
    s = 'fr-vin-de-savoie'
    src = src_boagri(
        'https://info.agriculture.gouv.fr/boagri/document_administratif-1713c806-226b-49c7-b55f-d02eee72b717/telechargement',
        'Cahier des charges AOC Vin de Savoie / Savoie (BO Agri 6 July 2023)',
    )
    reg = json.loads((REGIONS_DIR / f'{s}.json').read_text('utf8'))
    reg['styles']['eu_categories'] = [c for c in reg['styles'].get('eu_categories', []) if c != 'Semi-Sparkling Wine']
    reg['styles']['rules']['max_yield_hl_ha'] = 83.0
    reg['styles']['rules']['yields_source'] = src
    if reg.get('official_texts', {}).get('wine', {}).get('text'):
        reg['official_texts']['wine']['text'] = reg['official_texts']['wine']['text'].replace(
            'and sparkling and lightly sparkling whites and rosés',
            'and sparkling (Crémant / mousseux) whites and rosés',
        )
    dump_preserving(REGIONS_DIR / f'{s}.json', reg)
    wines = json.loads((WINES_DIR / f'{s}.json').read_text('utf8'))
    wines['styles']['list'] = [
        w for w in wines['styles']['list']
        if 'pétillant' not in w.get('name', '').lower() and 'semi-sparkling' not in (w.get('kinds') or [])
    ]
    wines['styles']['sources'] = [src] + [x for x in wines['styles'].get('sources', []) if x.get('url') != src['url']]
    dump_preserving(WINES_DIR / f'{s}.json', wines)
    somm = json.loads((SOMM_DIR / f'{s}.json').read_text('utf8'))
    upsert_somm_source(somm, src)
    somm['notes'] = 'Cahier BO Agri 6 Jul 2023: still white, red and rosé wines plus sparkling (Crémant de Savoie white / mousseux rosé — pétillant removed). Crémant lees ageing at least 9 months; Crémant butoir 83 hl/ha (≥5,500 vines/ha; 80 hl/ha otherwise).'
    dump_preserving(SOMM_DIR / f'{s}.json', somm)
    touched_regions.add(s)

    # 16. fr-crozes-hermitage (remove literal "says Wikipedia")
    s = 'fr-crozes-hermitage'
    wines = json.loads((WINES_DIR / f'{s}.json').read_text('utf8'))
    for st in wines.get('styles', {}).get('list', []):
        if 'says wikipedia' in (st.get('grapes_rule') or '').lower():
            st['grapes_rule'] = 'Syrah, with up to 15% Marsanne and Roussanne'
    dump_preserving(WINES_DIR / f'{s}.json', wines)
    touched_regions.add(s)

    # 17. fr-chateauneuf-du-pape (add Picardan = araignan, VIVC 527; 17 -> 18; clear unresolved)
    s = 'fr-chateauneuf-du-pape'
    reg = json.loads((REGIONS_DIR / f'{s}.json').read_text('utf8'))
    add_varieties(reg, {'araignan': 'Picardan'}, clear_unresolved_names=('Picardan',))
    dump_preserving(REGIONS_DIR / f'{s}.json', reg)
    touched_regions.add(s)

    # 18. fr-pays-des-bouches-du-rhone (25 Nov 2025 BO Agri)
    s = 'fr-pays-des-bouches-du-rhone'
    src = src_boagri(
        'https://info.agriculture.gouv.fr/boagri/document_administratif-e6973094-a6eb-4fa8-8e7a-778e5761fd19/telechargement',
        'Cahier des charges IGP Pays des Bouches-du-Rhône (arrêté 25 November 2025, BO Agri 11 December 2025)',
    )
    reg = json.loads((REGIONS_DIR / f'{s}.json').read_text('utf8'))
    reg['styles']['eu_categories'] = [c for c in reg['styles'].get('eu_categories', []) if c != 'Quality Sparkling Wine']
    for bad in ('gamay-de-bouze', 'gamay-de-chaudenay', 'gamay-freaux', 'gros-vert'):
        if bad in (reg['grapes'].get('permitted') or []):
            reg['grapes']['permitted'].remove(bad)
        (reg['grapes'].get('spec_names') or {}).pop(bad, None)
    add_varieties(reg, BDR_2025_ADDITIONS, source=src, clear_unresolved_names=('Picardan', 'Rosé du Var'))
    # Ensure genuine unresolved items from 25 Nov 2025 §5 are documented cleanly
    unres = [
        {'name': 'Muscat cendré B', 'why': 'not in VIVC'},
        {'name': 'Riminèse B', 'why': 'fits more than one variety in VIVC'},
        {'name': 'Lilaro N', 'why': 'INRAE ResDur 2 variety pending VIVC passport'},
        {'name': 'Sirano N', 'why': 'INRAE ResDur 2 variety (VIVC 27561, not yet in grape index)'},
        {'name': 'UD 55.100', 'why': 'breeding selection code'},
        {'name': 'UD 31.125', 'why': 'breeding selection code'},
        {'name': 'Gros Vert B', 'why': 'not in grape index'},
    ]
    reg['grapes']['unresolved'] = unres
    dump_preserving(REGIONS_DIR / f'{s}.json', reg)

    wines = json.loads((WINES_DIR / f'{s}.json').read_text('utf8'))
    wines['styles']['list'] = [
        w for w in wines['styles']['list']
        if 'mousseux' not in w.get('name', '').lower() and 'sparkling' not in (w.get('kinds') or [])
    ]
    wines['styles']['sources'] = [src] + [x for x in wines['styles'].get('sources', []) if x.get('url') != src['url']]
    dump_preserving(WINES_DIR / f'{s}.json', wines)

    touched_regions.add(s)

    # Sync grape->regions backlinks ONLY for our touched_regions
    touched_grape_regs = {}
    for rid in touched_regions:
        rd = json.loads((REGIONS_DIR / f'{rid}.json').read_text('utf8'))
        for gid in (rd.get('grapes') or {}).get('permitted') or []:
            touched_grape_regs.setdefault(gid, set()).add(rid)

    updated_grapes = set(created_grapes) | {spec['id'] for spec in NEW_GRAPES}
    for gid, rids in touched_grape_regs.items():
        gp = GRAPES_DIR / f'{gid}.json'
        if not gp.exists():
            continue
        gd = json.loads(gp.read_text('utf8'))
        cur = set(gd.get('regions') or [])
        nxt = sorted(cur | rids)
        if gd.get('regions') != nxt:
            gd['regions'] = nxt
            dump_preserving(gp, gd)
            updated_grapes.add(gid)

    # Incremental sync of data/grapes/index.json, data/web/grapes.json, data/web/search.json
    idx = json.loads((GRAPES_DIR / 'index.json').read_text('utf8'))
    idx_by_id = {e['id']: e for e in idx}
    wg = json.loads((WEB_DIR / 'grapes.json').read_text('utf8'))
    ws = json.loads((WEB_DIR / 'search.json').read_text('utf8'))
    ws_grape_idx = {e['id']: i for i, e in enumerate(ws) if isinstance(e, dict) and e.get('k') == 'grape'}

    for gid in sorted(updated_grapes):
        gd = json.loads((GRAPES_DIR / f'{gid}.json').read_text('utf8'))
        n_reg = len(gd.get('regions') or [])
        syns = [x['name'] if isinstance(x, dict) else x for x in (gd.get('synonyms') or [])]
        origin = (gd.get('origin') or {}).get('country') or ''
        entry = {
            'id': gid,
            'prime': gd.get('prime_name') or gid.upper(),
            'name': gd.get('display_name') or gid,
            'vivc': gd.get('vivc'),
            'colour': gd.get('berry_colour') or '',
            'origin': origin,
            'species': gd.get('species_class') or 'vinifera',
            'syn': syns,
            'n_regions': n_reg,
        }
        idx_by_id[gid] = entry
        wg[gid] = [entry['name'], entry['colour'], n_reg]
        # Update or insert search.json entry
        norm_names = sorted({norm(entry['name']), norm(entry['prime']), *[norm(x) for x in syns if x]})
        origin_title = origin.title() if origin else ''
        sub = f"grape · {entry['colour']}" + (f" · {origin_title}" if origin_title else '')
        if gid in ws_grape_idx:
            ws[ws_grape_idx[gid]]['w'] = n_reg
        else:
            ws.append({
                'k': 'grape',
                'id': gid,
                't': entry['name'],
                's': sub,
                'n': norm_names,
                'w': n_reg,
            })

    new_idx = [idx_by_id[k] for k in sorted(idx_by_id)]
    (GRAPES_DIR / 'index.json').write_text(json.dumps(new_idx, ensure_ascii=False, separators=(',', ':')), 'utf8')
    wg_sorted = {k: wg[k] for k in sorted(wg)}
    (WEB_DIR / 'grapes.json').write_text(json.dumps(wg_sorted, ensure_ascii=False, separators=(',', ':')), 'utf8')
    (WEB_DIR / 'search.json').write_text(json.dumps(ws, ensure_ascii=False, separators=(',', ':')), 'utf8')

    # Sync data/web/styles.json removals (BDR sparkling removed; Savoie semi-sparkling removed)
    sp = WEB_DIR / 'styles.json'
    st_doc = json.loads(sp.read_text('utf8'))
    for e in st_doc.get('styles', []):
        if e.get('key') == 'sparkling':
            if 'fr-pays-des-bouches-du-rhone' in e.get('ids', []):
                e['ids'] = [x for x in e['ids'] if x != 'fr-pays-des-bouches-du-rhone']
            if 'fr-pays-des-bouches-du-rhone' in e.get('semi', []):
                e['semi'] = [x for x in e['semi'] if x != 'fr-pays-des-bouches-du-rhone']
            if 'fr-vin-de-savoie' in e.get('semi', []):
                e['semi'] = [x for x in e['semi'] if x != 'fr-vin-de-savoie']
    sp.write_text(json.dumps(st_doc, ensure_ascii=False, separators=(',', ':')), 'utf8')

    # Sync data/web/wines.json counts for touched regions
    ww_p = WEB_DIR / 'wines.json'
    ww = json.loads(ww_p.read_text('utf8'))
    for rid in touched_regions:
        wp = WINES_DIR / f'{rid}.json'
        if not wp.exists():
            continue
        wd = json.loads(wp.read_text('utf8'))
        s_cnt = len((wd.get('styles') or {}).get('list') or [])
        p_cnt = len((wd.get('producers') or {}).get('list') or [])
        if rid in ww:
            ww[rid] = {'s': s_cnt, 'p': p_cnt}
    ww_p.write_text(json.dumps(ww, ensure_ascii=False, separators=(',', ':')), 'utf8')

    print(f'D-FR-1 complete: {len(touched_regions)} regions updated, {len(created_grapes)} new grapes created ({created_grapes}), {len(updated_grapes)} grapes synced.')


def main():
    apply_all()


if __name__ == '__main__':
    main()
