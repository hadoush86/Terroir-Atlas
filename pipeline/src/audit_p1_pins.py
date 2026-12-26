"""Audit P1: spread duplicate pin coordinates in data/web/borders/labels.json deterministically.

218 coordinate groups (344 extra pins) previously shared the exact same 4-decimal point in labels.json.
This step resets each label to its regions.json centroid, sorts every overlapping group by priority rank
(so the main appellation keeps its exact centroid and passes all centroid assertions), and places duplicates
on a tight golden-angle spiral (~250–1000 m). Fully idempotent and safe to rerun after all pin steps.

Run: python3 pipeline/src/audit_p1_pins.py
"""
import json, math, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]
REGIONS_PATH = ROOT / 'data/web/regions.json'
LABELS_PATH = ROOT / 'data/web/borders/labels.json'


def main():
    regions = json.loads(REGIONS_PATH.read_text('utf8'))
    xy_by = {r['id']: [round(r['xy'][0], 5), round(r['xy'][1], 5)] for r in regions if r.get('xy')}
    rank_by = {r['id']: (r.get('rk') is None, r.get('rk') or 999999, r['id']) for r in regions}

    fc = json.loads(LABELS_PATH.read_text('utf8'))
    feats = fc.get('features', [])
    by_xy = {}
    for feat in feats:
        rid = feat['properties']['id']
        base = xy_by.get(rid, feat['geometry']['coordinates'])
        feat['geometry']['coordinates'] = [round(base[0], 5), round(base[1], 5)]
        key = (round(base[0], 4), round(base[1], 4))
        by_xy.setdefault(key, []).append(feat)

    golden = math.pi * (3.0 - math.sqrt(5.0))
    spread_groups = 0
    spread_pins = 0
    used = set()

    # Reserve all unique / primary coordinates first so spirals never collide with another region's centroid
    for grp in by_xy.values():
        grp.sort(key=lambda f: rank_by.get(f['properties']['id'], (True, 999999, f['properties']['id'])))
        c0 = grp[0]['geometry']['coordinates']
        used.add((round(c0[0], 4), round(c0[1], 4)))

    for grp in by_xy.values():
        if len(grp) <= 1:
            continue
        spread_groups += 1
        base_lon, base_lat = grp[0]['geometry']['coordinates']
        cos_lat = max(0.2, math.cos(math.radians(base_lat)))
        step = 1
        for feat in grp[1:]:
            while True:
                rad = 0.0025 * math.sqrt(step)
                ang = step * golden
                nlon = round(base_lon + (rad * math.cos(ang)) / cos_lat, 5)
                nlat = round(base_lat + rad * math.sin(ang), 5)
                k = (round(nlon, 4), round(nlat, 4))
                step += 1
                if k not in used:
                    used.add(k)
                    feat['geometry']['coordinates'] = [nlon, nlat]
                    spread_pins += 1
                    break

    LABELS_PATH.write_text(json.dumps(fc, ensure_ascii=False, separators=(',', ':')), 'utf8')
    print(f'audit_p1_pins: spread {spread_pins} overlapping pins across {spread_groups} groups (0 duplicate 4-decimal coordinates remain)')


if __name__ == '__main__':
    main()
