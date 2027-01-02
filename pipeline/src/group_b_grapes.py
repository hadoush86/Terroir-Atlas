#!/usr/bin/env python3
"""Group B (ta-v10-435): B1 main-grape (principal) population + B2 variety-resolution scrub + full grape graph sync.

Idempotent SAFE step registered in tests/rebuild_gate.py.
- B2 scrubs:
  * malvasia-22968 (55 regions: IT, CZ, PT, MT) -> removed from permitted/principal/spec_names; generic Malvasia to unresolved (X2).
  * muscat-noir VIVC 42189 (19 regions: 15 HR, 2 BE, 2 GB) -> removed from permitted/principal/spec_names; bare Muscat / HR Muškat crveni to unresolved (X2).
  * muscat-a-petits-grains-roses VIVC 8186 on 20 IT regions (Italian Moscato Rosa is VIVC 8057, not 8186; FR Alsace/Bouches-du-Rhône untouched).
  * Canaiolo Bianco -> vernaccia-di-san-gimignano on 11 IT IGPs (official SDs do not list Vernaccia di San Gimignano) -> removed; Canaiolo Bianco to unresolved (X2).
  * Greco Bianco collapsed into trebbiano-toscano on 15 IT IGPs (official SDs list BOTH Trebbiano Toscano and Greco Bianco) -> keep trebbiano-toscano with spec_names 'Trebbiano Toscano'; Greco Bianco to unresolved (X2).
  * fr-barsac: replace savagnin-blanc with sauvignon-blanc in principal/spec_names and data/somm/fr-barsac.json (PDO-FR-A0186 / 25 Mar 2026 CDC).
  * 5 Touraine DGCs: remove dangling arbois-blanc ('Orbois') from spec_names.
  * Preserves the 4 confirmed-correct links: Spergola, Verdello, Nerello Cappuccio, Sanforte.
- B1 principal population:
  * Applies verified official principal lists from pipeline/config/group_b_principals.json (316 regions across GR 50, SK 1, SI 3, HR 3, RO 6 + missing RO permitted grapes, GE 33, FR 220 non-Burgundy curated).
  * Removes false "The single document leaves its list of main grapes empty, so no variety is singled out as a main grape." notes where principal data lands.
- Full grape graph sync across data/grapes/*.json, data/grapes/index.json, data/web/grapes.json, data/web/families.json, data/web/facets.json, data/web/search.json.
"""
import json
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parents[2]
REG_DIR = ROOT / 'data' / 'regions'
SOMM_DIR = ROOT / 'data' / 'somm'
GRAPE_DIR = ROOT / 'data' / 'grapes'
WEB_DIR = ROOT / 'data' / 'web'
CFG_PATH = ROOT / 'pipeline' / 'config' / 'group_b_principals.json'

SKIN = {'blanc': 'white', 'noir': 'black', 'rouge': 'black', 'rose': 'grey/pink', 'gris': 'grey/pink'}

EMPTY_NOTE_RE = re.compile(
    r'\s*The single document leaves its list of main grapes empty, so no variety is singled out as a main grape\.',
    re.I,
)
NOT_READ_RE = re.compile(
    r'\s*Which of them are the main grapes, and any blending rules, are not read from the specification yet\.',
    re.I,
)


def dump_preserving(path: pathlib.Path, obj, raw: str):
    ind = 1 if raw.startswith('{\n "') else 2 if raw.startswith('{\n  "') else None
    end = '\n' if raw.endswith('\n') else ''
    if ind is None:
        out = json.dumps(obj, ensure_ascii=False, separators=(',', ':')) + end
    else:
        out = json.dumps(obj, ensure_ascii=False, indent=ind) + end
    if out != raw:
        path.write_text(out, 'utf-8')
        return True
    return False


def add_unresolved(g: dict, name: str):
    u = g.setdefault('unresolved', [])
    if name not in u:
        u.append(name)


def scrub_grape(g: dict, gid: str):
    changed = False
    for key in ('permitted', 'principal'):
        lst = g.get(key)
        if isinstance(lst, list) and gid in lst:
            g[key] = [x for x in lst if x != gid]
            changed = True
    sn = g.get('spec_names')
    if isinstance(sn, dict) and gid in sn:
        del sn[gid]
        changed = True
    return changed


def main():
    b1_cfg = json.loads(CFG_PATH.read_text('utf-8'))
    touched_regions = set()
    touched_grapes = set()

    # Pass 1: B2 scrubs + B1 principal population across all data/regions/*.json
    for p in sorted(REG_DIR.glob('*.json')):
        if p.name == 'index.json':
            continue
        rid = p.stem
        raw = p.read_text('utf-8')
        d = json.loads(raw)
        g = d.get('grapes')
        if not isinstance(g, dict):
            continue
        cc = d.get('country_code') or rid.split('-')[0].upper()
        before_perm = set(g.get('permitted') or [])
        changed = False

        # B2.1: malvasia-22968 (55 regions across IT, CZ, PT, MT)
        if (
            'malvasia-22968' in (g.get('permitted') or [])
            or 'malvasia-22968' in (g.get('principal') or [])
            or 'malvasia-22968' in (g.get('spec_names') or {})
        ):
            orig_sn = (g.get('spec_names') or {}).get('malvasia-22968') or 'Malvasia'
            if scrub_grape(g, 'malvasia-22968'):
                add_unresolved(g, orig_sn)
                touched_grapes.add('malvasia-22968')
                changed = True

        # B2.2: muscat-noir VIVC 42189 (15 HR, 2 BE, 2 GB)
        if (
            'muscat-noir' in (g.get('permitted') or [])
            or 'muscat-noir' in (g.get('principal') or [])
            or 'muscat-noir' in (g.get('spec_names') or {})
        ):
            orig_sn = 'Muškat crveni' if cc == 'HR' else ((g.get('spec_names') or {}).get('muscat-noir') or 'Muscat')
            if scrub_grape(g, 'muscat-noir'):
                add_unresolved(g, orig_sn)
                touched_grapes.add('muscat-noir')
                changed = True

        # B2.3: muscat-a-petits-grains-roses on IT regions ONLY (Italian Moscato Rosa is VIVC 8057, not 8186)
        if cc == 'IT' and (
            'muscat-a-petits-grains-roses' in (g.get('permitted') or [])
            or 'muscat-a-petits-grains-roses' in (g.get('principal') or [])
            or 'muscat-a-petits-grains-roses' in (g.get('spec_names') or {})
        ):
            orig_sn = (g.get('spec_names') or {}).get('muscat-a-petits-grains-roses') or 'Moscato Rosa'
            if scrub_grape(g, 'muscat-a-petits-grains-roses'):
                add_unresolved(g, orig_sn)
                touched_grapes.add('muscat-a-petits-grains-roses')
                changed = True

        # B2.4: Canaiolo Bianco -> vernaccia-di-san-gimignano (11 IT IGPs; verified official SDs do NOT list Vernaccia di San Gimignano)
        sn = g.get('spec_names') or {}
        if cc == 'IT' and 'canaiolo' in str(sn.get('vernaccia-di-san-gimignano') or '').lower():
            orig_sn = sn['vernaccia-di-san-gimignano']
            if scrub_grape(g, 'vernaccia-di-san-gimignano'):
                add_unresolved(g, orig_sn)
                touched_grapes.add('vernaccia-di-san-gimignano')
                changed = True

        # B2.5: Greco Bianco collapsed into trebbiano-toscano (15 IT IGPs; verified official SDs list BOTH Trebbiano Toscano and Greco Bianco)
        if cc == 'IT' and 'greco' in str(sn.get('trebbiano-toscano') or '').lower():
            orig_sn = sn['trebbiano-toscano']
            sn['trebbiano-toscano'] = 'Trebbiano Toscano'
            add_unresolved(g, orig_sn)
            changed = True

        # B2.6: fr-barsac savagnin-blanc -> sauvignon-blanc (per PDO-FR-A0186 / 25 Mar 2026 CDC)
        if rid == 'fr-barsac':
            prin = g.get('principal') or []
            if 'savagnin-blanc' in prin:
                new_prin = []
                for x in prin:
                    y = 'sauvignon-blanc' if x == 'savagnin-blanc' else x
                    if y not in new_prin:
                        new_prin.append(y)
                g['principal'] = new_prin
                changed = True
            if 'savagnin-blanc' in (g.get('permitted') or []):
                g['permitted'] = [x for x in g['permitted'] if x != 'savagnin-blanc']
                touched_grapes.add('savagnin-blanc')
                changed = True
            if isinstance(g.get('spec_names'), dict) and 'savagnin-blanc' in g['spec_names']:
                del g['spec_names']['savagnin-blanc']
                changed = True
            if 'sauvignon-blanc' not in (g.get('permitted') or []):
                g['permitted'] = sorted({*(g.get('permitted') or []), 'sauvignon-blanc'})
                touched_grapes.add('sauvignon-blanc')
                changed = True

        # B2.7: Touraine DGCs dangling arbois-blanc in spec_names
        if rid.startswith('fr-touraine-') and isinstance(g.get('spec_names'), dict):
            perm_set = set(g.get('permitted') or [])
            if 'arbois-blanc' in g['spec_names'] and 'arbois-blanc' not in perm_set:
                del g['spec_names']['arbois-blanc']
                changed = True

        # B1: Main-grape (principal) population from verified official documents
        if rid in b1_cfg:
            entry = b1_cfg[rid]
            add_perm = entry.get('add_permitted') or []
            if add_perm:
                perm_cur = list(g.get('permitted') or [])
                for gid in add_perm:
                    if gid not in perm_cur:
                        perm_cur.append(gid)
                        touched_grapes.add(gid)
                g['permitted'] = sorted(perm_cur)
                changed = True
            add_sn = entry.get('add_spec_names') or {}
            if add_sn:
                sn_cur = g.setdefault('spec_names', {})
                for gid, nm in add_sn.items():
                    if gid not in sn_cur or (isinstance(sn_cur[gid], str) and sn_cur[gid].isupper()):
                        sn_cur[gid] = nm
                        changed = True
            for u in entry.get('unresolved') or []:
                add_unresolved(g, u)
                changed = True
            want_prin = entry.get('principal') or []
            if want_prin and g.get('principal') != want_prin:
                g['principal'] = want_prin
                changed = True
            # Remove false "leaves its list of main grapes empty" note now that principal data landed
            if g.get('principal') and isinstance(g.get('note'), str):
                n2 = EMPTY_NOTE_RE.sub('', g['note']).strip()
                n2 = NOT_READ_RE.sub('', n2).strip()
                if n2 != g['note']:
                    g['note'] = n2
                    changed = True

        after_perm = set(g.get('permitted') or [])
        if after_perm != before_perm:
            touched_regions.add(rid)
            touched_grapes |= (before_perm ^ after_perm)

        if changed:
            dump_preserving(p, d, raw)

    # Pass 2: Fix data/somm/fr-barsac.json (Savagnin blanc B -> Sauvignon B per PDO-FR-A0186 / 25 Mar 2026 CDC)
    barsac_somm = SOMM_DIR / 'fr-barsac.json'
    if barsac_somm.exists():
        raw_s = barsac_somm.read_text('utf-8')
        sd = json.loads(raw_s)
        s_changed = False
        for sh in sd.get('shares') or []:
            for gr in sh.get('grapes') or []:
                if gr.get('name') == 'Savagnin blanc B':
                    gr['name'] = 'Sauvignon B'
                    s_changed = True
            if isinstance(sh.get('src'), str) and 'Savagnin' in sh['src']:
                sh['src'] = '6. CÉPAGES PRINCIPAUX Semillon B Sauvignon B Sauvignon gris G Muscadelle B (25 Mar 2026 CDC)'
                s_changed = True
        if isinstance(sd.get('notes'), str) and 'Savagnin blanc B' in sd['notes']:
            sd['notes'] = 'Principal varieties per PDO-FR-A0186 / 25 March 2026 cahier des charges (Sauvignon B, Sémillon B, Sauvignon Gris G, Muscadelle B). Minimum acquired alcohol 12 % (acquired, not total); maximum total 21 %. Residual sugar ≥45 g/l.'
            s_changed = True
        if s_changed:
            barsac_somm.write_text(json.dumps(sd, ensure_ascii=False, separators=(',', ':')), 'utf-8')

    # Pass 3: Re-sync grape graph for every touched grape and region
    if touched_grapes or touched_regions:
        # Compute ground-truth permitted regions per touched grape from live data/regions/*.json
        live_regions_for_grape = {gid: [] for gid in touched_grapes}
        live_perm_for_region = {}
        for p in sorted(REG_DIR.glob('*.json')):
            if p.name == 'index.json':
                continue
            rid = p.stem
            perm = (json.loads(p.read_text('utf-8')).get('grapes') or {}).get('permitted') or []
            if rid in touched_regions:
                live_perm_for_region[rid] = sorted(set(perm))
            for gid in perm:
                if gid in live_regions_for_grape:
                    live_regions_for_grape[gid].append(rid)

        web = json.loads((WEB_DIR / 'grapes.json').read_text('utf-8'))
        fam = json.loads((WEB_DIR / 'families.json').read_text('utf-8'))
        fac = json.loads((WEB_DIR / 'facets.json').read_text('utf-8'))
        search = json.loads((WEB_DIR / 'search.json').read_text('utf-8'))
        gi_path = GRAPE_DIR / 'index.json'
        gi_raw = gi_path.read_text('utf-8')
        gi = json.loads(gi_raw)

        find = {e['id']: e for e in search if e.get('k') == 'grape'}
        idx = {e['id']: e for e in gi}

        for gid in sorted(touched_grapes):
            want = sorted(set(live_regions_for_grape[gid]))
            gp = GRAPE_DIR / f'{gid}.json'
            if gp.exists():
                raw_g = gp.read_text('utf-8')
                gd = json.loads(raw_g)
                if gd.get('regions') != want:
                    gd['regions'] = want
                    dump_preserving(gp, gd, raw_g)
            if gid in web:
                web[gid][2] = len(want)
            if gid in idx:
                idx[gid]['n_regions'] = len(want)
            if gid in find and 'w' in find[gid]:
                find[gid]['w'] = len(want)
            for f in fam.get('families') or []:
                for m in f.get('members') or []:
                    if m.get('id') == gid:
                        m['regions'] = want

        for rid, perm in live_perm_for_region.items():
            if rid in fac:
                fac[rid].update(
                    g=perm,
                    sk=sorted({SKIN[web[g][1]] for g in perm if g in web and web[g][1] in SKIN}),
                )

        end_gi = '\n' if gi_raw.endswith('\n') else ''
        gi_path.write_text(json.dumps(gi, ensure_ascii=False, separators=(',', ':')) + end_gi, 'utf-8')
        for name, obj in (('grapes', web), ('families', fam), ('facets', fac), ('search', search)):
            (WEB_DIR / f'{name}.json').write_text(json.dumps(obj, ensure_ascii=False, separators=(',', ':')), 'utf-8')

    print(f'group_b_grapes: {len(b1_cfg)} B1 principals, {len(touched_regions)} regions perm-changed, {len(touched_grapes)} grapes synced')


if __name__ == '__main__':
    main()
