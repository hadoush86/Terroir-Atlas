"""Tier 13, Serbia Pack 4 — Final 18 Serbian Wine Appellations (S–Ž),
group 198 (31 Dec 2026): +18 curated guides (2,402 curated total; SERBIA 116/116 100% COMPLETE).

Covers the final 18 existing Serbian entries (S–Ž), applying Owner Decisions 1 & 5
and wiring parent/children links for all non-legacy vinogorja:
  - 3 current official Serbian rejoni (PDO-level eligible, K.P.K./K.G.P.K.):
    Subotica / Subotičko-horgoška peščara (2.2), Toplica (1.5), Vranje (1.9).
  - 10 current official Serbian vinogorja (PDO-level eligible, K.P.K./K.G.P.K.):
    Surdulica (1.9.1), Temnić (1.11.5), Trstenik (1.11.6), Vinarci (1.8.3),
    Vlasotince (1.8.4), Vršac (2.6.1), Vrtogoš (1.9.2), Zaječar (1.3.3),
    Žitkovac (1.6.3), Župa (1.11.8).
  - 5 legacy UK-registered PGIs with no current Serbian appellation counterpart under the
    2015 rejonizacija: Tamnavsko, Timočki, Venčačko, Vrbičko, Zapadnomoravski.

Completes Serbia 100%: 102/102 official Prilog 2 names (3 PGI-level regioni, 22 PDO-level
eligible rejoni incl. established PDOs Šumadija & Tri Morave, 77 PDO-level eligible vinogorja)
plus all 14/14 legacy UK-registered PGIs.

Sources (official only, accessed 2026-12-31):
  - Prilog 2: Nazivi vinogradarskih geografskih proizvodnih područja u Republici Srbiji koji
    mogu da se koriste kao oznake geografskog porekla (Pravilnik o rejonizaciji, Sl. glasnik
    RS, br. 45/2015 & 18/2024), Ministry of Agriculture of the Republic of Serbia (via FAOLEX)
  - Pravilnik o uslovima za priznavanje, postupku priznavanja oznaka za mirna vina i neka
    specijalna vina sa geografskim poreklom (Sl. glasnik RS, br. 121/2012 & 102/2014), FAOLEX
  - UK Protected geographical food and drink names register (DEFRA, GOV.UK, 20 May 2021)

Run after t13_rs3_g197.py, before build_curated.py. Safe to run again: idempotent.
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
#   rs_parent_label (or None), try_list, aliases
RS_PACK4 = [
    (
        'rs-subotichko-khorgoshka-peshchara', 'Subotica – Horgoš Sands',
        'Суботичко- хоргошка пешчара / Subotica-Horgos Sands',
        'subotichko-khorghoshka-pieshchara-slash-subotica-horgos-sands',
        'rejon', 'Subotički rejon / Subotica / Subotičko-horgoška peščara (2.2)', 'rs-vojvodina',
        'Vinogradarski region Vojvodina',
        [
            {'id': 'rs-palitshko', 'why': 'Palićko vinogorje within Subotički rejon'},
            {'id': 'rs-khorgoshko', 'why': 'Horgoško vinogorje within Subotički rejon'},
            {'id': 'rs-ridjicko-ridjica', 'why': 'Riđičko vinogorje within Subotički rejon'},
        ],
        ['Subotica', 'Subotički rejon', 'Subotičko-horgoška peščara', 'Subotica-Horgos Sands', 'Суботичко-хоргошка пешчара'],
    ),
    (
        'rs-surdulichko', 'Surdulica', 'Сурдуличко / Surdulica',
        'surdulichko-slash-surdulica',
        'vinogorje', 'Surduličko vinogorje / Surdulica (1.9.1)', 'rs-vranjski-vranje',
        'Vranjski rejon (Centralna Srbija)',
        [
            {'id': 'rs-vranjski-vranje', 'why': 'Parent Vranjski rejon in southern Serbia'},
            {'id': 'rs-vrtogoshko-vrtogos', 'why': 'Fellow Vranjski rejon vinogorje'},
            {'id': 'rs-bushtranjsko-bustranje', 'why': 'Fellow Vranjski rejon vinogorje'},
        ],
        ['Surdulica', 'Surduličko', 'Surduličko vinogorje', 'Сурдуличко', 'Сурдуличко / Surdulica'],
    ),
    (
        'rs-tamnavsko', 'Tamnavsko', 'Тамнавско / Tamnava',
        'tamnavsko-slash-tamnava',
        'legacy', None, None, None,
        [
            {'id': 'rs-potserski-cer', 'why': 'Current Cer-Valjevo rejon in western Centralna Srbija'},
            {'id': 'rs-kolubarsko-ljisko', 'why': 'Current Kolubara – Ljig vinogorje'},
            {'id': 'rs-rasinsko-rasina', 'why': 'Fellow legacy UK-registered Serbian wine PGI'},
        ],
        ['Tamnavsko', 'Tamnava', 'Тамнавско', 'Тамнавско / Tamnava'],
    ),
    (
        'rs-temnichko', 'Temnić', 'Темничко / Temnic',
        'tiemnichko-slash-temnic',
        'vinogorje', 'Temnićko vinogorje / Temnić (1.11.5)', 'rs-tri-morave',
        'Rejon Tri Morave (Centralna Srbija)',
        [
            {'id': 'rs-tri-morave', 'why': 'Parent established PDO rejon Tri Morave'},
            {'id': 'rs-trstenichko', 'why': 'Fellow Rejon Tri Morave vinogorje'},
            {'id': 'rs-levachko-levac', 'why': 'Fellow Rejon Tri Morave vinogorje'},
        ],
        ['Temnić', 'Temnic', 'Temnićko', 'Temnićko vinogorje', 'Темничко', 'Темничко / Temnic'],
    ),
    (
        'rs-timochki', 'Timočki', 'Тимочки / Timok',
        'timochki-slash-timok',
        'legacy', None, None, None,
        [
            {'id': 'rs-krajinski-krajina', 'why': 'Current Rejon Negotinska Krajina in eastern Serbia'},
            {'id': 'rs-knjazhevachki-knjazevac', 'why': 'Current Knjaževački rejon in eastern Serbia'},
            {'id': 'rs-zajecharsko-zajecar', 'why': 'Current Zaječarsko vinogorje in eastern Serbia'},
        ],
        ['Timočki', 'Timok', 'Тимочки', 'Тимочки / Timok'],
    ),
    (
        'rs-toplichki', 'Toplica', 'Топлички / Toplica',
        'toplichki-slash-toplica',
        'rejon', 'Toplički rejon / Toplica (1.5)', 'rs-centralna-srbija',
        'Vinogradarski region Centralna Srbija',
        [
            {'id': 'rs-prokupachko-prokuplje', 'why': 'Prokupačko vinogorje within Toplički rejon'},
            {'id': 'rs-jugbogdanovacko-jug-bogdan', 'why': 'Jugbogdanovačko vinogorje within Toplički rejon'},
            {'id': 'rs-zitoradjsko-zitoradja', 'why': 'Žitorađsko vinogorje within Toplički rejon'},
        ],
        ['Toplica', 'Toplički', 'Toplički rejon', 'Топлички', 'Топлички / Toplica'],
    ),
    (
        'rs-trstenichko', 'Trstenik', 'Трстеничко / Trstenik',
        'trstienichko-slash-trstenik',
        'vinogorje', 'Trsteničko vinogorje / Trstenik (1.11.6)', 'rs-tri-morave',
        'Rejon Tri Morave (Centralna Srbija)',
        [
            {'id': 'rs-tri-morave', 'why': 'Parent established PDO rejon Tri Morave'},
            {'id': 'rs-temnichko', 'why': 'Fellow Rejon Tri Morave vinogorje'},
            {'id': 'rs-zhupsko-zupa', 'why': 'Fellow Rejon Tri Morave vinogorje'},
        ],
        ['Trstenik', 'Trsteničko', 'Trsteničko vinogorje', 'Трстеничко', 'Трстеничко / Trstenik'],
    ),
    (
        'rs-venchachko-vencac', 'Venčačko', 'Венчачко/Vencac',
        'vienchachko-slash-vencac',
        'legacy', None, None, None,
        [
            {'id': 'rs-sumadija', 'why': 'Current established PDO rejon Šumadija'},
            {'id': 'rs-oplenachki', 'why': 'Current Oplenačko vinogorje in Šumadija'},
            {'id': 'rs-vrbichko-vrbica', 'why': 'Fellow legacy UK-registered Serbian wine PGI'},
        ],
        ['Venčačko', 'Vencac', 'Venčac', 'Венчачко', 'Венчачко/Vencac'],
    ),
    (
        'rs-vinarachko-vinarce', 'Vinarci', 'Винарачко/Vinarce',
        'vinarachko-slash-vinarce',
        'vinogorje', 'Vinaračko vinogorje / Vinarci (1.8.3)', 'rs-leskovachki-leskovac',
        'Leskovački rejon (Centralna Srbija)',
        [
            {'id': 'rs-leskovachki-leskovac', 'why': 'Parent Leskovački rejon in southern Serbia'},
            {'id': 'rs-vlasotinachko-vlasotince', 'why': 'Fellow Leskovački rejon vinogorje'},
            {'id': 'rs-pustorechko-pusta-reka', 'why': 'Fellow Leskovački rejon vinogorje'},
        ],
        ['Vinarci', 'Vinarce', 'Vinaračko', 'Vinaračko vinogorje', 'Винарачко', 'Винарачко/Vinarce'],
    ),
    (
        'rs-vlasotinachko-vlasotince', 'Vlasotince', 'Власотиначко /Vlasotince',
        'vlasotinachko-slash-vlasotince',
        'vinogorje', 'Vlasotinačko vinogorje / Vlasotince (1.8.4)', 'rs-leskovachki-leskovac',
        'Leskovački rejon (Centralna Srbija)',
        [
            {'id': 'rs-leskovachki-leskovac', 'why': 'Parent Leskovački rejon in southern Serbia'},
            {'id': 'rs-vinarachko-vinarce', 'why': 'Fellow Leskovački rejon vinogorje'},
            {'id': 'rs-babichko-babicko', 'why': 'Fellow Leskovački rejon vinogorje'},
        ],
        ['Vlasotince', 'Vlasotinačko', 'Vlasotinačko vinogorje', 'Власотиначко', 'Власотиначко /Vlasotince'],
    ),
    (
        'rs-vranjski-vranje', 'Vranje', 'Врањски/Vranje',
        'vranjski-slash-vranje',
        'rejon', 'Vranjski rejon / Vranje (1.9)', 'rs-centralna-srbija',
        'Vinogradarski region Centralna Srbija',
        [
            {'id': 'rs-surdulichko', 'why': 'Surduličko vinogorje within Vranjski rejon'},
            {'id': 'rs-vrtogoshko-vrtogos', 'why': 'Vrtogoško vinogorje within Vranjski rejon'},
            {'id': 'rs-bushtranjsko-bustranje', 'why': 'Buštranjsko vinogorje within Vranjski rejon'},
        ],
        ['Vranje', 'Vranjski', 'Vranjski rejon', 'Врањски', 'Врањски/Vranje'],
    ),
    (
        'rs-vrbichko-vrbica', 'Vrbičko', 'Врбичко/Vrbica',
        'vrbichko-slash-vrbica',
        'legacy', None, None, None,
        [
            {'id': 'rs-sumadija', 'why': 'Current established PDO rejon Šumadija'},
            {'id': 'rs-oplenachki', 'why': 'Current Oplenačko vinogorje in Šumadija'},
            {'id': 'rs-venchachko-vencac', 'why': 'Fellow legacy UK-registered Serbian wine PGI'},
        ],
        ['Vrbičko', 'Vrbica', 'Врбичко', 'Врбичко/Vrbica'],
    ),
    (
        'rs-vrshachko-vrsac', 'Vršac', 'Вршачко/Vrsac',
        'vrshachko-slash-vrsac',
        'vinogorje', 'Vršačko vinogorje / Vršac (2.6.1)', 'rs-juzhnobanatski-southern-banat',
        'Južnobanatski rejon (Vojvodina)',
        [
            {'id': 'rs-juzhnobanatski-southern-banat', 'why': 'Parent Južnobanatski rejon in Vojvodina'},
            {'id': 'rs-belotsrkvansko-bela-crkva', 'why': 'Fellow Južnobanatski rejon vinogorje'},
            {'id': 'rs-deliblatska-peshchara-deliblato-sands', 'why': 'Fellow Južnobanatski rejon vinogorje'},
        ],
        ['Vršac', 'Vrsac', 'Vršačko', 'Vršačko vinogorje', 'Вршачко', 'Вршачко/Vrsac'],
    ),
    (
        'rs-vrtogoshko-vrtogos', 'Vrtogoš', 'Вртогошко/Vrtogos',
        'vrtoghoshko-slash-vrtogos',
        'vinogorje', 'Vrtogoško vinogorje / Vrtogoš (1.9.2)', 'rs-vranjski-vranje',
        'Vranjski rejon (Centralna Srbija)',
        [
            {'id': 'rs-vranjski-vranje', 'why': 'Parent Vranjski rejon in southern Serbia'},
            {'id': 'rs-surdulichko', 'why': 'Fellow Vranjski rejon vinogorje'},
            {'id': 'rs-bushtranjsko-bustranje', 'why': 'Fellow Vranjski rejon vinogorje'},
        ],
        ['Vrtogoš', 'Vrtogos', 'Vrtogoško', 'Vrtogoško vinogorje', 'Вртогошко', 'Вртогошко/Vrtogos'],
    ),
    (
        'rs-zajecharsko-zajecar', 'Zaječar', 'Зајечарско/Zajecar',
        'zajiecharsko-slash-zajecar',
        'vinogorje', 'Zaječarsko vinogorje / Zaječar (1.3.3)', 'rs-knjazhevachki-knjazevac',
        'Knjaževački rejon (Centralna Srbija)',
        [
            {'id': 'rs-knjazhevachki-knjazevac', 'why': 'Parent Knjaževački rejon in eastern Serbia'},
            {'id': 'rs-boljevachko-boljevac', 'why': 'Fellow Knjaževački rejon vinogorje'},
            {'id': 'rs-borsko-bor', 'why': 'Fellow Knjaževački rejon vinogorje'},
        ],
        ['Zaječar', 'Zajecar', 'Zaječarsko', 'Zaječarsko vinogorje', 'Зајечарско', 'Зајечарско/Zajecar'],
    ),
    (
        'rs-zapadnomoravski-zapadna-morava', 'Zapadnomoravski', 'Западноморавски/Zapadna Morava',
        'zapadnomoravski-slash-zapadna-morava',
        'legacy', None, None, None,
        [
            {'id': 'rs-chachanski', 'why': 'Current Čačansko-kraljevački rejon along the West Morava'},
            {'id': 'rs-tri-morave', 'why': 'Current established PDO rejon Tri Morave'},
            {'id': 'rs-timochki', 'why': 'Fellow legacy UK-registered Serbian wine PGI'},
        ],
        ['Zapadnomoravski', 'Zapadna Morava', 'Западноморавски', 'Западноморавски/Zapadna Morava'],
    ),
    (
        'rs-zhitkovachko-zitkoac', 'Žitkovac', 'Житковачко/Zitkoac',
        'zhitkovachko-slash-zitkoac',
        'vinogorje', 'Žitkovačko vinogorje / Žitkovac (1.6.3)', 'rs-nishki',
        'Niški rejon (Centralna Srbija)',
        [
            {'id': 'rs-nishki', 'why': 'Parent Niški rejon in Centralna Srbija'},
            {'id': 'rs-aleksinachki-aleksinac', 'why': 'Fellow Niški rejon vinogorje'},
            {'id': 'rs-cegarsko-cegar', 'why': 'Fellow Niški rejon vinogorje'},
        ],
        ['Žitkovac', 'Zitkoac', 'Žitkovačko', 'Žitkovačko vinogorje', 'Житковачко', 'Житковачко/Zitkoac'],
    ),
    (
        'rs-zhupsko-zupa', 'Župa', 'Жупско/Zupa',
        'zhupsko-slash-zupa',
        'vinogorje', 'Župsko vinogorje / Župa (1.11.8)', 'rs-tri-morave',
        'Rejon Tri Morave (Centralna Srbija)',
        [
            {'id': 'rs-tri-morave', 'why': 'Parent established PDO rejon Tri Morave'},
            {'id': 'rs-krushevachki-krusevac', 'why': 'Fellow Rejon Tri Morave vinogorje'},
            {'id': 'rs-trstenichko', 'why': 'Fellow Rejon Tri Morave vinogorje'},
        ],
        ['Župa', 'Zupa', 'Župsko', 'Župsko vinogorje', 'Жупско', 'Жупско/Zupa'],
    ),
]


def apply_pack4():
    rp = ROOT / 'data/web/regions.json'
    rj = json.loads(rp.read_text('utf8'))
    by_r = {x['id']: x for x in rj}

    sp = ROOT / 'data/web/search.json'
    sj = json.loads(sp.read_text('utf8'))
    by_s = {(x['k'], x['id']): x for x in sj}

    kids_map = {}

    for (rid, disp, reg_name, slug, kind, rs_official, parent_id, rs_parent_label, _trylist, aliases) in RS_PACK4:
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
            if parent_id:
                d['parent'] = parent_id
                kids_map.setdefault(parent_id, set()).add(rid)
                if rid in by_r:
                    by_r[rid]['parent'] = parent_id

        p.write_text(json.dumps(d, ensure_ascii=False, indent=1), 'utf8')

        if ('region', rid) in by_s:
            se = by_s['region', rid]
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
    apply_pack4()
    print(f'{len(RS_PACK4)} Serbia Pack 4 wine appellations updated and wired (SERBIA 116/116 COMPLETE)')
