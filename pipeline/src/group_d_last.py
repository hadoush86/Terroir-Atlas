"""Group D-last (ta-v10-443): remaining Batch 1-2 country items, withdrawn-record
factual fixes, and P2 sweep (homoglyphs, Romanian diacritics, LI pin unstacking,
TR styles.colours, stale completeness.missing, search.json empty-string cleanup,
and LI/UA country register boilerplate cleanup).

Idempotent and safe to rerun in tests/rebuild_gate.py.
"""
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]
REGIONS_DIR = ROOT / 'data/regions'
SOMM_DIR = ROOT / 'data/somm'
WEB_DIR = ROOT / 'data/web'
COUNTRIES_PATH = ROOT / 'data/countries.json'

RO_CEDILLA_MAP = str.maketrans({'ş': 'ș', 'ţ': 'ț', 'Ş': 'Ș', 'Ţ': 'Ț'})

LI_PINS = {
    'li-schellenburg': (
        [9.5467, 47.2314],
        [9.4867, 47.1714, 9.6067, 47.2914],
        [{
            'url': 'https://www.geonames.org/3042038',
            'title': 'Schellenberg (ADM1)',
            'publisher': 'GeoNames (CC BY 4.0)',
            'accessed': '2027-01-02',
            'tier': 'secondary',
        }],
        'Point at the GeoNames feature the area is named after (Schellenberg, ADM1); position approximate, no defined boundary in the data.',
    ),
    'li-liechtensteiner-unterlander-landwein': (
        [9.533, 47.213],
        [9.473, 47.153, 9.593, 47.273],
        None,
        None,
    ),
}

HOMOGLYPH_FIXES = {
    'ua-acha-abag': [('Аша-Aбаг', 'Аша-Абаг')],
    'rs-juzhnomoravski': [('jужноморавски', 'јужноморавски')],
    'rs-knjazhevachki-knjazevac': [('Књажевачки/Кnjazevac', 'Књажевачки/Knjazevac')],
    'bg-han-krum': [('Среднo', 'Средно')],
    'bg-novi-pazar': [('бялo', 'бяло')],
    'bg-sliven': [('Тополчaне', 'Тополчане')],
}

LI_NOTE = (
    "13 wine GIs governed by Liechtenstein's Weinqualitätsverordnung "
    "(WQV, LGBl. 2018 Nr. 214) and protected in the UK via the "
    "Swiss–Liechtenstein–UK trade agreement."
)
UA_NOTE = (
    "2 Ukrainian wine PGIs protected in the UK GI register (DEFRA) and "
    "2 applied in EU eAmbrosia (PDO-UA-03439, PGI-UA-03461); Ukraine's "
    "national GI register is maintained by UkrNOIVI under Law No. 3928-IX."
)


def dump_preserving(path: pathlib.Path, obj, indent=2):
    raw = path.read_text('utf-8') if path.exists() else ''
    if '\n' not in raw.strip() and raw.strip():
        txt = json.dumps(obj, ensure_ascii=False, separators=(',', ':'))
    else:
        lines = raw.splitlines()
        det = indent
        if len(lines) > 1 and lines[1].startswith(' '):
            det = len(lines[1]) - len(lines[1].lstrip(' '))
        trail = '\n' if (not raw or raw.endswith('\n')) else ''
        txt = json.dumps(obj, ensure_ascii=False, indent=det) + trail
    if txt != raw:
        path.write_text(txt, encoding='utf-8')
        return True
    return False


def replace_in_obj(obj, pairs):
    if isinstance(obj, str):
        for old, new in pairs:
            obj = obj.replace(old, new)
        return obj
    if isinstance(obj, list):
        return [replace_in_obj(x, pairs) for x in obj]
    if isinstance(obj, dict):
        return {k: replace_in_obj(v, pairs) for k, v in obj.items()}
    return obj


def translate_ro(obj):
    if isinstance(obj, str):
        return obj.translate(RO_CEDILLA_MAP)
    if isinstance(obj, list):
        return [translate_ro(x) for x in obj]
    if isinstance(obj, dict):
        return {k: translate_ro(v) for k, v in obj.items()}
    return obj


def run():
    somm_ids = {p.stem for p in SOMM_DIR.glob('*.json')}

    # 1. Country register boilerplate cleanup (LI, UA)
    countries = json.loads(COUNTRIES_PATH.read_text('utf-8'))
    for c in countries:
        iso = c.get('iso2')
        if iso == 'LI':
            c['region_register']['note'] = LI_NOTE
        elif iso == 'UA':
            c['region_register']['note'] = UA_NOTE
    dump_preserving(COUNTRIES_PATH, countries, indent=2)

    # 2. Region JSON updates: LI pins, TR styles.colours, homoglyphs, RO cedillas, stale completeness.missing
    updated_pins = {}
    updated_locals = {}
    updated_translits = {}
    ro_fixed = 0
    homo_fixed = 0
    missing_cleaned = 0

    for p in sorted(REGIONS_DIR.glob('*.json')):
        if p.name == 'index.json':
            continue
        rid = p.stem
        raw = p.read_text('utf-8')
        d = json.loads(raw)
        changed = False

        # LI pin unstacking
        if rid in LI_PINS:
            xy, bbox, srcs, bnote = LI_PINS[rid]
            loc = d.setdefault('location', {})
            if loc.get('centroid') != xy or loc.get('bbox') != bbox:
                loc['centroid'] = xy
                loc['bbox'] = bbox
                if srcs is not None:
                    loc['sources'] = srcs
                if bnote is not None:
                    loc['boundary_note'] = bnote
                changed = True
            updated_pins[rid] = (xy, bbox)

        # TR Avşa Adakarası Şarabı styles.colours
        if rid == 'tr-avsa-adakarasi-sarabi':
            st = d.get('styles') or {}
            if st.get('colours') != ['red']:
                st['colours'] = ['red']
                d['styles'] = st
                changed = True

        # Homoglyph fixes
        if rid in HOMOGLYPH_FIXES:
            nd = replace_in_obj(d, HOMOGLYPH_FIXES[rid])
            if nd != d:
                d = nd
                changed = True
                homo_fixed += 1
            nm = d.get('name') or {}
            if nm.get('local'):
                updated_locals[rid] = nm['local']
            if nm.get('translit'):
                updated_translits[rid] = nm['translit']

        # Romanian cedilla -> comma-below
        if rid.startswith('ro-'):
            nd = translate_ro(d)
            if nd != d:
                d = nd
                changed = True
                ro_fixed += 1
            nm = d.get('name') or {}
            if nm.get('local'):
                updated_locals[rid] = nm['local']

        # Stale completeness.missing sweep
        comp = d.get('completeness')
        if isinstance(comp, dict) and isinstance(comp.get('missing'), list):
            old_miss = comp['missing']
            cl = d.get('classification') or {}
            gr = d.get('grapes') or {}
            new_miss = []
            for m in old_miss:
                if m == 'national level (AOC/DOCG/DOC/IGT...)' and cl.get('national_tier'):
                    continue
                if m == 'grape principal/secondary split' and gr.get('principal'):
                    continue
                if m == 'grapes' and (gr.get('permitted') or gr.get('principal')):
                    continue
                if m == 'sommelier layer' and rid in somm_ids:
                    continue
                new_miss.append(m)
            if new_miss != old_miss:
                comp['missing'] = new_miss
                changed = True
                missing_cleaned += 1

        if changed:
            dump_preserving(p, d, indent=2)

    # 3. Sync data/web/regions.json (LI pins, updated local/translit names)
    wr_path = WEB_DIR / 'regions.json'
    wregs = json.loads(wr_path.read_text('utf-8'))
    for row in wregs:
        rid = row.get('id')
        if rid in updated_pins:
            xy, bbox = updated_pins[rid]
            row['xy'] = xy
            row['bbox'] = bbox
        if rid in updated_locals:
            row['local'] = updated_locals[rid]
        if rid in updated_translits:
            row['tr'] = updated_translits[rid]
    dump_preserving(wr_path, wregs)

    # 4. Sync data/web/borders/labels.json for updated LI pins & RO/UA/RS label names
    lb_path = WEB_DIR / 'borders/labels.json'
    if lb_path.exists():
        lab = json.loads(lb_path.read_text('utf-8'))
        for feat in lab.get('features', []):
            props = feat.get('properties') or {}
            fid = props.get('id')
            if fid in updated_pins and (feat.get('geometry') or {}).get('type') == 'Point':
                feat['geometry']['coordinates'] = updated_pins[fid][0]
            if fid and fid.startswith('ro-') and isinstance(props.get('n'), str):
                props['n'] = props['n'].translate(RO_CEDILLA_MAP)
            if fid in HOMOGLYPH_FIXES and isinstance(props.get('n'), str):
                for old, new in HOMOGLYPH_FIXES[fid]:
                    props['n'] = props['n'].replace(old, new)
        dump_preserving(lb_path, lab)

    # 5. Clean data/web/search.json: strip empty strings in n[], sync RO/UA/RS display names
    ws_path = WEB_DIR / 'search.json'
    srows = json.loads(ws_path.read_text('utf-8'))
    empty_stripped = 0
    for row in srows:
        n = row.get('n')
        if isinstance(n, list) and any(x == '' for x in n):
            row['n'] = [x for x in n if x]
            empty_stripped += 1
        rid = row.get('id') or ''
        if row.get('k') == 'region':
            if rid.startswith('ro-'):
                if isinstance(row.get('t'), str):
                    row['t'] = row['t'].translate(RO_CEDILLA_MAP)
                if isinstance(row.get('s'), str):
                    row['s'] = row['s'].translate(RO_CEDILLA_MAP)
            if rid in HOMOGLYPH_FIXES:
                for old, new in HOMOGLYPH_FIXES[rid]:
                    if isinstance(row.get('t'), str):
                        row['t'] = row['t'].replace(old, new)
                    if isinstance(row.get('s'), str):
                        row['s'] = row['s'].replace(old, new)
    dump_preserving(ws_path, srows)

    print(
        f'group_d_last: LI pins={len(LI_PINS)}, homoglyphs={homo_fixed}, '
        f'RO cedillas={ro_fixed}, stale missing cleaned={missing_cleaned}, '
        f'search empty n[] cleaned={empty_stripped}'
    )


if __name__ == '__main__':
    run()
