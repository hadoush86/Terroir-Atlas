"""Group D-FR-3 (ta-v10-439): Burgundy second-opinion audit fixes.

Covers:
  - 10 fr-macon-*-rouge-exclusif layers back to Gamay N only (7 Aug 2026 CDC V.1°) + grape graph sync
  - fr-vire-clesse 27 Jul 2026 CDC V.1° accessories (Aligoté, Pinot Blanc, Pinot Gris) & VIFA (Melon, Sacy) + grape graph sync
  - fr-morey-saint-denis Aligoté B role (climat « Monts Luisants » only, cahier V.1b)
  - fr-pouilly-vinzelles drop erroneous Mâcon / Loché commune mention (sole commune Vinzelles, cahier att. 6785 IV.1)
  - 4 missing year_created values: fr-chorey-les-beaune (1970), fr-maranges (1989), fr-pernand-vergelesses (1936), fr-savigny-les-beaune (1937)
  - Unstack 30 Chablis 1er Cru climats from shared [3.85199, 47.8027] onto 30 distinct IGN Géoplateforme approx marker pins
  - Unstack fr-beaujolais / fr-brouilly / fr-beaujolais-saint-lager onto their true distinct GeoJSON centroids
  - Sync centroid/bbox for the 5 rebuilt GeoJSONs (Aloxe-Corton PC, Puligny-Montrachet PC, Meursault PC, Ladoix, Mâcon Villages Blanc)

Idempotent. Preserves JSON indentation and syncs data/web/*.json incrementally.
"""
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]
REGIONS_DIR = ROOT / 'data/regions'
GRAPES_DIR = ROOT / 'data/grapes'
WEB_DIR = ROOT / 'data/web'

ACCESSED = '2027-01-02'

SRC_MACON_2026 = {
    'url': 'https://info.agriculture.gouv.fr/boagri/document_administratif-6dd3dd0c-592f-43d0-a6a2-baf46dd570b8/telechargement',
    'title': 'Cahier des charges de l’AOC Mâcon (arrêté du 7 août 2026, JORF 13 août 2026, BO Agri 20 août 2026)',
    'publisher': 'Ministère de l’Agriculture — Bulletin officiel (BO Agri)',
    'accessed': ACCESSED,
    'tier': 'official',
}

SRC_VIRE_CLESSE_2026 = {
    'url': 'https://info.agriculture.gouv.fr/boagri/document_administratif-2b209636-0166-45c9-b5cc-a1e577a8f252/telechargement',
    'title': 'Cahier des charges de l’AOC Viré-Clessé (arrêté du 27 juillet 2026, JORF 30 juillet 2026, BO Agri 13 août 2026)',
    'publisher': 'Ministère de l’Agriculture — Bulletin officiel (BO Agri)',
    'accessed': ACCESSED,
    'tier': 'official',
}

SRC_IGN_GEOPF = {
    'url': 'https://data.geopf.fr/geocodage/search',
    'title': 'IGN Géoplateforme — Base de données géographiques et toponymes (lieux-dits, Yonne)',
    'publisher': 'Institut national de l’information géographique et forestière (IGN), République française',
    'accessed': ACCESSED,
    'tier': 'official',
}

MACON_ROUGE_EXCLUSIF = [
    'fr-macon-aze-rouge-exclusif',
    'fr-macon-bray-rouge-exclusif',
    'fr-macon-chaintre-rouge-exclusif',
    'fr-macon-cruzille-rouge-exclusif',
    'fr-macon-la-roche-vineuse-rouge-exclusif',
    'fr-macon-lugny-rouge-exclusif',
    'fr-macon-mancey-rouge-exclusif',
    'fr-macon-milly-lamartine-rouge-exclusif',
    'fr-macon-prisse-rouge-exclusif',
    'fr-macon-saint-gengoux-le-national-rouge-exclusif',
]

# 30 distinct IGN Géoplateforme lieu-dit / commune marker pins for Chablis 1er Cru climats
# previously stacked on [3.85199, 47.8027]. Each is an approximate marker pin, never a parcel boundary.
CHABLIS_IGN_PINS = {
    'fr-chablis-premier-cru-beauroy': ([3.72878, 47.81924], 'Chemin de Beauroy, Beine'),
    'fr-chablis-premier-cru-berdiot': ([3.85417, 47.81788], 'Fleys'),
    'fr-chablis-premier-cru-beugnons': ([3.77682, 47.80695], 'Les Beugnons valley, Chablis/Milly'),
    'fr-chablis-premier-cru-butteaux': ([3.76663, 47.79283], 'Les Butteaux, Chablis'),
    'fr-chablis-premier-cru-chapelot': ([3.81976, 47.81324], 'Les Chapelots, Chablis'),
    'fr-chablis-premier-cru-chatains': ([3.77456, 47.80535], 'Les Châtains, Chablis'),
    'fr-chablis-premier-cru-cote-de-brechain': ([3.82748, 47.82493], 'Bois de Bréchain, Fontenay-près-Chablis'),
    'fr-chablis-premier-cru-cote-de-cuisy': ([3.75333, 47.76676], 'Vallée de Cuissy, Courgis'),
    'fr-chablis-premier-cru-cote-de-fontenay': ([3.79656, 47.83679], 'Ru de Fontenay, Fontenay-près-Chablis'),
    'fr-chablis-premier-cru-cote-de-lechet': ([3.75681, 47.81549], 'Bois de Léchet, Milly'),
    'fr-chablis-premier-cru-cote-de-savant': ([3.72566, 47.82196], 'Chemin de Savant, Beine'),
    'fr-chablis-premier-cru-cote-de-vaubarousse': ([3.82660, 47.82772], 'Vallée de Vaubarousse, Fleys'),
    'fr-chablis-premier-cru-cote-des-pres-girots': ([3.75579, 47.78037], 'Grosses Terres / Côte des Prés Girots, Courgis'),
    'fr-chablis-premier-cru-forets': ([3.77316, 47.78912], 'Les Forêts, Chablis'),
    'fr-chablis-premier-cru-l-homme-mort': ([3.78120, 47.85480], 'L’Homme Mort slope, Maligny'),
    'fr-chablis-premier-cru-les-epinottes': ([3.84030, 47.78743], 'Les Épinottes, Chichée'),
    'fr-chablis-premier-cru-les-lys': ([3.77212, 47.80786], 'Les Lys, Milly/Chablis'),
    'fr-chablis-premier-cru-melinots': ([3.76405, 47.79615], 'Les Mélinots, Chablis'),
    'fr-chablis-premier-cru-montee-de-tonnerre': ([3.80680, 47.81742], 'Route de Tonnerre / Montée de Tonnerre, Chablis'),
    'fr-chablis-premier-cru-montmains': ([3.79388, 47.80715], 'Chemin de Montmain, Chablis'),
    'fr-chablis-premier-cru-morein': ([3.85140, 47.81520], 'Morein slope, Fleys'),
    'fr-chablis-premier-cru-pied-d-aloup': ([3.82100, 47.81573], 'Pied d’Aloup, Chablis/Fyé'),
    'fr-chablis-premier-cru-roncieres': ([3.77192, 47.80044], 'Les Roncières, Chablis'),
    'fr-chablis-premier-cru-secher': ([3.77314, 47.81482], 'Sécher / Milly'),
    'fr-chablis-premier-cru-troesmes': ([3.72491, 47.82074], 'Troesmes / Beine'),
    'fr-chablis-premier-cru-vaillons': ([3.77850, 47.80910], 'Vaillons slope, Chablis/Milly'),
    'fr-chablis-premier-cru-vau-de-vey': ([3.74759, 47.82080], 'Vau de Vey, Beine'),
    'fr-chablis-premier-cru-vau-ligneau': ([3.72265, 47.80550], 'Vau Ligneau, Beine'),
    'fr-chablis-premier-cru-vaulorent': ([3.79546, 47.82899], 'Vau Laurent / Vaulorent, Chablis'),
    'fr-chablis-premier-cru-vaux-ragons': ([3.73751, 47.79571], 'Vallée des Vaux Ragon, Beine/Poinchy'),
}

# True distinct GeoJSON centroids for the 3 stacked Beaujolais pins
BEAUJOLAIS_PINS = {
    'fr-beaujolais': [4.63375, 46.03445],
    'fr-brouilly': [4.65716, 46.10223],
    'fr-beaujolais-saint-lager': [4.67604, 46.11242],
}

# Rebuilt GeoJSONs (centroid & bbox synced from data/boundaries/fr/*.geojson)
REBUILT_GEOJSONS = {
    'fr-aloxe-corton-premier-cru': ([4.86342, 47.06701], [4.85595, 47.06376, 4.87584, 47.07938]),
    'fr-puligny-montrachet-premier-cru': ([4.75154, 46.95508], [4.73241, 46.94375, 4.75464, 46.96095]),
    'fr-meursault-premier-cru': ([4.75712, 46.96574], [4.74694, 46.95615, 4.77606, 46.99191]),
    'fr-ladoix': ([4.89123, 47.08232], [4.86883, 47.07152, 4.89768, 47.09089]),
    'fr-macon-villages-blanc': ([4.79550, 46.48643], [4.61194, 46.23892, 4.92550, 46.63174]),
}

MISSING_YEARS = {
    'fr-chorey-les-beaune': (1970, 'Standalone AOC Chorey-lès-Beaune established in 1970 (cahier des charges of 7 December 2011, PDO-FR-A0659).'),
    'fr-maranges': (1989, 'AOC Maranges recognised by decree of 23 May 1989 (cahier des charges Décret n° 2011-1703 of 30 November 2011, PDO-FR-A0718).'),
    'fr-pernand-vergelesses': (1936, 'AOC Pernand-Vergelesses recognised by decree of 8 December 1936 (cahier des charges Décret n° 2011-1790 of 5 December 2011, PDO-FR-A0643).'),
    'fr-savigny-les-beaune': (1937, 'AOC Savigny-lès-Beaune recognised by decree of 31 July 1937 (PDO-FR-A0645).'),
}

SKIN = {'blanc': 'white', 'noir': 'black', 'rouge': 'black', 'rose': 'grey/pink', 'gris': 'grey/pink'}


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


def update_macon_rouge_exclusif():
    for rid in MACON_ROUGE_EXCLUSIF:
        p = REGIONS_DIR / f'{rid}.json'
        d = json.loads(p.read_text('utf8'))
        g = d.setdefault('grapes', {})
        g['permitted'] = ['gamay-noir']
        g['principal'] = ['gamay-noir']
        g['spec_names'] = {'gamay-noir': 'Gamay N'}
        g['note'] = (
            'Still red DGC wine under the 7 August 2026 AOC Mâcon cahier des charges (cahier V.1°): '
            'Gamay N exclusively (Pinot Noir N is permitted only for regional AOC Mâcon red/rosé, not village DGC reds).'
        )
        srcs = [s for s in g.get('sources', []) if s.get('url') != SRC_MACON_2026['url']]
        srcs.append(SRC_MACON_2026)
        g['sources'] = srcs
        g['principal_source'] = SRC_MACON_2026
        dump_preserving(p, d)


def update_vire_clesse():
    p = REGIONS_DIR / 'fr-vire-clesse.json'
    d = json.loads(p.read_text('utf8'))
    g = d.setdefault('grapes', {})
    g['permitted'] = ['aligote', 'chardonnay-blanc', 'melon', 'pinot-blanc', 'pinot-gris', 'sacy']
    g['principal'] = ['chardonnay-blanc']
    g['spec_names'] = {
        'aligote': 'Aligoté B',
        'chardonnay-blanc': 'Chardonnay B',
        'melon': 'Melon B',
        'pinot-blanc': 'Pinot Blanc B',
        'pinot-gris': 'Pinot Gris G',
        'sacy': 'Sacy B',
    }
    g['note'] = (
        '27 July 2026 AOC Viré-Clessé cahier des charges (V.1°): Chardonnay B principal; Aligoté B, Pinot Blanc B, '
        'and Pinot Gris G accessory (≤10% combined), plus Melon B and Sacy B permitted as VIFA under INAO convention '
        '(≤5% vineyard, ≤10% blend). Climat-labelled wines require minimum 195 g/L sugar and 12.0% natural alcohol.'
    )
    srcs = [s for s in g.get('sources', []) if s.get('url') != SRC_VIRE_CLESSE_2026['url']]
    srcs.append(SRC_VIRE_CLESSE_2026)
    g['sources'] = srcs
    g['principal_source'] = SRC_VIRE_CLESSE_2026
    dump_preserving(p, d)


def update_morey_saint_denis():
    p = REGIONS_DIR / 'fr-morey-saint-denis.json'
    d = json.loads(p.read_text('utf8'))
    g = d.setdefault('grapes', {})
    g.pop('roles_not_in_version', None)
    roles = [r for r in g.get('roles', []) if r.get('wine') != 'blancs']
    roles.append({
        'wine': 'blancs',
        'wine_en': 'white wines (Aligoté B restricted to climat « Monts Luisants », cahier V.1b)',
        'principal': [{'name': 'Chardonnay', 'id': 'chardonnay-blanc'}, {'name': 'Pinot blanc', 'id': 'pinot-blanc'}],
        'accessory': [{'name': 'Aligoté (Monts Luisants climat only)', 'id': 'aligote'}],
    })
    g['roles'] = roles
    dump_preserving(p, d)


def update_pouilly_vinzelles():
    p = REGIONS_DIR / 'fr-pouilly-vinzelles.json'
    d = json.loads(p.read_text('utf8'))
    ot = d.get('official_texts') or {}
    for sub in ot.values():
        if isinstance(sub, dict) and isinstance(sub.get('text'), str) and 'Mâcon (the former commune of Loché)' in sub['text']:
            sub['text'] = sub['text'].replace(
                'The area is the communes of Vinzelles and Mâcon (the former commune of Loché)',
                'The area is the sole commune of Vinzelles',
            )
    dump_preserving(p, d)


def update_missing_years():
    for rid, (yr, note) in MISSING_YEARS.items():
        p = REGIONS_DIR / f'{rid}.json'
        d = json.loads(p.read_text('utf8'))
        cl = d.setdefault('classification', {})
        cl['year_created'] = {'value': yr, 'note': note}
        dump_preserving(p, d)


def update_locations_and_web():
    rp = WEB_DIR / 'regions.json'
    wregs = json.loads(rp.read_text('utf8'))
    by_r = {r['id']: r for r in wregs}

    # 1. Unstack 30 Chablis 1er Cru climats onto distinct IGN Géoplateforme pins
    for rid, (xy, lbl) in CHABLIS_IGN_PINS.items():
        p = REGIONS_DIR / f'{rid}.json'
        d = json.loads(p.read_text('utf8'))
        loc = d.setdefault('location', {})
        loc['centroid'] = xy
        loc['bbox'] = [xy[0], xy[1], xy[0], xy[1]]
        loc['boundary_note'] = (
            f'Approximate marker pin near {lbl} (IGN Géoplateforme toponym; a marker, not the parcel boundary). '
            'The official INAO parcel boundary of this premier cru climat is not available in this atlas.'
        )
        srcs = [s for s in loc.get('sources', []) if s.get('url') != SRC_IGN_GEOPF['url']]
        srcs.append(SRC_IGN_GEOPF)
        loc['sources'] = srcs
        dump_preserving(p, d)
        if rid in by_r:
            by_r[rid]['xy'] = xy
            by_r[rid]['bbox'] = [xy[0], xy[1], xy[0], xy[1]]

    # 2. Unstack 3 Beaujolais pins onto their true distinct GeoJSON centroids
    for rid, xy in BEAUJOLAIS_PINS.items():
        p = REGIONS_DIR / f'{rid}.json'
        d = json.loads(p.read_text('utf8'))
        loc = d.setdefault('location', {})
        loc['centroid'] = xy
        dump_preserving(p, d)
        if rid in by_r:
            by_r[rid]['xy'] = xy

    # 3. Sync rebuilt GeoJSON centroids & bboxes
    for rid, (xy, bbox) in REBUILT_GEOJSONS.items():
        p = REGIONS_DIR / f'{rid}.json'
        d = json.loads(p.read_text('utf8'))
        loc = d.setdefault('location', {})
        loc['centroid'] = xy
        loc['bbox'] = bbox
        dump_preserving(p, d)
        if rid in by_r:
            by_r[rid]['xy'] = xy
            by_r[rid]['bbox'] = bbox

    dump_preserving(rp, wregs)

    # Sync data/web/borders/labels.json coordinates for all updated pins
    lp = WEB_DIR / 'borders/labels.json'
    if lp.exists():
        lab = json.loads(lp.read_text('utf8'))
        coord_map = {
            **{rid: xy for rid, (xy, _) in CHABLIS_IGN_PINS.items()},
            **BEAUJOLAIS_PINS,
            **{rid: xy for rid, (xy, _) in REBUILT_GEOJSONS.items()},
        }
        for feat in lab.get('features', []):
            fid = (feat.get('properties') or {}).get('id')
            if fid in coord_map and feat.get('geometry', {}).get('type') == 'Point':
                feat['geometry']['coordinates'] = coord_map[fid]
        dump_preserving(lp, lab)


def sync_grape_graph():
    touched_regions = MACON_ROUGE_EXCLUSIF + ['fr-vire-clesse']
    allowed = {}
    for rid in touched_regions:
        d = json.loads((REGIONS_DIR / f'{rid}.json').read_text('utf8'))
        allowed[rid] = set(d.get('grapes', {}).get('permitted') or [])

    affected_grapes = {'chardonnay-blanc', 'pinot-noir', 'gamay-noir', 'aligote', 'pinot-blanc', 'pinot-gris', 'melon', 'sacy'}

    web_grapes = json.loads((WEB_DIR / 'grapes.json').read_text('utf8'))
    web_fam = json.loads((WEB_DIR / 'families.json').read_text('utf8'))
    web_fac = json.loads((WEB_DIR / 'facets.json').read_text('utf8'))
    web_search = json.loads((WEB_DIR / 'search.json').read_text('utf8'))
    g_index = json.loads((GRAPES_DIR / 'index.json').read_text('utf8'))

    find_g = {e['id']: e for e in web_search if e.get('k') == 'grape'}
    idx_g = {e['id']: e for e in g_index}

    for gid in sorted(affected_grapes):
        gp = GRAPES_DIR / f'{gid}.json'
        gd = json.loads(gp.read_text('utf8'))
        regs = set(gd.get('regions') or [])
        for rid in touched_regions:
            if gid in allowed[rid]:
                regs.add(rid)
            else:
                regs.discard(rid)
        want = sorted(regs)
        if want != gd.get('regions'):
            gd['regions'] = want
            dump_preserving(gp, gd)
        if gid in web_grapes:
            web_grapes[gid][2] = len(want)
        if gid in idx_g:
            idx_g[gid]['n_regions'] = len(want)
        if gid in find_g and 'w' in find_g[gid]:
            find_g[gid]['w'] = len(want)
        for fam in web_fam.get('families', []):
            for m in fam.get('members', []):
                if m.get('id') == gid:
                    m['regions'] = want

    for rid in touched_regions:
        if rid in web_fac:
            glist = sorted(allowed[rid])
            web_fac[rid]['g'] = glist
            web_fac[rid]['sk'] = sorted({SKIN[web_grapes[g][1]] for g in glist if g in web_grapes and web_grapes[g][1] in SKIN})

    dump_preserving(GRAPES_DIR / 'index.json', g_index)
    dump_preserving(WEB_DIR / 'grapes.json', web_grapes)
    dump_preserving(WEB_DIR / 'families.json', web_fam)
    dump_preserving(WEB_DIR / 'facets.json', web_fac)
    dump_preserving(WEB_DIR / 'search.json', web_search)


def main():
    assert len(set(tuple(xy) for xy, _ in CHABLIS_IGN_PINS.values())) == 30, 'Chablis IGN pins must be 30 distinct coords'
    update_macon_rouge_exclusif()
    update_vire_clesse()
    update_morey_saint_denis()
    update_pouilly_vinzelles()
    update_missing_years()
    update_locations_and_web()
    sync_grape_graph()
    print('group_d_fr3: applied Burgundy D-FR-3 data, pin, GeoJSON metadata, and grape graph fixes')


if __name__ == '__main__':
    main()
