"""Group D-2 (ta-v10-441): DE, AT, GB, BE, CY, LU, DK, GR, HU factual & regulatory fixes.

Covers:
  - DE: statutory GG/EG citation to BGBl. 2026 I Nr. 243 §30 Abs. 2 Nr. 2 WeinV (12 curated + de-franken).
  - AT: at-wiener-gemischter-satz — year_created 2013 (BGBl. II Nr. 236/2013), 50%/10% field-blend rule,
        remove "drunk young" (curated via d2_curated.json).
  - GB: gb-sussex add red (styles.colours + curated); gb-english hybrids allowed (curated);
        gb-english & gb-welsh somm "No ageing rules" -> >=9 months on lees for QSW (+ styles.rules.ageing);
        gb-welsh remove Seyval (curated).
  - BE: be-cotes-de-sambre-et-meuse & be-vin-de-pays-des-jardins-de-wallonie volatile acidity
        <=18 meq/l white/rosé, <=20 meq/l red per 2014 cahier des charges / Reg. (EC) 606/2009;
        be-vlaamse-landwijn permitted-varieties wording & grapes note (no closed list; all V. vinifera + crosses).
  - CY: cy-koumandaria 4,500 kg/ha yield cap + planting-density split (2,750 pre-1969 / 2,000 from 1969);
        PGI main-grape wording on cy-lefkosia, cy-lemesos, cy-pafos (46-56% is not "nearly all").
  - LU: lu-moselle-luxembourgeoise 120 hl/ha general cap; 140 hl/ha only for Elbling and Rivaner (2020 cahier).
  - DK: dk-rosnaes grapes populated from OJ C/2026/5039 (9 varieties) + grape graph sync;
        refresh stale 2026-12-15 gaps across all 6 DK regions.
  - GR: gr-ileia add Fileri Rs (moschofilero, VIVC 8068) per PGI-GR-A0140 technical file + grape graph sync.
  - HU: hu-tokaj Slovakia cross-border PDO note + Reg. (EU) 2026/1556 context;
        hu-csopak & hu-balatonfured-csopak OJ C/2026/4519 & OJ C/2026/3256 (PDO-HU-A1516-AM02) context.

Idempotent. Syncs grape graph (data/grapes/*.json, index.json, data/web/grapes.json).
"""
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]
REGIONS_DIR = ROOT / 'data/regions'
GRAPES_DIR = ROOT / 'data/grapes'
SOMM_DIR = ROOT / 'data/somm'
WEB_DIR = ROOT / 'data/web'

ACCESSED = '2027-01-02'

SRC_DE_BGBL_2026 = {
    'url': 'https://www.recht.bund.de/bgbl/1/2026/243/regelungstext.pdf?__blob=publicationFile',
    'title': 'Dreizehnte Verordnung zur Änderung der Weinverordnung (BGBl. 2026 I Nr. 243, §30 Abs. 2 Nr. 2, 24 August 2026)',
    'publisher': 'Bundesministerium der Justiz (Bundesgesetzblatt)',
    'accessed': ACCESSED,
    'tier': 'official',
}

SRC_AT_WGS_2013 = {
    'url': 'https://www.ris.bka.gv.at/GeltendeFassung.wxe?Abfrage=Bundesnormen&Gesetzesnummer=20008544',
    'title': 'DAC-Verordnung „Wiener Gemischter Satz“ (BGBl. II Nr. 236/2013, consolidated text)',
    'publisher': 'Rechtsinformationssystem des Bundes (RIS), Bundeskanzleramt',
    'accessed': ACCESSED,
    'tier': 'official',
}

SRC_GB_ENGLISH = {
    'url': 'https://assets.publishing.service.gov.uk/media/5fd361f48fa8f54d6545da82/pfn-english-wine-pdo.pdf',
    'title': 'English Wine — Protected Designation of Origin (PDO) specification',
    'publisher': 'DEFRA (GOV.UK)',
    'accessed': ACCESSED,
    'tier': 'official',
}

SRC_GB_WELSH = {
    'url': 'https://assets.publishing.service.gov.uk/government/uploads/system/uploads/attachment_data/file/271312/pfn-welsh-wine-pdo.pdf',
    'title': 'Welsh Wine — Protected Designation of Origin (PDO) specification',
    'publisher': 'DEFRA (GOV.UK)',
    'accessed': ACCESSED,
    'tier': 'official',
}

SRC_GB_SUSSEX = {
    'url': 'https://assets.publishing.service.gov.uk/media/64198e2ce90e0769f47f4755/Product_specification_for_Sussex_final_.docx',
    'title': 'Product specification for Sussex',
    'publisher': 'Sussex Wine Producers, via DEFRA, UK geographical indications register (GOV.UK)',
    'accessed': ACCESSED,
    'tier': 'official',
}

SRC_BE_SAMBRE_2014 = {
    'url': 'https://ec.europa.eu/geographical-indications-register/eambrosia-public-api/api/v1/attachments/10202',
    'title': 'Cahier des charges AOP Côtes de Sambre et Meuse (12 March 2014, in French)',
    'publisher': 'European Commission, eAmbrosia',
    'accessed': ACCESSED,
    'tier': 'official',
}

SRC_BE_VLAAMSE = {
    'url': 'https://lv.vlaanderen.be/media/9152/download',
    'title': 'Productdossier BGA Vlaamse landwijn (standard amendment, in Dutch)',
    'publisher': 'Departement Landbouw en Visserij, Flanders',
    'accessed': ACCESSED,
    'tier': 'official',
}

SRC_CY_KOUMANDARIA = {
    'url': 'https://ec.europa.eu/geographical-indications-register/eambrosia-public-api/api/v1/attachments/11435',
    'title': 'Koumandaria (PDO-CY-A1622): official single document (in Greek)',
    'publisher': 'European Commission, eAmbrosia',
    'accessed': ACCESSED,
    'tier': 'official',
}

SRC_LU_MOSELLE_2020 = {
    'url': 'https://agriculture.public.lu/dam-assets/veroeffentlichungen/dokumentationen/weinbau/oenologie/2020-cahier-des-charges-aop-moselle-luxembourgeoise.pdf',
    'title': 'Cahier des charges AOP Moselle Luxembourgeoise (2020, in French)',
    'publisher': 'Ministère de l’Agriculture, de la Viticulture et du Développement rural, Luxembourg',
    'accessed': ACCESSED,
    'tier': 'official',
}

SRC_DK_ROSNAES = {
    'url': 'https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=OJ:C_202605039',
    'title': 'Røsnæs (PDO-DK-03048), application and single document, OJ C/2026/5039, 30 September 2026',
    'publisher': 'Official Journal of the European Union (EUR-Lex)',
    'accessed': ACCESSED,
    'tier': 'official',
}

SRC_GR_ILEIA = {
    'url': 'https://ec.europa.eu/geographical-indications-register/eambrosia-public-api/api/v1/attachments/11460',
    'title': 'Ileia (PGI-GR-A0140): technical file (in Greek)',
    'publisher': 'European Commission, eAmbrosia',
    'accessed': ACCESSED,
    'tier': 'official',
}

SRC_HU_TOKAJ_2026 = {
    'url': 'https://eur-lex.europa.eu/eli/reg_impl/2026/1556/oj/eng',
    'title': 'Commission Implementing Regulation (EU) 2026/1556 of 2 July 2026 approving a Union amendment to PDO Tokaj / Tokaji',
    'publisher': 'Official Journal of the European Union (EUR-Lex)',
    'accessed': ACCESSED,
    'tier': 'official',
}

SRC_HU_CSOPAK_2026 = {
    'url': 'https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=OJ:C_202604519',
    'title': 'Csopak / Csopaki (PDO-HU-02378), communication of approval of a standard amendment, OJ C/2026/4519, 21 August 2026',
    'publisher': 'Official Journal of the European Union (EUR-Lex)',
    'accessed': ACCESSED,
    'tier': 'official',
}

SRC_HU_BALATON_2026 = {
    'url': 'https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=OJ:C_202603256',
    'title': 'Balatonfüred-Csopak (PDO-HU-A1516-AM02), OJ C/2026/3256, 24 June 2026',
    'publisher': 'Official Journal of the European Union (EUR-Lex)',
    'accessed': ACCESSED,
    'tier': 'official',
}


def load_json(p):
    return json.loads(p.read_text('utf8'))


def save_json(p, obj, indent=2, trailing_nl=True):
    txt = json.dumps(obj, ensure_ascii=False, indent=indent)
    if trailing_nl:
        txt += '\n'
    p.write_text(txt, 'utf8')


def add_source(lst, src):
    urls = {s.get('url') for s in lst if isinstance(s, dict)}
    if src['url'] not in urls:
        lst.append(src)


def sync_grape_region(grape_slug, region_id, country, level, region_name):
    gp = GRAPES_DIR / f'{grape_slug}.json'
    g = load_json(gp)
    regs = g.setdefault('regions', [])
    if region_id not in regs:
        regs.append(region_id)
        regs.sort()
        # data/grapes/*.json MUST use indent=1 with NO trailing newline
        save_json(gp, g, indent=1, trailing_nl=False)
    return list(regs)


def main():
    touched_regions = set()
    grape_counts = {}

    # 1. DE: de-franken statutory citation for Erstes Gewächs / Großes Gewächs
    p = REGIONS_DIR / 'de-franken.json'
    r = load_json(p)
    rules = r.setdefault('styles', {}).setdefault('rules', {})
    note = rules.get('note', '')
    tag = 'BGBl. 2026 I Nr. 243 §30 Abs. 2 Nr. 2 WeinV'
    if tag not in note:
        add_txt = (
            ' Erstes Gewächs and Großes Gewächs are federally protected quality marks '
            '(Gütezeichen) under BGBl. 2026 I Nr. 243 §30 Abs. 2 Nr. 2 WeinV (in force 1 September 2026).'
        )
        rules['note'] = (note.rstrip() + add_txt).strip()
        add_source(r['styles'].setdefault('sources', []), SRC_DE_BGBL_2026)
        save_json(p, r)
        touched_regions.add('de-franken')

    # 2. AT: at-wiener-gemischter-satz — 2013 creation year + 50%/10% field-blend rule
    p = REGIONS_DIR / 'at-wiener-gemischter-satz.json'
    r = load_json(p)
    r['classification']['year_created'] = {
        'value': 2013,
        'unit': 'year',
        'sources': [SRC_AT_WGS_2013],
    }
    st = r.setdefault('styles', {})
    st['colours'] = ['white']
    st['eu_categories'] = ['Wine']
    st.setdefault('rules', {})['note'] = (
        'White field blend of at least three white quality-wine grape varieties planted together in one '
        'Vienna vineyard and harvested and pressed together; the largest variety may make up at most 50% '
        'and the third-largest at least 10% (DAC-Verordnung „Wiener Gemischter Satz“, BGBl. II Nr. 236/2013).'
    )
    add_source(st.setdefault('sources', []), SRC_AT_WGS_2013)
    # Remove stale year_created gap if present
    if 'gaps' in r and isinstance(r['gaps'], dict):
        r['gaps']['items'] = [
            it for it in r['gaps'].get('items', [])
            if it.get('what') != 'Year the name was first recognised'
        ]
        r['gaps']['checked'] = ACCESSED
    save_json(p, r)
    touched_regions.add('at-wiener-gemischter-satz')

    # 3. GB: gb-sussex add red; gb-english & gb-welsh QSW >=9 months on lees
    p = REGIONS_DIR / 'gb-sussex.json'
    r = load_json(p)
    r['styles']['colours'] = ['white', 'red', 'rose']
    r['styles']['colours_words'] = 'White, rosé and red (still and sparkling)'
    r['styles']['colours_source'] = SRC_GB_SUSSEX
    save_json(p, r)
    touched_regions.add('gb-sussex')

    for slug, src in [('gb-english', SRC_GB_ENGLISH), ('gb-welsh', SRC_GB_WELSH)]:
        rp = REGIONS_DIR / f'{slug}.json'
        r = load_json(rp)
        r['styles']['rules']['ageing'] = [
            {
                'term': 'Quality Sparkling Wine',
                'rule': 'At least 9 months on yeast lees in the bottle (traditional method)',
            }
        ]
        add_source(r['styles'].setdefault('sources', []), src)
        save_json(rp, r)
        touched_regions.add(slug)

        sp = SOMM_DIR / f'{slug}.json'
        s = load_json(sp)
        if 'No ageing rules.' in s.get('notes', ''):
            s['notes'] = s['notes'].replace(
                'No ageing rules.',
                'Quality Sparkling Wine must spend at least 9 months on yeast lees in the bottle (traditional method).',
            )
        for row in s.get('ladder', []):
            if 'Sparkling' in row.get('term', ''):
                row['min_ageing_months'] = 9
        save_json(sp, s)

    # 4. BE: volatile acidity per 2014 cahier des charges + be-vlaamse-landwijn note
    for slug in ('be-cotes-de-sambre-et-meuse', 'be-vin-de-pays-des-jardins-de-wallonie'):
        rp = REGIONS_DIR / f'{slug}.json'
        r = load_json(rp)
        ot = r.get('official_texts', {}).get('wine', {})
        orig = ot.get('original', '')
        for bad in (
            "L'acidité volatile maximale est de 18 méq/l pour les vins rouge et de 20 méq/l pour les vins blancs et rosés.",
            "L'acidité volatile maximale est de 18 méq/l pour les vins rouge et de 20méq/l pour les vins blancs et rosés.",
        ):
            if bad in orig:
                orig = orig.replace(
                    bad,
                    "L'acidité volatile maximale est de 18 méq/l pour les vins blancs et rosés et de 20 méq/l pour les vins rouges (annexe IC du règlement (CE) n° 606/2009; cahier des charges 2014).",
                )
        ot['original'] = orig
        txt = ot.get('text', '')
        va_line = 'Volatile acidity may not exceed 18 meq/l in whites and rosés or 20 meq/l in reds.'
        if 'Volatile acidity' not in txt and 'Total sulphur dioxide is limited' in txt:
            txt = txt.replace(
                'Total sulphur dioxide is limited',
                va_line + ' Total sulphur dioxide is limited',
            )
            ot['text'] = txt
        if slug == 'be-cotes-de-sambre-et-meuse':
            add_source(r.setdefault('styles', {}).setdefault('sources', []), SRC_BE_SAMBRE_2014)
        save_json(rp, r)
        touched_regions.add(slug)

    # be-vlaamse-landwijn: update gaps item to explain no closed grape list (all V. vinifera + crosses)
    rp = REGIONS_DIR / 'be-vlaamse-landwijn.json'
    r = load_json(rp)
    if 'gaps' in r and isinstance(r['gaps'], dict):
        for it in r['gaps'].get('items', []):
            if it.get('what') == 'Grape varieties':
                it['why'] = (
                    'The Flemish specification (PGI-BE-A1429) sets no closed variety list; it permits all '
                    'Vitis vinifera wine grape varieties and crossings with other Vitis species.'
                )
        r['gaps']['checked'] = ACCESSED
    add_source(r.setdefault('styles', {}).setdefault('sources', []), SRC_BE_VLAAMSE)
    save_json(rp, r)
    touched_regions.add('be-vlaamse-landwijn')

    # 5. CY: cy-koumandaria 4,500 kg/ha + planting-density split
    rp = REGIONS_DIR / 'cy-koumandaria.json'
    r = load_json(rp)
    rules = r['styles']['rules']
    rules['max_yield_kg_ha'] = 4500.0
    rules['min_planting_density_vines_ha'] = 2750.0
    rules['note'] = (
        'Maximum yield is 4,500 kg/ha. Minimum planting density is 2,750 vines/ha (275 vines/decare) for '
        'vineyards planted before 1969, and 2,000 vines/ha (200 vines/decare) for vineyards planted from 1969 onwards. '
        'At harvest, Xynisteri needs at least 212 g of sugar per litre of juice and Mavro 258 g. '
        'After drying in the sun it must be 390 to 450 g.'
    )
    add_source(r['styles'].setdefault('sources', []), SRC_CY_KOUMANDARIA)
    save_json(rp, r)
    touched_regions.add('cy-koumandaria')

    # 6. LU: lu-moselle-luxembourgeoise 120 hl/ha general cap; 140 only Elbling/Rivaner
    rp = REGIONS_DIR / 'lu-moselle-luxembourgeoise.json'
    r = load_json(rp)
    rules = r['styles']['rules']
    rules['max_yield_hl_ha'] = 120.0
    rules['note'] = (
        'General maximum yield is 120 hl/ha; up to 140 hl/ha is permitted only for the Elbling and Rivaner '
        '(Müller-Thurgau) variety group (2020 cahier des charges). The document shown gives no planting density. '
        'Late-harvest, ice and straw wines follow a national rule of 2001 that is not summarised here.'
    )
    add_source(r['styles'].setdefault('sources', []), SRC_LU_MOSELLE_2020)
    save_json(rp, r)
    touched_regions.add('lu-moselle-luxembourgeoise')

    # 7. DK: dk-rosnaes grapes from OJ C/2026/5039 + refresh stale 2026-12-15 gaps on all 6 DK regions
    dk_rosnaes_grapes = [
        ('cabernet-cantor', 'Cabernet Cantor'),
        ('johanniter', 'Johanniter'),
        ('leon-millot', 'Léon Millot'),
        ('monarch', 'Monarch'),
        ('muscaris', 'Muscaris'),
        ('pinot-noir', 'Pinot Noir'),
        ('rondo', 'Rondo'),
        ('solaris', 'Solaris'),
        ('souvignier-gris', 'Souvignier Gris'),
    ]
    rp = REGIONS_DIR / 'dk-rosnaes.json'
    r = load_json(rp)
    r['grapes'] = {
        'permitted': [g for g, _ in dk_rosnaes_grapes],
        'unresolved': [],
        'note': 'Every variety listed in the single document (OJ C/2026/5039); it singles out no main variety.',
        'sources': [SRC_DK_ROSNAES],
        'spec_names': {g: nm for g, nm in dk_rosnaes_grapes},
    }
    if 'gaps' in r and isinstance(r['gaps'], dict):
        r['gaps']['items'] = [
            it for it in r['gaps'].get('items', [])
            if it.get('what') != 'Grape varieties'
        ]
        r['gaps']['checked'] = ACCESSED
    save_json(rp, r)
    touched_regions.add('dk-rosnaes')

    for g_slug, _ in dk_rosnaes_grapes:
        cnt = sync_grape_region(g_slug, 'dk-rosnaes', 'DK', 'PDO', 'Røsnæs')
        if cnt is not None:
            grape_counts[g_slug] = cnt

    for dk_slug in ('dk-bornholm', 'dk-dons', 'dk-fyn', 'dk-jylland', 'dk-sjaelland'):
        dp = REGIONS_DIR / f'{dk_slug}.json'
        dr = load_json(dp)
        if 'gaps' in dr and isinstance(dr['gaps'], dict):
            dr['gaps']['checked'] = ACCESSED
            save_json(dp, dr)
            touched_regions.add(dk_slug)

    # 8. GR: gr-ileia add Fileri Rs (moschofilero)
    rp = REGIONS_DIR / 'gr-ileia.json'
    r = load_json(rp)
    perm = r['grapes']['permitted']
    if 'moschofilero' not in perm:
        perm.append('moschofilero')
        perm.sort()
    r['grapes'].setdefault('spec_names', {})['moschofilero'] = 'Fileri Rs'
    add_source(r['grapes'].setdefault('sources', []), SRC_GR_ILEIA)
    save_json(rp, r)
    touched_regions.add('gr-ileia')
    cnt = sync_grape_region('moschofilero', 'gr-ileia', 'GR', 'PGI', 'Ileia')
    if cnt is not None:
        grape_counts['moschofilero'] = cnt

    # 9. HU: hu-tokaj, hu-csopak, hu-balatonfured-csopak
    rp = REGIONS_DIR / 'hu-tokaj.json'
    r = load_json(rp)
    rules = r['styles']['rules']
    rules['note'] = (
        'The yield limits are for white wine. Other wines are limited to 10,000 kg of grapes and 70 hl per hectare. '
        '“6 puttonyos” may be shown only on aszú with at least 150 g of sugar per litre. '
        'Commission Implementing Regulation (EU) 2026/1556 (2 July 2026) approved a Union amendment '
        'formally separating dry and sweet Szamorodni, removing Aszúeszencia, dry Fordítás and dry Máslás, '
        'and confirming minimum 18 months barrel ageing for Aszú and 4,000 vines/ha density. '
        'The historic Tokaj region also extends across the border into Slovakia (separate EU PDO Tokaj, PDO-SK-A0607).'
    )
    add_source(r['styles'].setdefault('sources', []), SRC_HU_TOKAJ_2026)
    save_json(rp, r, indent=1, trailing_nl=False)
    touched_regions.add('hu-tokaj')

    rp = REGIONS_DIR / 'hu-csopak.json'
    r = load_json(rp)
    rules = r['styles']['rules']
    rules['note'] = (
        'Standard amendment published in OJ C/2026/4519 (21 August 2026). Under the 2026 Balatonfüred-Csopak '
        'amendment (PDO-HU-A1516-AM02, OJ C/2026/3256), the name “Csopak” may only be used under the Csopak PDO.'
    )
    add_source(r['styles'].setdefault('sources', []), SRC_HU_CSOPAK_2026)
    add_source(r['styles'].setdefault('sources', []), SRC_HU_BALATON_2026)
    save_json(rp, r)
    touched_regions.add('hu-csopak')

    rp = REGIONS_DIR / 'hu-balatonfured-csopak.json'
    r = load_json(rp)
    rules = r['styles']['rules']
    rules['note'] = (
        'Standard amendment PDO-HU-A1516-AM02 (OJ C/2026/3256, 24 June 2026) removed the Csopak district '
        'from the smaller geographical units so that “Csopak” is used exclusively under the separate Csopak PDO '
        '(PDO-HU-02378, OJ C/2026/4519).'
    )
    add_source(r['styles'].setdefault('sources', []), SRC_HU_BALATON_2026)
    add_source(r['styles'].setdefault('sources', []), SRC_HU_CSOPAK_2026)
    save_json(rp, r)
    touched_regions.add('hu-balatonfured-csopak')

    # Sync grape index + web grapes, search, families, facets
    if grape_counts:
        idx_p = GRAPES_DIR / 'index.json'
        idx = load_json(idx_p)
        for item in idx:
            if item['id'] in grape_counts:
                item['n_regions'] = len(grape_counts[item['id']])
        save_json(idx_p, idx, indent=1, trailing_nl=False)

        web_g_p = WEB_DIR / 'grapes.json'
        web_g = load_json(web_g_p)
        for slug, regs_list in grape_counts.items():
            if slug in web_g:
                web_g[slug][2] = len(regs_list)
        web_g_p.write_text(json.dumps(web_g, ensure_ascii=False, separators=(',', ':')), 'utf8')

        web_s_p = WEB_DIR / 'search.json'
        web_s = load_json(web_s_p)
        for item in web_s:
            if item.get('k') == 'grape' and item.get('id') in grape_counts and 'w' in item:
                item['w'] = len(grape_counts[item['id']])
        web_s_p.write_text(json.dumps(web_s, ensure_ascii=False, separators=(',', ':')), 'utf8')

        web_fam_p = WEB_DIR / 'families.json'
        web_fam = load_json(web_fam_p)
        for fam in web_fam.get('families', []):
            for m in fam.get('members', []):
                if m.get('id') in grape_counts:
                    m['regions'] = grape_counts[m['id']]
        web_fam_p.write_text(json.dumps(web_fam, ensure_ascii=False, separators=(',', ':')), 'utf8')

        SKIN = {'noir': 'black', 'blanc': 'white', 'gris': 'grey/pink', 'rose': 'grey/pink', 'rouge': 'grey/pink'}
        web_fac_p = WEB_DIR / 'facets.json'
        web_fac = load_json(web_fac_p)
        for rid in ('dk-rosnaes', 'gr-ileia'):
            r_obj = load_json(REGIONS_DIR / f'{rid}.json')
            glist = sorted((r_obj.get('grapes') or {}).get('permitted') or [])
            if rid in web_fac:
                web_fac[rid]['g'] = glist
                web_fac[rid]['sk'] = sorted({SKIN[web_g[g][1]] for g in glist if g in web_g and web_g[g][1] in SKIN})
        web_fac_p.write_text(json.dumps(web_fac, ensure_ascii=False, separators=(',', ':')), 'utf8')

    print(f'group_d_2: updated {len(touched_regions)} regions, {len(grape_counts)} grape graphs')


if __name__ == '__main__':
    main()
