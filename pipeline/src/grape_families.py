"""Grape families by shared VIVC prime name (December 2026, owner request: "tap Muscat or Malvasia and see every member
and where each is allowed").

A family here is a group of varieties whose VIVC prime name starts with the same name (MUSCAT…, MOSCATO…, MALVASIA…).
VIVC (Vitis International Variety Catalogue, JKI Geilweilerhof) lists each member as a separate variety with its own
passport; the shared name is the grouping, not a claim of kinship. Where each member is allowed comes from the
permitted-variety lists already on the grape records (data/grapes/<id>.json, "regions").

Writes data/web/families.json: {families: [{id, name, note, members: [{id, name, colour, origin, vivc, regions}]}],
of: {grape id: family id}, source}. Safe to run again.
"""
if __name__ == '__main__':  # before the imports: these need packages the check may not have
    from published import base_step
    base_step(__file__)
import glob
import json
import os
import re

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
GD, OUT = os.path.join(ROOT, 'data/grapes'), os.path.join(ROOT, 'data/web/families.json')

# (id, display name, prime-name pattern). Only names that are wine-trade families; words that just mean a colour
# or "grape" (Tinta, Tinto, Branco, Uva, Bianca) and breeders' series (Seibel, Seyve-Villard) are left out.
FAMILIES = [
    ('muscat', 'Muscat', r'^(MUSCAT|MOSCATO|MOSCATEL|MOSCATELLO|MUSKAT|MUSKATELLER|MUSCATEL)\b'),
    ('malvasia', 'Malvasia', r'^(MALVASIA|MALVAZIJA|MALVAZIA)\b'),
    ('trebbiano', 'Trebbiano', r'^TREBBIANO\b'),
    ('lambrusco', 'Lambrusco', r'^LAMBRUSCO\b'),
    ('vernaccia', 'Vernaccia', r'^VERNACCIA\b'),
    ('greco', 'Greco', r'^GRECO\b'),
    ('schiava', 'Schiava', r'^SCHIAVA\b'),
    ('refosco', 'Refosco', r'^REFOSCO\b'),
    ('groppello', 'Groppello', r'^GROPPELLO\b'),
    ('barbera', 'Barbera', r'^BARBERA\b'),
    ('pinot', 'Pinot', r'^PINOT\b'),
    ('cabernet', 'Cabernet', r'^CABERNET\b'),
    ('merlot', 'Merlot', r'^MERLOT\b'),
    ('sauvignon', 'Sauvignon', r'^SAUVIGNON\b'),
    ('gamay', 'Gamay', r'^GAMAY\b'),
    ('grenache', 'Grenache / Garnacha', r'^(GRENACHE|GARNACHA)\b'),
    ('carignan', 'Carignan', r'^CARIGNAN\b'),
    ('terret', 'Terret', r'^TERRET\b'),
    ('piquepoul', 'Piquepoul', r'^PIQUEPOUL\b'),
    ('aramon', 'Aramon', r'^ARAMON\b'),
    ('courbu', 'Courbu', r'^COURBU\b'),
    ('manseng', 'Manseng', r'^MANSENG\b'),
    ('grolleau', 'Grolleau', r'^GROLLEAU\b'),
    ('albillo', 'Albillo', r'^ALBILLO\b'),
    ('touriga', 'Touriga', r'^TOURIGA\b'),
    ('trincadeira', 'Trincadeira', r'^TRINCADEIRA\b'),
    ('gouveio', 'Gouveio', r'^GOUVEIO\b'),
    ('feteasca', 'Fetească', r'^FETEASCA\b'),
    ('veltliner', 'Veltliner', r'^VELTLINER\b'),
    ('silvaner', 'Silvaner', r'^SILVANER\b'),
    ('portugieser', 'Portugieser', r'^PORTUGIESER\b'),
    ('saperavi', 'Saperavi', r'^SAPERAVI\b'),
]
NOTE = ('Grouped by the name the varieties share in VIVC. VIVC lists each one as a separate variety with its own '
        'passport, so a shared name does not by itself mean the grapes are related.')
SOURCE = {'url': 'https://www.vivc.de/', 'title': 'Vitis International Variety Catalogue (VIVC): prime names and passports',
          'publisher': 'Julius Kühn-Institut (JKI), Institute for Grapevine Breeding Geilweilerhof', 'accessed': '2026-12-10',
          'tier': 'scholarly'}


def main():
    grapes = []
    for f in sorted(glob.glob(os.path.join(GD, '*.json'))):
        g = json.load(open(f))
        if isinstance(g, dict) and g.get('prime_name'): grapes.append(g)
    fams, of = [], {}
    for fid, name, pat in FAMILIES:
        rx = re.compile(pat)
        mem = [g for g in grapes if rx.search(g['prime_name'].upper())]
        if len(mem) < 2 or not any(g.get('regions') for g in mem): continue
        mem.sort(key=lambda g: (-len(g.get('regions') or []), g['display_name']))
        fams.append({'id': fid, 'name': name, 'note': NOTE, 'members': [{
            'id': g['id'], 'name': g['display_name'], 'prime': g['prime_name'], 'colour': g.get('berry_colour'),
            'origin': (g.get('origin') or {}).get('country'), 'vivc': g.get('vivc'), 'regions': g.get('regions') or []} for g in mem]})
        for g in mem: of[g['id']] = fid
    fams.sort(key=lambda f: -sum(len(m['regions']) for m in f['members']))
    json.dump({'_about': __doc__.split('\n\n')[0], 'families': fams, 'of': of, 'source': SOURCE},
              open(OUT, 'w'), ensure_ascii=False, separators=(',', ':'))
    print(len(fams), 'families,', len(of), 'grapes:', ', '.join(f"{f['name']} {len(f['members'])}" for f in fams))


if __name__ == '__main__':
    main()
