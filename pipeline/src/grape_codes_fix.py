#!/usr/bin/env python3
"""Two repairs to the grape lists read from EU single documents (reviewer note on ta-v10-129).

1. Some single documents number their main grapes ("13 Regent"). The number is a list position, not part of the
   name, so it is dropped from the names the pages show (every country).
2. German documents name the main grapes twice, once by a wine-law name with that number. The numbered names that
   were left unmatched (Blauer Spätburgunder, Weißer Burgunder, Ruländer, Grüner Silvaner ...) are matched here, and
   the main grapes are put in the document's own order, 01 to 14. Saale-Unstrut's document marks 14 names (MAIN);
   the other names in the same section are the full list, so only the 14 count as main grapes.
Re-runnable: a second run changes nothing."""
import json, pathlib, re

R = pathlib.Path(__file__).resolve().parents[2] / 'data' / 'regions'
CODE = re.compile(r'^\d{1,3}[.)]?\s+(?=[^\W\d])')
# the 14 numbered names in the German documents, in their order -> variety id
DE14 = [('Weißer Riesling', 'riesling-weiss'), ('Müller Thurgau', 'mueller-thurgau-weiss'), ('Blauer Spätburgunder', 'pinot-noir'),
        ('Dornfelder', 'dornfelder'), ('Grüner Silvaner', 'silvaner-gruen'), ('Ruländer', 'pinot-gris'),
        ('Blauer Portugieser', 'portugieser-blau'), ('Weißer Burgunder', 'pinot-blanc'), ('Kerner', 'kerner'),
        ('Blauer Trollinger', 'schiava-grossa'), ('Schwarzriesling', 'pinot-meunier'), ('Blauer Limberger', 'blaufraenkisch'),
        ('Regent', 'regent'), ('Gutedel', 'chasselas-blanc')]
ORDER = [g for _, g in DE14]
NAME = {n: g for n, g in DE14}

def main():
    coded = matched = 0
    for p in sorted(R.glob('*.json')):
        raw = p.read_text(encoding='utf-8'); r = json.loads(raw)
        g = r.get('grapes') if isinstance(r, dict) else None
        if not isinstance(g, dict): continue
        before = json.dumps(g, ensure_ascii=False)
        sn = g.get('spec_names') or {}
        numbered = {k: v for k, v in sn.items() if CODE.match(str(v))}
        for k, v in numbered.items(): sn[k] = CODE.sub('', v)
        coded += bool(numbered)
        pu = g.get('principal_unresolved') or []
        if p.name.startswith('de-') and any(CODE.match(x) for x in pu):
            num = [CODE.sub('', x) for x in pu if CODE.match(x)]
            ids = [NAME[n] for n in num]
            for n, i in zip(num, ids): sn.setdefault(i, n)
            g['spec_names'] = sn
            if p.stem == 'de-saale-unstrut': pr, left = list(ORDER), []
            else:
                pr = [x for x in ORDER if x in set(g['principal']) | set(ids)] + [x for x in g['principal'] if x not in ORDER]
                left = [x for x in pu if not CODE.match(x)]
            missing = [x for x in ids if x not in g['permitted']]
            if missing: g['permitted'] = sorted(g['permitted'] + missing); print('added to the permitted list', p.stem, missing)
            g['principal'] = pr
            if left: g['principal_unresolved'] = left; raise SystemExit(f'{p.stem}: still unmatched {left}')
            del g['principal_unresolved']
            g['note'] = re.sub(r' \d+ names? in that list could not be matched to a variety in the atlas:.*$', '', g['note'], flags=re.S)
            matched += 1
        gaps = (r.get('gaps') or {}).get('items') or []
        for it in list(gaps):
            if p.name.startswith('de-') and it.get('what') == 'Grape names not linked to a variety':
                keep = [x for x in it.get('names') or [] if CODE.sub('', x) not in NAME and re.sub(r' (B|N|Rs|Rg|G)$', '', x) not in
                        {v for v in sn.values()} | set(NAME)]
                if len(keep) != len(it['names']):
                    before = ''
                    it['names'] = keep
                    if not keep: gaps.remove(it)
        if json.dumps(g, ensure_ascii=False) != before:
            ind = 1 if raw.startswith('{\n "') else 2 if raw.startswith('{\n  "') else None
            p.write_text(json.dumps(r, ensure_ascii=False, indent=ind) + ('\n' if raw.endswith('\n') else ''), encoding='utf-8')
    print(f'numbers dropped on {coded} pages; German main grapes completed on {matched} pages')

if __name__ == '__main__': main()
