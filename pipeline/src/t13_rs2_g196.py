"""Tier 13, Serbia Pack 2 — 18 Serbian Wine Appellations (K–O),
group 196 (31 Dec 2026): +18 curated guides (2,366 curated total).

Covers the next 18 alphabetical existing Serbian entries (K–O), applying Owner Decisions 1, 2 & 5
and wiring parent/children links for all non-legacy vinogorja:
  - 6 current official Serbian rejoni (PDO-level eligible, K.P.K./K.G.P.K.):
    Knjaževac (1.3), Negotinska Krajina (1.2; renamed from UK Krajinski/Krajina),
    Leskovac (1.8), Mlava (1.4), Nišava (1.7), Niš (1.6).
  - 10 current official Serbian vinogorja (PDO-level eligible, K.P.K./K.G.P.K.):
    Avala – Kosmaj (1.12.1; renamed from UK Kosmajsko/Kosmaj), Kragujevac (1.13.4),
    Krnjevo (1.13.1), Kruševac (1.11.7), Kutina (1.6.5), Levač (1.11.4), Ljubić (1.10.1),
    Mihajlovac (1.2.3), Negotin (1.2.4), Oplenac (1.13.2).
  - 2 legacy UK-registered PGIs with no current Serbian appellation counterpart under the
    2015 rejonizacija: Matejevačko, Oreovačko.

Sources (official only, accessed 2026-12-31):
  - Prilog 2: Nazivi vinogradarskih geografskih proizvodnih područja u Republici Srbiji koji
    mogu da se koriste kao oznake geografskog porekla (Pravilnik o rejonizaciji, Sl. glasnik
    RS, br. 45/2015 & 18/2024), Ministry of Agriculture of the Republic of Serbia (via FAOLEX)
  - Pravilnik o uslovima za priznavanje, postupku priznavanja oznaka za mirna vina i neka
    specijalna vina sa geografskim poreklom (Sl. glasnik RS, br. 121/2012 & 102/2014), FAOLEX
  - UK Protected geographical food and drink names register (DEFRA, GOV.UK, 20 May 2021)

Run after t13_rs_vinogorja_g195.py, before build_curated.py. Safe to run again: idempotent.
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
RS_PACK2 = [
    (
        'rs-knjazhevachki-knjazevac', 'Knjaževac', 'Књажевачки/Кnjazevac',
        'knjazhievachki-slash-knjazevac',
        'rejon', 'Knjaževački rejon / Knjaževac (1.3)', 'rs-centralna-srbija',
        'Vinogradarski region Centralna Srbija', None,
        [
            {'id': 'rs-borsko-bor', 'why': 'Borsko vinogorje within Knjaževački rejon'},
            {'id': 'rs-boljevachko-boljevac', 'why': 'Boljevačko vinogorje within Knjaževački rejon'},
            {'id': 'rs-potrkanjsko-potrkanje', 'why': 'Potrkanjsko vinogorje within Knjaževački rejon'},
        ],
        ['Knjaževac', 'Knjazevac', 'Knjaževački', 'Knjaževački rejon', 'Књажевачки', 'Књажевачки/Кnjazevac'],
    ),
    (
        'rs-kosmajsko-kosmaj', 'Avala – Kosmaj', 'Космајско/Kosmaj',
        'kosmajsko-slash-kosmaj',
        'vinogorje', 'Avalsko-kosmajsko vinogorje / Avala – Kosmaj (1.12.1)', 'rs-beogradski-belgrade',
        'Beogradski rejon (Centralna Srbija)', 'Космајско/Kosmaj',
        [
            {'id': 'rs-beogradski-belgrade', 'why': 'Parent Beogradski rejon in Centralna Srbija'},
            {'id': 'rs-grochansko-grocka', 'why': 'Fellow Beogradski rejon vinogorje'},
            {'id': 'rs-dubonsko-dubona', 'why': 'Fellow Beogradski rejon vinogorje'},
        ],
        ['Avala – Kosmaj', 'Avala - Kosmaj', 'Avalsko-kosmajsko', 'Avalsko-kosmajsko vinogorje', 'Kosmaj', 'Kosmajsko', 'Космајско', 'Космајско/Kosmaj'],
    ),
    (
        'rs-kragujevachko-kragujevac', 'Kragujevac', 'Крагујевачко/Kragujevac',
        'kraghujievachko-slash-kragujevac',
        'vinogorje', 'Kragujevačko vinogorje / Kragujevac (1.13.4)', 'rs-sumadija',
        'Šumadijski rejon / Šumadija (Centralna Srbija)', None,
        [
            {'id': 'rs-sumadija', 'why': 'Parent established PDO rejon Šumadija'},
            {'id': 'rs-oplenachki', 'why': 'Fellow Šumadija vinogorje'},
            {'id': 'rs-krnjevachko-krnjevo', 'why': 'Fellow Šumadija vinogorje'},
        ],
        ['Kragujevac', 'Kragujevačko', 'Kragujevačko vinogorje', 'Крагујевачко', 'Крагујевачко/Kragujevac'],
    ),
    (
        'rs-krajinski-krajina', 'Negotinska Krajina', 'Крајински/Krajina',
        'krajinski-slash-krajina',
        'rejon', 'Rejon Negotinska Krajina / Negotinska Krajina (1.2)', 'rs-centralna-srbija',
        'Vinogradarski region Centralna Srbija', 'Крајински/Krajina',
        [
            {'id': 'rs-negotinsko', 'why': 'Negotinsko vinogorje within Rejon Negotinska Krajina'},
            {'id': 'rs-kljuchko-kljuc', 'why': 'Ključko vinogorje within Rejon Negotinska Krajina'},
            {'id': 'rs-mikhajlovachko', 'why': 'Mihajlovačko vinogorje within Rejon Negotinska Krajina'},
        ],
        ['Negotinska Krajina', 'Rejon Negotinska Krajina', 'Krajina', 'Krajinski', 'Крајински', 'Крајински/Krajina', 'Неготинска Крајина'],
    ),
    (
        'rs-krnjevachko-krnjevo', 'Krnjevo', 'Крњевачко/Krnjevo',
        'krnjievachko-slash-krnjevo',
        'vinogorje', 'Krnjevačko vinogorje / Krnjevo (1.13.1)', 'rs-sumadija',
        'Šumadijski rejon / Šumadija (Centralna Srbija)', None,
        [
            {'id': 'rs-sumadija', 'why': 'Parent established PDO rejon Šumadija'},
            {'id': 'rs-oplenachki', 'why': 'Fellow Šumadija vinogorje'},
            {'id': 'rs-kragujevachko-kragujevac', 'why': 'Fellow Šumadija vinogorje'},
        ],
        ['Krnjevo', 'Krnjevačko', 'Krnjevačko vinogorje', 'Крњевачко', 'Крњевачко/Krnjevo'],
    ),
    (
        'rs-krushevachki-krusevac', 'Kruševac', 'Крушевачки/Krusevac',
        'krushievachki-slash-krusevac',
        'vinogorje', 'Kruševačko vinogorje / Kruševac (1.11.7)', 'rs-tri-morave',
        'Rejon Tri Morave (Centralna Srbija)', None,
        [
            {'id': 'rs-tri-morave', 'why': 'Parent established PDO rejon Tri Morave'},
            {'id': 'rs-levachko-levac', 'why': 'Fellow Rejon Tri Morave vinogorje'},
            {'id': 'rs-jagodinski-jagodina', 'why': 'Fellow Rejon Tri Morave vinogorje'},
        ],
        ['Kruševac', 'Krusevac', 'Kruševački', 'Kruševačko', 'Kruševačko vinogorje', 'Крушевачки', 'Крушевачки/Krusevac'],
    ),
    (
        'rs-kutinsko-kutin', 'Kutina', 'Кутинско/Kutin',
        'kutinsko-slash-kutin',
        'vinogorje', 'Kutinsko vinogorje / Kutina (1.6.5)', 'rs-nishki',
        'Niški rejon (Centralna Srbija)', None,
        [
            {'id': 'rs-nishki', 'why': 'Parent Niški rejon in Centralna Srbija'},
            {'id': 'rs-cegarsko-cegar', 'why': 'Fellow Niški rejon vinogorje'},
            {'id': 'rs-aleksinachki-aleksinac', 'why': 'Fellow Niški rejon vinogorje'},
        ],
        ['Kutina', 'Kutin', 'Kutinsko', 'Kutinsko vinogorje', 'Кутинско', 'Кутинско/Kutin'],
    ),
    (
        'rs-leskovachki-leskovac', 'Leskovac', 'Лесковачки/Leskovac',
        'lieskovachki-slash-leskovac',
        'rejon', 'Leskovački rejon / Leskovac (1.8)', 'rs-centralna-srbija',
        'Vinogradarski region Centralna Srbija', None,
        [
            {'id': 'rs-babichko-babicko', 'why': 'Babičko vinogorje within Leskovački rejon'},
            {'id': 'rs-nishki', 'why': 'Neighbouring Niški rejon to the north'},
            {'id': 'rs-centralna-srbija', 'why': 'Parent PGI-level region Centralna Srbija'},
        ],
        ['Leskovac', 'Leskovački', 'Leskovački rejon', 'Лесковачки', 'Лесковачки/Leskovac'],
    ),
    (
        'rs-levachko-levac', 'Levač', 'Левачко/Levac',
        'lievachko-slash-levac',
        'vinogorje', 'Levačko vinogorje / Levač (1.11.4)', 'rs-tri-morave',
        'Rejon Tri Morave (Centralna Srbija)', None,
        [
            {'id': 'rs-tri-morave', 'why': 'Parent established PDO rejon Tri Morave'},
            {'id': 'rs-jagodinski-jagodina', 'why': 'Fellow Rejon Tri Morave vinogorje'},
            {'id': 'rs-krushevachki-krusevac', 'why': 'Fellow Rejon Tri Morave vinogorje'},
        ],
        ['Levač', 'Levac', 'Levačko', 'Levačko vinogorje', 'Левачко', 'Левачко/Levac'],
    ),
    (
        'rs-ljubitshko', 'Ljubić', 'Љубићко / Ljubic',
        'ljubitshko-slash-ljubic',
        'vinogorje', 'Ljubićko vinogorje / Ljubić (1.10.1)', 'rs-chachanski',
        'Čačansko-kraljevački rejon (Centralna Srbija)', None,
        [
            {'id': 'rs-chachanski', 'why': 'Parent Čačansko-kraljevački rejon'},
            {'id': 'rs-jelichko-jelica', 'why': 'Fellow Čačansko-kraljevački rejon vinogorje'},
            {'id': 'rs-ibarsko-ibar', 'why': 'Fellow Čačansko-kraljevački rejon vinogorje'},
        ],
        ['Ljubić', 'Ljubic', 'Ljubićko', 'Ljubićko vinogorje', 'Љубићко', 'Љубићко / Ljubic'],
    ),
    (
        'rs-matejevachko', 'Matejevačko', 'Матејевачко / Matejevac',
        'matiejievachko-slash-matejevac',
        'legacy', None, None, None, None,
        [
            {'id': 'rs-nishki', 'why': 'Current Niški rejon covering the Niš area'},
            {'id': 'rs-cegarsko-cegar', 'why': 'Current Čegarsko vinogorje in Niški rejon'},
            {'id': 'rs-juzhnomoravski', 'why': 'Fellow legacy UK-registered southern Serbian wine PGI'},
        ],
        ['Matejevačko', 'Matejevac', 'Матејевачко', 'Матејевачко / Matejevac'],
    ),
    (
        'rs-mikhajlovachko', 'Mihajlovac', 'Михајловачко / Mihajlovac',
        'mikhajlovachko-slash-mihajlovac',
        'vinogorje', 'Mihajlovačko vinogorje / Mihajlovac (1.2.3)', 'rs-krajinski-krajina',
        'Rejon Negotinska Krajina (Centralna Srbija)', None,
        [
            {'id': 'rs-krajinski-krajina', 'why': 'Parent Rejon Negotinska Krajina'},
            {'id': 'rs-negotinsko', 'why': 'Fellow Negotinska Krajina vinogorje'},
            {'id': 'rs-brzopalanachko-brza-palanka', 'why': 'Fellow Negotinska Krajina vinogorje'},
        ],
        ['Mihajlovac', 'Mihajlovačko', 'Mihajlovačko vinogorje', 'Михајловачко', 'Михајловачко / Mihajlovac'],
    ),
    (
        'rs-mlavski', 'Mlava', 'Млавски / Mlava',
        'mlavski-slash-mlava',
        'rejon', 'Mlavski rejon / Mlava (1.4)', 'rs-centralna-srbija',
        'Vinogradarski region Centralna Srbija', None,
        [
            {'id': 'rs-branichevsko-branicevo', 'why': 'Braničevsko vinogorje within Mlavski rejon'},
            {'id': 'rs-pozarevacko-pozarevac', 'why': 'Požarevačko vinogorje within Mlavski rejon'},
            {'id': 'rs-centralna-srbija', 'why': 'Parent PGI-level region Centralna Srbija'},
        ],
        ['Mlava', 'Mlavski', 'Mlavski rejon', 'Млавски', 'Млавски / Mlava'],
    ),
    (
        'rs-negotinsko', 'Negotin', 'Неготинско / Negotin',
        'nieghotinsko-slash-negotin',
        'vinogorje', 'Negotinsko vinogorje / Negotin (1.2.4)', 'rs-krajinski-krajina',
        'Rejon Negotinska Krajina (Centralna Srbija)', None,
        [
            {'id': 'rs-krajinski-krajina', 'why': 'Parent Rejon Negotinska Krajina'},
            {'id': 'rs-mikhajlovachko', 'why': 'Fellow Negotinska Krajina vinogorje'},
            {'id': 'rs-kljuchko-kljuc', 'why': 'Fellow Negotinska Krajina vinogorje'},
        ],
        ['Negotin', 'Negotinsko', 'Negotinsko vinogorje', 'Неготинско', 'Неготинско / Negotin'],
    ),
    (
        'rs-nishavski', 'Nišava', 'Нишавски / Nisava',
        'nishavski-slash-nisava',
        'rejon', 'Nišavski rejon / Nišava (1.7)', 'rs-centralna-srbija',
        'Vinogradarski region Centralna Srbija', None,
        [
            {'id': 'rs-belopalanachko-bela-palanka', 'why': 'Belopalanačko vinogorje within Nišavski rejon'},
            {'id': 'rs-babushnichko-babusnica', 'why': 'Babušničko vinogorje within Nišavski rejon'},
            {'id': 'rs-nishki', 'why': 'Neighbouring Niški rejon to the west'},
        ],
        ['Nišava', 'Nisava', 'Nišavski', 'Nišavski rejon', 'Нишавски', 'Нишавски / Nisava'],
    ),
    (
        'rs-nishki', 'Niš', 'Нишки / Nis',
        'nishki-slash-nis',
        'rejon', 'Niški rejon / Niš (1.6)', 'rs-centralna-srbija',
        'Vinogradarski region Centralna Srbija', None,
        [
            {'id': 'rs-aleksinachki-aleksinac', 'why': 'Aleksinačko vinogorje within Niški rejon'},
            {'id': 'rs-cegarsko-cegar', 'why': 'Čegarsko vinogorje within Niški rejon'},
            {'id': 'rs-kutinsko-kutin', 'why': 'Kutinsko vinogorje within Niški rejon'},
        ],
        ['Niš', 'Nis', 'Niški', 'Niški rejon', 'Нишки', 'Нишки / Nis'],
    ),
    (
        'rs-oplenachki', 'Oplenac', 'Опленачки / Oplenac',
        'oplienachki-slash-oplenac',
        'vinogorje', 'Oplenačko vinogorje / Oplenac (1.13.2)', 'rs-sumadija',
        'Šumadijski rejon / Šumadija (Centralna Srbija)', None,
        [
            {'id': 'rs-sumadija', 'why': 'Parent established PDO rejon Šumadija'},
            {'id': 'rs-kragujevachko-kragujevac', 'why': 'Fellow Šumadija vinogorje'},
            {'id': 'rs-krnjevachko-krnjevo', 'why': 'Fellow Šumadija vinogorje'},
        ],
        ['Oplenac', 'Oplenački', 'Oplenačko', 'Oplenačko vinogorje', 'Опленачки', 'Опленачки / Oplenac'],
    ),
    (
        'rs-oreovachko', 'Oreovačko', 'Ореовачко / Oreovica',
        'orieovachko-slash-oreovica',
        'legacy', None, None, None, None,
        [
            {'id': 'rs-mlavski', 'why': 'Current Mlavski rejon in eastern Centralna Srbija'},
            {'id': 'rs-pozarevacko-pozarevac', 'why': 'Current Požarevačko vinogorje in Mlavski rejon'},
            {'id': 'rs-matejevachko', 'why': 'Fellow legacy UK-registered Serbian wine PGI'},
        ],
        ['Oreovačko', 'Oreovica', 'Ореовачко', 'Ореовачко / Oreovica'],
    ),
]


def apply_pack2():
    rp = ROOT / 'data/web/regions.json'
    rj = json.loads(rp.read_text('utf8'))
    by_r = {x['id']: x for x in rj}

    sp = ROOT / 'data/web/search.json'
    sj = json.loads(sp.read_text('utf8'))
    by_s = {(x['k'], x['id']): x for x in sj}

    kids_map = {}

    for (rid, disp, reg_name, slug, kind, rs_official, parent_id, rs_parent_label, renamed_from, _trylist, aliases) in RS_PACK2:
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
    apply_pack2()
    print(f'{len(RS_PACK2)} Serbia Pack 2 wine appellations updated and wired')
