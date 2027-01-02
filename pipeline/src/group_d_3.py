"""Group D-3 (ta-v10-442) — MD, RS factual, AL, GE residue, PL factual.

Applies:
  1. GE region fixes:
     - ge-kardenakhi: fortified sugar 10 (± 0.5) g/l -> 100 (± 5) g/l (Sakpatenti Catalog: 100 g/dm3);
       pin moved from Akhasheni duplicate [45.73333, 41.8] to Kardenakhi village [45.8893, 41.67364];
       stale photo_note removed.
     - ge-tvishi: remove copy-pasted fortified entry & fortified=True (white naturally semi-sweet only);
       pin moved from [42.9, 42.51667] to Tvishi village [42.7948, 42.51513] (GeoNames 611322).
     - ge-akhoebi, ge-tsarapi, ge-teliani: unstack duplicate GE pins to distinct verified locations
       (and remove stale photo_note on ge-tsarapi).
  2. AL 11 centroid fixes (ADM1 Qarku centroids -> named PPLA/PPLC/ADM3 municipal seats via GeoNames).
  3. RS factual fixes (X1 Bermet & X2 Kosovo political_note / display-name untouched; Group E untouched):
     - Replace erroneous srb142166-1.pdf URL and "Prilog 2" references in data/regions/rs-*.json and
       data/countries.json with Official Gazette Sl. glasnik RS, br. 45/2015 & 18/2024 (Član 3 & Prilog).
     - Add approximate marker pins for rs-oreovachko (Oreovica, Žabari) and rs-vrbichko-vrbica
       (Vrbica, Aranđelovac, GeoNames 784191).
     - Unstack rs-telecka from rs-centralnotelecko-backa-topola ([19.63, 45.82] -> [19.3833, 45.8000]).
  4. PL factual status update in data/countries.json (none_exists -> official_loaded, 3 applied 2026 GIs).
  5. Surgical sync of data/web/regions.json (xy, bbox, bsrc) for all updated pins.

Safe to run again: idempotent.
"""
import json
import glob
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
REG_DIR = ROOT / 'data/regions'
WEB_DIR = ROOT / 'data/web'
COUNTRIES_PATH = ROOT / 'data/countries.json'

OLD_RS_URL = 'https://faolex.fao.org/docs/pdf/srb142166-1.pdf'
NEW_RS_URL = 'https://www.paragraf.rs/glasila/rs/sluzbeni-glasnik-republike-srbije-45-2015.html'
OLD_RS_TITLE = (
    'Prilog 2: Official wine-growing geographical production areas of the Republic of Serbia '
    'eligible as geographical indications (Pravilnik o rejonizaciji, Sl. glasnik RS, br. 45/2015 & 18/2024)'
)
NEW_RS_TITLE = (
    'Pravilnik o rejonizaciji vinogradarskih geografskih proizvodnih područja Srbije '
    '(Sl. glasnik RS, br. 45/2015 & 18/2024; Član 3 & Prilog)'
)
OLD_RS_PUB = 'Ministry of Agriculture of the Republic of Serbia (via FAOLEX, FAO)'
NEW_RS_PUB = 'Official Gazette of the Republic of Serbia (Službeni glasnik RS, br. 45/2015 & 18/2024; via Paragraf Lex)'

# 11 Albania ADM1 county centroids -> named municipal/city GeoNames seats
AL_PINS = {
    'al-berat':       ([19.95222, 40.70583], '3186084', 'Berat (PPLA)'),
    'al-diber':       ([20.4286,  41.6850],  '782061',  'Peshkopi, seat of Dibër (PPLA)'),
    'al-durres':      ([19.45469, 41.32355], '3185728', 'Durrës (PPLA)'),
    'al-elbasan':     ([20.08224, 41.11138], '783263',  'Elbasan (PPLA)'),
    'al-fier':        ([19.55823, 40.72510], '3185672', 'Fier (PPLA)'),
    'al-gjirokaster': ([20.11667, 40.08333], '783150',  'Bashkia e Gjirokastrës (ADM3)'),
    'al-korce':       ([20.78083, 40.61861], '782756',  'Korçë (PPLA)'),
    'al-kukes':       ([20.4219,  42.0769],  '782661',  'Kukës (PPLA)'),
    'al-lezhe':       ([19.64361, 41.78361], '3184935', 'Lezhë (PPLA)'),
    'al-tirane':      ([19.81866, 41.32744], '3183875', 'Tirana (PPLC)'),
    'al-vlore':       ([19.48379, 40.46960], '3183719', 'Vlorë (PPLA)'),
}

# GE pin updates (unstack Kardenakhi/Tsarapi/Akhoebi/Akhasheni & Teliani/Tsinandali; fix Tvishi)
GE_PINS = {
    'ge-kardenakhi': (
        [45.8893, 41.67364],
        [45.8693, 41.65364, 45.9093, 41.69364],
        'Point at Kardenakhi village (GeoNames 614133), which the specification names as the micro-zone. The specification describes the area in words and cadastral references, not as a map, so there is no legal outline here.',
        {'url': 'https://www.geonames.org/614133', 'title': "K'ardenakhi (PPL)", 'publisher': 'GeoNames (CC BY 4.0)', 'accessed': '2027-01-02', 'tier': 'secondary'},
    ),
    'ge-akhoebi': (
        [45.881, 41.681],
        [45.861, 41.661, 45.901, 41.701],
        'Approximate marker pin in the Akhoebi vineyard plot (NW side of Kardenakhi toward Bakurtsikhe, per the product specification). The specification describes the area in words and cadastral references, not as a map, so there is no legal outline here.',
        None,
    ),
    'ge-tsarapi': (
        [45.897, 41.679],
        [45.877, 41.659, 45.917, 41.699],
        'Approximate marker pin in the Tsarapi vineyard plot (NE side of Kardenakhi micro-zone, per the product specification). The specification describes the area in words and cadastral references, not as a map, so there is no legal outline here.',
        None,
    ),
    'ge-teliani': (
        [45.51468, 41.92125],
        [45.49468, 41.90125, 45.53468, 41.94125],
        'Approximate marker pin in the Teliani micro-zone (Telavi Municipality, Kakheti, distinct from neighbouring Tsinandali). The specification describes the area in words and cadastral references, not as a map, so there is no legal outline here.',
        None,
    ),
    'ge-tvishi': (
        [42.7948, 42.51513],
        [42.7748, 42.49513, 42.8148, 42.53513],
        'Point at Tvishi village (GeoNames 611322, Tsageri Municipality), which the specification names as the micro-zone. The specification describes the area in words and cadastral references, not as a map, so there is no legal outline here.',
        {'url': 'https://www.geonames.org/611322', 'title': "T'vishi (PPL)", 'publisher': 'GeoNames (CC BY 4.0)', 'accessed': '2027-01-02', 'tier': 'secondary'},
    ),
}

# RS pin additions & unstack
RS_PINS = {
    'rs-oreovachko': {
        'boundary_file': None,
        'boundary_source_tier': 'approx',
        'approx': True,
        'resolution': 'approx',
        'centroid': [21.20778, 44.42694],
        'bbox': [21.14778, 44.36694, 21.26778, 44.48694],
        'sources': [
            {
                'url': 'https://www.wikidata.org/wiki/Q3104974',
                'title': 'Oreovica (Žabari municipality, Braničevo District, Serbia)',
                'publisher': 'Wikidata (CC0)',
                'accessed': '2027-01-02',
                'tier': 'secondary',
            }
        ],
        'boundary_note': 'Approximate marker pin at Oreovica (Žabari municipality, Braničevo District); a marker only, not an official delimited polygon boundary.',
    },
    'rs-vrbichko-vrbica': {
        'boundary_file': None,
        'boundary_source_tier': 'approx',
        'approx': True,
        'resolution': 'approx',
        'centroid': [20.5575, 44.2914],
        'bbox': [20.4975, 44.2314, 20.6175, 44.3514],
        'sources': [
            {
                'url': 'https://www.geonames.org/784191',
                'title': 'Vrbica (Aranđelovac municipality, Šumadija District, PPL)',
                'publisher': 'GeoNames (CC BY 4.0)',
                'accessed': '2027-01-02',
                'tier': 'secondary',
            }
        ],
        'boundary_note': 'Approximate marker pin at Vrbica (Aranđelovac municipality, Šumadija District, GeoNames 784191); a marker only, not an official delimited polygon boundary.',
    },
}


def fix_rs_str(s: str) -> str:
    s = s.replace(OLD_RS_URL, NEW_RS_URL)
    s = s.replace(OLD_RS_TITLE, NEW_RS_TITLE)
    s = s.replace('Prilog 2, Sl. glasnik RS 45/2015 & 18/2024', 'Član 3 & Prilog, Sl. glasnik RS 45/2015 & 18/2024')
    s = s.replace('Prilog 2 (Sl. glasnik RS 45/2015 & 18/2024)', 'Član 3 & Prilog (Sl. glasnik RS 45/2015 & 18/2024)')
    s = s.replace('Prilog 2', 'Član 3 & Prilog')
    return s


def fix_rs_obj(obj):
    if isinstance(obj, str):
        return fix_rs_str(obj)
    if isinstance(obj, list):
        return [fix_rs_obj(x) for x in obj]
    if isinstance(obj, dict):
        is_rej = (obj.get('url') == OLD_RS_URL)
        out = {}
        for k, v in obj.items():
            if is_rej and k == 'publisher' and v == OLD_RS_PUB:
                out[k] = NEW_RS_PUB
            else:
                out[k] = fix_rs_obj(v)
        return out
    return obj


def save_json(path: Path, data, indent=2):
    path.write_text(json.dumps(data, ensure_ascii=False, indent=indent) + '\n', encoding='utf-8')


def run():
    updated_pins = {}  # rid -> (xy, bbox, bsrc)

    # 1. GE region fixes
    # 1a. ge-kardenakhi sugar + pin + photo_note
    p_kar = REG_DIR / 'ge-kardenakhi.json'
    r_kar = json.loads(p_kar.read_text('utf-8'))
    for t in r_kar.get('styles', {}).get('types', []):
        if t.get('sweetness') == 'fortified':
            t['sugar'] = '100 (± 5) g/l'
    # Add Sakpatenti catalog source note if not present
    kar_srcs = r_kar.get('styles', {}).get('sources', [])
    if not any('katalog_Jafdl12.pdf' in s.get('url', '') for s in kar_srcs):
        kar_srcs.append({
            'url': 'https://www.sakpatenti.gov.ge/media/publication_pdf/katalog_Jafdl12.pdf',
            'title': 'Appellations of Origin of Georgian Wine (Kardenakhi: 100 g/dm³ sugar)',
            'publisher': 'National Intellectual Property Center of Georgia (Sakpatenti)',
            'accessed': '2027-01-02',
            'tier': 'official',
        })
    r_kar['location'].pop('photo_note', None)
    save_json(p_kar, r_kar)

    # 1b. ge-tvishi remove bogus copy-pasted fortified style
    p_tvi = REG_DIR / 'ge-tvishi.json'
    r_tvi = json.loads(p_tvi.read_text('utf-8'))
    r_tvi['styles']['types'] = [
        t for t in r_tvi['styles'].get('types', []) if t.get('sweetness') != 'fortified'
    ]
    r_tvi['styles'].pop('fortified', None)
    save_json(p_tvi, r_tvi)

    # 1c. ge-tsarapi remove stale photo_note
    p_tsa = REG_DIR / 'ge-tsarapi.json'
    r_tsa = json.loads(p_tsa.read_text('utf-8'))
    r_tsa['location'].pop('photo_note', None)
    save_json(p_tsa, r_tsa)

    # 1d. GE pin coordinates
    for rid, (xy, bbox, bnote, gn_src) in GE_PINS.items():
        rp = REG_DIR / f'{rid}.json'
        r = json.loads(rp.read_text('utf-8'))
        loc = r['location']
        loc['centroid'] = xy
        loc['bbox'] = bbox
        loc['boundary_note'] = bnote
        if gn_src is not None:
            srcs = [s for s in loc.get('sources', []) if 'geonames.org' not in s.get('url', '')]
            srcs.append(gn_src)
            loc['sources'] = srcs
        save_json(rp, r)
        updated_pins[rid] = (xy, bbox, 'approx')

    # 2. AL 11 centroid fixes
    for rid, (xy, gn_id, gn_title) in AL_PINS.items():
        rp = REG_DIR / f'{rid}.json'
        r = json.loads(rp.read_text('utf-8'))
        loc = r['location']
        bbox = [round(xy[0] - 0.06, 5), round(xy[1] - 0.06, 5), round(xy[0] + 0.06, 5), round(xy[1] + 0.06, 5)]
        loc['centroid'] = xy
        loc['bbox'] = bbox
        loc['sources'] = [{
            'url': f'https://www.geonames.org/{gn_id}',
            'title': gn_title,
            'publisher': 'GeoNames (CC BY 4.0)',
            'accessed': '2027-01-02',
            'tier': 'secondary',
        }]
        loc['boundary_note'] = f'Point at the GeoNames feature the area is named after ({gn_title}); position approximate, no defined boundary in the data.'
        save_json(rp, r)
        updated_pins[rid] = (xy, bbox, 'approx')

    # 3. RS region files: rulebook/PRILOG citation + 3 pin fixes
    rs_reg_fixed = 0
    for p_str in sorted(glob.glob(str(REG_DIR / 'rs-*.json'))):
        rp = Path(p_str)
        rid = rp.stem
        raw = rp.read_text('utf-8')
        r = json.loads(raw)
        changed = False
        if OLD_RS_URL in raw or 'Prilog 2' in raw:
            r = fix_rs_obj(r)
            changed = True
        if rid in RS_PINS:
            r['location'] = RS_PINS[rid]
            updated_pins[rid] = (RS_PINS[rid]['centroid'], RS_PINS[rid]['bbox'], 'approx')
            changed = True
        if rid == 'rs-telecka':
            xy = [19.3833, 45.8]
            bbox = [19.3833, 45.8, 19.3833, 45.8]
            r['location']['centroid'] = xy
            r['location']['bbox'] = bbox
            r['location']['boundary_note'] = (
                'Approximate marker pin at Telečka on the Telečka loess plateau, Vojvodina; '
                'a marker only, not an official delimited polygon boundary. No official vector boundary polygon is published in the loaded Serbian rulebooks.'
            )
            updated_pins[rid] = (xy, bbox, 'approx')
            changed = True
        if changed:
            save_json(rp, r)
            rs_reg_fixed += 1

    # 4. data/countries.json: PL status + RS Prilog/URL citation
    countries = json.loads(COUNTRIES_PATH.read_text('utf-8'))
    for c in countries:
        iso = c.get('iso2')
        if iso == 'PL':
            c['region_register']['status'] = 'official_loaded'
            c['region_register']['note'] = (
                '3 wine geographical indications applied in EU eAmbrosia (2026): '
                'Dolina Dolnej Odry (PGI-PL-03491), Kazimierz Dolny (PDO-PL-03502), '
                'and Libiąż (PDO-PL-03523); none yet registered.'
            )
        elif iso == 'RS':
            c['region_register']['registers'] = [
                fix_rs_str(x) for x in c['region_register']['registers']
            ]
            c['region_register']['note'] = fix_rs_str(c['region_register']['note'])
    save_json(COUNTRIES_PATH, countries)

    # Also replace the erroneous old RS register string in data/web/countries.json so sync_web_group_a's drift gate passes
    wc_path = WEB_DIR / 'countries.json'
    if wc_path.exists():
        wc = json.loads(wc_path.read_text('utf-8'))
        for c in wc:
            if c.get('iso') == 'RS' and c.get('register'):
                c['register']['registers'] = [fix_rs_str(x) for x in c['register'].get('registers') or []]
        wc_path.write_text(json.dumps(wc, ensure_ascii=False, separators=(',', ':')), encoding='utf-8')

    # 5. Surgical sync of data/web/regions.json for all updated pins
    wr_path = WEB_DIR / 'regions.json'
    web_regs = json.loads(wr_path.read_text('utf-8'))
    synced = 0
    for row in web_regs:
        rid = row.get('id')
        if rid in updated_pins:
            xy, bbox, bsrc = updated_pins[rid]
            row['xy'] = xy
            row['bbox'] = bbox
            row['bsrc'] = bsrc
            synced += 1
    wr_path.write_text(json.dumps(web_regs, ensure_ascii=False, separators=(',', ':')), encoding='utf-8')

    print(f'group_d_3: GE pins={len(GE_PINS)}, AL pins={len(AL_PINS)}, RS regions={rs_reg_fixed}, web pins synced={synced}')


if __name__ == '__main__':
    run()
