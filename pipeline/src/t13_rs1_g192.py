"""Tier 13, Serbia Pack 1 — 27 Serbian Wine Appellations (A–K),
group 192 (31 Dec 2026) + group 193 alignment (ta-v10-403): 27 curated guides (2,313 curated total).

Covers the first 27 alphabetical Serbian wine names registered on the UK Protected
Geographical Food and Drink Names register (DEFRA, GOV.UK, registered 20 May 2021 under
the UK–Serbia Partnership, Trade and Cooperation Agreement), aligned with Serbia's official
national wine classification:
  - 4 legacy UK-registered PGIs with no current Serbian appellation counterpart under the
    2015 rejonizacija: Banat-Tisa, Dobrič, Džervin, Nišava-Južna Morava.
  - 4 current official Serbian rejoni (PDO-level eligible, K.P.K./K.G.P.K.):
    Banat (2.5), Beograd (1.12), Čačansko-kraljevački / Čačak – Kraljevo (1.10),
    Južnobanatski / Južni Banat (2.6).
  - 19 current official Serbian vinogorja (PDO-level eligible, K.P.K./K.G.P.K.):
    Aleksinac (1.6.2), Babičko (1.8.1), Babušnica (1.7.3), Bela Palanka (1.7.1),
    Bela Crkva (2.6.2), Boljevac (1.3.2), Bor (1.3.1), Braničevo (1.4.1),
    Brza Palanka (1.2.2), Buštranje (1.9.3), Deliblatska peščara (2.6.3),
    Dubona (1.12.4), Fruška gora (2.1.1), Grocka (1.12.2), Jagodina (1.11.2),
    Jelica (1.10.2), Jovac (1.11.3), Horgoš (2.2.3), Ključ (1.2.1).

Sources (official only, accessed 2026-12-31):
  - UK Protected geographical food and drink names register (Wines PGI, registered 20 May 2021,
    UK–Serbia Partnership, Trade and Cooperation Agreement), Department for Environment,
    Food & Rural Affairs (DEFRA), GOV.UK
  - Prilog 2: Nazivi vinogradarskih geografskih proizvodnih područja u Republici Srbiji koji
    mogu da se koriste kao oznake geografskog porekla (Pravilnik o rejonizaciji vinogradarskih
    geografskih proizvodnih područja Srbije, Službeni glasnik RS, br. 45/2015 & 18/2024), FAOLEX
  - Pravilnik o uslovima za priznavanje, postupku priznavanja oznaka za mirna vina i neka
    specijalna vina sa geografskim poreklom (Službeni glasnik RS, br. 121/2012 & 102/2014), FAOLEX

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

RS_REJ_FAO = {
    'url': 'https://faolex.fao.org/docs/pdf/srb142166-1.pdf',
    'title': 'Prilog 2: Official wine-growing geographical production areas of the Republic of Serbia eligible as geographical indications (Pravilnik o rejonizaciji, Sl. glasnik RS, br. 45/2015 & 18/2024)',
    'publisher': 'Ministry of Agriculture of the Republic of Serbia (via FAOLEX, FAO)',
    'accessed': ACC_RS,
    'tier': 'official',
}

RS_GI_FAO = {
    'url': 'https://faolex.fao.org/docs/pdf/srb142153.pdf',
    'title': 'Rulebook on conditions and procedure for recognition of designations for still wines and certain special wines with geographical origin (Sl. glasnik RS, br. 121/2012 & 102/2014)',
    'publisher': 'Ministry of Agriculture of the Republic of Serbia (via FAOLEX, FAO)',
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
        RS_REJ_FAO,
        RS_GI_FAO,
        RS_UK_REG_INDEX,
    ]


RS_LEGACY_STATUS = (
    'UK-registered PGI (DEFRA, 20 May 2021) with no current Serbian appellation counterpart '
    'under the 2015 rejonizacija.'
)

RS_LEVEL_RULE = (
    'In Serbia’s national wine GI framework (Sl. glasnik RS, br. 121/2012 & 102/2014), only '
    'the three wine-growing regions (regioni: Centralna Srbija, Vojvodina, Kosovo i Metohija) '
    'are PGI-level designations (G.I.); rejoni and vinogorja are PDO-level eligible names '
    '(K.P.K. / K.G.P.K.). Listing in Prilog 2 of the 2015 rejonizacija makes a name eligible '
    'for PDO establishment (ustanovljavanje) by Ministry decision and does not by itself mean '
    'that a PDO has been established.'
)

RS_NO_GRAPE_CURRENT = (
    'Neither the UK Geographical Indication register (DEFRA, GOV.UK) nor Prilog 2 of Serbia’s '
    '2015 rejonizacija prescribes a fixed grape variety list for this appellation; permitted '
    'cultivars are set in the relevant national product specification if a PDO is established.'
)

RS_NO_GRAPE_LEGACY = (
    'The checked UK Geographical Indication register (DEFRA, GOV.UK) lists no prescribed grape '
    'varieties for this UK-registered PGI, and it has no current Serbian appellation counterpart '
    'under the 2015 rejonizacija.'
)

# Each entry:
#   id, display_en, reg_name, uk_slug, kind ('legacy'|'rejon'|'vinogorje'),
#   rs_official (Prilog 2 name or None for legacy),
#   rs_parent_label (Prilog 2 parent area text or None for legacy),
#   try_list, aliases
RS_PACK1 = [
    (
        'rs-aleksinachki-aleksinac', 'Aleksinac', 'Алексиначки/Aleksinac',
        'alieksinachki-slash-aleksinac',
        'vinogorje', 'Aleksinačko vinogorje / Aleksinac (1.6.2)', 'Niški rejon (Centralna Srbija)',
        [
            {'id': 'rs-juzhnomoravski', 'why': 'Legacy UK-registered Serbian wine PGI in the Nišava–South Morava basin'},
            {'id': 'rs-jagodinski-jagodina', 'why': 'Central Serbian Morava valley vinogorje'},
            {'id': 'rs-frushkogorsko', 'why': 'Well-known Serbian vinogorje in Vojvodina'},
        ],
        ['Aleksinac', 'Aleksinački', 'Aleksinačko vinogorje', 'Алексиначки', 'Алексиначки/Aleksinac'],
    ),
    (
        'rs-babichko-babicko', 'Babicko', 'Бабичко/Babicko',
        'babichko-slash-babicko',
        'vinogorje', 'Babičko vinogorje / Babičko (1.8.1)', 'Leskovački rejon (Centralna Srbija)',
        [
            {'id': 'rs-juzhnomoravski', 'why': 'Legacy UK-registered Serbian wine PGI in southern Serbia'},
            {'id': 'rs-dobrichko-dobric', 'why': 'Nearby legacy UK-registered Serbian wine PGI'},
            {'id': 'rs-frushkogorsko', 'why': 'Well-known Serbian vinogorje in Vojvodina'},
        ],
        ['Babicko', 'Babičko', 'Babičko vinogorje', 'Бабичко', 'Бабичко/Babicko'],
    ),
    (
        'rs-babushnichko-babusnica', 'Babusnica', 'Бабушничко/Babusnica',
        'babushnichko-slash-babusnica',
        'vinogorje', 'Babušničko vinogorje / Babušnica (1.7.3)', 'Nišavski rejon (Centralna Srbija)',
        [
            {'id': 'rs-belopalanachko-bela-palanka', 'why': 'Fellow Nišavski rejon vinogorje in southeastern Serbia'},
            {'id': 'rs-juzhnomoravski', 'why': 'Legacy UK-registered Serbian wine PGI in southeastern Serbia'},
            {'id': 'rs-frushkogorsko', 'why': 'Well-known Serbian vinogorje in Vojvodina'},
        ],
        ['Babusnica', 'Babušnica', 'Babušničko', 'Babušničko vinogorje', 'Бабушничко', 'Бабушничко/Babusnica'],
    ),
    (
        'rs-banatski-banat', 'Banat', 'Банатски/Banat',
        'banatski-slash-banat',
        'rejon', 'Banatski rejon / Banat (2.5)', 'Vinogradarski region Vojvodina',
        [
            {'id': 'rs-juzhnobanatski-southern-banat', 'why': 'Neighbouring Southern Banat rejon in Vojvodina'},
            {'id': 'rs-banatsko-potisko-banat-tisa', 'why': 'Legacy UK-registered Banat-Tisa wine PGI'},
            {'id': 'rs-deliblatska-peshchara-deliblato-sands', 'why': 'Southern Banat vinogorje in Vojvodina'},
        ],
        ['Banat', 'Banatski', 'Banatski rejon', 'Банатски', 'Банатски/Banat'],
    ),
    (
        'rs-banatsko-potisko-banat-tisa', 'Banat-Tisa', 'Банатско-потиско/Banat-Tisa',
        'banatsko-potisko-slash-banat-tisa',
        'legacy', None, None,
        [
            {'id': 'rs-banatski-banat', 'why': 'Current Banatski rejon in Vojvodina'},
            {'id': 'rs-juzhnobanatski-southern-banat', 'why': 'Current Južnobanatski rejon in Vojvodina'},
            {'id': 'rs-khorgoshko', 'why': 'Northern Vojvodina vinogorje'},
        ],
        ['Banat-Tisa', 'Banatsko-potisko', 'Банатско-потиско', 'Банатско-потиско/Banat-Tisa'],
    ),
    (
        'rs-belopalanachko-bela-palanka', 'Bela Palanka', 'Белопаланачко/Bela Palanka',
        'bielopalanachko-slash-bela-palanka',
        'vinogorje', 'Belopalanačko vinogorje / Bela Palanka (1.7.1)', 'Nišavski rejon (Centralna Srbija)',
        [
            {'id': 'rs-babushnichko-babusnica', 'why': 'Fellow Nišavski rejon vinogorje in southeastern Serbia'},
            {'id': 'rs-juzhnomoravski', 'why': 'Legacy UK-registered Serbian wine PGI in southeastern Serbia'},
            {'id': 'rs-aleksinachki-aleksinac', 'why': 'Neighbouring Niški rejon vinogorje'},
        ],
        ['Bela Palanka', 'Belopalanačko', 'Belopalanačko vinogorje', 'Белопаланачко', 'Белопаланачко/Bela Palanka'],
    ),
    (
        'rs-belotsrkvansko-bela-crkva', 'Bela Crkva', 'Белоцркванско/Bela Crkva',
        'bielotsrkvansko-slash-bela-crkva',
        'vinogorje', 'Belocrkvansko vinogorje / Bela Crkva (2.6.2)', 'Južnobanatski rejon (Vojvodina)',
        [
            {'id': 'rs-juzhnobanatski-southern-banat', 'why': 'Parent Južnobanatski rejon in Vojvodina'},
            {'id': 'rs-deliblatska-peshchara-deliblato-sands', 'why': 'Fellow Južnobanatski rejon vinogorje'},
            {'id': 'rs-banatski-banat', 'why': 'Neighbouring Banatski rejon in Vojvodina'},
        ],
        ['Bela Crkva', 'Belocrkvansko', 'Belocrkvansko vinogorje', 'Белоцркванско', 'Белоцркванско/Bela Crkva'],
    ),
    (
        'rs-beogradski-belgrade', 'Belgrade', 'Београдски/Belgrade',
        'bieoghradski-slash-belgrade',
        'rejon', 'Beogradski rejon / Beograd (1.12)', 'Vinogradarski region Centralna Srbija',
        [
            {'id': 'rs-grochansko-grocka', 'why': 'Vinogorje within Beogradski rejon'},
            {'id': 'rs-dubonsko-dubona', 'why': 'Vinogorje within Beogradski rejon'},
            {'id': 'rs-frushkogorsko', 'why': 'Neighbouring Fruška gora vinogorje in Vojvodina'},
        ],
        ['Belgrade', 'Beograd', 'Beogradski', 'Beogradski rejon', 'Београдски', 'Београдски/Belgrade'],
    ),
    (
        'rs-boljevachko-boljevac', 'Boljevac', 'Бољевачко/Boljevac',
        'boljievachko-slash-boljevac',
        'vinogorje', 'Boljevačko vinogorje / Boljevac (1.3.2)', 'Knjaževački rejon (Centralna Srbija)',
        [
            {'id': 'rs-borsko-bor', 'why': 'Fellow Knjaževački rejon vinogorje in eastern Serbia'},
            {'id': 'rs-dzhervinsko', 'why': 'Legacy UK-registered eastern Serbian wine PGI'},
            {'id': 'rs-kljuchko-kljuc', 'why': 'Eastern Serbian Danube vinogorje'},
        ],
        ['Boljevac', 'Boljevačko', 'Boljevačko vinogorje', 'Бољевачко', 'Бољевачко/Boljevac'],
    ),
    (
        'rs-borsko-bor', 'Bor', 'Борско/Bor',
        'borsko-slash-bor',
        'vinogorje', 'Borsko vinogorje / Bor (1.3.1)', 'Knjaževački rejon (Centralna Srbija)',
        [
            {'id': 'rs-boljevachko-boljevac', 'why': 'Fellow Knjaževački rejon vinogorje in eastern Serbia'},
            {'id': 'rs-brzopalanachko-brza-palanka', 'why': 'Neighbouring eastern Serbian Danube vinogorje'},
            {'id': 'rs-kljuchko-kljuc', 'why': 'Eastern Serbian Danube vinogorje'},
        ],
        ['Bor', 'Borsko', 'Borsko vinogorje', 'Борско', 'Борско/Bor'],
    ),
    (
        'rs-branichevsko-branicevo', 'Branicevo', 'Браничевско/Branicevo',
        'branichievsko-slash-branicevo',
        'vinogorje', 'Braničevsko vinogorje / Braničevo (1.4.1)', 'Mlavski rejon (Centralna Srbija)',
        [
            {'id': 'rs-beogradski-belgrade', 'why': 'Upstream Danube rejon in Centralna Srbija'},
            {'id': 'rs-borsko-bor', 'why': 'Eastern Serbian vinogorje'},
            {'id': 'rs-banatski-banat', 'why': 'Vojvodina rejon across the Danube'},
        ],
        ['Branicevo', 'Braničevo', 'Braničevsko', 'Braničevsko vinogorje', 'Браничевско', 'Браничевско/Branicevo'],
    ),
    (
        'rs-brzopalanachko-brza-palanka', 'Brza Palanka', 'Брзопаланачко/Brza Palanka',
        'brzopalanachko-slash-brza-palanka',
        'vinogorje', 'Brzopalanačko vinogorje / Brza Palanka (1.2.2)', 'Rejon Negotinska Krajina (Centralna Srbija)',
        [
            {'id': 'rs-kljuchko-kljuc', 'why': 'Fellow Negotinska Krajina Danube vinogorje'},
            {'id': 'rs-borsko-bor', 'why': 'Neighbouring eastern Serbian vinogorje'},
            {'id': 'rs-boljevachko-boljevac', 'why': 'Eastern Serbian vinogorje'},
        ],
        ['Brza Palanka', 'Brzopalanačko', 'Brzopalanačko vinogorje', 'Брзопаланачко', 'Брзопаланачко/Brza Palanka'],
    ),
    (
        'rs-bushtranjsko-bustranje', 'Bustranje', 'Буштрањско/Bustranje',
        'bushtranjsko-slash-bustranje',
        'vinogorje', 'Buštranjsko vinogorje / Buštranje (1.9.3)', 'Vranjski rejon (Centralna Srbija)',
        [
            {'id': 'rs-juzhnomoravski', 'why': 'Legacy UK-registered southern Serbian wine PGI'},
            {'id': 'rs-babichko-babicko', 'why': 'Southern Serbian vinogorje'},
            {'id': 'rs-dobrichko-dobric', 'why': 'Legacy UK-registered southern Serbian wine PGI'},
        ],
        ['Bustranje', 'Buštranje', 'Buštranjsko', 'Buštranjsko vinogorje', 'Буштрањско', 'Буштрањско/Bustranje'],
    ),
    (
        'rs-chachanski', 'Čačak – Kraljevo', 'Чачански / Cacak',
        'chachanski-slash-cacak',
        'rejon', 'Čačansko-kraljevački rejon / Čačak – Kraljevo (1.10)', 'Vinogradarski region Centralna Srbija',
        [
            {'id': 'rs-jelichko-jelica', 'why': 'Vinogorje within Čačansko-kraljevački rejon'},
            {'id': 'rs-jagodinski-jagodina', 'why': 'Central Serbian Morava vinogorje'},
            {'id': 'rs-beogradski-belgrade', 'why': 'Northern Centralna Srbija rejon'},
        ],
        ['Cacak', 'Čačak', 'Čačanski', 'Čačansko-kraljevački', 'Čačansko-kraljevački rejon', 'Čačak – Kraljevo', 'Чачански', 'Чачански / Cacak'],
    ),
    (
        'rs-deliblatska-peshchara-deliblato-sands', 'Deliblato Sands', 'Делиблатска пешчара/Deliblato Sands',
        'dieliblatska-pieshchara-slash-deliblato-sands',
        'vinogorje', 'Vinogorje Deliblatske peščare / Deliblatska peščara (2.6.3)', 'Južnobanatski rejon (Vojvodina)',
        [
            {'id': 'rs-juzhnobanatski-southern-banat', 'why': 'Parent Južnobanatski rejon in Vojvodina'},
            {'id': 'rs-belotsrkvansko-bela-crkva', 'why': 'Fellow Južnobanatski rejon vinogorje'},
            {'id': 'rs-banatski-banat', 'why': 'Neighbouring Banatski rejon in Vojvodina'},
        ],
        ['Deliblato Sands', 'Deliblatska peščara', 'Vinogorje Deliblatske peščare', 'Делиблатска пешчара', 'Делиблатска пешчара/Deliblato Sands'],
    ),
    (
        'rs-dobrichko-dobric', 'Dobrič', 'Добричко/Dobric',
        'dobrichko-slash-dobric',
        'legacy', None, None,
        [
            {'id': 'rs-juzhnomoravski', 'why': 'Legacy UK-registered southern Serbian wine PGI'},
            {'id': 'rs-aleksinachki-aleksinac', 'why': 'Southern Serbian vinogorje in Niški rejon'},
            {'id': 'rs-babichko-babicko', 'why': 'Southern Serbian vinogorje in Leskovački rejon'},
        ],
        ['Dobric', 'Dobrič', 'Dobričko', 'Добричко', 'Добричко/Dobric'],
    ),
    (
        'rs-dubonsko-dubona', 'Dubona', 'Дубонско/Dubona',
        'dubonsko-slash-dubona',
        'vinogorje', 'Dubonsko vinogorje / Dubona (1.12.4)', 'Beogradski rejon (Centralna Srbija)',
        [
            {'id': 'rs-beogradski-belgrade', 'why': 'Parent Beogradski rejon in Centralna Srbija'},
            {'id': 'rs-grochansko-grocka', 'why': 'Fellow Beogradski rejon vinogorje'},
            {'id': 'rs-jagodinski-jagodina', 'why': 'Central Serbian Morava vinogorje'},
        ],
        ['Dubona', 'Dubonsko', 'Dubonsko vinogorje', 'Дубонско', 'Дубонско/Dubona'],
    ),
    (
        'rs-dzhervinsko', 'Džervin', 'Џервинско / Dzervin',
        'dzhiervinsko-slash-dzervin',
        'legacy', None, None,
        [
            {'id': 'rs-boljevachko-boljevac', 'why': 'Eastern Serbian vinogorje in Knjaževački rejon'},
            {'id': 'rs-borsko-bor', 'why': 'Eastern Serbian vinogorje in Knjaževački rejon'},
            {'id': 'rs-juzhnomoravski', 'why': 'Legacy UK-registered southern Serbian wine PGI'},
        ],
        ['Dzervin', 'Džervin', 'Džervinsko', 'Џервинско', 'Џервинско / Dzervin'],
    ),
    (
        'rs-frushkogorsko', 'Fruška Gora', 'Фрушкогорско / Fruska Gora',
        'frushkoghorsko-slash-fruska-gora',
        'vinogorje', 'Fruškogorsko vinogorje / Fruška gora (2.1.1)', 'Sremski rejon (Vojvodina)',
        [
            {'id': 'rs-beogradski-belgrade', 'why': 'Neighbouring Beogradski rejon to the southeast'},
            {'id': 'rs-banatski-banat', 'why': 'Vojvodina Banatski rejon'},
            {'id': 'rs-khorgoshko', 'why': 'Northern Vojvodina vinogorje'},
        ],
        ['Fruska Gora', 'Fruška Gora', 'Fruška gora', 'Fruškogorsko', 'Fruškogorsko vinogorje', 'Фрушкогорско', 'Фрушкогорско / Fruska Gora'],
    ),
    (
        'rs-grochansko-grocka', 'Grocka', 'Грочанско/Grocka',
        'grochansko-slash-grocka',
        'vinogorje', 'Gročansko vinogorje / Grocka (1.12.2)', 'Beogradski rejon (Centralna Srbija)',
        [
            {'id': 'rs-beogradski-belgrade', 'why': 'Parent Beogradski rejon in Centralna Srbija'},
            {'id': 'rs-dubonsko-dubona', 'why': 'Fellow Beogradski rejon vinogorje'},
            {'id': 'rs-branichevsko-branicevo', 'why': 'Downstream Danube vinogorje in Mlavski rejon'},
        ],
        ['Grocka', 'Gročansko', 'Gročansko vinogorje', 'Грочанско', 'Грочанско/Grocka'],
    ),
    (
        'rs-jagodinski-jagodina', 'Jagodina', 'Јагодински/Jagodina',
        'jaghodinski-slash-jagodina',
        'vinogorje', 'Jagodinsko vinogorje / Jagodina (1.11.2)', 'Rejon Tri Morave (Centralna Srbija)',
        [
            {'id': 'rs-jovachko-jovac', 'why': 'Fellow Rejon Tri Morave vinogorje'},
            {'id': 'rs-chachanski', 'why': 'Neighbouring Čačansko-kraljevački rejon'},
            {'id': 'rs-beogradski-belgrade', 'why': 'Northern Centralna Srbija rejon'},
        ],
        ['Jagodina', 'Jagodinski', 'Jagodinsko', 'Jagodinsko vinogorje', 'Јагодински', 'Јагодински/Jagodina'],
    ),
    (
        'rs-jelichko-jelica', 'Jelica', 'Јеличко/Jelica',
        'jielichko-slash-jelica',
        'vinogorje', 'Jeličko vinogorje / Jelica (1.10.2)', 'Čačansko-kraljevački rejon (Centralna Srbija)',
        [
            {'id': 'rs-chachanski', 'why': 'Parent Čačansko-kraljevački rejon'},
            {'id': 'rs-jagodinski-jagodina', 'why': 'Central Serbian Morava vinogorje'},
            {'id': 'rs-beogradski-belgrade', 'why': 'Northern Centralna Srbija rejon'},
        ],
        ['Jelica', 'Jeličko', 'Jeličko vinogorje', 'Јеличко', 'Јеличко/Jelica'],
    ),
    (
        'rs-jovachko-jovac', 'Jovac', 'Јовачко/Jovac',
        'jovachko-slash-jovac',
        'vinogorje', 'Jovačko vinogorje / Jovac (1.11.3)', 'Rejon Tri Morave (Centralna Srbija)',
        [
            {'id': 'rs-jagodinski-jagodina', 'why': 'Fellow Rejon Tri Morave vinogorje'},
            {'id': 'rs-aleksinachki-aleksinac', 'why': 'Southern Morava vinogorje in Niški rejon'},
            {'id': 'rs-beogradski-belgrade', 'why': 'Northern Centralna Srbija rejon'},
        ],
        ['Jovac', 'Jovačko', 'Jovačko vinogorje', 'Јовачко', 'Јовачко/Jovac'],
    ),
    (
        'rs-juzhnobanatski-southern-banat', 'Southern Banat', 'Јужнобанатски/Southern Banat',
        'juzhnobanatski-slash-southern-banat',
        'rejon', 'Južnobanatski rejon / Južni Banat (2.6)', 'Vinogradarski region Vojvodina',
        [
            {'id': 'rs-banatski-banat', 'why': 'Neighbouring Banatski rejon in Vojvodina'},
            {'id': 'rs-deliblatska-peshchara-deliblato-sands', 'why': 'Vinogorje within Južnobanatski rejon'},
            {'id': 'rs-belotsrkvansko-bela-crkva', 'why': 'Vinogorje within Južnobanatski rejon'},
        ],
        ['Southern Banat', 'Južni Banat', 'Južnobanatski', 'Južnobanatski rejon', 'Јужнобанатски', 'Јужнобанатски/Southern Banat'],
    ),
    (
        'rs-juzhnomoravski', 'Nišava-Južna Morava', 'Нишавско- jужноморавски / Nisava-Juzna Morava',
        'nishavsko-juzhnomoravski-slash-nisava-juzna-morava',
        'legacy', None, None,
        [
            {'id': 'rs-aleksinachki-aleksinac', 'why': 'Current vinogorje in Niški rejon'},
            {'id': 'rs-belopalanachko-bela-palanka', 'why': 'Current vinogorje in Nišavski rejon'},
            {'id': 'rs-dobrichko-dobric', 'why': 'Fellow legacy UK-registered southern Serbian wine PGI'},
        ],
        ['Nisava-Juzna Morava', 'Nišava-Južna Morava', 'Nišavsko-južnomoravski', 'Нишавско-јужноморавски', 'Južnomoravski'],
    ),
    (
        'rs-khorgoshko', 'Horgoš', 'Хоргошко / Horgos',
        'khorghoshko-slash-horgos',
        'vinogorje', 'Horgoško vinogorje / Horgoš (2.2.3)', 'Subotički rejon (Vojvodina)',
        [
            {'id': 'rs-banatsko-potisko-banat-tisa', 'why': 'Legacy UK-registered northern Vojvodina wine PGI'},
            {'id': 'rs-banatski-banat', 'why': 'Vojvodina Banatski rejon'},
            {'id': 'rs-frushkogorsko', 'why': 'Vojvodina Fruška gora vinogorje'},
        ],
        ['Horgos', 'Horgoš', 'Horgoško', 'Horgoško vinogorje', 'Хоргошко', 'Хоргошко / Horgos'],
    ),
    (
        'rs-kljuchko-kljuc', 'Ključ', 'Кључко/Kljuc',
        'kljuchko-slash-kljuc',
        'vinogorje', 'Ključko vinogorje / Ključ (1.2.1)', 'Rejon Negotinska Krajina (Centralna Srbija)',
        [
            {'id': 'rs-brzopalanachko-brza-palanka', 'why': 'Fellow Negotinska Krajina Danube vinogorje'},
            {'id': 'rs-borsko-bor', 'why': 'Neighbouring eastern Serbian vinogorje'},
            {'id': 'rs-boljevachko-boljevac', 'why': 'Eastern Serbian vinogorje'},
        ],
        ['Kljuc', 'Ključ', 'Ključko', 'Ključko vinogorje', 'Кључко', 'Кључко/Kljuc'],
    ),
]


def apply_regions_and_search():
    rp = ROOT / 'data/web/regions.json'
    rj = json.loads(rp.read_text('utf8'))
    by_r = {x['id']: x for x in rj}

    sp = ROOT / 'data/web/search.json'
    sj = json.loads(sp.read_text('utf8'))
    by_s = {(x['k'], x['id']): x for x in sj}

    renamed_p1 = {
        'rs-chachanski': (
            'Čačak – Kraljevo',
            ['Čačansko-kraljevački rejon', 'Чачански / Cacak', 'Чачански', 'Cacak'],
            'PDO-level eligible (K.P.K./K.G.P.K.) · Centralna Srbija, Serbia',
        ),
    }

    for (rid, disp, reg_name, slug, kind, rs_official, rs_parent_label, _trylist, aliases) in RS_PACK1:
        p = ROOT / f'data/regions/{rid}.json'
        d = json.loads(p.read_text('utf8'))
        srcs = rs_srcs(slug, reg_name)
        if kind == 'legacy':
            d['history'] = {
                'text': (
                    f'{disp} ({reg_name}) is a {RS_LEGACY_STATUS} '
                    f'It was added to the UK Protected Geographical Food and Drink Names register '
                    f'on 20 May 2021 under the UK–Serbia Partnership, Trade and Cooperation Agreement, '
                    f'but does not appear in Prilog 2 of Serbia’s 2015 rejonizacija.'
                ),
                'key_dates': [
                    {'year': 2015, 'event': 'Serbia’s 2015 wine-growing rejonizacija (Sl. glasnik RS, br. 45/2015) omits this name from the current Prilog 2 appellation list'},
                    {'year': 2021, 'event': f'Registered as a UK-protected wine PGI ({reg_name}) on the UK GI register (DEFRA, 20 May 2021, UK–Serbia trade agreement)'},
                ],
                'sources': srcs,
            }
        else:
            unit_word = 'rejon' if kind == 'rejon' else 'vinogorje'
            d['history'] = {
                'text': (
                    f'{disp} corresponds in Serbia’s national register to {rs_official} '
                    f'in {rs_parent_label}, a PDO-level eligible {unit_word} name (K.P.K. / K.G.P.K.) '
                    f'under Prilog 2 of Serbia’s 2015 rejonizacija (Sl. glasnik RS, br. 45/2015 & 18/2024); '
                    f'listing on Prilog 2 establishes eligibility rather than an established PDO. '
                    f'Separately, {reg_name} was registered at PGI level on the UK Protected Geographical '
                    f'Food and Drink Names register (DEFRA, 20 May 2021) under the UK–Serbia trade agreement.'
                ),
                'key_dates': [
                    {'year': 2015, 'event': f'Listed as a PDO-level eligible {unit_word} ({rs_official}) in Prilog 2 of Serbia’s wine rejonizacija (Sl. glasnik RS, br. 45/2015)'},
                    {'year': 2021, 'event': f'Registered as a PGI ({reg_name}) on the UK GI register (DEFRA, 20 May 2021, UK–Serbia trade agreement)'},
                ],
                'sources': srcs,
            }
        if rid in renamed_p1:
            r_local, r_alt, _r_sub = renamed_p1[rid]
            d['name'] = {'local': r_local, 'alt': r_alt}
            if rid in by_r:
                by_r[rid]['local'] = r_local
                by_r[rid]['alt'] = r_alt
        p.write_text(json.dumps(d, ensure_ascii=False, indent=1), 'utf8')

        if ('region', rid) in by_s:
            se = by_s['region', rid]
            if rid in renamed_p1:
                se['t'] = renamed_p1[rid][0]
                se['s'] = renamed_p1[rid][2]
            norms = list(se.get('n', []))
            for a in aliases:
                na = b11.norm(a)
                if na not in norms:
                    norms.append(na)
            se['n'] = norms

    rp.write_text(json.dumps(rj, ensure_ascii=False, separators=(',', ':')), 'utf8')
    sp.write_text(json.dumps(sj, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    apply_regions_and_search()
    print(f'{len(RS_PACK1)} Serbia Pack 1 wine appellations aligned')
