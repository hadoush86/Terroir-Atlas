"""Group D-FR-2 (ta-v10-438): French VIFA additions (8 BO Agri cahiers, incl. 4 Bordeaux VIFA)
and fr-medoc-blanc PDO-FR-A0730 deduplication (440 -> 439 FR registered EU PDO/PGI count).

Idempotent. Preserves indentation and syncs data/web/*.json incrementally.
"""
import json
import pathlib
import re
import unicodedata

ROOT = pathlib.Path(__file__).resolve().parents[2]
REGIONS_DIR = ROOT / 'data/regions'
SOMM_DIR = ROOT / 'data/somm'
GRAPES_DIR = ROOT / 'data/grapes'
WEB_DIR = ROOT / 'data/web'

ACCESSED = '2027-01-02'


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


NEW_GRAPES = [
    {
        'id': 'felen',
        'prime_name': 'FELEN',
        'display_name': 'Felen',
        'vivc': 24200,
        'berry_colour': 'blanc',
        'species': 'VITIS VINIFERA LINNÉ SUBSP. SATIVA (DE CANDOLLE) HEGI',
        'species_class': 'vinifera',
        'country': 'FRANCE',
        'parents': [],
        'breeder': None,
        'year_crossed': None,
        'synonyms': ['SAINT COME'],
    },
    {
        'id': 'verdanel',
        'prime_name': 'VERDANEL',
        'display_name': 'Verdanel',
        'vivc': 15181,
        'berry_colour': 'blanc',
        'species': 'VITIS VINIFERA LINNÉ SUBSP. SATIVA (DE CANDOLLE) HEGI',
        'species_class': 'vinifera',
        'country': 'FRANCE',
        'parents': ['SAVAGNIN = TRAMINER'],
        'breeder': None,
        'year_crossed': None,
        'synonyms': [],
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
            'piwi': False,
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


def add_varieties(reg, additions, source=None):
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
    if source:
        srcs = [s for s in (g.get('sources') or []) if s.get('url') != source['url']]
        srcs.insert(0, source)
        g['sources'] = srcs


VIFA_SPECS = [
    (
        'fr-bordeaux',
        src_boagri(
            'https://info.agriculture.gouv.fr/boagri/document_administratif-b4abea2e-df6b-4d43-96b2-ec396770aa24/telechargement',
            'Cahier des charges AOC Bordeaux (arrêté 13 May 2026, BO Agri 21 May 2026)',
        ),
        {
            'floreal': 'Floréal B (VIFA)',
            'sauvignac': 'Sauvignac B (VIFA)',
            'souvignier-gris': 'Souvignier gris G (VIFA)',
            'vidoc': 'Vidoc N (VIFA)',
        },
        'Arrêté 13 May 2026 (BO Agri 21 May 2026) expands VIFA to 10 varieties (≤5% vineyard, ≤10% blend): adds Floréal B, Sauvignac B, Souvignier gris G and Vidoc N alongside Arinarnoa N, Castets N, Marselan N, Touriga Nacional N, Alvarinho B and Liliorila B.',
    ),
    (
        'fr-champagne',
        src_boagri(
            'https://info.agriculture.gouv.fr/boagri/document_administratif-3b36a01e-8edd-4742-ade7-fbd3251816c4/telechargement',
            'Cahier des charges AOC Champagne (arrêté 30 November 2022, BO Agri 15 December 2022)',
        ),
        {
            'voltis': 'Voltis B (VIFA)',
        },
        'Arrêté 30 November 2022 (BO Agri 15 December 2022) authorises Voltis B as VIFA (≤5% of vineyard area, ≤10% of blend).',
    ),
    (
        'fr-cotes-du-rhone',
        src_boagri(
            'https://info.agriculture.gouv.fr/boagri/document_administratif-6eb78f58-4ff6-4404-90d9-959067933433/telechargement',
            'Cahier des charges AOC Côtes du Rhône (BO Agri 18 July 2024)',
        ),
        {
            'carignan-blanc': 'Carignan blanc B (VIFA)',
            'floreal': 'Floréal B (VIFA)',
            'vidoc': 'Vidoc N (VIFA)',
        },
        'BO Agri 18 July 2024 adds VIFA (Carignan blanc B, Floréal B, Rolle B for whites; Carignan blanc B, Floréal B, Rolle B, Vidoc N for reds/rosés; ≤5% vineyard).',
    ),
    (
        'fr-luberon',
        src_boagri(
            'https://info.agriculture.gouv.fr/boagri/document_administratif-f63e7269-2cfc-4d20-bdf0-e4de815e3753/telechargement',
            'Cahier des charges AOC Luberon (BO Agri 19 November 2026)',
        ),
        {
            'carignan-blanc': 'Carignan blanc B (VIFA)',
            'assyrtiko': 'Assyrtiko B (VIFA)',
            'parellada': 'Parellada B (VIFA)',
            'sciaccarello': 'Sciaccarello N (VIFA)',
            'sangiovese': 'Nielluccio N (VIFA)',
        },
        'BO Agri 19 November 2026 adds 5 VIFA (white: Carignan blanc B, Assyrtiko B, Parellada B; red/rosé: Sciaccarello N, Nielluccio N; ≤5% vineyard).',
    ),
    (
        'fr-gaillac',
        src_boagri(
            'https://info.agriculture.gouv.fr/boagri/document_administratif-b13c44bb-b1f8-4c56-8b41-5fd2d69659cb/telechargement',
            'Cahier des charges AOC Gaillac (arrêté 5 September 2025, BO Agri 11 September 2025)',
        ),
        {
            'alvarinho': 'Alvarinho B (VIFA)',
            'felen': 'Felen B (VIFA)',
            'furmint': 'Furmint B (VIFA)',
            'verdanel': 'Verdanel B (VIFA)',
            'jurancon-noir': 'Jurançon noir N (VIFA)',
        },
        'Arrêté 5 September 2025 (BO Agri 11 September 2025) adds 5 VIFA (white: Alvarinho B, Felen B, Furmint B, Verdanel B; red/rosé: Jurançon noir N; ≤5% vineyard).',
    ),
    (
        'fr-listrac-medoc',
        src_boagri(
            'https://info.agriculture.gouv.fr/boagri/document_administratif-f6d9d034-1fd3-40ff-a10b-fc965726676b/telechargement',
            'Cahier des charges AOC Listrac-Médoc (BO Agri 14 August 2025)',
        ),
        {
            'arinarnoa': 'Arinarnoa N (VIFA)',
            'castets': 'Castets N (VIFA)',
            'marselan': 'Marselan N (VIFA)',
            'touriga-nacional': 'Touriga Nacional N (VIFA)',
        },
        'BO Agri 14 August 2025 adds 4 VIFA (Arinarnoa N, Castets N, Marselan N, Touriga Nacional N; ≤5% vineyard).',
    ),
    (
        'fr-cremant-d-alsace',
        src_boagri(
            'https://info.agriculture.gouv.fr/boagri/document_administratif-5738187d-eb02-46ff-97db-2454db638583/telechargement',
            'Cahier des charges AOC Crémant d’Alsace (BO Agri 15 January 2026)',
        ),
        {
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
        },
        'BO Agri 15 January 2026 adds 10 VIFA (white: Voltis B, Opalor B, Selenor B, Souvignier gris G, Johanniter B, Chenin B, Vermentino B; rosé: Coliris N, Nebbiolo N, Syrah N; ≤5% vineyard).',
    ),
    (
        'fr-cremant-de-loire',
        src_boagri(
            'https://info.agriculture.gouv.fr/boagri/document_administratif-1ce678a7-178b-4258-9ce7-9d0825d57fee/telechargement',
            'Cahier des charges AOC Crémant de Loire (BO Agri 18 June 2026)',
        ),
        {
            'artaban': 'Artaban N (VIFA)',
            'gascon': 'Gascon N (VIFA)',
            'gouget': 'Gouget N (VIFA)',
            'jacquere': 'Jacquère B (VIFA)',
            'sacy': 'Sacy B (VIFA)',
            'vidoc': 'Vidoc N (VIFA)',
            'voltis': 'Voltis B (VIFA)',
        },
        'BO Agri 18 June 2026 adds 7 VIFA (Artaban N, Gascon N, Gouget N, Jacquère B, Sacy B, Vidoc N, Voltis B; ≤5% vineyard).',
    ),
]


def apply_all():
    created_grapes = ensure_new_grapes()
    touched_regions = set()

    # 1. Apply VIFA additions across the 8 official BO Agri cahiers
    for rid, src, adds, note_txt in VIFA_SPECS:
        rp = REGIONS_DIR / f'{rid}.json'
        reg = json.loads(rp.read_text('utf8'))
        add_varieties(reg, adds, source=src)
        dump_preserving(rp, reg)
        touched_regions.add(rid)

        sp = SOMM_DIR / f'{rid}.json'
        if sp.exists():
            somm = json.loads(sp.read_text('utf8'))
            somm['source'] = {
                'url': src['url'],
                'title': src['title'],
                'publisher': src['publisher'],
                'accessed': src['accessed'],
            }
            if note_txt[:45] not in (somm.get('notes') or ''):
                somm['notes'] = ((somm.get('notes') or '').strip() + ' ' + note_txt).strip()
            dump_preserving(sp, somm)

    # 2. Deduplicate fr-medoc-blanc PDO-FR-A0730 (440 -> 439 FR registered EU PDO/PGI count)
    mb_p = REGIONS_DIR / 'fr-medoc-blanc.json'
    mb = json.loads(mb_p.read_text('utf8'))
    cl = mb['classification']
    cl['scheme'] = 'French AOC (INAO)'
    cl['level'] = 'AOC/AOP'
    cl['eu_type'] = None
    cl['register_id'] = 'INAO produit Médoc blanc (under PDO-FR-A0730)'
    cl['status'] = 'national_only'
    cl['national_tier'] = 'AOC (white-wine colour layer)'
    cl['tier_note'] = (
        'White-wine colour layer within AOC Médoc (PDO-FR-A0730, Ministerial Order of 31 July 2025, '
        'INAO fiche medoc-blanc-24900); shares the parent EU registration rather than holding a separate eAmbrosia PDO entry.'
    )
    dump_preserving(mb_p, mb)

    # Update fr-medoc-blanc in data/web/regions.json so live counts reflect 439 registered (not 440)
    wr_p = WEB_DIR / 'regions.json'
    wr = json.loads(wr_p.read_text('utf8'))
    for e in wr:
        if e.get('id') == 'fr-medoc-blanc':
            e['eu'] = None
            e['st'] = 'national_only'
            e['nt'] = 'AOC (white-wine colour layer)'
            break
    wr_p.write_text(json.dumps(wr, ensure_ascii=False, separators=(',', ':')), 'utf8')

    # 3. Sync grape->regions backlinks ONLY for touched_regions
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

    # 4. Incremental sync of data/grapes/index.json, data/web/grapes.json, data/web/search.json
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
    fam = json.loads((WEB_DIR / 'families.json').read_text('utf8'))
    for f in fam.get('families') or []:
        for m in f.get('members') or []:
            gid = m.get('id')
            gp = GRAPES_DIR / f'{gid}.json'
            if gp.exists():
                gd = json.loads(gp.read_text('utf8'))
                regs = gd.get('regions') or []
                if m.get('regions') != regs:
                    m['regions'] = regs
    (WEB_DIR / 'families.json').write_text(json.dumps(fam, ensure_ascii=False, separators=(',', ':')), 'utf8')

    print(f'D-FR-2 complete: {len(touched_regions)} VIFA regions updated, fr-medoc-blanc deduplicated, {len(created_grapes)} new grapes created ({created_grapes}), {len(updated_grapes)} grapes synced.')


def main():
    apply_all()


if __name__ == '__main__':
    main()
