"""Tier 10, tenth list (Non-Italy EU 186), group 62 (27 Dec 2026): Bulgaria I — first 25 of 49 remaining Bulgarian PDOs (1,073 curated total — Tenth List 8/9).

Run after t10_ro_g61.py, before build_curated.py. Safe to run again: every value is set, not appended.
All EU eAmbrosia records cited here were read on 27 December 2026.
"""
import json

import batch11_spain_italy as b11
from batch9_usa import ROOT, load

S = lambda url, title, pub, tier='official': {'url': url, 'title': title, 'publisher': pub, 'accessed': '2026-12-27', 'tier': tier}

EAMB = lambda code, title: S(
    'https://ec.europa.eu/agriculture/eambrosia/geographical-indications-register/',
    f'{title} ({code}, EU eAmbrosia register)',
    'European Commission, DG AGRI (eAmbrosia)'
)

EU_ASEN = EAMB('PDO-BG-A0877', 'Асеновград / Asenovgrad')
EU_BOLY = EAMB('PDO-BG-A0985', 'Болярово / Bolyarovo')
EU_BRES = EAMB('PDO-BG-A0944', 'Брестник / Brestnik')
EU_DRAG = EAMB('PDO-BG-A0952', 'Драгоево / Dragoevo')
EU_EVKS = EAMB('PDO-BG-A0881', 'Евксиноград / Evksinograd')
EU_HANK = EAMB('PDO-BG-A1030', 'Хан Крум / Han Krum')
EU_HARS = EAMB('PDO-BG-A0946', 'Хърсово / Harsovo')
EU_HASK = EAMB('PDO-BG-A1043', 'Хасково / Haskovo')
EU_HISA = EAMB('PDO-BG-A1393', 'Хисаря / Hisarya')
EU_IVAY = EAMB('PDO-BG-A1047', 'Ивайловград / Ivaylovgrad')
EU_KARL = EAMB('PDO-BG-A1044', 'Карлово / Karlovo')
EU_KARN = EAMB('PDO-BG-A1175', 'Карнобат / Karnobat')
EU_LOM  = EAMB('PDO-BG-A1441', 'Лом / Lom')
EU_LOVE = EAMB('PDO-BG-A0956', 'Ловеч / Lovech')
EU_LOZI = EAMB('PDO-BG-A0360', 'Лозица / Lozitsa')
EU_LYAS = EAMB('PDO-BG-A0951', 'Лясковец / Lyaskovets')
EU_LYUB = EAMB('PDO-BG-A1177', 'Любимец / Lyubimets')
EU_MONT = EAMB('PDO-BG-A1314', 'Монтана / Montana')
EU_NZAG = EAMB('PDO-BG-A1494', 'Нова Загора / Nova Zagora')
EU_NPAZ = EAMB('PDO-BG-A1031', 'Нови Пазар / Novi Pazar')
EU_NSEL = EAMB('PDO-BG-A0382', 'Ново село / Novo Selo')
EU_ORYA = EAMB('PDO-BG-A1344', 'Оряховица / Oryahovitsa')
EU_PAVL = EAMB('PDO-BG-A0420', 'Павликени / Pavlikeni')
EU_PAZA = EAMB('PDO-BG-A1182', 'Пазарджик / Pazardzhik')
EU_PERU = EAMB('PDO-BG-A1474', 'Перущица / Perushtitsa')

G62 = {
    'bg-asenovgrad': {
        'year': None,
        'history': (
            'Asenovgrad (Асеновград) is a Thracian Lowland PDO at the northern foot of the Rhodope Mountains in Plovdiv Province, southern Bulgaria (EU PDO-BG-A0877). It centers on varietal reds from Mavrud, Rubin, Syrah, Merlot, Cabernet Sauvignon and light Pamid, plus pale pink rosé.',
            [('EU PDO', 'Bulgarian PDO registered on EU eAmbrosia (PDO-BG-A0877)')],
            [EU_ASEN]
        ),
        'search': ['Asenovgrad', 'Асеновград'],
    },
    'bg-bolyarovo': {
        'year': None,
        'history': (
            'Bolyarovo (Болярово) is a southeastern Bulgarian PDO in Yambol Province near the Strandzha hills (EU PDO-BG-A0985). Warm continental-Mediterranean slopes yield deep-red Cabernet Sauvignon and Merlot with forest-fruit density alongside fresh raspberry rosé.',
            [('EU PDO', 'Bulgarian PDO registered on EU eAmbrosia (PDO-BG-A0985)')],
            [EU_BOLY]
        ),
        'search': ['Bolyarovo', 'Болярово'],
    },
    'bg-brestnik': {
        'year': None,
        'history': (
            'Brestnik (Брестник) is a Rhodope-foothill PDO just south of Plovdiv in the Thracian Lowland, Bulgaria (EU PDO-BG-A0944). It covers a dense ruby red blend of Cabernet Sauvignon, Merlot and Mavrud with forest fruit and oak vanilla, plus juicy strawberry rosé.',
            [('EU PDO', 'Bulgarian PDO registered on EU eAmbrosia (PDO-BG-A0944)')],
            [EU_BRES]
        ),
        'search': ['Brestnik', 'Брестник'],
    },
    'bg-dragoevo': {
        'year': None,
        'history': (
            'Dragoevo (Драгоево) is a northeastern Bulgarian PDO in Shumen Province near Veliki Preslav (EU PDO-BG-A0952). Continental hills yield fresh aromatic whites from Chardonnay, Traminer and Muscat Ottonel alongside full-bodied Cabernet Sauvignon and Merlot reds.',
            [('EU PDO', 'Bulgarian PDO registered on EU eAmbrosia (PDO-BG-A0952)')],
            [EU_DRAG]
        ),
        'search': ['Dragoevo', 'Драгоево'],
    },
    'bg-evksinograd': {
        'year': None,
        'history': (
            'Evksinograd (Евксиноград) is a Black Sea coastal white-wine PDO near Varna in northeastern Bulgaria (EU PDO-BG-A0881). Maritime breezes shape aromatic whites from Dimyat, Chardonnay, Riesling, Traminer, Muscat Ottonel, Misket Cherven and Misket Vrachanski.',
            [('EU PDO', 'Bulgarian PDO registered on EU eAmbrosia (PDO-BG-A0881)')],
            [EU_EVKS]
        ),
        'search': ['Evksinograd', 'Евксиноград', 'Euxinograd'],
    },
    'bg-han-krum': {
        'year': None,
        'history': (
            'Han Krum (Хан Крум) is a northeastern Bulgarian white-wine PDO in Shumen Province near the Black Sea hinterland (EU PDO-BG-A1030). Its specification centers on two whites: rich rose-scented Traminer and tropical, nutty Chardonnay.',
            [('EU PDO', 'Bulgarian PDO registered on EU eAmbrosia (PDO-BG-A1030)')],
            [EU_HANK]
        ),
        'search': ['Han Krum', 'Хан Крум', 'Khan Krum'],
    },
    'bg-harsovo': {
        'year': None,
        'history': (
            'Harsovo (Хърсово) is a Struma Valley PDO near Melnik in Blagoevgrad Province, southwestern Bulgaria (EU PDO-BG-A0946). Warm Mediterranean-influenced slopes produce ripe cherry-and-spice Shiroka Melnishka Loza reds and fresh wild-strawberry rosé.',
            [('EU PDO', 'Bulgarian PDO registered on EU eAmbrosia (PDO-BG-A0946)')],
            [EU_HARS]
        ),
        'search': ['Harsovo', 'Хърсово'],
    },
    'bg-haskovo': {
        'year': None,
        'history': (
            'Haskovo (Хасково) is a southern Thracian Lowland PDO in Haskovo Province, Bulgaria (EU PDO-BG-A1043). It produces crisp Dimyat and Tamyanka whites, raspberry rosé, and reds ranging from light Pamid to spiced Syrah, Merlot and Cabernet Sauvignon.',
            [('EU PDO', 'Bulgarian PDO registered on EU eAmbrosia (PDO-BG-A1043)')],
            [EU_HASK]
        ),
        'search': ['Haskovo', 'Хасково'],
    },
    'bg-hisarya': {
        'year': None,
        'history': (
            'Hisarya (Хисаря) is a central Bulgarian white-wine PDO on the southern slopes of Sredna Gora in Plovdiv Province (EU PDO-BG-A1393). It covers fresh, balanced varietal whites from Chardonnay, Traminer, Sauvignon Blanc, Red Misket, Pinot Gris, Riesling and Aligoté.',
            [('EU PDO', 'Bulgarian PDO registered on EU eAmbrosia (PDO-BG-A1393)')],
            [EU_HISA]
        ),
        'search': ['Hisarya', 'Хисаря', 'Hissarya'],
    },
    'bg-ivaylovgrad': {
        'year': None,
        'history': (
            'Ivaylovgrad (Ивайловград) is an eastern Rhodope PDO in Haskovo Province near the Greek border in southeastern Bulgaria (EU PDO-BG-A1047). Stony hillsides yield mineral, saline whites, rosés and full-bodied reds from Alicante Bouschet, Syrah, Pinot Noir, Merlot and Cabernet Sauvignon.',
            [('EU PDO', 'Bulgarian PDO registered on EU eAmbrosia (PDO-BG-A1047)')],
            [EU_IVAY]
        ),
        'search': ['Ivaylovgrad', 'Ивайловград'],
    },
    'bg-karlovo': {
        'year': None,
        'history': (
            'Karlovo (Карлово) is a Sub-Balkan Rose Valley PDO between the Balkan Mountains and Sredna Gora in central Bulgaria (EU PDO-BG-A1044). Cool mountain-valley slopes yield apple-and-herb Misket Cherven and Traminer whites, cherry rosé, and Merlot and Cabernet Sauvignon reds.',
            [('EU PDO', 'Bulgarian PDO registered on EU eAmbrosia (PDO-BG-A1044)')],
            [EU_KARL]
        ),
        'search': ['Karlovo', 'Карлово'],
    },
    'bg-karnobat': {
        'year': None,
        'history': (
            'Karnobat (Карнобат) is an eastern Sub-Balkan PDO in Burgas Province, eastern Bulgaria (EU PDO-BG-A1175). Its specification highlights floral, fresh white varietals including Chardonnay, Muscat Ottonel, Red Misket, Riesling, Sauvignon Blanc, Traminer, Tamyanka and Ugni Blanc.',
            [('EU PDO', 'Bulgarian PDO registered on EU eAmbrosia (PDO-BG-A1175)')],
            [EU_KARN]
        ),
        'search': ['Karnobat', 'Карнобат'],
    },
    'bg-lom': {
        'year': None,
        'history': (
            'Lom (Лом) is a northwestern Danubian Plain PDO along the Danube in Montana Province, Bulgaria (EU PDO-BG-A1441). Loess terraces produce fresh floral whites from Riesling, Vrachanski Misket, Chardonnay, Traminer, Tamyanka and Sauvignon Blanc alongside soft-tannined Cabernet Sauvignon and rosé.',
            [('EU PDO', 'Bulgarian PDO registered on EU eAmbrosia (PDO-BG-A1441)')],
            [EU_LOM]
        ),
        'search': ['Lom', 'Лом', 'Lom PDO'],
    },
    'bg-lovech': {
        'year': None,
        'history': (
            'Lovech (Ловеч) is a central Danubian Plain PDO in the Balkan foothills of northern Bulgaria (EU PDO-BG-A0956). It focuses on deeply coloured berry-and-cherry Cabernet Sauvignon, Merlot and Pinot Noir reds alongside fresh strawberry-toned rosé.',
            [('EU PDO', 'Bulgarian PDO registered on EU eAmbrosia (PDO-BG-A0956)')],
            [EU_LOVE]
        ),
        'search': ['Lovech', 'Ловеч'],
    },
    'bg-lozitsa': {
        'year': None,
        'history': (
            'Lozitsa (Лозица) is a Danubian Plain red-wine PDO in Pleven Province near the Danube in northern Bulgaria (EU PDO-BG-A0360). It covers a single Cabernet Sauvignon red with bottle-aged raisin, smoke, spice and herb notes.',
            [('EU PDO', 'Bulgarian PDO registered on EU eAmbrosia (PDO-BG-A0360)')],
            [EU_LOZI]
        ),
        'search': ['Lozitsa', 'Лозица'],
    },
    'bg-lyaskovets': {
        'year': None,
        'history': (
            'Lyaskovets (Лясковец) is a central Danubian Plain PDO in Veliko Tarnovo Province, northern Bulgaria (EU PDO-BG-A0951). It produces fresh Chardonnay, Aligoté and Dimyat whites alongside Merlot, Cabernet Sauvignon and light, cherry-scented Gamza reds.',
            [('EU PDO', 'Bulgarian PDO registered on EU eAmbrosia (PDO-BG-A0951)')],
            [EU_LYAS]
        ),
        'search': ['Lyaskovets', 'Лясковец'],
    },
    'bg-lyubimets': {
        'year': None,
        'history': (
            'Lyubimets (Любимец) is a Sakar–Maritsa valley PDO in Haskovo Province, southern Bulgaria (EU PDO-BG-A1177). Warm continental conditions yield floral whites from Chardonnay, Traminer, Sauvignon Blanc, Muscat Ottonel and Tamyanka alongside Pamid, Merlot and oak-spiced Cabernet Sauvignon.',
            [('EU PDO', 'Bulgarian PDO registered on EU eAmbrosia (PDO-BG-A1177)')],
            [EU_LYUB]
        ),
        'search': ['Lyubimets', 'Любимец'],
    },
    'bg-montana': {
        'year': None,
        'history': (
            'Montana (Монтана) is a northwestern Bulgarian PDO in the western Balkan foothills of Montana Province (EU PDO-BG-A1314). It produces juicy Riesling, Vrachanski Misket and Chardonnay whites alongside forest-fruit Merlot, Cabernet Sauvignon and Pinot Noir reds.',
            [('EU PDO', 'Bulgarian PDO registered on EU eAmbrosia (PDO-BG-A1314)')],
            [EU_MONT]
        ),
        'search': ['Montana Bulgaria', 'Монтана'],
    },
    'bg-nova-zagora': {
        'year': None,
        'history': (
            'Nova Zagora (Нова Загора) is an eastern Thracian Lowland PDO in Sliven Province, Bulgaria (EU PDO-BG-A1494). It covers still Muscat Ottonel and red varietals (Buket, Rubin, Syrah, Pinot Noir) alongside quality sparkling Chardonnay and rosé Pinot Noir.',
            [('EU PDO', 'Bulgarian PDO registered on EU eAmbrosia (PDO-BG-A1494)')],
            [EU_NZAG]
        ),
        'search': ['Nova Zagora', 'Нова Загора'],
    },
    'bg-novi-pazar': {
        'year': None,
        'history': (
            'Novi Pazar (Нови Пазар) is a northeastern Bulgarian white-wine PDO in Shumen Province near the Black Sea hinterland (EU PDO-BG-A1031). It covers a single mineral, citrus-and-peach Chardonnay that gains volume in oak barriques.',
            [('EU PDO', 'Bulgarian PDO registered on EU eAmbrosia (PDO-BG-A1031)')],
            [EU_NPAZ]
        ),
        'search': ['Novi Pazar', 'Нови Пазар'],
    },
    'bg-novo-selo': {
        'year': None,
        'history': (
            'Novo Selo (Ново село) is a northwestern Danubian PDO in Vidin Province at the Danube bend in Bulgaria (EU PDO-BG-A0382). Sandy-loess riverbanks yield deep ruby Gamza, Merlot and Cabernet Sauvignon reds plus pale, juicy berry rosé.',
            [('EU PDO', 'Bulgarian PDO registered on EU eAmbrosia (PDO-BG-A0382)')],
            [EU_NSEL]
        ),
        'search': ['Novo Selo', 'Ново село'],
    },
    'bg-oryahovitsa': {
        'year': None,
        'history': (
            'Oryahovitsa (Оряховица) is a Thracian Lowland PDO in Stara Zagora Province, central-southern Bulgaria (EU PDO-BG-A1344). Sunny Sredna Gora foothills yield intensely coloured, velvety Cabernet Sauvignon and Merlot reds alongside fresh wild-berry rosé.',
            [('EU PDO', 'Bulgarian PDO registered on EU eAmbrosia (PDO-BG-A1344)')],
            [EU_ORYA]
        ),
        'search': ['Oryahovitsa', 'Оряховица'],
    },
    'bg-pavlikeni': {
        'year': None,
        'history': (
            'Pavlikeni (Павликени) is a central Danubian Plain red-wine PDO in Veliko Tarnovo Province, northern Bulgaria (EU PDO-BG-A0420). It is dedicated to single-variety Gamza with soft ruby colour, raspberry fruit, fine resinous notes and dried-fruit palate.',
            [('EU PDO', 'Bulgarian PDO registered on EU eAmbrosia (PDO-BG-A0420)')],
            [EU_PAVL]
        ),
        'search': ['Pavlikeni', 'Павликени'],
    },
    'bg-pazardzhik': {
        'year': None,
        'history': (
            'Pazardzhik (Пазарджик) is a western Thracian Lowland red-wine PDO in Pazardzhik Province, southern Bulgaria (EU PDO-BG-A1182). Warm alluvial plains produce spiced black-fruit Mavrud and Cabernet Sauvignon alongside light, early-drinking Pamid.',
            [('EU PDO', 'Bulgarian PDO registered on EU eAmbrosia (PDO-BG-A1182)')],
            [EU_PAZA]
        ),
        'search': ['Pazardzhik', 'Пазарджик'],
    },
    'bg-perushtitsa': {
        'year': None,
        'history': (
            'Perushtitsa (Перущица) is a Rhodope-foothill PDO in Plovdiv Province in the Thracian Lowland, southern Bulgaria (EU PDO-BG-A1474). Limestone-rich slopes yield fruit-driven Merlot and Cabernet Sauvignon with chocolate and cinnamon hints plus fresh rosé.',
            [('EU PDO', 'Bulgarian PDO registered on EU eAmbrosia (PDO-BG-A1474)')],
            [EU_PERU]
        ),
        'search': ['Perushtitsa', 'Перущица'],
    },
}


def apply(rid, x):
    p = f'data/regions/{rid}.json'
    d = load(p)
    text, dates, src = x['history']
    d['history'] = {'text': text, 'key_dates': [{'year': a, 'event': b} for a, b in dates], 'sources': src}
    if x['year'] is not None:
        y, note, s = x['year']
        d['classification']['year_created'] = {'value': y, 'unit': 'year', 'sources': [s], 'note': note}
        if isinstance(d.get('gaps'), dict) and isinstance(d['gaps'].get('items'), list):
            d['gaps']['items'] = [g for g in d['gaps']['items'] if g.get('what') != 'Year the name was first recognised']
    d['completeness']['missing'] = [m for m in d['completeness']['missing'] if m in ('boundary', 'hierarchy')] + ['sommelier layer', 'soil units from an official soil map']
    (ROOT / p).write_text(json.dumps(d, ensure_ascii=False, indent=1), 'utf8')


def search_names():
    s = load('data/web/search.json')
    by = {(e['k'], e['id']): e for e in s}
    for rid, x in G62.items():
        e = by['region', rid]
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in x['search']) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for rid, x in G62.items():
        apply(rid, x)
    search_names()
    print(len(G62), 'regions')
