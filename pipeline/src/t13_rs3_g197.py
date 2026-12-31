"""Tier 13, Serbia Pack 3 — 18 Serbian Wine Appellations (P–S),
group 197 (31 Dec 2026): +18 curated guides (2,384 curated total).

Covers the next 18 alphabetical existing Serbian entries (P–S), applying Owner Decisions 1, 2 & 5
and wiring parent/children links for all non-legacy vinogorja:
  - 2 current official Serbian rejoni (PDO-level eligible, K.P.K./K.G.P.K.):
    Cer-Valjevo (1.1; renamed from UK Поцерски/Cer), Srem (2.1).
  - 13 current official Serbian vinogorja (PDO-level eligible, K.P.K./K.G.P.K.):
    Palić (2.2.2), Paraćin (1.11.1), Pirot (1.7.2), Podgorina (1.1.2), Prokuplje (1.5.1),
    Pusta Reka (1.8.2), Rača (1.13.3), Rogljevo – Rajac (1.2.5; renamed from UK Рајачко/Rajac),
    Ražanj (1.11.9), Resava (1.4.3), Kikinda (2.5.1; renamed from UK Севернобанатски / Northern Banat),
    Smederevo (1.12.3), Sokobanja (1.6.1).
  - 3 legacy UK-registered PGIs with no current Serbian appellation counterpart under the
    2015 rejonizacija: Rasinsko, Šumadijsko-Velikomoravski, Sićevačko.

Sources (official only, accessed 2026-12-31):
  - Prilog 2: Nazivi vinogradarskih geografskih proizvodnih područja u Republici Srbiji koji
    mogu da se koriste kao oznake geografskog porekla (Pravilnik o rejonizaciji, Sl. glasnik
    RS, br. 45/2015 & 18/2024), Ministry of Agriculture of the Republic of Serbia (via FAOLEX)
  - Pravilnik o uslovima za priznavanje, postupku priznavanja oznaka za mirna vina i neka
    specijalna vina sa geografskim poreklom (Sl. glasnik RS, br. 121/2012 & 102/2014), FAOLEX
  - UK Protected geographical food and drink names register (DEFRA, GOV.UK, 20 May 2021)

Run after t13_rs2_g196.py, before build_curated.py. Safe to run again: idempotent.
"""
import json

import batch11_spain_italy as b11
from batch9_usa import ROOT
from t13_rs1_g192 import (
    RS_LEGACY_STATUS,
    rs_srcs,
)

# Each entry:
#   id, disp, reg_name, uk_slug, kind ('legacy'|'rejon'|'vinogorje'),
#   rs_official (Prilog 2 name or None), rs_parent_id (or None),
#   rs_parent_label (or None), renamed_from (str or None), try_list, aliases
RS_PACK3 = [
    (
        'rs-palitshko', 'Palić', 'Палићко / Palic',
        'palitshko-slash-palic',
        'vinogorje', 'Palićko vinogorje / Palić (2.2.2)', 'rs-subotichko-khorgoshka-peshchara',
        'Subotički rejon (Vojvodina)', None,
        [
            {'id': 'rs-khorgoshko', 'why': 'Fellow Subotički rejon vinogorje'},
            {'id': 'rs-ridjicko-ridjica', 'why': 'Fellow Subotički rejon vinogorje'},
            {'id': 'rs-vojvodina', 'why': 'Parent PGI-level region Vojvodina'},
        ],
        ['Palić', 'Palic', 'Palićko', 'Palićko vinogorje', 'Палићко', 'Палићко / Palic'],
    ),
    (
        'rs-paratshinsko', 'Paraćin', 'Параћинско / Paracin',
        'paratshinsko-slash-paracin',
        'vinogorje', 'Paraćinsko vinogorje / Paraćin (1.11.1)', 'rs-tri-morave',
        'Rejon Tri Morave (Centralna Srbija)', None,
        [
            {'id': 'rs-tri-morave', 'why': 'Parent established PDO rejon Tri Morave'},
            {'id': 'rs-jagodinski-jagodina', 'why': 'Fellow Rejon Tri Morave vinogorje'},
            {'id': 'rs-jovachko-jovac', 'why': 'Fellow Rejon Tri Morave vinogorje'},
        ],
        ['Paraćin', 'Paracin', 'Paraćinsko', 'Paraćinsko vinogorje', 'Параћинско', 'Параћинско / Paracin'],
    ),
    (
        'rs-pirotsko', 'Pirot', 'Пиротско / Pirot',
        'pirotsko-slash-pirot',
        'vinogorje', 'Pirotsko vinogorje / Pirot (1.7.2)', 'rs-nishavski',
        'Nišavski rejon (Centralna Srbija)', None,
        [
            {'id': 'rs-nishavski', 'why': 'Parent Nišavski rejon in southeastern Serbia'},
            {'id': 'rs-belopalanachko-bela-palanka', 'why': 'Fellow Nišavski rejon vinogorje'},
            {'id': 'rs-babushnichko-babusnica', 'why': 'Fellow Nišavski rejon vinogorje'},
        ],
        ['Pirot', 'Pirotsko', 'Pirotsko vinogorje', 'Пиротско', 'Пиротско / Pirot'],
    ),
    (
        'rs-podgorsko-podgorina', 'Podgorina', 'Подгорско/Podgorina',
        'podghorsko-slash-podgorina',
        'vinogorje', 'Podgorsko vinogorje / Podgorina (1.1.2)', 'rs-potserski-cer',
        'Pocersko-valjevski rejon / Cer-Valjevo (Centralna Srbija)', None,
        [
            {'id': 'rs-potserski-cer', 'why': 'Parent Pocersko-valjevski rejon / Cer-Valjevo'},
            {'id': 'rs-pocersko-pocerina', 'why': 'Fellow Pocersko-valjevski rejon vinogorje'},
            {'id': 'rs-kolubarsko-ljisko', 'why': 'Fellow Pocersko-valjevski rejon vinogorje'},
        ],
        ['Podgorina', 'Podgorsko', 'Podgorsko vinogorje', 'Подгорско', 'Подгорско/Podgorina'],
    ),
    (
        'rs-potserski-cer', 'Cer-Valjevo', 'Поцерски/Cer',
        'potsierski-slash-cer',
        'rejon', 'Pocersko-valjevski rejon / Cer-Valjevo (1.1)', 'rs-centralna-srbija',
        'Vinogradarski region Centralna Srbija', 'Поцерски/Cer',
        [
            {'id': 'rs-pocersko-pocerina', 'why': 'Pocersko vinogorje within Pocersko-valjevski rejon'},
            {'id': 'rs-podgorsko-podgorina', 'why': 'Podgorsko vinogorje within Pocersko-valjevski rejon'},
            {'id': 'rs-kolubarsko-ljisko', 'why': 'Kolubarsko-ljiško vinogorje within Pocersko-valjevski rejon'},
        ],
        ['Cer-Valjevo', 'Pocersko-valjevski', 'Pocersko-valjevski rejon', 'Cer', 'Pocerski', 'Поцерски', 'Поцерски/Cer'],
    ),
    (
        'rs-prokupachko-prokuplje', 'Prokuplje', 'Прокупачко/Prokuplje',
        'prokupachko-slash-prokuplje',
        'vinogorje', 'Prokupačko vinogorje / Prokuplje (1.5.1)', 'rs-toplichki',
        'Toplički rejon (Centralna Srbija)', None,
        [
            {'id': 'rs-jugbogdanovacko-jug-bogdan', 'why': 'Fellow Toplički rejon vinogorje'},
            {'id': 'rs-zitoradjsko-zitoradja', 'why': 'Fellow Toplički rejon vinogorje'},
            {'id': 'rs-centralna-srbija', 'why': 'Parent PGI-level region Centralna Srbija'},
        ],
        ['Prokuplje', 'Prokupačko', 'Prokupačko vinogorje', 'Прокупачко', 'Прокупачко/Prokuplje'],
    ),
    (
        'rs-pustorechko-pusta-reka', 'Pusta Reka', 'Пусторечко/Pusta reka',
        'pustoriechko-slash-pusta-reka',
        'vinogorje', 'Pustorečko vinogorje / Pusta Reka (1.8.2)', 'rs-leskovachki-leskovac',
        'Leskovački rejon (Centralna Srbija)', None,
        [
            {'id': 'rs-leskovachki-leskovac', 'why': 'Parent Leskovački rejon'},
            {'id': 'rs-babichko-babicko', 'why': 'Fellow Leskovački rejon vinogorje'},
            {'id': 'rs-zitoradjsko-zitoradja', 'why': 'Neighbouring Toplički rejon vinogorje'},
        ],
        ['Pusta Reka', 'Pusta reka', 'Pustorečko', 'Pustorečko vinogorje', 'Пусторечко', 'Пусторечко/Pusta reka'],
    ),
    (
        'rs-rachansko-raca', 'Rača', 'Рачанско/Raca',
        'rachansko-slash-raca',
        'vinogorje', 'Račansko vinogorje / Rača (1.13.3)', 'rs-sumadija',
        'Šumadijski rejon / Šumadija (Centralna Srbija)', None,
        [
            {'id': 'rs-sumadija', 'why': 'Parent established PDO rejon Šumadija'},
            {'id': 'rs-kragujevachko-kragujevac', 'why': 'Fellow Šumadija vinogorje'},
            {'id': 'rs-oplenachki', 'why': 'Fellow Šumadija vinogorje'},
        ],
        ['Rača', 'Raca', 'Račansko', 'Račansko vinogorje', 'Рачанско', 'Рачанско/Raca'],
    ),
    (
        'rs-rajachko-rajac', 'Rogljevo – Rajac', 'Рајачко/Rajac',
        'rajachko-slash-rajac',
        'vinogorje', 'Rogljevačko-rajačko vinogorje / Rogljevo – Rajac (1.2.5)', 'rs-krajinski-krajina',
        'Rejon Negotinska Krajina (Centralna Srbija)', 'Рајачко/Rajac',
        [
            {'id': 'rs-krajinski-krajina', 'why': 'Parent Rejon Negotinska Krajina'},
            {'id': 'rs-negotinsko', 'why': 'Fellow Negotinska Krajina vinogorje'},
            {'id': 'rs-mikhajlovachko', 'why': 'Fellow Negotinska Krajina vinogorje'},
        ],
        ['Rogljevo – Rajac', 'Rogljevo - Rajac', 'Rogljevačko-rajačko', 'Rogljevačko-rajačko vinogorje', 'Rajac', 'Rajačko', 'Рајачко', 'Рајачко/Rajac'],
    ),
    (
        'rs-rasinsko-rasina', 'Rasinsko', 'Расинско/Rasina',
        'rasinsko-slash-rasina',
        'legacy', None, None, None, None,
        [
            {'id': 'rs-tri-morave', 'why': 'Current established PDO rejon covering Kruševac and Župa'},
            {'id': 'rs-krushevachki-krusevac', 'why': 'Current Kruševačko vinogorje in Rejon Tri Morave'},
            {'id': 'rs-matejevachko', 'why': 'Fellow legacy UK-registered Serbian wine PGI'},
        ],
        ['Rasinsko', 'Rasina', 'Расинско', 'Расинско/Rasina'],
    ),
    (
        'rs-razhanjsko-razanj', 'Ražanj', 'Ражањско/Razanj',
        'razhanjsko-slash-razanj',
        'vinogorje', 'Ražanjsko vinogorje / Ražanj (1.11.9)', 'rs-tri-morave',
        'Rejon Tri Morave (Centralna Srbija)', None,
        [
            {'id': 'rs-tri-morave', 'why': 'Parent established PDO rejon Tri Morave'},
            {'id': 'rs-paratshinsko', 'why': 'Fellow Rejon Tri Morave vinogorje'},
            {'id': 'rs-aleksinachki-aleksinac', 'why': 'Neighbouring Niški rejon vinogorje'},
        ],
        ['Ražanj', 'Razanj', 'Ražanjsko', 'Ražanjsko vinogorje', 'Ражањско', 'Ражањско/Razanj'],
    ),
    (
        'rs-resavsko-resava', 'Resava', 'Ресавско/Resava',
        'riesavsko-slash-resava',
        'vinogorje', 'Resavsko vinogorje / Resava (1.4.3)', 'rs-mlavski',
        'Mlavski rejon (Centralna Srbija)', None,
        [
            {'id': 'rs-mlavski', 'why': 'Parent Mlavski rejon'},
            {'id': 'rs-branichevsko-branicevo', 'why': 'Fellow Mlavski rejon vinogorje'},
            {'id': 'rs-pozarevacko-pozarevac', 'why': 'Fellow Mlavski rejon vinogorje'},
        ],
        ['Resava', 'Resavsko', 'Resavsko vinogorje', 'Ресавско', 'Ресавско/Resava'],
    ),
    (
        'rs-severnobanatski', 'Kikinda', 'Севернобанатски / Northern Banat',
        'sieviernobanatski-slash-northern-banat',
        'vinogorje', 'Kikindsko vinogorje / Kikinda (2.5.1)', 'rs-banatski-banat',
        'Banatski rejon (Vojvodina)', 'Севернобанатски / Northern Banat',
        [
            {'id': 'rs-banatski-banat', 'why': 'Parent Banatski rejon in Vojvodina'},
            {'id': 'rs-srednjebanatsko-srednji-banat', 'why': 'Fellow Banatski rejon vinogorje'},
            {'id': 'rs-vojvodina', 'why': 'Parent PGI-level region Vojvodina'},
        ],
        ['Kikinda', 'Kikindsko', 'Kikindsko vinogorje', 'Northern Banat', 'Severnobanatski', 'Севернобанатски', 'Севернобанатски / Northern Banat'],
    ),
    (
        'rs-shumadijsko-velikomoravski', 'Šumadijsko-Velikomoravski', 'Шумадијско- великоморавски / Sumadija-Velika Morava',
        'shumadijsko-vielikomoravski-slash-sumadija-velika-morava',
        'legacy', None, None, None, None,
        [
            {'id': 'rs-sumadija', 'why': 'Current established PDO rejon Šumadija'},
            {'id': 'rs-tri-morave', 'why': 'Current established PDO rejon Tri Morave'},
            {'id': 'rs-rasinsko-rasina', 'why': 'Fellow legacy UK-registered Serbian wine PGI'},
        ],
        ['Šumadijsko-Velikomoravski', 'Sumadija-Velika Morava', 'Шумадијско-великоморавски', 'Шумадијско- великоморавски'],
    ),
    (
        'rs-sitshevachko', 'Sićevačko', 'Сићевачко / Sicevo',
        'sitshievachko-slash-sicevo',
        'legacy', None, None, None, None,
        [
            {'id': 'rs-nishki', 'why': 'Current Niški rejon covering the Niš area'},
            {'id': 'rs-nishavski', 'why': 'Current Nišavski rejon along the Nišava river'},
            {'id': 'rs-matejevachko', 'why': 'Fellow legacy UK-registered Serbian wine PGI'},
        ],
        ['Sićevačko', 'Sicevo', 'Сићевачко', 'Сићевачко / Sicevo'],
    ),
    (
        'rs-smederevsko', 'Smederevo', 'Смедеревско / Smederevo',
        'smiedierievsko-slash-smederevo',
        'vinogorje', 'Smederevsko vinogorje / Smederevo (1.12.3)', 'rs-beogradski-belgrade',
        'Beogradski rejon (Centralna Srbija)', None,
        [
            {'id': 'rs-beogradski-belgrade', 'why': 'Parent Beogradski rejon'},
            {'id': 'rs-grochansko-grocka', 'why': 'Fellow Beogradski rejon vinogorje'},
            {'id': 'rs-dubonsko-dubona', 'why': 'Fellow Beogradski rejon vinogorje'},
        ],
        ['Smederevo', 'Smederevsko', 'Smederevsko vinogorje', 'Смедеревско', 'Смедеревско / Smederevo'],
    ),
    (
        'rs-sokobanjsko', 'Sokobanja', 'Сокобањско / Sokobanja',
        'sokobanjsko-slash-sokobanja',
        'vinogorje', 'Sokobanjsko vinogorje / Sokobanja (1.6.1)', 'rs-nishki',
        'Niški rejon (Centralna Srbija)', None,
        [
            {'id': 'rs-nishki', 'why': 'Parent Niški rejon'},
            {'id': 'rs-aleksinachki-aleksinac', 'why': 'Fellow Niški rejon vinogorje'},
            {'id': 'rs-boljevachko-boljevac', 'why': 'Neighbouring Knjaževački rejon vinogorje'},
        ],
        ['Sokobanja', 'Sokobanjsko', 'Sokobanjsko vinogorje', 'Сокобањско', 'Сокобањско / Sokobanja'],
    ),
    (
        'rs-sremski-srem', 'Srem', 'Сремски/Srem',
        'sriemski-slash-srem',
        'rejon', 'Sremski rejon / Srem (2.1)', 'rs-vojvodina',
        'Vinogradarski region Vojvodina', None,
        [
            {'id': 'rs-frushkogorsko', 'why': 'Fruškogorsko vinogorje within Sremski rejon'},
            {'id': 'rs-vojvodina', 'why': 'Parent PGI-level region Vojvodina'},
            {'id': 'rs-backi-backa', 'why': 'Neighbouring Bački rejon across the Danube'},
        ],
        ['Srem', 'Sremski', 'Sremski rejon', 'Сремски', 'Сремски/Srem'],
    ),
]


def apply_pack3():
    rp = ROOT / 'data/web/regions.json'
    rj = json.loads(rp.read_text('utf8'))
    by_r = {x['id']: x for x in rj}

    sp = ROOT / 'data/web/search.json'
    sj = json.loads(sp.read_text('utf8'))
    by_s = {(x['k'], x['id']): x for x in sj}

    kids_map = {}

    for (rid, disp, reg_name, slug, kind, rs_official, parent_id, rs_parent_label, renamed_from, _trylist, aliases) in RS_PACK3:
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
            rename_clause = (
                f' (formerly listed as {renamed_from} on the UK GI register)' if renamed_from else ''
            )
            d['history'] = {
                'text': (
                    f'{disp}{rename_clause} corresponds in Serbia’s national register to {rs_official} '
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
            if parent_id:
                d['parent'] = parent_id
                kids_map.setdefault(parent_id, set()).add(rid)
                if rid in by_r:
                    by_r[rid]['parent'] = parent_id

        if renamed_from:
            off_short = rs_official.split(' / ')[0]
            r_alt = [off_short, renamed_from]
            for extra in renamed_from.split('/'):
                ex = extra.strip()
                if ex and ex not in r_alt:
                    r_alt.append(ex)
            d['name'] = {'local': disp, 'alt': r_alt}
            if rid in by_r:
                by_r[rid]['local'] = disp
                by_r[rid]['alt'] = r_alt
        p.write_text(json.dumps(d, ensure_ascii=False, indent=1), 'utf8')

        if ('region', rid) in by_s:
            se = by_s['region', rid]
            if renamed_from:
                se['t'] = disp
                se['s'] = f"PDO-level eligible (K.P.K./K.G.P.K.) · {rs_parent_label.split(' (')[0]}, Serbia"
            norms = list(se.get('n', []))
            for a in aliases:
                na = b11.norm(a)
                if na not in norms:
                    norms.append(na)
            se['n'] = norms

    for parent_id, kids in kids_map.items():
        pp = ROOT / f'data/regions/{parent_id}.json'
        pd = json.loads(pp.read_text('utf8'))
        pd['children'] = sorted(set(pd.get('children', [])) | kids)
        pp.write_text(json.dumps(pd, ensure_ascii=False, indent=1), 'utf8')
        if parent_id in by_r:
            by_r[parent_id]['kids'] = sorted(set(by_r[parent_id].get('kids', [])) | kids)

    rp.write_text(json.dumps(rj, ensure_ascii=False, separators=(',', ':')), 'utf8')
    sp.write_text(json.dumps(sj, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    apply_pack3()
    print(f'{len(RS_PACK3)} Serbia Pack 3 wine appellations updated and wired')
