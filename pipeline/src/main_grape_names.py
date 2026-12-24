#!/usr/bin/env python3
"""Main grapes that EU single documents write in a form the matcher missed (reviewer note on ta-v10-136, Balaton: 15 against 17).

NAMES holds only clear cases: an abbreviation, a printing slip or a transliteration of a variety the atlas already has.
A name is matched only when its variety is already on that page's list of permitted grapes, so no grape is ever added
to a page. Matched grapes go to the end of the main list. Lines that are not grape names (file numbers, headings) are
dropped from the "could not be matched" list. Re-runnable: a second run changes nothing."""
if __name__ == '__main__':  # before the imports: these need packages the check may not have
    from published import base_step
    base_step(__file__)
import json, pathlib, re

R = pathlib.Path(__file__).resolve().parents[2] / 'data' / 'regions'
NAMES = {
    'cabernet sauv.': 'cabernet-sauvignon', 'cserszegi fűszeres': 'cserszegi-fueszeres', 'ezerfürtű': 'ezerfuertue',
    'csabagyöngye': 'csaba-gyoengye', 'rózsakő': 'rozsakoe', 'alicante boushet': 'alicante-henri-bouschet',
    'zöldszilváni': 'silvaner-gruen', 'sauvignon': 'sauvignon-blanc', 'blauer frühburgunder': 'pinot-precoce-noir',
    'frühburgunder': 'pinot-precoce-noir', 'précoce noir': 'pinot-precoce-noir',
    'sylvánské zelené (syn. sylvánské, grüner silvaner)': 'silvaner-gruen', 'tramín červený': 'gewuerztraminer',
    'riesling italico': 'welschriesling', 'ansonica o inzolia': 'ansonica', "calabrese o nero d'avola": 'calabrese',
    'moscato bianco': 'muscat-a-petits-grains-blancs', 'viogner': 'viognier', 'cabernet souvignon': 'cabernet-sauvignon',
    'ΜΑΛΑΓΑ': 'muscat-of-alexandria', 'ΣΟΒΙΝΙΟΝ': 'sauvignon-blanc', 'ΣΕΜΙΓΙΟΝ': 'semillon', 'ΜΕΡΛΟ ΝΟΥΑΡ': 'merlot-noir', 'ΛΕΥΚΑΔΑ': 'vertzami',
    'ΣΙΑΡΤΟΝΕΥ': 'chardonnay-blanc', 'ΜΑΡΑΘΕΥΤΙΚΟ': 'maratheftico', 'ΜΑΤΑΡΟ': 'monastrell', 'ΣΙΗΡΑΖ': 'syrah',
    'ΚΑΠΕΡΝΕ ΣΩΒΙΝΙΟ': 'cabernet-sauvignon', 'ΚΑΠΕΡΝΕ ΦΡΑΝ': 'cabernet-franc', 'ΝΤΟΠΙΟ ΜΑΥΡΟ': 'mauro',
    'ΑΛΙΚΑΝΤΕ ΜΠΟΥΣΙ': 'alicante-henri-bouschet', 'ΚΡΕΝΑΣ ΝΟΥΑΡ': 'garnacha-tinta', 'ΚΑΡΙΝΙΑΝ ΝΟΥΑΡ': 'carignan-noir'}
NAMES = {k.lower(): v for k, v in NAMES.items()}
SHOW = {'Cabernet sauv.': 'Cabernet Sauvignon', 'Alicante boushet': 'Alicante Bouschet', 'Viogner': 'Viognier',
        "CALABRESE O NERO D'AVOLA": "Calabrese o Nero d'Avola"}
JUNK = re.compile(r'^(Ügyiratszám|Journalnummer|TEKNISK DOSSIER|TECHNICKÁ ZLOŽKA|smyslu článku)', re.I)
strip = lambda s: re.sub(r'\s+(B|N|Rs|Rg|G)\.?$', '', re.sub(r'^\d{1,3}[.)]?\s+', '', s.strip())).strip()
WHY = 'Named as a main grape'

def main():
    pages, added = {}, {}
    for p in sorted(R.glob('*.json')):
        raw = p.read_text(encoding='utf-8')
        if 'principal_unresolved' not in raw: continue
        r = json.loads(raw)
        g = r.get('grapes') if isinstance(r, dict) else None
        if not isinstance(g, dict) or not g.get('principal_unresolved'): continue
        pu, left, new = g['principal_unresolved'], [], []
        pr, ok, sn = g['principal'], set(g.get('permitted') or []), g.setdefault('spec_names', {})
        if p.name.startswith('cy-') and 'ΜΑΤΑΡΟ' == sn.get('carignan-noir'):  # Mataro is Mourvèdre, not Carignan
            sn['carignan-noir'] = 'ΚΑΡΙΝΙΑΝ ΝΟΥΑΡ'; pr[pr.index('carignan-noir')] = 'monastrell'; new.append('monastrell')
        for n in pu:
            i = NAMES.get(strip(n).lower())
            if JUNK.match(n) or (i and i in pr): continue
            if i and i in ok:
                pr.append(i); new.append(i); sn.setdefault(i, SHOW.get(strip(n), strip(n).title() if p.name.startswith('it-') and strip(n).isupper() else strip(n)))
            else: left.append(n)
        if left == pu and not new: continue
        gone = [n for n in pu if n not in left]
        g['note'] = re.sub(r' \d+ names? in that list could not be matched to a variety in the atlas:.*$', '', g.get('note') or '', flags=re.S)
        if left:
            g['principal_unresolved'] = left
            g['note'] += (f" {len(left)} name{'s' if len(left) > 1 else ''} in that list could not be matched to a variety in the atlas: "
                          + ', '.join(left[:6]) + (' and others' if len(left) > 6 else '') + '.')
        else: del g['principal_unresolved']
        items = (r.get('gaps') or {}).get('items') or []
        for it in list(items):
            if it.get('what') != 'Grape names not linked to a variety' or not str(it.get('why')).startswith(WHY): continue
            it['names'] = [x for x in it.get('names') or [] if x not in gone and strip(x) not in {strip(y) for y in gone}]
            if not it['names']: items.remove(it)
        ind = 1 if raw.startswith('{\n "') else 2 if raw.startswith('{\n  "') else None
        p.write_text(json.dumps(r, ensure_ascii=False, indent=ind) + ('\n' if raw.endswith('\n') else ''), encoding='utf-8')
        c = p.stem[:2]; pages[c] = pages.get(c, 0) + 1
        if new: added[c] = added.get(c, 0) + 1
    print('main grape names repaired on pages:', pages, '; grapes added to the main list on:', added)

if __name__ == '__main__':
    main()
