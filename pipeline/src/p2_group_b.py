"""Programme 2 Group B (ta-v10-448): US AVA hierarchy & data hygiene (TTB / 27 CFR part 9).

B1. Restore us-augusta to standalone (parent: null) and remove from us-ozark-mountain.children.
B2. Set us-comptche parent: null (excluded from North Coast per 27 CFR § 9.292) and restore register_id.
B3. Break all 5 mutual parent/child cycles and record TTB partial overlaps (*) in classification.partial_overlaps.
B4. Parent the 7 US orphan AVAs per TTB and complete their parents' children[].
B5. Complete incomplete US children[] (us-monterey, us-yakima-valley, us-sonoma-coast, us-northern-sonoma,
    us-russian-river-valley, us-north-coast, us-umpqua-valley, etc.) and deduplicate us-sierra-foothills.
B6. Strip leading spaces / normalize state codes in classification.us_states; fix Pinot Noir / Pinot Gris
    casing on us-willamette-valley; remove all partial overlaps from children[] and parent.

Held items (6 Jan 2027): Mendocino Ridge rename and Conneaut Creek creation are NOT touched.
Safe to run again: idempotent.
"""
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]
REG_DIR = ROOT / 'data' / 'regions'
WEB_REG_PATH = ROOT / 'data' / 'web' / 'regions.json'

# All 23 TTB partial-overlap (*) pairs from TTB Established American Viticultural Areas table.
# Partial overlaps are never parent/child relations; they are recorded symmetrically in
# classification.partial_overlaps and removed from parent, children[], and also_within.
PARTIAL_OVERLAPS = [
    ('us-alexander-valley', 'us-pine-mountain-cloverdale-peak'),   # cycle 1
    ('us-alexander-valley', 'us-russian-river-valley'),            # cycle 2
    ('us-anderson-valley', 'us-mendocino-ridge'),                  # cycle 3
    ('us-dry-creek-valley', 'us-rockpile'),                        # cycle 4
    ('us-northern-sonoma', 'us-sonoma-coast'),                     # cycle 5
    ('us-bennett-valley', 'us-sonoma-coast'),
    ('us-bennett-valley', 'us-sonoma-mountain'),
    ('us-chalk-hill', 'us-sonoma-coast'),
    ('us-el-dorado', 'us-sierra-foothills'),
    ('us-los-carneros', 'us-napa-valley'),
    ('us-los-carneros', 'us-sonoma-coast'),
    ('us-los-carneros', 'us-sonoma-valley'),
    ('us-mendocino', 'us-mendocino-ridge'),
    ('us-north-coast', 'us-suisun-valley'),
    ('us-northern-sonoma', 'us-pine-mountain-cloverdale-peak'),
    ('us-northern-sonoma', 'us-rockpile'),
    ('us-petaluma-gap', 'us-sonoma-coast'),
    ('us-russian-river-valley', 'us-sonoma-coast'),
    ('us-san-francisco-bay', 'us-central-coast'),
    ('us-solano-county-green-valley', 'us-wild-horse-valley'),
    ('us-sonoma-coast', 'us-sonoma-valley'),
    ('us-swan-creek', 'us-yadkin-valley'),
    ('us-wild-horse-valley', 'us-napa-valley'),
]

# Explicit parent overrides per TTB table (B1, B2, B3/B6 partial-overlap parents, B4 orphans).
PARENT_OVERRIDES = {
    # B1: Augusta standalone (27 CFR § 9.22; not inside Ozark Mountain 27 CFR § 9.108)
    'us-augusta': None,
    # B2: Comptche excluded from North Coast (27 CFR § 9.292)
    'us-comptche': None,
    # B3/B6: AVAs whose previous parent was a partial overlap (*) in TTB
    'us-mendocino-ridge': 'us-north-coast',
    'us-los-carneros': 'us-north-coast',
    'us-wild-horse-valley': 'us-north-coast',
    'us-el-dorado': None,
    'us-suisun-valley': None,
    'us-san-francisco-bay': None,
    'us-swan-creek': None,
    # B4: 7 US orphans parented per TTB table
    'us-gabilan-mountains': 'us-central-coast',
    'us-west-sonoma-coast': 'us-sonoma-coast',
    'us-contra-costa': 'us-san-francisco-bay',
    'us-long-valley-lake-county': 'us-north-coast',
    'us-beverly-washington': 'us-columbia-valley',
    'us-crystal-springs-of-napa-valley': 'us-napa-valley',
    'us-lake-wisconsin': 'us-upper-mississippi-river-valley',
}

# Additional wholly-containing ancestors for multi-tier newly parented AVAs (B4)
ALSO_WITHIN_ADD = {
    'us-west-sonoma-coast': ['us-north-coast'],
    'us-contra-costa': ['us-central-coast'],
    'us-crystal-springs-of-napa-valley': ['us-north-coast'],
}

STATE_NORM = {
    'Washington': 'WA',
    'Tennessee': 'TN',
}


def load_json(path: pathlib.Path):
    return json.loads(path.read_text('utf8'))


def save_json(path: pathlib.Path, data, compact: bool = False):
    if path.exists():
        try:
            if json.loads(path.read_text('utf8')) == data:
                return False
        except Exception:
            pass
    if compact:
        text = json.dumps(data, ensure_ascii=False, separators=(',', ':'))
    else:
        text = json.dumps(data, ensure_ascii=False, indent=1)
    path.write_text(text, 'utf8')
    return True


def main():
    us_paths = sorted(REG_DIR.glob('us-*.json'))
    regs = {p.stem: load_json(p) for p in us_paths}

    # Build symmetric partial-overlap lookup
    po_map = {rid: set() for rid in regs}
    for a, b in PARTIAL_OVERLAPS:
        if a in po_map and b in po_map:
            po_map[a].add(b)
            po_map[b].add(a)

    # B1, B2, B3/B6 parent overrides, B4 orphans
    for rid, new_parent in PARENT_OVERRIDES.items():
        if rid in regs:
            regs[rid]['parent'] = new_parent

    # B2: restore us-comptche register_id
    if 'us-comptche' in regs:
        regs['us-comptche']['classification']['register_id'] = '27 CFR § 9.292'

    # B1: remove us-augusta from us-ozark-mountain.children; B2: remove us-comptche from us-north-coast.children
    for parent_id, drop_id in [('us-ozark-mountain', 'us-augusta'), ('us-north-coast', 'us-comptche')]:
        if parent_id in regs:
            regs[parent_id]['children'] = [c for c in regs[parent_id].get('children', []) if c != drop_id]

    # B4: add multi-tier also_within
    for rid, extras in ALSO_WITHIN_ADD.items():
        if rid in regs:
            cl = regs[rid]['classification']
            aw = list(cl.get('also_within') or [])
            for e in extras:
                if e not in aw:
                    aw.append(e)
            cl['also_within'] = aw

    # B3 & B6: strip partial overlaps from children[] and also_within, record in partial_overlaps
    for rid, d in regs.items():
        po = po_map[rid]
        cl = d['classification']
        # Remove partial overlaps from children[]
        d['children'] = [c for c in d.get('children', []) if c not in po and c != rid]
        # Clean also_within: remove partial overlaps, self, and direct parent
        if 'also_within' in cl:
            aw = sorted({x for x in (cl['also_within'] or []) if x not in po and x != rid and x != d.get('parent')})
            if aw:
                cl['also_within'] = aw
            else:
                cl.pop('also_within', None)
        # Record symmetric partial_overlaps
        if po:
            cl['partial_overlaps'] = sorted(po)
        else:
            cl.pop('partial_overlaps', None)

    # B5: complete children[] for every wholly-containing ancestor (parent + also_within)
    for rid, d in regs.items():
        ancs = []
        if d.get('parent'):
            ancs.append(d['parent'])
        for aw in d['classification'].get('also_within') or []:
            if aw not in ancs:
                ancs.append(aw)
        for anc in ancs:
            if anc in regs and rid not in po_map[anc] and anc != rid:
                kids = regs[anc].setdefault('children', [])
                if rid not in kids:
                    kids.append(rid)

    # B5 & B6: deduplicate & sort all US children[], normalize us_states, fix Willamette casing
    for rid, d in regs.items():
        d['children'] = sorted(set(d.get('children') or []))
        cl = d['classification']
        if 'us_states' in cl and isinstance(cl['us_states'], list):
            cl['us_states'] = [STATE_NORM.get(s.strip(), s.strip()) for s in cl['us_states']]

    if 'us-willamette-valley' in regs:
        wv = regs['us-willamette-valley']
        hist = wv.get('history') or {}
        if isinstance(hist.get('text'), str):
            hist['text'] = hist['text'].replace('Pinot noir', 'Pinot Noir').replace('Pinot gris', 'Pinot Gris')
        for m in hist.get('milestones') or []:
            if isinstance(m.get('event'), str):
                m['event'] = m['event'].replace('Pinot noir', 'Pinot Noir').replace('Pinot gris', 'Pinot Gris')

    # Save modified US region files
    changed_regs = 0
    for rid, d in sorted(regs.items()):
        if save_json(REG_DIR / f'{rid}.json', d):
            changed_regs += 1

    # Sync parent and kids into data/web/regions.json
    web_regs = load_json(WEB_REG_PATH)
    web_changed = 0
    for entry in web_regs:
        rid = entry['id']
        if rid in regs:
            new_p = regs[rid].get('parent')
            new_k = regs[rid].get('children') or []
            if entry.get('parent') != new_p or entry.get('kids') != new_k:
                entry['parent'] = new_p
                entry['kids'] = new_k
                web_changed += 1
    if web_changed:
        save_json(WEB_REG_PATH, web_regs, compact=True)

    print(f'p2_group_b: updated {changed_regs} US region files, synced {web_changed} web/regions.json rows')


if __name__ == '__main__':
    main()
