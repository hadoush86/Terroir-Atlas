"""Group E (ta-v10-444) — Completeness additions & Serbia status/level alignment (closes Fix Programme 1).

E1. Ukraine:
    - Promote ua-chabag (UkrNOIVI AO No. 3125, PDO, 20 Dec 2023; EU PDO-UA-03439 applied) and
      ua-acha-abag (UkrNOIVI GI No. 3126, PGI, 20 Dec 2023; EU PGI-UA-03461 applied) to registered.
    - Add 9 missing Ukrainian wine GIs from the UkrNOIVI national register (Law No. 3928-IX):
      ua-zolota-balka (#13), ua-tavria (#14), ua-meganom (#15), ua-balaklava (#16), ua-magarach (#20),
      ua-prydunaiska-bessarabiya (#3127), ua-yalpuh (#3128), ua-zakarpattia (#3129), ua-dolyna-frumushyka (#3132).
    - Update UA country register metadata.
E2. Georgia:
    - Add ge-guriis-chkhaveri (Sakpatenti AO No. 992, registered 15 Dec 2026, Guria — 34th Georgian PDO).
    - Update GE country register count (33 -> 34).
E3. Serbia factual status:
    - Mark all 9 established Prilog 2 wine GIs with ministerial decision years (Knjaževac 2015,
      Negotinska Krajina 2016, Šumadija 2016, Subotica 2017, Toplica 2017, Srem 2019, Tri Morave 2019,
      Beograd 2021, Vojvodina G.I. 2024).
    - Rename rs-banatski-banat to post-2024 name (Sl. glasnik RS 18/2024):
      Северно-средње банатски рејон / Северни-средњи Банат (Severno-srednje banatski rejon / Severni-srednji Banat)
      and update references across all referencing RS region files.
E4. Serbia level switch:
    - Switch all 67 UK-register-matched rejoni (15) and vinogorja (52) from PGI -> PDO under the Serbian
      Wine GI System (Sl. glasnik RS 45/2015 & 18/2024), yielding 17 PGI / 99 PDO (116 total).
    - Update RS country register metadata.
E5. Burgundy 6 withdrawn parents:
    - Remove fr-marsannay, fr-vire-clesse, fr-pouilly-loche, fr-pouilly-vinzelles, fr-chorey-les-beaune,
      fr-saint-romain (and ua-chabag, ua-acha-abag) from pipeline/config/withdrawn_guides.json.
    - Curated entries/patches loaded via pipeline/config/group_e_curated.json in build_curated.py.

Idempotent and safe for tests/rebuild_gate.py.
"""
import json, pathlib, re, unicodedata

ROOT = pathlib.Path(__file__).resolve().parents[2]
REGIONS_DIR = ROOT / 'data/regions'
GRAPES_DIR = ROOT / 'data/grapes'
WEB_DIR = ROOT / 'data/web'
COUNTRIES_P = ROOT / 'data/countries.json'
WITHDRAWN_P = ROOT / 'pipeline/config/withdrawn_guides.json'

ACC = '2027-01-02'

UKRNOIVI_URL = 'https://sis.nipo.gov.ua/en/services/geographical-indications/'
UKRNOIVI_PUB = 'Ukrainian National Office for Intellectual Property and Innovations (UkrNOIVI)'

SAKPATENTI_PDF = 'https://www.sakpatenti.gov.ge/media/django-summernote/2026-12-15/c76fc46c-9c1d-4d44-860b-77b36949a1a6.pdf'
SAKPATENTI_REG = 'https://www.sakpatenti.gov.ge/en/state_registry/'
SAKPATENTI_PUB = 'Sakpatenti — National Intellectual Property Center of Georgia'

CRIMEA_NOTE = (
    'Located in Crimea, annexed by Russia in 2014; the annexation is not recognised by most UN member states. '
    'Listed here as registered under Ukraine in the source register.'
)
KHERSON_NOTE = (
    'Located in left-bank Kherson Oblast, partially occupied by Russia since 2022; the occupation and purported annexation '
    'are not recognised by most UN member states. Listed here as registered under Ukraine in the source register.'
)

SKIN = {'B': 'white', 'N': 'black', 'Rg': 'pink', 'G': 'pink', 'Rs': 'pink', 'Nr': 'black'}


def detect_indent_and_nl(p: pathlib.Path):
    if not p.exists():
        return 2, True
    raw = p.read_text('utf8')
    has_nl = raw.endswith('\n')
    for line in raw.splitlines()[1:15]:
        if line.startswith(' '):
            n = len(line) - len(line.lstrip(' '))
            if n in (1, 2, 4):
                return n, has_nl
    return None, has_nl


def dump_preserving(p: pathlib.Path, obj, default_indent=2):
    ind, has_nl = detect_indent_and_nl(p) if p.exists() else (default_indent, True)
    if ind is None:
        text = json.dumps(obj, ensure_ascii=False, separators=(',', ':'))
    else:
        text = json.dumps(obj, ensure_ascii=False, indent=ind)
    if has_nl:
        text += '\n'
    if not p.exists() or p.read_text('utf8') != text:
        p.write_text(text, 'utf8')
        return True
    return False


def norm_key(s: str) -> str:
    s = unicodedata.normalize('NFKD', s or '').encode('ascii', 'ignore').decode().lower()
    return re.sub(r'[^a-z0-9]+', ' ', s).strip()


def ukr_src(num: str, label: str):
    return {
        'url': UKRNOIVI_URL,
        'title': f'State Register of Geographical Indications of Ukraine — {num} ({label})',
        'publisher': UKRNOIVI_PUB,
        'accessed': ACC,
        'tier': 'official',
    }


def geo_src(url: str, title: str):
    return {
        'url': url,
        'title': title,
        'publisher': 'GeoNames (CC BY 4.0)',
        'accessed': ACC,
        'tier': 'secondary',
    }


def bbox_from_xy(lon, lat, d=0.06):
    return [round(lon - d, 5), round(lat - d, 5), round(lon + d, 5), round(lat + d, 5)]


NEW_UA_SPECS = [
    {
        'id': 'ua-zolota-balka',
        'local': 'Золота Балка',
        'translit': 'Zolota Balka',
        'alt': ['Zolota Balka'],
        'level': 'PDO',
        'reg_no': 'AO No. 13',
        'year': 2011,
        'date': '2011-09-26',
        'xy': [33.615, 44.525],
        'geo': ('https://www.geonames.org/712930', 'Balaklava (Zolota Balka valley)'),
        'place': 'Balaklava valley, Crimea',
        'colours': ['red', 'white', 'rose', 'sparkling'],
        'grapes': None,
        'political_note': CRIMEA_NOTE,
    },
    {
        'id': 'ua-tavria',
        'local': 'Таврія',
        'translit': 'Tavria',
        'alt': ['Tavria'],
        'level': 'PDO',
        'reg_no': 'AO No. 14',
        'year': 2011,
        'date': '2011-09-26',
        'xy': [33.34864, 46.75451],
        'geo': ('https://www.geonames.org/postal-codes/3610706/UA-74907-nova-kakhovka.html', 'Nova Kakhovka'),
        'place': 'Nova Kakhovka, Kherson Oblast',
        'colours': ['red', 'white'],
        'grapes': {'permitted': ['aligote', 'rkatsiteli'], 'unresolved': ['Cabernet'], 'note': 'Aligoté, Rkatsiteli and Cabernet per UkrNOIVI AO No. 14.'},
        'political_note': KHERSON_NOTE,
    },
    {
        'id': 'ua-meganom',
        'local': 'Меганом',
        'translit': 'Meganom',
        'alt': ['Meganom'],
        'level': 'PDO',
        'reg_no': 'AO No. 15',
        'year': 2011,
        'date': '2011-09-26',
        'xy': [35.083, 44.795],
        'geo': ('https://www.geonames.org/692372', 'Sudak / Cape Meganom'),
        'place': 'Cape Meganom near Sudak, Crimea',
        'colours': ['red', 'white'],
        'grapes': None,
        'political_note': CRIMEA_NOTE,
    },
    {
        'id': 'ua-balaklava',
        'local': 'Балаклава',
        'translit': 'Balaklava',
        'alt': ['Balaklava'],
        'level': 'PDO',
        'reg_no': 'AO No. 16',
        'year': 2011,
        'date': '2011-09-26',
        'xy': [33.59942, 44.51118],
        'geo': ('https://www.geonames.org/712930', 'Balaklava'),
        'place': 'Balaklava, Crimea',
        'colours': ['red', 'white', 'sparkling'],
        'grapes': None,
        'political_note': CRIMEA_NOTE,
    },
    {
        'id': 'ua-magarach',
        'local': 'Магарач',
        'translit': 'Magarach',
        'alt': ['Magarach'],
        'level': 'PDO',
        'reg_no': 'AO No. 20',
        'year': 2013,
        'date': '2013-07-25',
        'xy': [34.235, 44.515],
        'geo': ('https://www.geonames.org/698159', 'Vidradne (Otradnoye) / Magarach'),
        'place': 'Magarach Tract near Vidradne, Crimea',
        'colours': ['red', 'white', 'sweet', 'fortified'],
        'grapes': None,
        'political_note': CRIMEA_NOTE,
    },
    {
        'id': 'ua-prydunaiska-bessarabiya',
        'local': 'Придунайська Бессарабія',
        'translit': 'Prydunaiska Bessarabia',
        'alt': ['Prydunaiska Bessarabia'],
        'level': 'PGI',
        'reg_no': 'GI No. 3127',
        'year': 2023,
        'date': '2023-12-20',
        'xy': [28.66861, 45.40559],
        'geo': ('https://www.geonames.org/698107', 'Ozerne (Danube lakes, Odesa Oblast)'),
        'place': 'Danube lakes zone, Odesa Oblast',
        'colours': ['red', 'white', 'sparkling'],
        'grapes': None,
        'political_note': None,
    },
    {
        'id': 'ua-yalpuh',
        'local': 'Ялпуг',
        'translit': 'Yalpuh',
        'alt': ['Yalpuh', 'Yalpug'],
        'level': 'PDO',
        'reg_no': 'AO No. 3128',
        'year': 2023,
        'date': '2023-12-20',
        'xy': [28.61811, 45.67786],
        'geo': ('https://www.geonames.org/711841', 'Bolhrad / Lake Yalpuh'),
        'place': 'Lake Yalpuh (Bolhrad), Odesa Oblast',
        'colours': ['red', 'white'],
        'grapes': {
            'permitted': ['odesskii-chernyi', 'sukholimanskii-belyi'],
            'principal': ['odesskii-chernyi', 'sukholimanskii-belyi'],
            'unresolved': [],
            'note': 'At least 85% Odesa Black (Odesskii Chernyi) for reds and 85% Sukholymanskyi White (Sukholimanskii Belyi) for whites per UkrNOIVI AO No. 3128.',
        },
        'political_note': None,
    },
    {
        'id': 'ua-zakarpattia',
        'local': 'Закарпаття/Закарпатське вино',
        'translit': 'Zakarpattia / Zakarpattia wine',
        'alt': ['Zakarpattia', 'Zakarpatske vyno'],
        'level': 'PGI',
        'reg_no': 'GI No. 3129',
        'year': 2024,
        'date': '2024-05-29',
        'xy': [22.64683, 48.20695],
        'geo': ('https://www.geonames.org/712424', 'Berehove Raion, Zakarpattia Oblast'),
        'place': 'Zakarpattia Oblast (Berehove foothills)',
        'colours': ['red', 'white', 'rose'],
        'grapes': None,
        'political_note': None,
    },
    {
        'id': 'ua-dolyna-frumushyka',
        'local': 'Долина Фрумушика',
        'translit': 'Frumushika Valley',
        'alt': ['Frumushika Valley', 'Dolyna Frumushyka'],
        'level': 'PDO',
        'reg_no': 'AO No. 3132',
        'year': 2024,
        'date': '2024-07-24',
        'xy': [29.433, 46.298],
        'geo': ('https://www.geonames.org/694812', 'Frumushika Valley / Sarata-Tarutyne, Odesa Oblast'),
        'place': 'Frumushika River valley, Odesa Oblast',
        'colours': ['red', 'white', 'rose'],
        'grapes': {
            'permitted': ['cabernet-sauvignon', 'merlot-noir', 'rkatsiteli'],
            'unresolved': ['Tsytronnyi Maharacha'],
            'note': 'Tsytronnyi Maharacha, Rkatsiteli, Merlot and Cabernet Sauvignon per UkrNOIVI AO No. 3132.',
        },
        'political_note': None,
    },
]


def build_ukraine():
    # 1. Promote ua-chabag & ua-acha-abag
    for rid, reg_no, level, eu_id, colours, grapes in [
        (
            'ua-chabag', 'AO No. 3125', 'PDO', 'PDO-UA-03439',
            ['red', 'white', 'sparkling'],
            {'permitted': ['tilki-kuyrugu'], 'unresolved': [], 'note': 'Locally grown grape varieties including native Telti-Kuruk (Tilki Kuyrugu) per UkrNOIVI AO No. 3125.'},
        ),
        (
            'ua-acha-abag', 'GI No. 3126', 'PGI', 'PGI-UA-03461',
            ['red', 'white', 'rose', 'sparkling', 'sweet'],
            None,
        ),
    ]:
        p = REGIONS_DIR / f'{rid}.json'
        d = json.loads(p.read_text('utf8'))
        lbl = f"{d['name']['local']} / {d['name']['translit']}"
        d['classification']['scheme'] = 'Ukraine: State Register of Geographical Indications (UkrNOIVI; Law No. 3928-IX) & EU eAmbrosia application'
        d['classification']['level'] = level
        d['classification']['register_id'] = f'UkrNOIVI {reg_no}'
        d['classification']['status'] = 'registered'
        d['classification']['year_created'] = {
            'value': 2023,
            'unit': 'year',
            'sources': [ukr_src(reg_no, lbl)],
            'note': f'Registered in Ukraine ({reg_no}) on 20 December 2023.',
        }
        d['classification']['governing_body'] = UKRNOIVI_PUB
        d['classification']['status_note'] = (
            f'Registered nationally as {reg_no} (20 December 2023) in Ukraine\'s State Register of Geographical Indications '
            f'(UkrNOIVI; Law No. 3928-IX); EU application {eu_id} pending in eAmbrosia.'
        )
        srcs = d.get('identity_sources') or []
        if not any('sis.nipo.gov.ua' in s.get('url', '') for s in srcs):
            srcs.insert(0, ukr_src(reg_no, lbl))
        d['identity_sources'] = srcs
        d['styles'] = {'colours': colours, 'sources': [ukr_src(reg_no, lbl)]}
        if grapes:
            d['grapes'] = {**grapes, 'sources': [ukr_src(reg_no, lbl)]}
        d['completeness']['missing'] = [m for m in d['completeness'].get('missing', []) if m not in ('sommelier layer', 'grapes')]
        dump_preserving(p, d)

    # 2. Create/update 9 missing UA regions
    for sp in NEW_UA_SPECS:
        p = REGIONS_DIR / f"{sp['id']}.json"
        lbl = f"{sp['local']} / {sp['translit']}"
        src = ukr_src(sp['reg_no'], lbl)
        obj = {
            'id': sp['id'],
            'name': {'local': sp['local'], 'alt': sp['alt'], 'translit': sp['translit']},
            'country': 'UA',
            'parent': None,
            'children': [],
            'classification': {
                'scheme': 'Ukraine: State Register of Geographical Indications (UkrNOIVI; Law No. 3928-IX)',
                'level': sp['level'],
                'eu_type': None,
                'register_id': f"UkrNOIVI {sp['reg_no']}",
                'status': 'registered',
                'year_created': {
                    'value': sp['year'],
                    'unit': 'year',
                    'sources': [src],
                    'note': f"Registered in Ukraine ({sp['reg_no']}) on {sp['date']}.",
                },
                'governing_body': UKRNOIVI_PUB,
                'status_note': f"Registered nationally ({sp['reg_no']}, {sp['date']}) in Ukraine's State Register of Geographical Indications (UkrNOIVI; Law No. 3928-IX).",
            },
            'identity_sources': [src],
            'completeness': {
                'phase': 'index',
                'expert_reviewed': False,
                'missing': ['hierarchy', 'boundary', 'soil units from an official soil map'],
            },
            'location': {
                'boundary_file': None,
                'boundary_source_tier': 'approx',
                'approx': True,
                'resolution': 'approx',
                'centroid': sp['xy'],
                'bbox': bbox_from_xy(sp['xy'][0], sp['xy'][1]),
                'sources': [geo_src(sp['geo'][0], sp['geo'][1])],
                'boundary_note': f"Point at {sp['place']}. Position approximate, no defined boundary in the data.",
            },
            'history': {
                'text': (
                    f"{sp['translit']} ({sp['local']}) is a Ukrainian wine geographical indication in {sp['place']}, "
                    f"entered in Ukraine's State Register of Geographical Indications ({sp['reg_no']}, registered {sp['date']}) "
                    f"administered by UkrNOIVI under Law No. 3928-IX."
                ),
                'key_dates': [{'year': sp['year'], 'event': f"Registered in Ukraine's State Register of Geographical Indications ({sp['reg_no']}, {sp['date']})."}],
                'sources': [src],
            },
            'styles': {'colours': sp['colours'], 'sources': [src]},
        }
        if sp['political_note']:
            obj['political_note'] = sp['political_note']
        if sp['grapes']:
            obj['grapes'] = {**sp['grapes'], 'sources': [src]}
        else:
            obj['gaps'] = {
                'items': [{'what': 'Grape varieties', 'why': f"The checked UkrNOIVI register summary for {sp['translit']} ({sp['reg_no']}) does not list individual permitted grape varieties."}],
                'checks': [],
                'checked': ACC,
            }
        if p.exists():
            prev = json.loads(p.read_text('utf8'))
            if prev.get('gaps'):
                obj['gaps'] = prev['gaps']
        dump_preserving(p, obj, default_indent=1)


def build_georgia_guriis_chkhaveri():
    p = REGIONS_DIR / 'ge-guriis-chkhaveri.json'
    pdf_src = {
        'url': SAKPATENTI_PDF,
        'title': 'Appellation of Origin of Goods: Guriis Chkhaveri (Registration No. 992, 15/12/2026)',
        'publisher': SAKPATENTI_PUB,
        'accessed': ACC,
        'tier': 'official',
    }
    reg_src = {
        'url': SAKPATENTI_REG,
        'title': 'State Registry of Appellations of Origin and Geographical Indications — No. 992 Guriis Chkhaveri',
        'publisher': SAKPATENTI_PUB,
        'accessed': ACC,
        'tier': 'official',
    }
    obj = {
        'id': 'ge-guriis-chkhaveri',
        'name': {'local': 'გურიის ჩხავერი', 'translit': 'Guriis Chkhaveri'},
        'country': 'GE',
        'parent': None,
        'children': [],
        'classification': {
            'scheme': 'Georgia: appellation of origin (Law of Georgia on Vine and Wine; registered by Sakpatenti)',
            'level': 'Appellation of origin',
            'level_local': 'ადგილწარმოშობის დასახელება',
            'eu_type': None,
            'register_id': 'Sakpatenti AO No. 992',
            'status': 'registered',
            'year_created': {
                'value': 2026,
                'unit': 'year',
                'sources': [pdf_src],
                'note': 'Year of registration as an appellation of origin (15 December 2026).',
            },
            'governing_body': 'National Wine Agency of Georgia; Sakpatenti (National Intellectual Property Center)',
            'status_note': 'Registration date as shown by Sakpatenti: 15/12/2026 (Registration No. 992). First wine appellation of origin in Guria (Ozurgeti, Chokhatauri and Lanchkhuti Municipalities).',
        },
        'identity_sources': [reg_src, pdf_src],
        'completeness': {
            'phase': 'partial',
            'expert_reviewed': False,
            'missing': ['boundary', 'soil units from an official soil map'],
        },
        'location': {
            'boundary_file': None,
            'boundary_source_tier': 'approx',
            'approx': True,
            'resolution': 'approx',
            'centroid': [42.23945, 42.01896],
            'bbox': bbox_from_xy(42.23945, 42.01896, d=0.12),
            'sources': [geo_src('https://www.geonames.org/615118/chokhatauri.html', 'Chokhatauri, Guria')],
            'boundary_note': 'Approximate marker in Chokhatauri Municipality, Guria (microzone spans Ozurgeti, Chokhatauri and Lanchkhuti Municipalities at 50–350 m a.s.l.).',
        },
        'grapes': {
            'permitted': [],
            'unresolved': ['Chkhaveri'],
            'note': 'Exclusively Chkhaveri grown in Ozurgeti, Chokhatauri and Lanchkhuti Municipalities; all other varieties are prohibited (Sakpatenti AO No. 992 §1 & §6.1).',
            'rule_text': 'Wine "Guriis Chkhaveri" may be produced exclusively from grapes of the Chkhaveri variety grown in the Guriis Chkhaveri microzone. The use of other grape varieties is prohibited.',
            'sources': [pdf_src],
        },
        'history': {
            'text': (
                'Guriis Chkhaveri (გურიის ჩხავერი) was registered by Sakpatenti as Appellation of Origin No. 992 on '
                '15 December 2026 — the first wine appellation of origin in Guria (Ozurgeti, Chokhatauri and Lanchkhuti '
                'Municipalities) and Georgia\'s 34th registered wine appellation of origin.'
            ),
            'key_dates': [{'year': 2026, 'event': 'Registered as Appellation of Origin No. 992 by Sakpatenti (15 December 2026).'}],
            'sources': [pdf_src, reg_src],
        },
        'styles': {
            'colours': ['white', 'rose', 'red', 'sparkling'],
            'rules': {
                'max_yield_t_ha': 8.0,
                'max_yield_l_t': 650.0,
                'altitude_m': '50-350',
                'min_alcohol_pct': 11.0,
            },
            'sources': [pdf_src],
        },
    }
    if p.exists():
        prev = json.loads(p.read_text('utf8'))
        if prev.get('gaps'):
            obj['gaps'] = prev['gaps']
    dump_preserving(p, obj, default_indent=1)


ESTABLISHED_RS = {
    'rs-knjazhevachki-knjazevac': ('Knjaževac', 'Knjaževački rejon', 2015, 'PDO'),
    'rs-krajinski-krajina': ('Negotinska Krajina', 'Rejon Negotinska Krajina', 2016, 'PDO'),
    'rs-sumadija': ('Šumadija', 'Šumadijski rejon', 2016, 'PDO'),
    'rs-subotichko-khorgoshka-peshchara': ('Subotica', 'Subotički rejon', 2017, 'PDO'),
    'rs-toplichki': ('Toplica', 'Toplički rejon', 2017, 'PDO'),
    'rs-sremski-srem': ('Srem', 'Sremski rejon', 2019, 'PDO'),
    'rs-tri-morave': ('Tri Morave', 'Rejon Tri Morave', 2019, 'PDO'),
    'rs-beogradski-belgrade': ('Beograd', 'Beogradski rejon', 2021, 'PDO'),
    'rs-vojvodina': ('Vojvodina', 'Vinogradarski region Vojvodina', 2024, 'PGI'),
}


def update_serbia():
    rs_files = sorted(REGIONS_DIR.glob('rs-*.json'))
    rs_map = {p.stem: json.loads(p.read_text('utf8')) for p in rs_files}
    switched = 0
    for rid, d in rs_map.items():
        changed = False
        # E4: switch all 67 UK-register-matched rejoni (depth 1) & vinogorja (depth 2) from PGI -> PDO
        if d.get('parent') and d['classification'].get('level') == 'PGI':
            d['classification']['level'] = 'PDO'
            d['classification']['scheme'] = 'Serbia: Wine GI System (Sl. glasnik RS 45/2015 & 18/2024); also UK GI register (DEFRA)'
            sn = d['classification'].get('status_note') or ''
            if 'Serbian Wine GI System' not in sn:
                d['classification']['status_note'] = (
                    (sn + ' ').strip() +
                    ' Classified as PDO-level (K.P.K. / K.G.P.K.) under the Serbian Wine GI System (Sl. glasnik RS 45/2015 & 18/2024).'
                ).strip()
            switched += 1
            changed = True

        # E3a: 9 established Prilog 2 GIs
        if rid in ESTABLISHED_RS:
            ename, rname, yr, elvl = ESTABLISHED_RS[rid]
            sn = d['classification'].get('status_note') or ''
            tag = f'Established Serbian wine GI ({ename}, ministerial decision {yr}; Ministry of Agriculture list of established wine GIs).'
            if 'Ministry of Agriculture Prilog 2 list' in sn:
                sn = sn.replace('Ministry of Agriculture Prilog 2 list', 'Ministry of Agriculture list of established wine GIs')
                d['classification']['status_note'] = sn
                changed = True
            if f'ministerial decision {yr}' not in sn:
                d['classification']['status_note'] = (sn + ' ' + tag).strip() if sn else tag
                changed = True
            if not (d['classification'].get('year_created') or {}).get('value'):
                d['classification']['year_created'] = {
                    'value': yr,
                    'unit': 'year',
                    'note': f'Established as a Serbian wine GI ({ename}, {rname}) by ministerial decision in {yr}.',
                }
                changed = True

        # E3b: rs-banatski-banat post-2024 rename
        if rid == 'rs-banatski-banat':
            if d['name'].get('local') != 'Северно-средње банатски рејон / Северни-средњи Банат':
                d['name']['local'] = 'Северно-средње банатски рејон / Северни-средњи Банат'
                d['name']['translit'] = 'Severno-srednje banatski rejon / Severni-srednji Banat'
                alt = list(d['name'].get('alt') or [])
                for a in ('Банатски/Banat', 'Banatski rejon / Banat'):
                    if a not in alt:
                        alt.append(a)
                d['name']['alt'] = alt
                sn = d['classification'].get('status_note') or ''
                rnote = 'Renamed from Banatski rejon / Banat to Severno-srednje banatski rejon / Severni-srednji Banat under Sl. glasnik RS 18/2024.'
                if '18/2024' not in sn:
                    d['classification']['status_note'] = (sn + ' ' + rnote).strip()
                changed = True

        # Replace legacy Banatski rejon / Banat text inside other RS region files
        raw = json.dumps(d, ensure_ascii=False)
        new_raw = raw.replace('Banatski rejon / Banat (2.5)', 'Severno-srednje banatski rejon / Severni-srednji Banat (2.5; formerly Banatski rejon / Banat)')
        if new_raw != raw:
            d = json.loads(new_raw)
            changed = True

        if changed:
            dump_preserving(REGIONS_DIR / f'{rid}.json', d)

    # Verify exact RS counts: 17 PGI / 99 PDO
    lvls = {}
    for p in rs_files:
        lv = json.loads(p.read_text('utf8'))['classification']['level']
        lvls[lv] = lvls.get(lv, 0) + 1
    assert lvls == {'PGI': 17, 'PDO': 99}, f'Unexpected RS level counts: {lvls}'
    return switched, lvls


def update_withdrawn():
    d = json.loads(WITHDRAWN_P.read_text('utf8'))
    remove_fr = {
        'fr-marsannay', 'fr-vire-clesse', 'fr-pouilly-loche',
        'fr-pouilly-vinzelles', 'fr-chorey-les-beaune', 'fr-saint-romain',
    }
    d['ids']['fr'] = [x for x in d['ids']['fr'] if x not in remove_fr]
    if 'ua' in d['ids']:
        d['ids']['ua'] = [x for x in d['ids']['ua'] if x not in {'ua-chabag', 'ua-acha-abag'}]
        if not d['ids']['ua']:
            del d['ids']['ua']
    dump_preserving(WITHDRAWN_P, d, default_indent=1)


def update_countries():
    countries = json.loads(COUNTRIES_P.read_text('utf8'))
    for row in countries:
        iso = row.get('iso2')
        if iso == 'UA':
            row['region_register'] = {
                'status': 'official_loaded',
                'registers': [
                    f'UkrNOIVI State Register of Geographical Indications (Law No. 3928-IX) - {UKRNOIVI_URL}',
                    'UK GI register (DEFRA), wine GIs protected in the UK',
                    'European Commission eAmbrosia (pending EU applications PDO-UA-03439, PGI-UA-03461)',
                ],
                'note': (
                    '13 Ukrainian wine GIs from the national State Register of Geographical Indications '
                    '(UkrNOIVI; Law No. 3928-IX, in force 1 January 2026): 10 Appellations of Origin '
                    '(PDO: Nos. 2, 7, 13–16, 20, 3125, 3128, 3132) and 3 Geographical Indications '
                    '(PGI: Nos. 3126, 3127, 3129). Two Crimean entries (Nos. 2, 7) are also protected in the '
                    'UK GI register (DEFRA); Chabag (PDO-UA-03439) and Acha-Abag (PGI-UA-03461) have pending EU eAmbrosia applications.'
                ),
            }
        elif iso == 'GE':
            row['region_register']['note'] = (
                '34 appellations of origin (Sakpatenti Nos. 1-5, 787-799, 975-987, 989-990, 992; '
                'No. 988 is not on the list; No. 992 Guriis Chkhaveri registered 15 December 2026). '
                'The 18 also protected in the UK are attached to their entries. '
                'Locations are approximate (village hulls or points from the product specifications).'
            )
        elif iso == 'RS':
            row['region_register']['note'] = (
                'Official Serbian wine rejonizacija (Član 3 & Prilog, Sl. glasnik RS 45/2015 & 18/2024: '
                '17 PGI-level entries including 3 regioni, and 99 PDO-level rejoni/vinogorja; 116 total). '
                '9 established Prilog 2 wine GIs with ministerial decisions: Knjaževac (2015), '
                'Negotinska Krajina (2016), Šumadija (2016), Subotica (2017), Toplica (2017), Srem (2019), '
                'Tri Morave (2019), Beograd (2021), and Vojvodina G.I. (2024). '
                'Banatski rejon / Banat was renamed Severno-srednje banatski rejon / Severni-srednji Banat in 2024 (Sl. glasnik RS 18/2024). '
                'Serbia acceded to the Geneva Act of the WIPO Lisbon Agreement (in force 21 October 2026).'
            )
    dump_preserving(COUNTRIES_P, countries, default_indent=2)


def sync_indexes_and_web():
    # 1. data/regions/index.json
    idx_p = REGIONS_DIR / 'index.json'
    idx = json.loads(idx_p.read_text('utf8'))
    by_id = {x['id']: x for x in idx}
    all_rids = [sp['id'] for sp in NEW_UA_SPECS] + ['ua-chabag', 'ua-acha-abag', 'ge-guriis-chkhaveri'] + [p.stem for p in sorted(REGIONS_DIR.glob('rs-*.json'))]
    for rid in all_rids:
        d = json.loads((REGIONS_DIR / f'{rid}.json').read_text('utf8'))
        cl = d['classification']
        tstr = f"{cl['level']} ({cl['level_local']})" if cl.get('level_local') else cl['level']
        row = {
            'id': rid,
            'name': d['name']['local'],
            'alt': d['name'].get('alt'),
            'translit': d['name'].get('translit'),
            'country': d['country'],
            'type': tstr,
            'status': cl.get('status'),
            'register_id': cl.get('register_id'),
        }
        if rid in by_id:
            by_id[rid].update(row)
        else:
            idx.append(row)
            by_id[rid] = row
    idx.sort(key=lambda x: x['id'])
    dump_preserving(idx_p, idx)

    # 2. data/web/regions.json
    wreg_p = WEB_DIR / 'regions.json'
    wreg = json.loads(wreg_p.read_text('utf8'))
    wby = {x['id']: x for x in wreg}
    max_rk = max(x.get('rk', 0) for x in wreg)
    for rid in all_rids:
        d = json.loads((REGIONS_DIR / f'{rid}.json').read_text('utf8'))
        cl = d['classification']
        loc = d['location']
        if rid in wby:
            wby[rid]['local'] = d['name']['local']
            wby[rid]['tr'] = d['name'].get('translit')
            wby[rid]['alt'] = d['name'].get('alt')
            wby[rid]['lvl'] = cl['level']
            wby[rid]['st'] = cl.get('status')
        else:
            max_rk += 1
            row = {
                'id': rid,
                'local': d['name']['local'],
                'en': None,
                'tr': d['name'].get('translit'),
                'alt': d['name'].get('alt'),
                'c': d['country'],
                'lvl': cl['level'],
                'eu': cl.get('eu_type'),
                'st': cl.get('status'),
                'parent': d.get('parent'),
                'kids': d.get('children') or [],
                'xy': loc['centroid'],
                'bbox': loc['bbox'],
                'bsrc': 'approx',
                'tile': None,
                'rk': max_rk,
            }
            wreg.append(row)
            wby[rid] = row
    wreg.sort(key=lambda x: x['id'])
    dump_preserving(wreg_p, wreg)

    # 3. data/web/facets.json
    wfac_p = WEB_DIR / 'facets.json'
    wfac = json.loads(wfac_p.read_text('utf8'))
    wgrapes = json.loads((WEB_DIR / 'grapes.json').read_text('utf8'))
    for rid in all_rids:
        d = json.loads((REGIONS_DIR / f'{rid}.json').read_text('utf8'))
        cur = wfac.get(rid, {'w': 'old'})
        cur['lvl'] = d['classification']['level']
        cur.setdefault('w', 'old')
        glist = sorted((d.get('grapes') or {}).get('permitted') or [])
        if glist:
            cur['g'] = glist
            cur['sk'] = sorted({SKIN[wgrapes[g][1]] for g in glist if g in wgrapes and wgrapes[g][1] in SKIN})
        cols = (d.get('styles') or {}).get('colours') or []
        if cols:
            cur['col'] = cols
        wfac[rid] = cur
    dump_preserving(wfac_p, wfac)

    # 4. data/web/borders/labels.json
    lbl_p = WEB_DIR / 'borders/labels.json'
    lbl = json.loads(lbl_p.read_text('utf8'))
    lby = {f['properties']['id']: f for f in lbl['features']}
    for rid in all_rids:
        if rid in lby:
            d_tmp = json.loads((REGIONS_DIR / f'{rid}.json').read_text('utf8'))
            lby[rid]['properties']['l'] = d_tmp['classification']['level']
    for rid in [sp['id'] for sp in NEW_UA_SPECS] + ['ge-guriis-chkhaveri', 'rs-banatski-banat', 'ua-chabag', 'ua-acha-abag']:
        d = json.loads((REGIONS_DIR / f'{rid}.json').read_text('utf8'))
        wr = wby[rid]
        disp = d['name'].get('translit') or d['name']['local']
        if rid in lby:
            lby[rid]['properties']['n'] = disp
            lby[rid]['properties']['l'] = d['classification']['level']
        else:
            feat = {
                'type': 'Feature',
                'properties': {
                    'id': rid,
                    'n': disp,
                    'c': d['country'],
                    'l': d['classification']['level'],
                    'd': 0,
                    'rk': wr['rk'],
                    'z': 10.0,
                    'o': 0,
                },
                'geometry': {'type': 'Point', 'coordinates': d['location']['centroid']},
            }
            lbl['features'].append(feat)
            lby[rid] = feat
    lbl['features'].sort(key=lambda f: f['properties']['id'])
    dump_preserving(lbl_p, lbl)

    # 5. data/web/search.json
    ws_p = WEB_DIR / 'search.json'
    ws = json.loads(ws_p.read_text('utf8'))
    sby = {(x.get('k'), x.get('id')): x for x in ws}
    for rid in [sp['id'] for sp in NEW_UA_SPECS] + ['ge-guriis-chkhaveri', 'rs-banatski-banat', 'ua-chabag', 'ua-acha-abag']:
        d = json.loads((REGIONS_DIR / f'{rid}.json').read_text('utf8'))
        t = d['name'].get('translit') or d['name']['local']
        s = d['name']['local'] if d['name'].get('translit') else ''
        keys = {norm_key(t), norm_key(s)}
        for a in (d['name'].get('alt') or []):
            keys.add(norm_key(a))
        nlist = sorted(k for k in keys if k)
        if ('region', rid) in sby:
            sby[('region', rid)]['t'] = t
            sby[('region', rid)]['s'] = s
            sby[('region', rid)]['n'] = nlist
        else:
            ws.append({'k': 'region', 'id': rid, 'c': d['country'], 't': t, 's': s, 'n': nlist})
    dump_preserving(ws_p, ws)

    # 6. Sync grape graph for new/promoted UA regions that list permitted grapes
    touched_ua = ['ua-chabag', 'ua-tavria', 'ua-yalpuh', 'ua-dolyna-frumushyka']
    allowed = {rid: set((json.loads((REGIONS_DIR / f'{rid}.json').read_text('utf8')).get('grapes') or {}).get('permitted') or []) for rid in touched_ua}
    gids = sorted({g for s in allowed.values() for g in s})
    g_index = json.loads((GRAPES_DIR / 'index.json').read_text('utf8'))
    idx_g = {g['id']: g for g in g_index}
    web_fam = json.loads((WEB_DIR / 'families.json').read_text('utf8'))
    ws = json.loads(ws_p.read_text('utf8'))
    find_g = {x['id']: x for x in ws if x.get('k') == 'grape'}
    for gid in gids:
        gp = GRAPES_DIR / f'{gid}.json'
        if not gp.exists():
            continue
        gd = json.loads(gp.read_text('utf8'))
        regs = set(gd.get('regions') or [])
        for rid in touched_ua:
            if gid in allowed[rid]:
                regs.add(rid)
        want = sorted(regs)
        if want != gd.get('regions'):
            gd['regions'] = want
            dump_preserving(gp, gd)
        if gid in wgrapes:
            wgrapes[gid][2] = len(want)
        if gid in idx_g:
            idx_g[gid]['n_regions'] = len(want)
        if gid in find_g and 'w' in find_g[gid]:
            find_g[gid]['w'] = len(want)
        for fam in web_fam.get('families', []):
            for m in fam.get('members', []):
                if m.get('id') == gid:
                    m['regions'] = want
    dump_preserving(GRAPES_DIR / 'index.json', g_index)
    dump_preserving(WEB_DIR / 'grapes.json', wgrapes)
    dump_preserving(WEB_DIR / 'families.json', web_fam)
    dump_preserving(ws_p, ws)


def main():
    update_withdrawn()
    build_ukraine()
    build_georgia_guriis_chkhaveri()
    switched, rs_lvls = update_serbia()
    update_countries()
    sync_indexes_and_web()
    print(f'group_e: UA=13, GE=34, RS switched={switched} ({rs_lvls}), Burgundy 6 un-withdrawn')


if __name__ == '__main__':
    main()
