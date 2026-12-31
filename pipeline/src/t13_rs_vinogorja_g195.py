"""Tier 13, Serbia Creations Pack 2 — All 25 Missing Official Serbian Vinogorja,
group 195 (31 Dec 2026): +25 newly created official Serbian appellations (2,348 curated total).

Creates all 25 remaining missing official Serbian vinogorja from Prilog 2 of Serbia's
2015 rejonizacija (Sl. glasnik RS, br. 45/2015 & 18/2024), completing 100% of all 102
official Prilog 2 names in the atlas (3 regioni + 22 rejoni + 77 vinogorja):
  - Centralna Srbija (10): Pocerina (1.1.1), Kolubara – Ljig (1.1.3), Potrkanje (1.3.4),
    Požarevac (1.4.2), Jug Bogdan (1.5.2), Žitorađa (1.5.3), Čegar (1.6.4), Svrljig (1.6.6),
    Ibar (1.10.3), Lazarevac (1.12.5).
  - Vojvodina (8): Riđica (2.2.1), Telečka kosa (2.3.1), Bačka Topola (2.3.2),
    Mali Iđoš (2.3.3), Gornja Tisa (2.4.1), Srednje Potisje (2.4.2), Donja Tisa (2.4.3),
    Srednji Banat (2.5.2).
  - Kosovo i Metohija (7): Peć (3.1.1), Istok (3.1.2), Đakovica (3.2.1), Orahovac (3.2.2),
    Prizren (3.2.3), Suva Reka (3.2.4), Mališevo (3.2.5).

All 25 creations are PDO-level eligible vinogorja (K.P.K. / K.G.P.K.; eligibility does not
by itself signify an established PDO), use clearly labelled approximate marker pins
(approx=True, boundary_file=None, boundary_source_tier='approx', bsrc='approx'), and wire
parent/children links cleanly into their existing parent rejoni.

Sources (official Serbian sources only, accessed 2026-12-31):
  - Prilog 2: Nazivi vinogradarskih geografskih proizvodnih područja u Republici Srbiji koji
    mogu da se koriste kao oznake geografskog porekla (Pravilnik o rejonizaciji, Sl. glasnik
    RS, br. 45/2015 & 18/2024), Ministry of Agriculture of the Republic of Serbia (via FAOLEX)
  - Pravilnik o uslovima za priznavanje, postupku priznavanja oznaka za mirna vina i neka
    specijalna vina sa geografskim poreklom (Sl. glasnik RS, br. 121/2012 & 102/2014), FAOLEX

Run after t13_rs_parents_g194.py, before build_curated.py. Safe to run again: idempotent.
"""
import json

import batch11_spain_italy as b11
from batch9_usa import ROOT
from t13_rs1_g192 import ACC_RS, RS_REJ_FAO
from t13_rs_parents_g194 import RS_SCHEME, SRCS_RS_OFFICIAL

# Each entry:
#   id, local_name, official_prefix, code, parent_id, parent_label, xy [lon, lat], rk,
#   marker_place, search_sub, try_list, aliases
RS_VINOGORJA = [
    # --- Centralna Srbija (10) ---
    (
        'rs-pocersko-pocerina', 'Pocerina', 'Pocersko vinogorje', '1.1.1',
        'rs-potserski-cer', 'Pocersko-valjevski rejon (Centralna Srbija)',
        [19.55, 44.65], 3698, 'the Cer–Pocerina foothills, western Centralna Srbija',
        'PDO-level eligible (K.P.K./K.G.P.K.) · Pocersko-valjevski rejon, Serbia',
        [
            {'id': 'rs-kolubarsko-ljisko', 'why': 'Fellow Pocersko-valjevski rejon vinogorje'},
            {'id': 'rs-beogradski-belgrade', 'why': 'Neighbouring Beogradski rejon to the east'},
            {'id': 'rs-centralna-srbija', 'why': 'Parent PGI-level region Centralna Srbija'},
        ],
        ['Pocerina', 'Pocersko', 'Pocersko vinogorje', 'Поцерина', 'Поцерско виногорје'],
    ),
    (
        'rs-kolubarsko-ljisko', 'Kolubara – Ljig', 'Kolubarsko-ljiško vinogorje', '1.1.3',
        'rs-potserski-cer', 'Pocersko-valjevski rejon (Centralna Srbija)',
        [20.24, 44.22], 3699, 'the Kolubara and Ljig valleys, Centralna Srbija',
        'PDO-level eligible (K.P.K./K.G.P.K.) · Pocersko-valjevski rejon, Serbia',
        [
            {'id': 'rs-pocersko-pocerina', 'why': 'Fellow Pocersko-valjevski rejon vinogorje'},
            {'id': 'rs-lazarevacko-lazarevac', 'why': 'Neighbouring Beogradski rejon vinogorje'},
            {'id': 'rs-sumadija', 'why': 'Neighbouring established PDO rejon Šumadija'},
        ],
        ['Kolubara – Ljig', 'Kolubara - Ljig', 'Kolubarsko-ljiško', 'Kolubarsko-ljiško vinogorje', 'Колубарско-љишко виногорје'],
    ),
    (
        'rs-potrkanjsko-potrkanje', 'Potrkanje', 'Potrkanjsko vinogorje', '1.3.4',
        'rs-knjazhevachki-knjazevac', 'Knjaževački rejon (Centralna Srbija)',
        [22.25, 43.59], 3700, 'the Potrkanje area near Knjaževac, eastern Centralna Srbija',
        'PDO-level eligible (K.P.K./K.G.P.K.) · Knjaževački rejon, Serbia',
        [
            {'id': 'rs-boljevachko-boljevac', 'why': 'Fellow Knjaževački rejon vinogorje'},
            {'id': 'rs-borsko-bor', 'why': 'Fellow Knjaževački rejon vinogorje'},
            {'id': 'rs-centralna-srbija', 'why': 'Parent PGI-level region Centralna Srbija'},
        ],
        ['Potrkanje', 'Potrkanjsko', 'Potrkanjsko vinogorje', 'Потркање', 'Потркањско виногорје'],
    ),
    (
        'rs-pozarevacko-pozarevac', 'Požarevac', 'Požarevačko vinogorje', '1.4.2',
        'rs-mlavski', 'Mlavski rejon (Centralna Srbija)',
        [21.19, 44.62], 3701, 'the Požarevac area in the Mlava–Danube basin, Centralna Srbija',
        'PDO-level eligible (K.P.K./K.G.P.K.) · Mlavski rejon, Serbia',
        [
            {'id': 'rs-branichevsko-branicevo', 'why': 'Fellow Mlavski rejon vinogorje'},
            {'id': 'rs-beogradski-belgrade', 'why': 'Upstream Danube rejon in Centralna Srbija'},
            {'id': 'rs-centralna-srbija', 'why': 'Parent PGI-level region Centralna Srbija'},
        ],
        ['Požarevac', 'Pozarevac', 'Požarevačko', 'Požarevačko vinogorje', 'Пожаревац', 'Пожаревачко виногорје'],
    ),
    (
        'rs-jugbogdanovacko-jug-bogdan', 'Jug Bogdan', 'Jugbogdanovačko vinogorje', '1.5.2',
        'rs-toplichki', 'Toplički rejon (Centralna Srbija)',
        [21.63, 43.25], 3702, 'the Jug Bogdan area of the Toplica valley, southern Centralna Srbija',
        'PDO-level eligible (K.P.K./K.G.P.K.) · Toplički rejon, Serbia',
        [
            {'id': 'rs-zitoradjsko-zitoradja', 'why': 'Fellow Toplički rejon vinogorje'},
            {'id': 'rs-aleksinachki-aleksinac', 'why': 'Neighbouring Niški rejon vinogorje'},
            {'id': 'rs-centralna-srbija', 'why': 'Parent PGI-level region Centralna Srbija'},
        ],
        ['Jug Bogdan', 'Jugbogdanovačko', 'Jugbogdanovačko vinogorje', 'Југ Богдан', 'Југбогдановачко виногорје'],
    ),
    (
        'rs-zitoradjsko-zitoradja', 'Žitorađa', 'Žitorađsko vinogorje', '1.5.3',
        'rs-toplichki', 'Toplički rejon (Centralna Srbija)',
        [21.71, 43.19], 3703, 'the Žitorađa area of the lower Toplica valley, southern Centralna Srbija',
        'PDO-level eligible (K.P.K./K.G.P.K.) · Toplički rejon, Serbia',
        [
            {'id': 'rs-jugbogdanovacko-jug-bogdan', 'why': 'Fellow Toplički rejon vinogorje'},
            {'id': 'rs-babichko-babicko', 'why': 'Neighbouring Leskovački rejon vinogorje'},
            {'id': 'rs-centralna-srbija', 'why': 'Parent PGI-level region Centralna Srbija'},
        ],
        ['Žitorađa', 'Zitoradja', 'Žitorađsko', 'Žitorađsko vinogorje', 'Житорађа', 'Житорађско виногорје'],
    ),
    (
        'rs-cegarsko-cegar', 'Čegar', 'Čegarsko vinogorje', '1.6.4',
        'rs-nishki', 'Niški rejon (Centralna Srbija)',
        [21.95, 43.37], 3704, 'the Čegar hills northeast of Niš, Centralna Srbija',
        'PDO-level eligible (K.P.K./K.G.P.K.) · Niški rejon, Serbia',
        [
            {'id': 'rs-aleksinachki-aleksinac', 'why': 'Fellow Niški rejon vinogorje'},
            {'id': 'rs-svrljisko-svrljig', 'why': 'Fellow Niški rejon vinogorje'},
            {'id': 'rs-belopalanachko-bela-palanka', 'why': 'Neighbouring Nišavski rejon vinogorje'},
        ],
        ['Čegar', 'Cegar', 'Čegarsko', 'Čegarsko vinogorje', 'Чегар', 'Чегарско виногорје'],
    ),
    (
        'rs-svrljisko-svrljig', 'Svrljig', 'Svrljiško vinogorje', '1.6.6',
        'rs-nishki', 'Niški rejon (Centralna Srbija)',
        [22.12, 43.41], 3705, 'the Svrljig valley in Niški rejon, eastern Centralna Srbija',
        'PDO-level eligible (K.P.K./K.G.P.K.) · Niški rejon, Serbia',
        [
            {'id': 'rs-cegarsko-cegar', 'why': 'Fellow Niški rejon vinogorje'},
            {'id': 'rs-aleksinachki-aleksinac', 'why': 'Fellow Niški rejon vinogorje'},
            {'id': 'rs-potrkanjsko-potrkanje', 'why': 'Neighbouring Knjaževački rejon vinogorje'},
        ],
        ['Svrljig', 'Svrljiško', 'Svrljiško vinogorje', 'Сврљиг', 'Сврљишко виногорје'],
    ),
    (
        'rs-ibarsko-ibar', 'Ibar', 'Ibarsko vinogorje', '1.10.3',
        'rs-chachanski', 'Čačansko-kraljevački rejon (Centralna Srbija)',
        [20.69, 43.72], 3706, 'the Ibar valley near Kraljevo, Centralna Srbija',
        'PDO-level eligible (K.P.K./K.G.P.K.) · Čačansko-kraljevački rejon, Serbia',
        [
            {'id': 'rs-chachanski', 'why': 'Parent Čačansko-kraljevački rejon'},
            {'id': 'rs-jelichko-jelica', 'why': 'Fellow Čačansko-kraljevački rejon vinogorje'},
            {'id': 'rs-tri-morave', 'why': 'Neighbouring established PDO rejon Tri Morave'},
        ],
        ['Ibar', 'Ibarsko', 'Ibarsko vinogorje', 'Ибар', 'Ибарско виногорје'],
    ),
    (
        'rs-lazarevacko-lazarevac', 'Lazarevac', 'Lazarevačko vinogorje', '1.12.5',
        'rs-beogradski-belgrade', 'Beogradski rejon (Centralna Srbija)',
        [20.26, 44.38], 3707, 'the Lazarevac area south of Belgrade, Centralna Srbija',
        'PDO-level eligible (K.P.K./K.G.P.K.) · Beogradski rejon, Serbia',
        [
            {'id': 'rs-beogradski-belgrade', 'why': 'Parent Beogradski rejon'},
            {'id': 'rs-grochansko-grocka', 'why': 'Fellow Beogradski rejon vinogorje'},
            {'id': 'rs-dubonsko-dubona', 'why': 'Fellow Beogradski rejon vinogorje'},
        ],
        ['Lazarevac', 'Lazarevačko', 'Lazarevačko vinogorje', 'Лазаревац', 'Лазаревачко виногорје'],
    ),
    # --- Vojvodina (8) ---
    (
        'rs-ridjicko-ridjica', 'Riđica', 'Riđičko vinogorje', '2.2.1',
        'rs-subotichko-khorgoshka-peshchara', 'Subotički rejon (Vojvodina)',
        [19.10, 45.99], 3708, 'the Riđica area of northwestern Bačka, Vojvodina',
        'PDO-level eligible (K.P.K./K.G.P.K.) · Subotički rejon, Serbia',
        [
            {'id': 'rs-khorgoshko', 'why': 'Fellow Subotički rejon vinogorje'},
            {'id': 'rs-telecka', 'why': 'Neighbouring Rejon Telečka in Vojvodina'},
            {'id': 'rs-vojvodina', 'why': 'Parent PGI-level region Vojvodina'},
        ],
        ['Riđica', 'Ridjica', 'Riđičko', 'Riđičko vinogorje', 'Риђица', 'Риђичко виногорје'],
    ),
    (
        'rs-zapadnotelecko-telecka-kosa', 'Telečka kosa', 'Zapadnotelečko vinogorje', '2.3.1',
        'rs-telecka', 'Rejon Telečka (Vojvodina)',
        [19.38, 45.79], 3709, 'the western Telečka loess ridge, Vojvodina',
        'PDO-level eligible (K.P.K./K.G.P.K.) · Rejon Telečka, Serbia',
        [
            {'id': 'rs-telecka', 'why': 'Parent Rejon Telečka'},
            {'id': 'rs-centralnotelecko-backa-topola', 'why': 'Fellow Rejon Telečka vinogorje'},
            {'id': 'rs-istocnotelecko-mali-idjos', 'why': 'Fellow Rejon Telečka vinogorje'},
        ],
        ['Telečka kosa', 'Telecka kosa', 'Zapadnotelečko', 'Zapadnotelečko vinogorje', 'Телечка коса', 'Западнотелечко виногорје'],
    ),
    (
        'rs-centralnotelecko-backa-topola', 'Bačka Topola', 'Centralnotelečko vinogorje', '2.3.2',
        'rs-telecka', 'Rejon Telečka (Vojvodina)',
        [19.63, 45.82], 3710, 'the Bačka Topola area of central Telečka, Vojvodina',
        'PDO-level eligible (K.P.K./K.G.P.K.) · Rejon Telečka, Serbia',
        [
            {'id': 'rs-telecka', 'why': 'Parent Rejon Telečka'},
            {'id': 'rs-zapadnotelecko-telecka-kosa', 'why': 'Fellow Rejon Telečka vinogorje'},
            {'id': 'rs-istocnotelecko-mali-idjos', 'why': 'Fellow Rejon Telečka vinogorje'},
        ],
        ['Bačka Topola', 'Backa Topola', 'Centralnotelečko', 'Centralnotelečko vinogorje', 'Бачка Топола', 'Централнотелечко виногорје'],
    ),
    (
        'rs-istocnotelecko-mali-idjos', 'Mali Iđoš', 'Istočnotelečko vinogorje', '2.3.3',
        'rs-telecka', 'Rejon Telečka (Vojvodina)',
        [19.66, 45.71], 3711, 'the Mali Iđoš area of eastern Telečka, Vojvodina',
        'PDO-level eligible (K.P.K./K.G.P.K.) · Rejon Telečka, Serbia',
        [
            {'id': 'rs-telecka', 'why': 'Parent Rejon Telečka'},
            {'id': 'rs-centralnotelecko-backa-topola', 'why': 'Fellow Rejon Telečka vinogorje'},
            {'id': 'rs-backi-backa', 'why': 'Neighbouring Bački rejon in Vojvodina'},
        ],
        ['Mali Iđoš', 'Mali Idjos', 'Istočnotelečko', 'Istočnotelečko vinogorje', 'Мали Иђош', 'Источнотелечко виногорје'],
    ),
    (
        'rs-severnopotisko-gornja-tisa', 'Gornja Tisa', 'Severnopotisko vinogorje', '2.4.1',
        'rs-potiski-tisa', 'Potiski rejon (Vojvodina)',
        [20.08, 45.93], 3712, 'the upper Tisa valley around Kanjiža and Senta, Vojvodina',
        'PDO-level eligible (K.P.K./K.G.P.K.) · Potiski rejon, Serbia',
        [
            {'id': 'rs-potiski-tisa', 'why': 'Parent Potiski rejon'},
            {'id': 'rs-srednjepotisko-srednje-potisje', 'why': 'Fellow Potiski rejon vinogorje'},
            {'id': 'rs-khorgoshko', 'why': 'Neighbouring Subotički rejon vinogorje'},
        ],
        ['Gornja Tisa', 'Severnopotisko', 'Severnopotisko vinogorje', 'Горња Тиса', 'Севернопотиско виногорје'],
    ),
    (
        'rs-srednjepotisko-srednje-potisje', 'Srednje Potisje', 'Srednjepotisko vinogorje', '2.4.2',
        'rs-potiski-tisa', 'Potiski rejon (Vojvodina)',
        [20.14, 45.60], 3713, 'the middle Tisa valley around Bečej and Novi Bečej, Vojvodina',
        'PDO-level eligible (K.P.K./K.G.P.K.) · Potiski rejon, Serbia',
        [
            {'id': 'rs-potiski-tisa', 'why': 'Parent Potiski rejon'},
            {'id': 'rs-severnopotisko-gornja-tisa', 'why': 'Fellow Potiski rejon vinogorje'},
            {'id': 'rs-juznopotisko-donja-tisa', 'why': 'Fellow Potiski rejon vinogorje'},
        ],
        ['Srednje Potisje', 'Srednjepotisko', 'Srednjepotisko vinogorje', 'Средње Потисје', 'Средњепотиско виногорје'],
    ),
    (
        'rs-juznopotisko-donja-tisa', 'Donja Tisa', 'Južnopotisko vinogorje', '2.4.3',
        'rs-potiski-tisa', 'Potiski rejon (Vojvodina)',
        [20.19, 45.28], 3714, 'the lower Tisa valley approaching the Danube, Vojvodina',
        'PDO-level eligible (K.P.K./K.G.P.K.) · Potiski rejon, Serbia',
        [
            {'id': 'rs-potiski-tisa', 'why': 'Parent Potiski rejon'},
            {'id': 'rs-srednjepotisko-srednje-potisje', 'why': 'Fellow Potiski rejon vinogorje'},
            {'id': 'rs-srednjebanatsko-srednji-banat', 'why': 'Neighbouring Banatski rejon vinogorje'},
        ],
        ['Donja Tisa', 'Južnopotisko', 'Juznopotisko', 'Južnopotisko vinogorje', 'Доња Тиса', 'Јужнопотиско виногорје'],
    ),
    (
        'rs-srednjebanatsko-srednji-banat', 'Srednji Banat', 'Srednjebanatsko vinogorje', '2.5.2',
        'rs-banatski-banat', 'Banatski rejon (Vojvodina)',
        [20.39, 45.38], 3715, 'central Banat around Zrenjanin, Vojvodina',
        'PDO-level eligible (K.P.K./K.G.P.K.) · Banatski rejon, Serbia',
        [
            {'id': 'rs-banatski-banat', 'why': 'Parent Banatski rejon'},
            {'id': 'rs-juzhnobanatski-southern-banat', 'why': 'Neighbouring Južnobanatski rejon'},
            {'id': 'rs-juznopotisko-donja-tisa', 'why': 'Neighbouring Potiski rejon vinogorje'},
        ],
        ['Srednji Banat', 'Srednjebanatsko', 'Srednjebanatsko vinogorje', 'Средњи Банат', 'Средњебанатско виногорје'],
    ),
    # --- Kosovo i Metohija (7 — factual wording only, per Prilog 2) ---
    (
        'rs-pecko-pec', 'Peć', 'Pećko vinogorje', '3.1.1',
        'rs-severna-metohija', 'Severnometohijski rejon (Kosovo i Metohija)',
        [20.29, 42.66], 3716, 'the Peć area (Severnometohijski rejon, Prilog 2)',
        'PDO-level eligible (K.P.K./K.G.P.K.) · Severnometohijski rejon, Serbia',
        [
            {'id': 'rs-severna-metohija', 'why': 'Parent Severnometohijski rejon'},
            {'id': 'rs-istocko-istok', 'why': 'Fellow Severnometohijski rejon vinogorje'},
            {'id': 'rs-kosovo-i-metohija', 'why': 'Parent PGI-level region Kosovo i Metohija'},
        ],
        ['Peć', 'Pec', 'Pećko', 'Pećko vinogorje', 'Пећ', 'Пећко виногорје'],
    ),
    (
        'rs-istocko-istok', 'Istok', 'Istočko vinogorje', '3.1.2',
        'rs-severna-metohija', 'Severnometohijski rejon (Kosovo i Metohija)',
        [20.49, 42.78], 3717, 'the Istok area (Severnometohijski rejon, Prilog 2)',
        'PDO-level eligible (K.P.K./K.G.P.K.) · Severnometohijski rejon, Serbia',
        [
            {'id': 'rs-severna-metohija', 'why': 'Parent Severnometohijski rejon'},
            {'id': 'rs-pecko-pec', 'why': 'Fellow Severnometohijski rejon vinogorje'},
            {'id': 'rs-kosovo-i-metohija', 'why': 'Parent PGI-level region Kosovo i Metohija'},
        ],
        ['Istok', 'Istočko', 'Istocko', 'Istočko vinogorje', 'Исток', 'Источко виногорје'],
    ),
    (
        'rs-djakovacko-djakovica', 'Đakovica', 'Đakovačko vinogorje', '3.2.1',
        'rs-juzna-metohija', 'Južnometohijski rejon (Kosovo i Metohija)',
        [20.43, 42.38], 3718, 'the Đakovica area (Južnometohijski rejon, Prilog 2)',
        'PDO-level eligible (K.P.K./K.G.P.K.) · Južnometohijski rejon, Serbia',
        [
            {'id': 'rs-juzna-metohija', 'why': 'Parent Južnometohijski rejon'},
            {'id': 'rs-orahovacko-orahovac', 'why': 'Fellow Južnometohijski rejon vinogorje'},
            {'id': 'rs-prizrensko-prizren', 'why': 'Fellow Južnometohijski rejon vinogorje'},
        ],
        ['Đakovica', 'Djakovica', 'Đakovačko', 'Đakovačko vinogorje', 'Ђаковица', 'Ђаковачко виногорје'],
    ),
    (
        'rs-orahovacko-orahovac', 'Orahovac', 'Orahovačko vinogorje', '3.2.2',
        'rs-juzna-metohija', 'Južnometohijski rejon (Kosovo i Metohija)',
        [20.65, 42.40], 3719, 'the Orahovac area (Južnometohijski rejon, Prilog 2)',
        'PDO-level eligible (K.P.K./K.G.P.K.) · Južnometohijski rejon, Serbia',
        [
            {'id': 'rs-juzna-metohija', 'why': 'Parent Južnometohijski rejon'},
            {'id': 'rs-djakovacko-djakovica', 'why': 'Fellow Južnometohijski rejon vinogorje'},
            {'id': 'rs-suvorecko-suva-reka', 'why': 'Fellow Južnometohijski rejon vinogorje'},
        ],
        ['Orahovac', 'Orahovačko', 'Orahovacko', 'Orahovačko vinogorje', 'Ораховац', 'Ораховачко виногорје'],
    ),
    (
        'rs-prizrensko-prizren', 'Prizren', 'Prizrensko vinogorje', '3.2.3',
        'rs-juzna-metohija', 'Južnometohijski rejon (Kosovo i Metohija)',
        [20.74, 42.21], 3720, 'the Prizren area (Južnometohijski rejon, Prilog 2)',
        'PDO-level eligible (K.P.K./K.G.P.K.) · Južnometohijski rejon, Serbia',
        [
            {'id': 'rs-juzna-metohija', 'why': 'Parent Južnometohijski rejon'},
            {'id': 'rs-suvorecko-suva-reka', 'why': 'Fellow Južnometohijski rejon vinogorje'},
            {'id': 'rs-orahovacko-orahovac', 'why': 'Fellow Južnometohijski rejon vinogorje'},
        ],
        ['Prizren', 'Prizrensko', 'Prizrensko vinogorje', 'Призрен', 'Призренско виногорје'],
    ),
    (
        'rs-suvorecko-suva-reka', 'Suva Reka', 'Suvorečko vinogorje', '3.2.4',
        'rs-juzna-metohija', 'Južnometohijski rejon (Kosovo i Metohija)',
        [20.82, 42.36], 3721, 'the Suva Reka area (Južnometohijski rejon, Prilog 2)',
        'PDO-level eligible (K.P.K./K.G.P.K.) · Južnometohijski rejon, Serbia',
        [
            {'id': 'rs-juzna-metohija', 'why': 'Parent Južnometohijski rejon'},
            {'id': 'rs-prizrensko-prizren', 'why': 'Fellow Južnometohijski rejon vinogorje'},
            {'id': 'rs-malisevsko-malisevo', 'why': 'Fellow Južnometohijski rejon vinogorje'},
        ],
        ['Suva Reka', 'Suvorečko', 'Suvorecko', 'Suvorečko vinogorje', 'Сува Река', 'Суворечко виногорје'],
    ),
    (
        'rs-malisevsko-malisevo', 'Mališevo', 'Mališevsko vinogorje', '3.2.5',
        'rs-juzna-metohija', 'Južnometohijski rejon (Kosovo i Metohija)',
        [20.74, 42.48], 3722, 'the Mališevo area (Južnometohijski rejon, Prilog 2)',
        'PDO-level eligible (K.P.K./K.G.P.K.) · Južnometohijski rejon, Serbia',
        [
            {'id': 'rs-juzna-metohija', 'why': 'Parent Južnometohijski rejon'},
            {'id': 'rs-orahovacko-orahovac', 'why': 'Fellow Južnometohijski rejon vinogorje'},
            {'id': 'rs-suvorecko-suva-reka', 'why': 'Fellow Južnometohijski rejon vinogorje'},
        ],
        ['Mališevo', 'Malisevo', 'Mališevsko', 'Malisevsko', 'Mališevsko vinogorje', 'Малишево', 'Малишевско виногорје'],
    ),
]


def make_vinogorja_and_wire():
    kids_map = {}
    for (rid, local, prefix, code, parent_id, parent_label, xy, rk, marker_place, _sub, _trylist, _aliases) in RS_VINOGORJA:
        kids_map.setdefault(parent_id, set()).add(rid)
        official_full = f'{prefix} / {local}'
        marker_note = (
            f'Approximate marker pin in {marker_place}; a marker only, not an official delimited '
            f'polygon boundary. No official vector boundary polygon is published in the loaded Serbian rulebooks.'
        )
        d = {
            'id': rid,
            'name': {
                'local': local,
                'alt': [prefix],
            },
            'country': 'RS',
            'parent': parent_id,
            'children': [],
            'classification': {
                'scheme': RS_SCHEME,
                'level': 'PDO',
                'eu_type': None,
                'register_id': f'RS Prilog 2 ({code})',
                'status': 'registered',
                'year_created': {
                    'value': 2015,
                    'unit': 'year',
                    'sources': [RS_REJ_FAO],
                    'note': 'Listed in Prilog 2 of the 2015 Serbian wine rejonizacija (Sl. glasnik RS, br. 45/2015, amended br. 18/2024).',
                },
                'governing_body': 'Ministry of Agriculture, Forestry and Water Management of the Republic of Serbia',
                'status_note': (
                    f'Official Serbian vinogorje ({official_full}, Prilog 2 code {code}) within {parent_label}: '
                    f'PDO-level eligible name (K.P.K. / K.G.P.K.) under Prilog 2 of the 2015 rejonizacija '
                    f'(eligibility does not by itself signify an established PDO).'
                ),
            },
            'identity_sources': SRCS_RS_OFFICIAL,
            'completeness': {
                'phase': 'index',
                'expert_reviewed': False,
                'missing': [
                    'boundary (official vector polygon not published in loaded rulebooks)',
                    'sommelier layer',
                    'soil units from an official soil map',
                ],
            },
            'location': {
                'boundary_file': None,
                'boundary_source_tier': 'approx',
                'approx': True,
                'resolution': 'approx',
                'centroid': xy,
                'bbox': [xy[0], xy[1], xy[0], xy[1]],
                'sources': [RS_REJ_FAO],
                'boundary_note': marker_note,
            },
            'gaps': {
                'items': [
                    {
                        'what': 'Grape varieties',
                        'why': 'Prilog 2 of Serbia’s 2015 rejonizacija lists eligible geographical names without prescribing a fixed grape variety list per vinogorje.',
                    }
                ],
                'checks': [],
                'checked': ACC_RS,
            },
            'history': {
                'text': (
                    f'{official_full} (Prilog 2 code {code}) is an official wine-growing vinogorje in '
                    f'{parent_label}, listed in Prilog 2 of Serbia’s 2015 rejonizacija (Sl. glasnik RS, '
                    f'br. 45/2015 & 18/2024) as a PDO-level eligible name (K.P.K. / K.G.P.K.); listing in '
                    f'Prilog 2 establishes eligibility for PDO establishment (ustanovljavanje) by Ministry '
                    f'decision rather than an established PDO.'
                ),
                'key_dates': [
                    {'year': 2015, 'event': f'Listed as a PDO-level eligible vinogorje ({official_full}, code {code}) in Prilog 2 of Serbia’s wine rejonizacija (Sl. glasnik RS, br. 45/2015)'},
                ],
                'sources': SRCS_RS_OFFICIAL,
            },
        }
        (ROOT / f'data/regions/{rid}.json').write_text(json.dumps(d, ensure_ascii=False, indent=1), 'utf8')

    # Update parent rejoni children in data/regions/*.json
    for parent_id, kids in kids_map.items():
        pp = ROOT / f'data/regions/{parent_id}.json'
        pd = json.loads(pp.read_text('utf8'))
        pd['children'] = sorted(set(pd.get('children', [])) | kids)
        pp.write_text(json.dumps(pd, ensure_ascii=False, indent=1), 'utf8')

    # Update data/web/regions.json
    rp = ROOT / 'data/web/regions.json'
    rj = json.loads(rp.read_text('utf8'))
    by_r = {x['id']: x for x in rj}

    for (rid, local, prefix, _code, parent_id, _plbl, xy, rk, _mp, _sub, _trylist, _aliases) in RS_VINOGORJA:
        entry = {
            'id': rid,
            'local': local,
            'en': None,
            'tr': None,
            'alt': [prefix],
            'c': 'RS',
            'lvl': 'PDO',
            'eu': None,
            'st': 'registered',
            'parent': parent_id,
            'kids': [],
            'xy': xy,
            'bbox': [xy[0], xy[1], xy[0], xy[1]],
            'bsrc': 'approx',
            'tile': None,
            'rk': rk,
        }
        if rid in by_r:
            rj[rj.index(by_r[rid])] = entry
            by_r[rid] = entry
        else:
            rj.append(entry)
            by_r[rid] = entry

    for parent_id, kids in kids_map.items():
        if parent_id in by_r:
            by_r[parent_id]['kids'] = sorted(set(by_r[parent_id].get('kids', [])) | kids)

    rj.sort(key=lambda x: x['id'])
    rp.write_text(json.dumps(rj, ensure_ascii=False, separators=(',', ':')), 'utf8')

    # Update data/web/search.json
    sp = ROOT / 'data/web/search.json'
    sj = json.loads(sp.read_text('utf8'))
    by_s = {(x['k'], x['id']): x for x in sj}
    for (rid, local, _prefix, _code, _pid, _plbl, _xy, _rk, _mp, sub, _trylist, aliases) in RS_VINOGORJA:
        se = {
            'k': 'region',
            'id': rid,
            't': local,
            's': sub,
            'n': list(dict.fromkeys(b11.norm(n) for n in aliases)),
        }
        if ('region', rid) in by_s:
            sj[sj.index(by_s['region', rid])] = se
        else:
            sj.append(se)
            by_s['region', rid] = se
    sp.write_text(json.dumps(sj, ensure_ascii=False, separators=(',', ':')), 'utf8')

    # Update data/web/facets.json
    fp = ROOT / 'data/web/facets.json'
    fj = json.loads(fp.read_text('utf8'))
    for row in RS_VINOGORJA:
        fj[row[0]] = {'lvl': 'PDO', 'w': 'old'}
    fp.write_text(json.dumps(fj, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    make_vinogorja_and_wire()
    print(f'{len(RS_VINOGORJA)} Serbia vinogorja created and wired to parent rejoni')
