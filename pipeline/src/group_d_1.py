"""Group D-1 (ta-v10-440): PT residue, ES MAPA variety syncs, IT residue, and CH traditional names.

Covers 22 pages (plus the 2 Corton parent nt rows fixed in fr_tiers.py):
  - PT (2): pt-lagoa (16 varieties per IVV Feb 2026 Caderno, drop erroneous Perrum/Malvasia Fina/Trincadeira),
            pt-transmontano (fix trincadeira spec_name 'Mourisco Branco' -> 'Trincadeira').
  - ES (6): es-bullas, es-calatayud, es-carinena, es-cigales, es-costers-del-segre (+ 7th subzone Urgell),
            es-lanzarote — synced to MAPA 9 Jul 2026 Variedades autorizadas register.
  - IT (4): it-custoza (add friulano to principal + riesling-weiss spec_name),
            it-marsala (update to MASAF DM 5 Aug 2026 consolidated disciplinare),
            it-barolo (populate year_created=1966 DOC / 1980 DOCG per MASAF disciplinare),
            it-bramaterra (populate ageing 22/34 mo & min ABV 12.0% vol per MASAF disciplinare).
  - CH (10): ch-goron (Vin de pays Cat. II, red+rosé), ch-nostrano (Ticino IGT Cat. II),
             ch-dole (red only, Pinot Noir/Gamay), ch-fendant / ch-dorin (white only, Chasselas),
             ch-johannisberg-du-valais (white only, Sylvaner), ch-malvoisie-du-valais (white only, Pinot Gris),
             ch-ermitage-du-valais (white only, Marsanne), ch-paien (white only, Savagnin blanc),
             ch-salvagnin (red+rosé, Vaud red varieties).

Idempotent. Syncs grape graph (data/grapes/*.json) for all modified region-grape links.
"""
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]
REGIONS_DIR = ROOT / 'data/regions'
CURATED_DIR = ROOT / 'data/curated'
GRAPES_DIR = ROOT / 'data/grapes'
SOMM_DIR = ROOT / 'data/somm'

ACCESSED = '2027-01-02'

SRC_IVV_LAGOA = {
    'url': 'https://www.ivv.gov.pt/wp-content/uploads/2026/02/DO_Lagoa.pdf',
    'title': 'Caderno de Especificações – DO "Lagoa" (PDO-PT-A1450)',
    'publisher': 'Instituto da Vinha e do Vinho (IVV), Portugal',
    'accessed': ACCESSED,
    'tier': 'official',
}

SRC_MAPA_2026 = {
    'url': 'https://www.mapa.gob.es/es/dam/jcr:87989633-9fd8-4418-af74-fe6a232e1e67/vitisxccaa.2026-07-09-09-46-22.pdf',
    'title': 'Variedades de uva autorizadas en las Indicaciones Geográficas de España (9 July 2026)',
    'publisher': 'Ministerio de Agricultura, Pesca y Alimentación (MAPA), Spain',
    'accessed': ACCESSED,
    'tier': 'official',
}

SRC_MAPA_COSTERS = {
    'url': 'https://www.mapa.gob.es/es/alimentacion/temas/calidad-diferenciada/dop-igp/detalle/vcprd/dop_costersegre',
    'title': 'Denominación de Origen Protegida "Costers del Segre" — Pliego de condiciones (in force since 28 Jan 2025)',
    'publisher': 'Ministerio de Agricultura, Pesca y Alimentación (MAPA), Spain',
    'accessed': ACCESSED,
    'tier': 'official',
}

SRC_MASAF_MARSALA_2026 = {
    'url': 'https://www.masaf.gov.it/flex/cm/pages/ServeBLOB.php/L/IT/IDPagina/23293',
    'title': 'Disciplinare di produzione consolidato: Marsala DOC (DM 5 agosto 2026, GURI n. 186 del 12.08.2026)',
    'publisher': 'Ministero dell’agricoltura, della sovranità alimentare e delle foreste (MASAF)',
    'accessed': ACCESSED,
    'tier': 'official',
}

SRC_MASAF_BAROLO = {
    'url': 'http://catalogoviti.politicheagricole.it/scheda_denom.php?t=dsc&q=1011',
    'title': 'Disciplinare di produzione: Barolo DOCG (DOC DPR 23.04.1966; DOCG DPR 01.07.1980)',
    'publisher': 'Ministero dell’agricoltura, della sovranità alimentare e delle foreste (MASAF)',
    'accessed': ACCESSED,
    'tier': 'official',
}

SRC_MASAF_BRAMATERRA = {
    'url': 'http://catalogoviti.politicheagricole.it/scheda_denom.php?t=dsc&q=2038',
    'title': 'Disciplinare di produzione: Bramaterra DOC (DPR 09.04.1979; PDO-IT-A1075-AM01)',
    'publisher': 'Ministero dell’agricoltura, della sovranità alimentare e delle foreste (MASAF)',
    'accessed': ACCESSED,
    'tier': 'official',
}

SRC_CH_VALAIS = {
    'url': 'https://lex.vs.ch/app/fr/texts_of_law/916.142',
    'title': 'Ordonnance sur la vigne et le vin (RS 916.142), Canton du Valais',
    'publisher': 'Canton du Valais (Recueil systématique)',
    'accessed': ACCESSED,
    'tier': 'official',
}

SRC_CH_VAUD = {
    'url': 'https://www.vd.ch/fileadmin/user_upload/themes/economie_emploi/viticulture/fichiers_pdf/REG_20240901_R%C3%A8glement-vins-vaudois-VD.pdf',
    'title': 'Règlement sur les vins vaudois (RVV, 916.125.2), Canton de Vaud',
    'publisher': 'État de Vaud',
    'accessed': ACCESSED,
    'tier': 'official',
}

SRC_CH_TICINO = {
    'url': 'https://m3.ti.ch/CAN/RLeggi/public/index.php/raccolta-leggi/legge/num/825',
    'title': 'Regolamento sulla viticoltura (RViti, 916.150, 11 settembre 2024), Cantone Ticino',
    'publisher': 'Repubblica e Cantone Ticino (Raccolta delle leggi)',
    'accessed': ACCESSED,
    'tier': 'official',
}


def load_json(path):
    return json.loads(path.read_text('utf8'))


def save_json(path, data, indent=1, trailing_nl=True):
    s = json.dumps(data, ensure_ascii=False, indent=indent)
    path.write_text(s + ('\n' if trailing_nl else ''), 'utf8')


def sync_grape_graph(region_id, old_perm, new_perm):
    old_set = set(old_perm or [])
    new_set = set(new_perm or [])
    for gid in old_set - new_set:
        gp = GRAPES_DIR / f'{gid}.json'
        if gp.exists():
            g = load_json(gp)
            regs = g.get('regions') or []
            if region_id in regs:
                g['regions'] = [x for x in regs if x != region_id]
                save_json(gp, g, indent=1, trailing_nl=False)
    for gid in new_set - old_set:
        gp = GRAPES_DIR / f'{gid}.json'
        if gp.exists():
            g = load_json(gp)
            regs = g.get('regions') or []
            if region_id not in regs:
                regs.append(region_id)
                g['regions'] = sorted(set(regs))
                save_json(gp, g, indent=1, trailing_nl=False)


def ensure_source(sources, src):
    urls = {s.get('url') for s in sources if isinstance(s, dict)}
    if src['url'] not in urls:
        sources.append(src)
    return sources


def fix_pt():
    # 1. pt-lagoa: 16 varieties per IVV Feb 2026 Caderno (drop palomino-fino / Perrum)
    rp = REGIONS_DIR / 'pt-lagoa.json'
    r = load_json(rp)
    gr = r.setdefault('grapes', {})
    old_perm = list(gr.get('permitted') or [])
    new_perm = [g for g in old_perm if g != 'palomino-fino']
    gr['permitted'] = new_perm
    sn = gr.get('spec_names') or {}
    sn.pop('palomino-fino', None)
    gr['spec_names'] = sn
    gr['sources'] = ensure_source(list(gr.get('sources') or []), SRC_IVV_LAGOA)
    save_json(rp, r)
    sync_grape_graph('pt-lagoa', old_perm, new_perm)


    # 2. pt-transmontano: fix trincadeira spec_name 'Mourisco Branco' -> 'Trincadeira'
    rp2 = REGIONS_DIR / 'pt-transmontano.json'
    r2 = load_json(rp2)
    sn2 = r2.setdefault('grapes', {}).setdefault('spec_names', {})
    if sn2.get('trincadeira') == 'Mourisco Branco':
        sn2['trincadeira'] = 'Trincadeira'
        save_json(rp2, r2)


def fix_es():
    # Exact MAPA 9 Jul 2026 variety syncs
    es_specs = {
        'es-bullas': {
            'principal': ['viura', 'monastrell'],
            'permitted': [
                'airen', 'alicante-henri-bouschet', 'cabernet-sauvignon', 'chardonnay-blanc',
                'garnacha-tinta', 'malvasia-dubrovacka', 'merlot-noir', 'monastrell',
                'muscat-a-petits-grains-blancs', 'muscat-of-alexandria', 'sauvignon-blanc',
                'syrah', 'tempranillo-tinto', 'verdot-petit', 'viura',
            ],
            'spec_names': {
                'viura': 'Macabeo', 'monastrell': 'Monastrell', 'airen': 'Airén',
                'cabernet-sauvignon': 'Cabernet Sauvignon', 'chardonnay-blanc': 'Chardonnay',
                'garnacha-tinta': 'Garnacha Tinta', 'alicante-henri-bouschet': 'Garnacha Tintorera',
                'malvasia-dubrovacka': 'Malvasía Aromática', 'merlot-noir': 'Merlot',
                'muscat-of-alexandria': 'Moscatel de Alejandría',
                'muscat-a-petits-grains-blancs': 'Moscatel de Grano Menudo',
                'verdot-petit': 'Petit Verdot', 'sauvignon-blanc': 'Sauvignon Blanc',
                'syrah': 'Syrah', 'tempranillo-tinto': 'Tempranillo',
            },
            'unresolved': [],
        },
        'es-calatayud': {
            'principal': [
                'alarije', 'bobal', 'cabernet-sauvignon', 'carignan-noir', 'chardonnay-blanc',
                'garnacha-blanca', 'garnacha-tinta', 'gewuerztraminer', 'merlot-noir',
                'monastrell', 'muscat-of-alexandria', 'sauvignon-blanc', 'syrah',
                'tempranillo-tinto', 'viura',
            ],
            'permitted': [
                'alarije', 'bobal', 'cabernet-sauvignon', 'carignan-noir', 'chardonnay-blanc',
                'garnacha-blanca', 'garnacha-tinta', 'gewuerztraminer', 'merlot-noir',
                'monastrell', 'muscat-of-alexandria', 'sauvignon-blanc', 'syrah',
                'tempranillo-tinto', 'viura',
            ],
            'spec_names': {
                'alarije': 'Alarije', 'bobal': 'Bobal', 'cabernet-sauvignon': 'Cabernet Sauvignon',
                'chardonnay-blanc': 'Chardonnay', 'garnacha-blanca': 'Garnacha Blanca',
                'garnacha-tinta': 'Garnacha Tinta', 'gewuerztraminer': 'Gewürztraminer',
                'viura': 'Macabeo', 'carignan-noir': 'Mazuela', 'merlot-noir': 'Merlot',
                'monastrell': 'Monastrell', 'muscat-of-alexandria': 'Moscatel de Alejandría',
                'sauvignon-blanc': 'Sauvignon Blanc', 'syrah': 'Syrah',
                'tempranillo-tinto': 'Tempranillo',
            },
            'unresolved': [],
        },
        'es-carinena': {
            'principal': [
                'cabernet-sauvignon', 'carignan-blanc', 'chardonnay-blanc', 'garnacha-blanca',
                'garnacha-tinta', 'viura', 'carignan-noir', 'merlot-noir', 'syrah',
                'tempranillo-tinto',
            ],
            'permitted': [
                'cabernet-sauvignon', 'carignan-blanc', 'carignan-noir', 'chardonnay-blanc',
                'garnacha-blanca', 'garnacha-tinta', 'merlot-noir', 'monastrell', 'moristel',
                'muscat-of-alexandria', 'parellada', 'sauvignon-blanc', 'syrah',
                'tempranillo-tinto', 'verdejo-blanco', 'vidadillo', 'viura',
            ],
            'spec_names': {
                'cabernet-sauvignon': 'Cabernet Sauvignon', 'carignan-blanc': 'Cariñena Blanca',
                'chardonnay-blanc': 'Chardonnay', 'garnacha-blanca': 'Garnacha Blanca',
                'garnacha-tinta': 'Garnacha Tinta', 'viura': 'Macabeo', 'carignan-noir': 'Mazuela',
                'merlot-noir': 'Merlot', 'syrah': 'Syrah', 'tempranillo-tinto': 'Tempranillo',
                'monastrell': 'Monastrell', 'moristel': 'Moristel',
                'muscat-of-alexandria': 'Moscatel de Alejandría', 'parellada': 'Parellada',
                'sauvignon-blanc': 'Sauvignon Blanc', 'verdejo-blanco': 'Verdejo',
                'vidadillo': 'Vidadillo',
            },
            'unresolved': [],
        },
        'es-cigales': {
            'principal': [
                'albillo-mayor', 'alicante-henri-bouschet', 'cabernet-sauvignon',
                'garnacha-blanca', 'garnacha-roja', 'garnacha-tinta', 'merlot-noir',
                'sauvignon-blanc', 'syrah', 'tempranillo-tinto', 'verdejo-blanco', 'viura',
            ],
            'permitted': [
                'albillo-mayor', 'alicante-henri-bouschet', 'cabernet-sauvignon',
                'garnacha-blanca', 'garnacha-roja', 'garnacha-tinta', 'merlot-noir',
                'sauvignon-blanc', 'syrah', 'tempranillo-tinto', 'verdejo-blanco', 'viura',
            ],
            'spec_names': {
                'albillo-mayor': 'Albillo Mayor', 'cabernet-sauvignon': 'Cabernet Sauvignon',
                'garnacha-blanca': 'Garnacha Blanca', 'garnacha-roja': 'Garnacha Roja',
                'garnacha-tinta': 'Garnacha Tinta', 'alicante-henri-bouschet': 'Garnacha Tintorera',
                'viura': 'Macabeo', 'merlot-noir': 'Merlot', 'sauvignon-blanc': 'Sauvignon Blanc',
                'syrah': 'Syrah', 'tempranillo-tinto': 'Tempranillo', 'verdejo-blanco': 'Verdejo',
            },
            'unresolved': [],
        },
        'es-costers-del-segre': {
            'principal': [
                'carignan-gris', 'garnacha-blanca', 'garnacha-tinta', 'alicante-henri-bouschet',
                'viura', 'parellada', 'tempranillo-tinto', 'xarello',
            ],
            'permitted': [
                'alarije', 'alicante-henri-bouschet', 'alvarinho', 'cabernet-franc',
                'cabernet-sauvignon', 'carignan-gris', 'carignan-noir', 'chardonnay-blanc',
                'chenin-blanc', 'cot', 'garnacha-blanca', 'garnacha-peluda', 'garnacha-tinta',
                'gewuerztraminer', 'godello', 'malvasia-dubrovacka', 'manzoni-bianco',
                'marselan', 'merlot-noir', 'monastrell', 'muscat-a-petits-grains-blancs',
                'muscat-of-alexandria', 'parellada', 'pinot-noir', 'riesling-weiss',
                'sauvignon-blanc', 'sumoll', 'syrah', 'tempranillo-tinto', 'trepat',
                'trobat', 'verdejo-blanco', 'verdot-petit', 'viognier', 'viura', 'xarello',
            ],
            'spec_names': {
                'carignan-gris': 'Cariñena Gris', 'garnacha-blanca': 'Garnacha Blanca',
                'garnacha-tinta': 'Garnacha Tinta', 'alicante-henri-bouschet': 'Garnacha Tintorera',
                'viura': 'Macabeo', 'parellada': 'Parellada', 'tempranillo-tinto': 'Tempranillo',
                'xarello': 'Xarello', 'chenin-blanc': 'Agudelo', 'alarije': 'Alarije',
                'alvarinho': 'Albariño', 'cabernet-franc': 'Cabernet Franc',
                'cabernet-sauvignon': 'Cabernet Sauvignon', 'chardonnay-blanc': 'Chardonnay',
                'garnacha-peluda': 'Garnacha Peluda', 'gewuerztraminer': 'Gewürztraminer',
                'godello': 'Godello', 'manzoni-bianco': 'Incrocio Manzoni', 'cot': 'Malbec',
                'malvasia-dubrovacka': 'Malvasía Aromática', 'marselan': 'Marselán',
                'carignan-noir': 'Mazuela', 'merlot-noir': 'Merlot', 'monastrell': 'Monastrell',
                'muscat-of-alexandria': 'Moscatel de Alejandría',
                'muscat-a-petits-grains-blancs': 'Moscatel de Grano Menudo',
                'verdot-petit': 'Petit Verdot', 'pinot-noir': 'Pinot Noir',
                'riesling-weiss': 'Riesling', 'sauvignon-blanc': 'Sauvignon Blanc',
                'sumoll': 'Sumoll Tinto', 'syrah': 'Syrah', 'trepat': 'Trepat',
                'trobat': 'Trobat', 'verdejo-blanco': 'Verdejo', 'viognier': 'Viognier',
            },
            'unresolved': [
                {'name': 'Gonfaus', 'why': 'Catalan recovered variety not yet in atlas grape catalogue'},
                {'name': 'Pirene', 'why': 'Catalan recovered variety not yet in atlas grape catalogue'},
            ],
        },
        'es-lanzarote': {
            'principal': [
                'albillo', 'malvasia-fina', 'listan-negro', 'malvasia-volcanica',
                'trousseau-noir', 'verdelho-branco', 'vijariego-blanco',
            ],
            'permitted': [
                'airen', 'albillo', 'beba', 'cabernet-sauvignon', 'listan-negro',
                'malvasia-fina', 'malvasia-volcanica', 'merlot-noir', 'mollar-cano',
                'muscat-of-alexandria', 'palomino-fino', 'pedro-ximenez', 'pinot-noir',
                'ruby-cabernet', 'syrah', 'tempranillo-tinto', 'trousseau-noir',
                'verdelho-branco', 'vijariego-blanco', 'vijariego-negro',
            ],
            'spec_names': {
                'albillo': 'Albillo Criollo', 'malvasia-fina': 'Gual',
                'listan-negro': 'Listán Negro', 'malvasia-volcanica': 'Malvasía Volcánica',
                'trousseau-noir': 'Merenzao', 'verdelho-branco': 'Verdello',
                'vijariego-blanco': 'Vijariego Blanco', 'beba': 'Breval',
                'airen': 'Burrablanca', 'cabernet-sauvignon': 'Cabernet Sauvignon',
                'palomino-fino': 'Listán Blanco de Canarias', 'merlot-noir': 'Merlot',
                'muscat-of-alexandria': 'Moscatel de Alejandría', 'mollar-cano': 'Negramoll',
                'pedro-ximenez': 'Pedro Ximénez', 'pinot-noir': 'Pinot Noir',
                'ruby-cabernet': 'Ruby Cabernet', 'syrah': 'Syrah',
                'tempranillo-tinto': 'Tempranillo', 'vijariego-negro': 'Vijariego Negro',
            },
            'unresolved': [
                {'name': 'Bastardo Negro', 'why': 'ambiguous: [277, 12668]'},
                {'name': 'Malvasía Rosada', 'why': 'colour mismatch'},
                {'name': 'Moscatel Negro', 'why': 'ambiguous: [6860, 8226, 8238, 23166, 27435, 40043]'},
                {'name': 'Torrontés', 'why': 'ambiguous: [213, 715, 1568, 4100, 5335]'},
            ],
        },
    }

    for slug, spec in es_specs.items():
        rp = REGIONS_DIR / f'{slug}.json'
        r = load_json(rp)
        gr = r.setdefault('grapes', {})
        old_perm = list(gr.get('permitted') or [])
        gr['principal'] = spec['principal']
        gr['permitted'] = spec['permitted']
        gr['spec_names'] = spec['spec_names']
        gr['unresolved'] = spec['unresolved']
        gr['sources'] = ensure_source(list(gr.get('sources') or []), SRC_MAPA_2026)
        save_json(rp, r)
        sync_grape_graph(slug, old_perm, spec['permitted'])



def fix_it():
    # 1. it-custoza: add friulano to principal and riesling-weiss to spec_names
    rp = REGIONS_DIR / 'it-custoza.json'
    r = load_json(rp)
    gr = r.setdefault('grapes', {})
    princ = list(gr.get('principal') or [])
    if 'friulano' not in princ:
        princ.append('friulano')
        gr['principal'] = princ
    sn = gr.setdefault('spec_names', {})
    if 'riesling-weiss' not in sn:
        sn['riesling-weiss'] = 'Riesling'
    save_json(rp, r)

    # 2. it-marsala: update to MASAF DM 5 Aug 2026 consolidated disciplinare
    rp_m = REGIONS_DIR / 'it-marsala.json'
    rm = load_json(rp_m)
    rules = rm.setdefault('styles', {}).setdefault('rules', {})
    rules['min_alcohol'] = '17.5% vol for Fine; 18.0% vol for Superiore, Superiore Riserva, Vergine/Soleras and Vergine Stravecchio/Riserva'
    rules['ageing'] = [
        {'term': 'Fine', 'rule': 'Minimum 1 year in wood (first 4 months may use other vessels); ≥17.5% vol (DM 5 Aug 2026).'},
        {'term': 'Superiore', 'rule': 'Minimum 2 years in wood; ≥18.0% vol.'},
        {'term': 'Superiore Riserva', 'rule': 'Minimum 4 years in wood; ≥18.0% vol.'},
        {'term': 'Vergine / Soleras', 'rule': 'Minimum 5 years in wood; ≥18.0% vol; <40 g/l natural sugars, no cooked/concentrated must or sifone.'},
        {'term': 'Vergine Stravecchio / Riserva', 'rule': 'Minimum 10 years in wood; ≥18.0% vol.'},
    ]
    rules.pop('sweetness', None)
    rm['styles']['sources'] = ensure_source(list(rm['styles'].get('sources') or []), SRC_MASAF_MARSALA_2026)
    save_json(rp_m, rm)


    sp_m = SOMM_DIR / 'it-marsala.json'
    if sp_m.exists():
        sm = load_json(sp_m)
        sm['source'] = {**SRC_MASAF_MARSALA_2026, 'lang': 'it'}
        save_json(sp_m, sm, indent=2)

    # 3. it-barolo: populate year_created (1966 DOC / 1980 DOCG)
    rp_b = REGIONS_DIR / 'it-barolo.json'
    rb = load_json(rp_b)
    rb.setdefault('classification', {})['year_created'] = {
        'value': 1966,
        'unit': 'year',
        'sources': [SRC_MASAF_BAROLO],
        'note': 'Recognised as DOC by DPR 23 April 1966 (GU 146, 15 June 1966) and elevated to DOCG by DPR 1 July 1980 (GU 21, 22 January 1981).',
    }
    save_json(rp_b, rb)

    # 4. it-bramaterra: populate ageing & min ABV in styles.rules and curated.levels
    rp_br = REGIONS_DIR / 'it-bramaterra.json'
    rbr = load_json(rp_br)
    br_rules = rbr.setdefault('styles', {}).setdefault('rules', {})
    br_rules['min_alcohol'] = '12.0% vol total (11.5% natural for Bramaterra; 12.0% natural for Riserva and Vigna)'
    br_rules['ageing'] = [
        {'term': 'Bramaterra', 'rule': 'Minimum 22 months (18 months in wood) from 1 November of harvest year; ≥12.0% vol.'},
        {'term': 'Bramaterra Riserva', 'rule': 'Minimum 34 months (24 months in wood) from 1 November of harvest year; ≥12.0% vol.'},
    ]
    rbr['styles']['sources'] = ensure_source(list(rbr['styles'].get('sources') or []), SRC_MASAF_BRAMATERRA)
    save_json(rp_br, rbr)



def fix_ch():
    ch_specs = {
        'ch-goron': {
            'status_note': (
                'Valais traditional wine name for Vin de pays (VDP, Category II) red and rosé wines '
                '("Goron" / "Rosé de Goron", Art. 61 Valais OVV RS 916.142) — not an AOC. '
                'Also listed in the UK GI register (31 December 2020).'
            ),
            'colours': ['red', 'rose'],
            'curated_colour': 'Red and rosé',
            'curated_grape': 'Valais-authorised red Vitis vinifera varieties (Category II Vin de pays)',
            'curated_levels': (
                'Goron — Valais Category II Vin de pays (VDP) traditional wine name (Art. 61, Valais OVV RS 916.142), '
                'not an AOC; also protected in the UK GI register since 31 December 2020.'
            ),
            'curated_style': (
                'Red wine ("Goron") and rosé ("Rosé de Goron") produced exclusively from Valais vineyards '
                'under the Category II Vin de pays (VDP) class.'
            ),
            'src': SRC_CH_VALAIS,
            'grapes': None,
        },
        'ch-nostrano': {
            'status_note': (
                'Ticino traditional wine name for Indicazione Geografica Tipica (IGT, Category II) wines '
                '(Art. 18 Ticino RViti 916.150) — not an AOC/DOC. '
                'Also listed in the UK GI register (31 December 2020).'
            ),
            'colours': None,
            'curated_colour': 'Red, white and rosé',
            'curated_grape': 'Varieties registered in the Ticino / Mesolcina viticultural cadastre (IGT)',
            'curated_levels': (
                'Nostrano — Ticino Category II Indicazione Geografica Tipica (IGT) traditional wine name '
                '(Art. 18, Ticino RViti 916.150), not a DOC/AOC; also protected in the UK GI register since 31 December 2020.'
            ),
            'curated_style': (
                'Ticino and Mesolcina IGT (Category II) wines bearing the traditional denomination "Nostrano", '
                'made from varieties registered in the cantonal viticultural cadastre.'
            ),
            'src': SRC_CH_TICINO,
            'grapes': None,
        },
        'ch-dole': {
            'status_note': (
                'Valais traditional wine name for AOC Valais red wine (Art. 55 Valais OVV RS 916.142: '
                'pure Pinot Noir or red blend with ≥85% Pinot Noir and Gamay, Pinot Noir predominating). '
                'Used with AOC Valais; not a separate federal AOC.'
            ),
            'colours': ['red'],
            'curated_colour': 'Red',
            'curated_grape': 'Pinot Noir (100%, or ≥85% Pinot Noir and Gamay with Pinot Noir predominating)',
            'curated_levels': (
                'Dôle — Valais traditional wine name used under AOC Valais (Art. 55, Valais OVV RS 916.142); '
                'also protected in the UK GI register since 31 December 2020.'
            ),
            'curated_style': (
                'Red AOC Valais wine made from pure Pinot Noir or a red blend containing at least 85% '
                'Pinot Noir and Gamay with Pinot Noir predominating.'
            ),
            'src': SRC_CH_VALAIS,
            'grapes': (['pinot-noir', 'gamay-noir'], ['pinot-noir', 'gamay-noir'], {'pinot-noir': 'Pinot noir', 'gamay-noir': 'Gamay'}),
        },
        'ch-fendant': {
            'status_note': (
                'Valais traditional wine name for AOC Valais white wine made exclusively from Chasselas '
                '(Art. 49 Valais OVV RS 916.142). Used with AOC Valais; not a separate federal AOC.'
            ),
            'colours': ['white'],
            'curated_colour': 'White',
            'curated_grape': 'Chasselas (100%)',
            'curated_levels': (
                'Fendant — Valais traditional wine name used under AOC Valais (Art. 49, Valais OVV RS 916.142); '
                'also protected in the UK GI register since 31 December 2020.'
            ),
            'curated_style': 'White AOC Valais wine made exclusively from the Chasselas grape.',
            'src': SRC_CH_VALAIS,
            'grapes': (['chasselas-blanc'], ['chasselas-blanc'], {'chasselas-blanc': 'Chasselas'}),
        },
        'ch-johannisberg-du-valais': {
            'status_note': (
                'Valais traditional wine name for AOC Valais white wine made from Sylvaner/Rhin '
                '(Art. 50 Valais OVV RS 916.142). Used with AOC Valais; not a separate federal AOC.'
            ),
            'colours': ['white'],
            'curated_colour': 'White',
            'curated_grape': 'Sylvaner (Rhin)',
            'curated_levels': (
                'Johannisberg du Valais — Valais traditional wine name used under AOC Valais (Art. 50, Valais OVV RS 916.142); '
                'also protected in the UK GI register since 31 December 2020.'
            ),
            'curated_style': 'White AOC Valais wine made from the Sylvaner (Rhin) grape.',
            'src': SRC_CH_VALAIS,
            'grapes': (['silvaner-gruen'], ['silvaner-gruen'], {'silvaner-gruen': 'Sylvaner/Rhin'}),
        },
        'ch-malvoisie-du-valais': {
            'status_note': (
                'Valais traditional wine name for AOC Valais white wine made from Pinot Gris '
                '(Art. 52 Valais OVV RS 916.142). Used with AOC Valais; not a separate federal AOC.'
            ),
            'colours': ['white'],
            'curated_colour': 'White',
            'curated_grape': 'Pinot Gris',
            'curated_levels': (
                'Malvoisie du Valais — Valais traditional wine name used under AOC Valais (Art. 52, Valais OVV RS 916.142); '
                'also protected in the UK GI register since 31 December 2020.'
            ),
            'curated_style': 'White AOC Valais wine made from the Pinot Gris grape.',
            'src': SRC_CH_VALAIS,
            'grapes': (['pinot-gris'], ['pinot-gris'], {'pinot-gris': 'Pinot gris'}),
        },
        'ch-ermitage-du-valais': {
            'status_note': (
                'Valais traditional wine name for AOC Valais white wine made from Marsanne blanche '
                '(Art. 53 Valais OVV RS 916.142). Used with AOC Valais; not a separate federal AOC.'
            ),
            'colours': ['white'],
            'curated_colour': 'White',
            'curated_grape': 'Marsanne blanche',
            'curated_levels': (
                'Ermitage du Valais — Valais traditional wine name used under AOC Valais (Art. 53, Valais OVV RS 916.142); '
                'also protected in the UK GI register since 31 December 2020.'
            ),
            'curated_style': 'White AOC Valais wine made from the Marsanne blanche grape.',
            'src': SRC_CH_VALAIS,
            'grapes': (['marsanne'], ['marsanne'], {'marsanne': 'Marsanne blanche'}),
        },
        'ch-paien': {
            'status_note': (
                'Valais traditional wine name ("Païen" or "Heida") for AOC Valais white wine made from Savagnin blanc '
                '(Art. 54 Valais OVV RS 916.142). Used with AOC Valais; not a separate federal AOC.'
            ),
            'colours': ['white'],
            'curated_colour': 'White',
            'curated_grape': 'Savagnin blanc',
            'curated_levels': (
                'Païen / Heida — Valais traditional wine name used under AOC Valais (Art. 54, Valais OVV RS 916.142); '
                'also protected in the UK GI register since 31 December 2020.'
            ),
            'curated_style': 'White AOC Valais wine made from the Savagnin blanc grape.',
            'src': SRC_CH_VALAIS,
            'grapes': (['savagnin-blanc'], ['savagnin-blanc'], {'savagnin-blanc': 'Savagnin blanc'}),
        },
        'ch-dorin': {
            'status_note': (
                'Vaud traditional wine name for AOC Vaud white wine made exclusively from Chasselas '
                '(Art. 25 Vaud RVV 916.125.2). Used with AOC Vaud; not a separate federal AOC.'
            ),
            'colours': ['white'],
            'curated_colour': 'White',
            'curated_grape': 'Chasselas (100%)',
            'curated_levels': (
                'Dorin — Vaud traditional wine name used under AOC Vaud (Art. 25, Vaud RVV 916.125.2); '
                'also protected in the UK GI register since 31 December 2020.'
            ),
            'curated_style': 'White AOC Vaud wine made exclusively from Chasselas harvested in Canton Vaud.',
            'src': SRC_CH_VAUD,
            'grapes': (['chasselas-blanc'], ['chasselas-blanc'], {'chasselas-blanc': 'Chasselas'}),
        },
        'ch-salvagnin': {
            'status_note': (
                'Vaud traditional wine name for AOC Vaud red and rosé ("Salvagnin rosé") wines '
                '(Art. 24 Vaud RVV 916.125.2). Used with AOC Vaud; not a separate federal AOC.'
            ),
            'colours': ['red', 'rose'],
            'curated_colour': 'Red and rosé',
            'curated_grape': 'Vaud-authorised red Vitis vinifera varieties',
            'curated_levels': (
                'Salvagnin — Vaud traditional wine name used under AOC Vaud for red and rosé ("Salvagnin rosé") wines '
                '(Art. 24, Vaud RVV 916.125.2); also protected in the UK GI register since 31 December 2020.'
            ),
            'curated_style': (
                'Red and rosé ("Salvagnin rosé") AOC Vaud wines made from red grape varieties '
                'authorised under Art. 14 of the Vaud Wine Regulation.'
            ),
            'src': SRC_CH_VAUD,
            'grapes': None,
        },
    }

    for slug, cfg in ch_specs.items():
        rp = REGIONS_DIR / f'{slug}.json'
        r = load_json(rp)
        r.setdefault('classification', {})['status_note'] = cfg['status_note']
        r['identity_sources'] = ensure_source(list(r.get('identity_sources') or []), cfg['src'])
        if cfg['colours'] is not None:
            st = r.setdefault('styles', {})
            st['colours'] = cfg['colours']
            st['colours_source'] = cfg['src']
        if cfg['grapes'] is not None:
            princ, perm, sn = cfg['grapes']
            gr = r.setdefault('grapes', {})
            old_perm = list(gr.get('permitted') or [])
            gr['principal'] = princ
            gr['permitted'] = perm
            gr['spec_names'] = sn
            gr['sources'] = ensure_source(list(gr.get('sources') or []), cfg['src'])
            sync_grape_graph(slug, old_perm, perm)
        save_json(rp, r)



def sync_web_grape_counts():
    counts = {}
    for gp in GRAPES_DIR.glob('*.json'):
        if gp.name == 'index.json':
            continue
        g = load_json(gp)
        counts[gp.stem] = len(g.get('regions') or [])
    idx_p = GRAPES_DIR / 'index.json'
    idx = load_json(idx_p)
    for row in idx:
        if row.get('id') in counts:
            row['n_regions'] = counts[row['id']]
    idx_p.write_text(json.dumps(idx, ensure_ascii=False, indent=1), 'utf8')
    wg_p = ROOT / 'data/web/grapes.json'
    wg = load_json(wg_p)
    for gid, arr in wg.items():
        if gid in counts and isinstance(arr, list) and len(arr) >= 3:
            arr[2] = counts[gid]
    wg_p.write_text(json.dumps(wg, ensure_ascii=False, separators=(',', ':')), 'utf8')


def main():
    fix_pt()
    fix_es()
    fix_it()
    fix_ch()
    sync_web_grape_counts()
    print('group_d_1: applied PT (2), ES (6), IT (4), CH (10) = 22 region fixes')


if __name__ == '__main__':
    main()
