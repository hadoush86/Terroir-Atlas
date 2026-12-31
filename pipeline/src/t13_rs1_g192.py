"""Tier 13, Serbia Pack 1 — 27 Serbian Wine PGIs (A–K),
group 192 (31 Dec 2026): +27 curated guides (2,313 curated total; Serbia 27/81).

Covers the first 27 alphabetical Serbian wine Protected Geographical Indications (PGIs)
registered on the UK Protected Geographical Food and Drink Names register (DEFRA, GOV.UK,
registered 20 May 2021 under the UK–Serbia Partnership, Trade and Cooperation Agreement):
  Aleksinac, Babicko, Babusnica, Banat, Banat-Tisa, Bela Palanka, Bela Crkva, Belgrade,
  Boljevac, Bor, Branicevo, Brza Palanka, Bustranje, Cacak, Deliblato Sands, Dobric,
  Dubona, Dzervin, Fruska Gora, Grocka, Jagodina, Jelica, Jovac, Southern Banat,
  Nisava-Juzna Morava, Horgos, Kljuc.

Sources (official only, accessed 2026-12-31):
  - UK Protected geographical food and drink names register (Wines PGI, registered 20 May 2021,
    UK–Serbia Partnership, Trade and Cooperation Agreement), Department for Environment,
    Food & Rural Affairs (DEFRA), GOV.UK

Run after t13_au3_g191.py, before build_curated.py. Safe to run again: idempotent.
"""
import json

import batch11_spain_italy as b11
from batch9_usa import ROOT

ACC_RS = '2026-12-31'

RS_UK_REG_INDEX = {
    'url': 'https://www.gov.uk/protected-food-drink-names',
    'title': 'Protected geographical food and drink names register (Wines, Serbia)',
    'publisher': 'Department for Environment, Food & Rural Affairs (DEFRA), GOV.UK',
    'accessed': ACC_RS,
    'tier': 'official',
}


def rs_srcs(slug, reg_name):
    return [
        {
            'url': f'https://www.gov.uk/protected-food-drink-names/{slug}',
            'title': f'Protected geographical food and drink names: {reg_name} (Wines PGI, registered 20 May 2021)',
            'publisher': 'Department for Environment, Food & Rural Affairs (DEFRA), GOV.UK',
            'accessed': ACC_RS,
            'tier': 'official',
        },
        RS_UK_REG_INDEX,
    ]


RS_RULE_BASE = (
    'Protected as a Serbian wine Protected Geographical Indication (PGI) on the UK Protected '
    'Geographical Food and Drink Names register (DEFRA, GOV.UK), registered on 20 May 2021 under '
    'the Partnership, Trade and Cooperation Agreement between the United Kingdom and the Republic '
    'of Serbia. Detailed national production rules (permitted varieties, yields and analytical '
    'thresholds) are governed by Serbia’s national wine register and product specifications, '
    'which are not published on the UK GI register page.'
)

RS_NO_GRAPE = (
    'The checked UK Geographical Indication register (DEFRA, GOV.UK) lists no prescribed grape '
    'varieties for this Serbian PGI; authorised cultivars are governed by Serbia’s national '
    'product specification.'
)

# Each entry:
#   id, display_en, reg_name, uk_slug, try_list, aliases
RS_PACK1 = [
    (
        'rs-aleksinachki-aleksinac', 'Aleksinac', 'Алексиначки/Aleksinac',
        'alieksinachki-slash-aleksinac',
        [
            {'id': 'rs-juzhnomoravski', 'why': 'Serbian wine PGI in the Nišava–South Morava basin'},
            {'id': 'rs-jagodinski-jagodina', 'why': 'Serbian Morava valley wine PGI'},
            {'id': 'rs-frushkogorsko', 'why': 'Major Serbian wine PGI'},
        ],
        ['Aleksinac', 'Aleksinački', 'Алексиначки', 'Алексиначки/Aleksinac'],
    ),
    (
        'rs-babichko-babicko', 'Babicko', 'Бабичко/Babicko',
        'babichko-slash-babicko',
        [
            {'id': 'rs-juzhnomoravski', 'why': 'Serbian wine PGI in southern Serbia'},
            {'id': 'rs-dobrichko-dobric', 'why': 'Fellow Serbian wine PGI'},
            {'id': 'rs-frushkogorsko', 'why': 'Major Serbian wine PGI'},
        ],
        ['Babicko', 'Babičko', 'Бабичко', 'Бабичко/Babicko'],
    ),
    (
        'rs-babushnichko-babusnica', 'Babusnica', 'Бабушничко/Babusnica',
        'babushnichko-slash-babusnica',
        [
            {'id': 'rs-belopalanachko-bela-palanka', 'why': 'Neighbouring southeastern Serbian wine PGI'},
            {'id': 'rs-juzhnomoravski', 'why': 'Southeastern Serbian wine PGI'},
            {'id': 'rs-frushkogorsko', 'why': 'Major Serbian wine PGI'},
        ],
        ['Babusnica', 'Babušnica', 'Babušničko', 'Бабушничко', 'Бабушничко/Babusnica'],
    ),
    (
        'rs-banatski-banat', 'Banat', 'Банатски/Banat',
        'banatski-slash-banat',
        [
            {'id': 'rs-juzhnobanatski-southern-banat', 'why': 'Southern Banat Serbian wine PGI'},
            {'id': 'rs-banatsko-potisko-banat-tisa', 'why': 'Banat-Tisa Serbian wine PGI'},
            {'id': 'rs-deliblatska-peshchara-deliblato-sands', 'why': 'Deliblato Sands Serbian wine PGI'},
        ],
        ['Banat', 'Banatski', 'Банатски', 'Банатски/Banat'],
    ),
    (
        'rs-banatsko-potisko-banat-tisa', 'Banat-Tisa', 'Банатско-потиско/Banat-Tisa',
        'banatsko-potisko-slash-banat-tisa',
        [
            {'id': 'rs-banatski-banat', 'why': 'Banat Serbian wine PGI'},
            {'id': 'rs-juzhnobanatski-southern-banat', 'why': 'Southern Banat Serbian wine PGI'},
            {'id': 'rs-khorgoshko', 'why': 'Northern Vojvodina Serbian wine PGI'},
        ],
        ['Banat-Tisa', 'Banatsko-potisko', 'Банатско-потиско', 'Банатско-потиско/Banat-Tisa'],
    ),
    (
        'rs-belopalanachko-bela-palanka', 'Bela Palanka', 'Белопаланачко/Bela Palanka',
        'bielopalanachko-slash-bela-palanka',
        [
            {'id': 'rs-babushnichko-babusnica', 'why': 'Neighbouring southeastern Serbian wine PGI'},
            {'id': 'rs-juzhnomoravski', 'why': 'Southeastern Serbian wine PGI'},
            {'id': 'rs-aleksinachki-aleksinac', 'why': 'Fellow Serbian wine PGI'},
        ],
        ['Bela Palanka', 'Belopalanačko', 'Белопаланачко', 'Белопаланачко/Bela Palanka'],
    ),
    (
        'rs-belotsrkvansko-bela-crkva', 'Bela Crkva', 'Белоцркванско/Bela Crkva',
        'bielotsrkvansko-slash-bela-crkva',
        [
            {'id': 'rs-juzhnobanatski-southern-banat', 'why': 'Southern Banat Serbian wine PGI'},
            {'id': 'rs-deliblatska-peshchara-deliblato-sands', 'why': 'Neighbouring Banat sands wine PGI'},
            {'id': 'rs-banatski-banat', 'why': 'Banat Serbian wine PGI'},
        ],
        ['Bela Crkva', 'Belocrkvansko', 'Белоцркванско', 'Белоцркванско/Bela Crkva'],
    ),
    (
        'rs-beogradski-belgrade', 'Belgrade', 'Београдски/Belgrade',
        'bieoghradski-slash-belgrade',
        [
            {'id': 'rs-grochansko-grocka', 'why': 'Belgrade-area Serbian wine PGI'},
            {'id': 'rs-dubonsko-dubona', 'why': 'Belgrade-area Serbian wine PGI'},
            {'id': 'rs-frushkogorsko', 'why': 'Neighbouring Fruška Gora Serbian wine PGI'},
        ],
        ['Belgrade', 'Beogradski', 'Београдски', 'Београдски/Belgrade'],
    ),
    (
        'rs-boljevachko-boljevac', 'Boljevac', 'Бољевачко/Boljevac',
        'boljievachko-slash-boljevac',
        [
            {'id': 'rs-borsko-bor', 'why': 'Neighbouring eastern Serbian wine PGI'},
            {'id': 'rs-dzhervinsko', 'why': 'Eastern Serbian wine PGI'},
            {'id': 'rs-kljuchko-kljuc', 'why': 'Eastern Serbian Danube wine PGI'},
        ],
        ['Boljevac', 'Boljevačko', 'Бољевачко', 'Бољевачко/Boljevac'],
    ),
    (
        'rs-borsko-bor', 'Bor', 'Борско/Bor',
        'borsko-slash-bor',
        [
            {'id': 'rs-boljevachko-boljevac', 'why': 'Neighbouring eastern Serbian wine PGI'},
            {'id': 'rs-brzopalanachko-brza-palanka', 'why': 'Eastern Serbian Danube wine PGI'},
            {'id': 'rs-kljuchko-kljuc', 'why': 'Eastern Serbian Danube wine PGI'},
        ],
        ['Bor', 'Borsko', 'Борско', 'Борско/Bor'],
    ),
    (
        'rs-branichevsko-branicevo', 'Branicevo', 'Браничевско/Branicevo',
        'branichievsko-slash-branicevo',
        [
            {'id': 'rs-beogradski-belgrade', 'why': 'Neighbouring Serbian Danube wine PGI'},
            {'id': 'rs-borsko-bor', 'why': 'Eastern Serbian wine PGI'},
            {'id': 'rs-banatski-banat', 'why': 'Northern Serbian wine PGI across the Danube'},
        ],
        ['Branicevo', 'Braničevo', 'Braničevsko', 'Браничевско', 'Браничевско/Branicevo'],
    ),
    (
        'rs-brzopalanachko-brza-palanka', 'Brza Palanka', 'Брзопаланачко/Brza Palanka',
        'brzopalanachko-slash-brza-palanka',
        [
            {'id': 'rs-kljuchko-kljuc', 'why': 'Neighbouring eastern Serbian Danube wine PGI'},
            {'id': 'rs-borsko-bor', 'why': 'Eastern Serbian wine PGI'},
            {'id': 'rs-boljevachko-boljevac', 'why': 'Eastern Serbian wine PGI'},
        ],
        ['Brza Palanka', 'Brzopalanačko', 'Брзопаланачко', 'Брзопаланачко/Brza Palanka'],
    ),
    (
        'rs-bushtranjsko-bustranje', 'Bustranje', 'Буштрањско/Bustranje',
        'bushtranjsko-slash-bustranje',
        [
            {'id': 'rs-juzhnomoravski', 'why': 'Southern Serbian wine PGI'},
            {'id': 'rs-babichko-babicko', 'why': 'Southern Serbian wine PGI'},
            {'id': 'rs-dobrichko-dobric', 'why': 'Southern Serbian wine PGI'},
        ],
        ['Bustranje', 'Buštranjsko', 'Буштрањско', 'Буштрањско/Bustranje'],
    ),
    (
        'rs-chachanski', 'Cacak', 'Чачански / Cacak',
        'chachanski-slash-cacak',
        [
            {'id': 'rs-jelichko-jelica', 'why': 'Neighbouring Western Morava Serbian wine PGI'},
            {'id': 'rs-jagodinski-jagodina', 'why': 'Central Serbian wine PGI'},
            {'id': 'rs-beogradski-belgrade', 'why': 'Northern central Serbian wine PGI'},
        ],
        ['Cacak', 'Čačak', 'Čačanski', 'Чачански', 'Чачански / Cacak'],
    ),
    (
        'rs-deliblatska-peshchara-deliblato-sands', 'Deliblato Sands', 'Делиблатска пешчара/Deliblato Sands',
        'dieliblatska-pieshchara-slash-deliblato-sands',
        [
            {'id': 'rs-juzhnobanatski-southern-banat', 'why': 'Southern Banat Serbian wine PGI'},
            {'id': 'rs-belotsrkvansko-bela-crkva', 'why': 'Neighbouring Southern Banat wine PGI'},
            {'id': 'rs-banatski-banat', 'why': 'Banat Serbian wine PGI'},
        ],
        ['Deliblato Sands', 'Deliblatska peščara', 'Делиблатска пешчара', 'Делиблатска пешчара/Deliblato Sands'],
    ),
    (
        'rs-dobrichko-dobric', 'Dobric', 'Добричко/Dobric',
        'dobrichko-slash-dobric',
        [
            {'id': 'rs-juzhnomoravski', 'why': 'Southern Serbian wine PGI'},
            {'id': 'rs-aleksinachki-aleksinac', 'why': 'Neighbouring southern Serbian wine PGI'},
            {'id': 'rs-babichko-babicko', 'why': 'Southern Serbian wine PGI'},
        ],
        ['Dobric', 'Dobrič', 'Dobričko', 'Добричко', 'Добричко/Dobric'],
    ),
    (
        'rs-dubonsko-dubona', 'Dubona', 'Дубонско/Dubona',
        'dubonsko-slash-dubona',
        [
            {'id': 'rs-beogradski-belgrade', 'why': 'Belgrade Serbian wine PGI'},
            {'id': 'rs-grochansko-grocka', 'why': 'Neighbouring Belgrade-area Serbian wine PGI'},
            {'id': 'rs-jagodinski-jagodina', 'why': 'Central Serbian wine PGI'},
        ],
        ['Dubona', 'Dubonsko', 'Дубонско', 'Дубонско/Dubona'],
    ),
    (
        'rs-dzhervinsko', 'Dzervin', 'Џервинско / Dzervin',
        'dzhiervinsko-slash-dzervin',
        [
            {'id': 'rs-boljevachko-boljevac', 'why': 'Neighbouring eastern Serbian wine PGI'},
            {'id': 'rs-borsko-bor', 'why': 'Eastern Serbian wine PGI'},
            {'id': 'rs-juzhnomoravski', 'why': 'Southern Serbian wine PGI'},
        ],
        ['Dzervin', 'Džervin', 'Džervinsko', 'Џервинско', 'Џервинско / Dzervin'],
    ),
    (
        'rs-frushkogorsko', 'Fruska Gora', 'Фрушкогорско / Fruska Gora',
        'frushkoghorsko-slash-fruska-gora',
        [
            {'id': 'rs-beogradski-belgrade', 'why': 'Neighbouring Belgrade Serbian wine PGI'},
            {'id': 'rs-banatski-banat', 'why': 'Vojvodina Serbian wine PGI'},
            {'id': 'rs-khorgoshko', 'why': 'Northern Vojvodina Serbian wine PGI'},
        ],
        ['Fruska Gora', 'Fruška Gora', 'Fruškogorsko', 'Фрушкогорско', 'Фрушкогорско / Fruska Gora'],
    ),
    (
        'rs-grochansko-grocka', 'Grocka', 'Грочанско/Grocka',
        'grochansko-slash-grocka',
        [
            {'id': 'rs-beogradski-belgrade', 'why': 'Belgrade Serbian wine PGI'},
            {'id': 'rs-dubonsko-dubona', 'why': 'Neighbouring Belgrade-area Serbian wine PGI'},
            {'id': 'rs-branichevsko-branicevo', 'why': 'Downstream Danube Serbian wine PGI'},
        ],
        ['Grocka', 'Gročansko', 'Грочанско', 'Грочанско/Grocka'],
    ),
    (
        'rs-jagodinski-jagodina', 'Jagodina', 'Јагодински/Jagodina',
        'jaghodinski-slash-jagodina',
        [
            {'id': 'rs-jovachko-jovac', 'why': 'Neighbouring central Serbian wine PGI'},
            {'id': 'rs-chachanski', 'why': 'Central-western Serbian wine PGI'},
            {'id': 'rs-beogradski-belgrade', 'why': 'Northern Serbian wine PGI'},
        ],
        ['Jagodina', 'Jagodinski', 'Јагодински', 'Јагодински/Jagodina'],
    ),
    (
        'rs-jelichko-jelica', 'Jelica', 'Јеличко/Jelica',
        'jielichko-slash-jelica',
        [
            {'id': 'rs-chachanski', 'why': 'Neighbouring Čačak Serbian wine PGI'},
            {'id': 'rs-jagodinski-jagodina', 'why': 'Central Serbian wine PGI'},
            {'id': 'rs-beogradski-belgrade', 'why': 'Northern Serbian wine PGI'},
        ],
        ['Jelica', 'Jeličko', 'Јеличко', 'Јеличко/Jelica'],
    ),
    (
        'rs-jovachko-jovac', 'Jovac', 'Јовачко/Jovac',
        'jovachko-slash-jovac',
        [
            {'id': 'rs-jagodinski-jagodina', 'why': 'Neighbouring Jagodina Serbian wine PGI'},
            {'id': 'rs-aleksinachki-aleksinac', 'why': 'Southern Morava Serbian wine PGI'},
            {'id': 'rs-beogradski-belgrade', 'why': 'Northern Serbian wine PGI'},
        ],
        ['Jovac', 'Jovačko', 'Јовачко', 'Јовачко/Jovac'],
    ),
    (
        'rs-juzhnobanatski-southern-banat', 'Southern Banat', 'Јужнобанатски/Southern Banat',
        'juzhnobanatski-slash-southern-banat',
        [
            {'id': 'rs-banatski-banat', 'why': 'Banat Serbian wine PGI'},
            {'id': 'rs-deliblatska-peshchara-deliblato-sands', 'why': 'Deliblato Sands Serbian wine PGI'},
            {'id': 'rs-belotsrkvansko-bela-crkva', 'why': 'Bela Crkva Serbian wine PGI'},
        ],
        ['Southern Banat', 'Južnobanatski', 'Јужнобанатски', 'Јужнобанатски/Southern Banat'],
    ),
    (
        'rs-juzhnomoravski', 'Nisava-Juzna Morava', 'Нишавско- jужноморавски / Nisava-Juzna Morava',
        'nishavsko-juzhnomoravski-slash-nisava-juzna-morava',
        [
            {'id': 'rs-aleksinachki-aleksinac', 'why': 'Neighbouring Morava Serbian wine PGI'},
            {'id': 'rs-belopalanachko-bela-palanka', 'why': 'Nišava-area Serbian wine PGI'},
            {'id': 'rs-dobrichko-dobric', 'why': 'Southern Serbian wine PGI'},
        ],
        ['Nisava-Juzna Morava', 'Nišavsko-južnomoravski', 'Нишавско-јужноморавски', 'Južnomoravski'],
    ),
    (
        'rs-khorgoshko', 'Horgos', 'Хоргошко / Horgos',
        'khorghoshko-slash-horgos',
        [
            {'id': 'rs-banatsko-potisko-banat-tisa', 'why': 'Northern Vojvodina Tisa Serbian wine PGI'},
            {'id': 'rs-banatski-banat', 'why': 'Vojvodina Banat Serbian wine PGI'},
            {'id': 'rs-frushkogorsko', 'why': 'Vojvodina Fruška Gora Serbian wine PGI'},
        ],
        ['Horgos', 'Horgoš', 'Horgoško', 'Хоргошко', 'Хоргошко / Horgos'],
    ),
    (
        'rs-kljuchko-kljuc', 'Kljuc', 'Кључко/Kljuc',
        'kljuchko-slash-kljuc',
        [
            {'id': 'rs-brzopalanachko-brza-palanka', 'why': 'Neighbouring eastern Serbian Danube wine PGI'},
            {'id': 'rs-borsko-bor', 'why': 'Eastern Serbian wine PGI'},
            {'id': 'rs-boljevachko-boljevac', 'why': 'Eastern Serbian wine PGI'},
        ],
        ['Kljuc', 'Ključ', 'Ključko', 'Кључко', 'Кључко/Kljuc'],
    ),
]


def apply_regions_and_search():
    sp = ROOT / 'data/web/search.json'
    sj = json.loads(sp.read_text('utf8'))
    by_s = {(x['k'], x['id']): x for x in sj}

    for (rid, disp, reg_name, slug, _trylist, aliases) in RS_PACK1:
        p = ROOT / f'data/regions/{rid}.json'
        d = json.loads(p.read_text('utf8'))
        srcs = rs_srcs(slug, reg_name)
        d['history'] = {
            'text': (
                f'{reg_name} ({disp}) is a Serbian wine Protected Geographical Indication (PGI) '
                f'registered on the UK Protected Geographical Food and Drink Names register on '
                f'20 May 2021 under the UK–Serbia Partnership, Trade and Cooperation Agreement.'
            ),
            'key_dates': [
                {'year': 2021, 'event': f'Registered as a protected Serbian wine PGI ({reg_name}) in the UK GI register (20 May 2021, UK–Serbia trade agreement)'},
            ],
            'sources': srcs,
        }
        p.write_text(json.dumps(d, ensure_ascii=False, indent=1), 'utf8')

        if ('region', rid) in by_s:
            se = by_s['region', rid]
            norms = list(se.get('n', []))
            for a in aliases:
                na = b11.norm(a)
                if na not in norms:
                    norms.append(na)
            se['n'] = norms

    sp.write_text(json.dumps(sj, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    apply_regions_and_search()
    print(f'{len(RS_PACK1)} Serbia Pack 1 wine PGIs updated')
