"""Croatia: the wine description (section 4 of the single document) for the 15 Croatian PDOs whose saved text held
only the line "ZOI - zaštićena oznaka izvornosti" (audit 15 Dec 2026). Reads the section from
pipeline/raw/hr_sd/hr_wine_desc.json (eAmbrosia PDFs) and its English from pipeline/config/hr_wine_text_en.json,
translated by the AI assistant that built this dataset; the Croatian original is kept and shown with it."""
if __name__ == '__main__':  # before the imports: these need packages the check may not have
    from published import base_step
    base_step(__file__)
import glob, json, os

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
RAW = json.load(open(os.path.join(ROOT, 'pipeline/raw/hr_sd/hr_wine_desc.json')))
EN = json.load(open(os.path.join(ROOT, 'pipeline/config/hr_wine_text_en.json')))['paras']
API = 'https://ec.europa.eu/geographical-indications-register/eambrosia-public-api/api/gi-applications/id/{}'


def main():
    done = 0
    for path in sorted(glob.glob(os.path.join(ROOT, 'data/regions/hr-*.json'))):
        r = json.load(open(path))
        doc = RAW['docs'].get((r.get('classification') or {}).get('register_id'))
        if not doc: continue
        missing = [p for p in doc['paras'] if p not in EN]
        if missing: raise SystemExit(f"{r['id']}: no English for {missing[0][:80]}")
        ot = r.setdefault('official_texts', {})
        ot['wine'] = {
            'text': '\n\n'.join(EN[p] for p in doc['paras']),
            'original': '\n\n'.join(doc['paras']), 'lang': 'hr', 'machine_translated': True, 'translated_by': 'assistant',
            'sources': [{'url': API.format(doc['api_id']), 'title': f"eAmbrosia single document {r['classification']['register_id']}, section 4 (description of the wines)",
                         'publisher': 'European Commission, eAmbrosia (EU geographical indications register)', 'accessed': RAW['accessed'], 'tier': 'official',
                         'note': 'Section text saved in pipeline/raw/hr_sd/hr_wine_desc.json; analytical tables left out.'}]}
        json.dump(r, open(path, 'w'), ensure_ascii=False, indent=1)
        open(path, 'a').write('\n')
        done += 1
    print(done, 'Croatian wine descriptions')


if __name__ == '__main__':
    main()
