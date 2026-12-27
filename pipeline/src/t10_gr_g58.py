"""Tier 10, tenth list (Non-Italy EU 186), group 58 (27 Dec 2026): Greece — all 21 remaining Greek PDOs (979 curated total — completes all Greece data/somm regions).

Run after t10_at_be_cy_g57.py, before build_curated.py. Safe to run again: every value is set, not appended.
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

EU_ANC = EAMB('PDO-GR-A1484', 'Αγχίαλος (Anchialos)')
EU_ARC = EAMB('PDO-GR-A1340', 'Αρχάνες (Archanes)')
EU_CHA = EAMB('PDO-GR-A1615', 'Χάνδακας - Candia (Chandakas - Candia)')
EU_LIM = EAMB('PDO-GR-A1614', 'Λήμνος (Limnos)')
EU_MCC = EAMB('PDO-GR-A1617', 'Malvasia Χάνδακας-Candia')
EU_MPA = EAMB('PDO-GR-A1607', 'Malvasia Πάρος (Malvasia Paros)')
EU_MSI = EAMB('PDO-GR-A1608', 'Malvasia Σητείας (Malvasia Siteias)')
EU_MVK = EAMB('PDO-GR-A1055', 'Μαυροδάφνη Κεφαλληνίας (Mavrodafni Kefallinias)')
EU_MVP = EAMB('PDO-GR-A1048', 'Μαυροδάφνη Πατρών (Mavrodafni Patron)')
EU_MES = EAMB('PDO-GR-A1253', 'Μεσενικόλα (Mesenikola)')
EU_MON = EAMB('PDO-GR-A1533', 'Μονεμβασία - Malvasia (Monemvasia - Malvasia)')
EU_MTP = EAMB('PDO-GR-A1087', 'Μοσχάτο Πατρών (Moschato Patron)')
EU_MTK = EAMB('PDO-GR-A1566', 'Μοσχάτος Κεφαλληνίας (Moschatos Kefallinias)')
EU_MTL = EAMB('PDO-GR-A1432', 'Μοσχάτος Λήμνου (Moschatos Limnou)')
EU_MTR = EAMB('PDO-GR-A1316', 'Μοσχάτος Ρίου Πάτρας (Moschatos Riou Patras)')
EU_MRO = EAMB('PDO-GR-A1567', 'Μοσχάτος Ρόδου (Moschatos Rodou)')
EU_PEZ = EAMB('PDO-GR-A1401', 'Πεζά (Peza)')
EU_PME = EAMB('PDO-GR-A1096', 'Πλαγιές Μελίτωνα (Plagies Melitona)')
EU_ROD = EAMB('PDO-GR-A1612', 'Ρόδος (Rodos)')
EU_ROM = EAMB('PDO-GR-A1240', 'Ρομπόλα Κεφαλληνίας (Rompola Kefallinias)')
EU_ZIT = EAMB('PDO-GR-A1532', 'Ζίτσα (Zitsa)')

G58 = {
    'gr-anchialos': {
        'year': None,
        'history': (
            'Anchialos is a white-only coastal Thessaly PDO on the Pagasetic Gulf near Volos in central Greece (EU PDO-GR-A1484). Savatiano and Roditis yield dry, semi-dry and semi-sweet whites with citrus, pear and melon fruit plus oak-aged Réserve and Grande Réserve bottlings.',
            [('EU PDO', 'Greek PDO registered on EU eAmbrosia (PDO-GR-A1484)')],
            [EU_ANC]
        ),
        'search': ['Anchialos', 'PDO Anchialos', 'Nea Anchialos'],
    },
    'gr-archanes': {
        'year': None,
        'history': (
            'Archanes is a red-only inland Cretan PDO south of Heraklion (EU PDO-GR-A1340). Co-fermented Kotsifali and Mandilaria produce bright ruby dry reds with spice and dried-fruit notes, including oak-aged Réserve (2 years) and Grande Réserve (4 years) tiers.',
            [('EU PDO', 'Greek PDO registered on EU eAmbrosia (PDO-GR-A1340)')],
            [EU_ARC]
        ),
        'search': ['Archanes', 'PDO Archanes'],
    },
    'gr-chandakas-candia': {
        'year': None,
        'history': (
            'Chandakas - Candia is a central Crete PDO around Heraklion covering both dry white and dry red wines (EU PDO-GR-A1615). Cretan whites from Assyrtiko, Vidiano, Vilana, Athiri and Thrapsathiri sit alongside structured Kotsifali and Mandilaria reds with Réserve and Grande Réserve ageing tiers.',
            [('EU PDO', 'Greek PDO registered on EU eAmbrosia (PDO-GR-A1615)')],
            [EU_CHA]
        ),
        'search': ['Chandakas - Candia', 'Chandakas Candia', 'Candia'],
    },
    'gr-limnos': {
        'year': None,
        'history': (
            'Limnos is a northeastern Aegean volcanic-island PDO (EU PDO-GR-A1614). Muscat of Alexandria produces floral, citrus-scented dry to semi-sweet whites, while native Limnio yields spiced ruby reds as well as sun-dried sweet and fortified red wines.',
            [('EU PDO', 'Greek PDO registered on EU eAmbrosia (PDO-GR-A1614)')],
            [EU_LIM]
        ),
        'search': ['Limnos', 'Lemnos', 'PDO Limnos'],
    },
    'gr-malvasia-chandakas-candia': {
        'year': None,
        'history': (
            'Malvasia Chandakas-Candia is a sweet Cretan PDO around Heraklion dedicated to sun-dried and fortified oxidative wines aged at least 24 months in oak (EU PDO-GR-A1617). Native Cretan varieties—Assyrtiko, Athiri, Vidiano, Thrapsathiri and white-vinified Liatiko—yield amber honeyed Liastos and dark-amber liqueur wines.',
            [('EU PDO', 'Greek PDO registered on EU eAmbrosia (PDO-GR-A1617)')],
            [EU_MCC]
        ),
        'search': ['Malvasia Chandakas-Candia', 'Malvasia Chandakas Candia'],
    },
    'gr-malvasia-paros': {
        'year': None,
        'history': (
            'Malvasia Paros is a Cycladic sweet-wine PDO on the island of Paros (EU PDO-GR-A1607). Sun-dried Monemvasia (at least 85%) with Assyrtiko undergoes at least 24 months of oxidative oak ageing as either a naturally sweet wine or a fortified liqueur wine.',
            [('EU PDO', 'Greek PDO registered on EU eAmbrosia (PDO-GR-A1607)')],
            [EU_MPA]
        ),
        'search': ['Malvasia Paros', 'PDO Malvasia Paros'],
    },
    'gr-malvasia-siteias': {
        'year': None,
        'history': (
            'Malvasia Siteias is an eastern Crete sweet-wine PDO in the Siteia hills (EU PDO-GR-A1608). Sun-dried Assyrtiko, Athiri, Thrapsathiri, white-vinified Liatiko and up to 15% Muscat and Malvasia di Candia aromatica age oxidatively for at least 24 months as Liastos or liqueur wine.',
            [('EU PDO', 'Greek PDO registered on EU eAmbrosia (PDO-GR-A1608)')],
            [EU_MSI]
        ),
        'search': ['Malvasia Siteias', 'Malvasia Sitia', 'PDO Malvasia Siteias'],
    },
    'gr-mavrodafni-kefallinias': {
        'year': None,
        'history': (
            'Mavrodafni Kefallinias is a fortified red liqueur-wine PDO on the Ionian island of Kefalonia (EU PDO-GR-A1055). Made from Mavrodafni (over 50%, alone or co-fermented with Mavri Korinthiaki), grape spirit halts fermentation to yield deep, tannic sweet reds with fig, plum and cocoa notes.',
            [('EU PDO', 'Greek PDO registered on EU eAmbrosia (PDO-GR-A1055)')],
            [EU_MVK]
        ),
        'search': ['Mavrodafni Kefallinias', 'Mavrodaphne of Kefalonia', 'Mavrodaphne of Cephalonia'],
    },
    'gr-mavrodafni-patron': {
        'year': None,
        'history': (
            'Mavrodafni Patron is a fortified red liqueur-wine PDO in Achaea around Patras in the northern Peloponnese (EU PDO-GR-A1048). Made predominantly from Mavrodafni (over 51%, optionally blended with Mavri Korinthiaki), wines age at least 12 months in oak and up to seven years for Grand Reserve.',
            [('EU PDO', 'Greek PDO registered on EU eAmbrosia (PDO-GR-A1048)')],
            [EU_MVP]
        ),
        'search': ['Mavrodafni Patron', 'Mavrodaphne of Patras', 'PDO Mavrodafni Patron'],
    },
    'gr-mesenikola': {
        'year': None,
        'history': (
            'Mesenikola is a red-only mountain PDO near Lake Plastiras in Karditsa, Thessaly (EU PDO-GR-A1253). Native Mavro Mesenikola blended with Syrah and Carignan produces ruby dry reds with forest-fruit and pepper notes, plus oak-aged Réserve and Grande Réserve tiers.',
            [('EU PDO', 'Greek PDO registered on EU eAmbrosia (PDO-GR-A1253)')],
            [EU_MES]
        ),
        'search': ['Mesenikola', 'Messenikola', 'PDO Mesenikola'],
    },
    'gr-monemvasia-malvasia': {
        'year': None,
        'history': (
            'Monemvasia - Malvasia is a southeastern Peloponnese sweet-wine PDO in Laconia (EU PDO-GR-A1533). Sun-dried Monemvasia (at least 51%) with Assyrtiko, Kydonitsa and Asproudes ages at least 24 months oxidatively in oak as naturally sweet or fortified liqueur wine.',
            [('EU PDO', 'Greek PDO registered on EU eAmbrosia (PDO-GR-A1533)')],
            [EU_MON]
        ),
        'search': ['Monemvasia - Malvasia', 'Monemvasia Malvasia'],
    },
    'gr-moschato-patron': {
        'year': None,
        'history': (
            'Moschato Patron is a sweet white Muscat PDO in Achaea around Patras in the northern Peloponnese (EU PDO-GR-A1087). It encompasses fortified vin doux naturel (including Grand Cru selected vineyards), mistelle-style liqueur wine and naturally sweet wine from sun-dried grapes.',
            [('EU PDO', 'Greek PDO registered on EU eAmbrosia (PDO-GR-A1087)')],
            [EU_MTP]
        ),
        'search': ['Moschato Patron', 'Muscat of Patras', 'PDO Moschato Patron'],
    },
    'gr-moschatos-kefallinias': {
        'year': None,
        'history': (
            'Moschatos Kefallinias is a sweet white Muscat PDO on the Ionian island of Kefalonia (EU PDO-GR-A1566). It covers fortified vin doux naturel (including Grand Cru selected vineyards), pre-fermentation fortified sweet wine and unfortified sun-dried Muscat.',
            [('EU PDO', 'Greek PDO registered on EU eAmbrosia (PDO-GR-A1566)')],
            [EU_MTK]
        ),
        'search': ['Moschatos Kefallinias', 'Muscat of Kefalonia', 'Muscat of Cephalonia'],
    },
    'gr-moschatos-limnou': {
        'year': None,
        'history': (
            'Moschatos Limnou is a sweet white Muscat PDO on the northeastern Aegean island of Limnos (EU PDO-GR-A1432). Volcanic slopes yield golden, apricot-and-rose-scented fortified vin doux naturel (including Grand Cru) and naturally sweet sun-dried Muscat wines.',
            [('EU PDO', 'Greek PDO registered on EU eAmbrosia (PDO-GR-A1432)')],
            [EU_MTL]
        ),
        'search': ['Moschatos Limnou', 'Muscat of Limnos', 'Muscat of Lemnos'],
    },
    'gr-moschatos-riou-patras': {
        'year': None,
        'history': (
            'Moschatos Riou Patras is a sweet white Muscat PDO on the coastal hills east of Patras in the northern Peloponnese (EU PDO-GR-A1316). It produces fortified vin doux naturel (including Grand Cru), pre-fermentation fortified liqueur wine and age-worthy sun-dried naturally sweet Muscat.',
            [('EU PDO', 'Greek PDO registered on EU eAmbrosia (PDO-GR-A1316)')],
            [EU_MTR]
        ),
        'search': ['Moschatos Riou Patras', 'Muscat of Rio Patras', 'Rio Patras'],
    },
    'gr-moschatos-rodou': {
        'year': None,
        'history': (
            'Moschatos Rodou is a sweet white Muscat PDO on the Dodecanese island of Rhodes in the southeastern Aegean (EU PDO-GR-A1567). Warm island vineyards yield citrus-peel and rose-scented fortified vin doux naturel (including Grand Cru), sweet liqueur wine and sun-dried naturally sweet Muscat.',
            [('EU PDO', 'Greek PDO registered on EU eAmbrosia (PDO-GR-A1567)')],
            [EU_MRO]
        ),
        'search': ['Moschatos Rodou', 'Muscat of Rhodes', 'PDO Moschatos Rodou'],
    },
    'gr-peza': {
        'year': None,
        'history': (
            'Peza is an inland central Crete PDO south of Heraklion spanning mountain-grown Vilana whites and Kotsifali–Mandilaria reds (EU PDO-GR-A1401). Both dry whites and dry reds include oak-aged Réserve and Grande Réserve tiers.',
            [('EU PDO', 'Greek PDO registered on EU eAmbrosia (PDO-GR-A1401)')],
            [EU_PEZ]
        ),
        'search': ['Peza', 'PDO Peza'],
    },
    'gr-plagies-melitona': {
        'year': None,
        'history': (
            'Plagies Melitona (Slopes of Meliton) is a coastal peninsula PDO around Neos Marmaras on Sithonia in Halkidiki, northern Greece (EU PDO-GR-A1096). Dry whites from Athiri, Assyrtiko and Roditis sit alongside structured reds from Limnio, Cabernet Sauvignon and Cabernet Franc.',
            [('EU PDO', 'Greek PDO registered on EU eAmbrosia (PDO-GR-A1096)')],
            [EU_PME]
        ),
        'search': ['Plagies Melitona', 'Slopes of Meliton', 'Cotes de Meliton'],
    },
    'gr-rodos': {
        'year': None,
        'history': (
            'Rodos (Rhodes) is a Dodecanese island PDO in the southeastern Aegean (EU PDO-GR-A1612). Native Athiri, Assyrtiko and Malagousia yield floral dry to semi-sweet whites and sparkling wines alongside Mandilaria and Mavrothiriko reds and rosés.',
            [('EU PDO', 'Greek PDO registered on EU eAmbrosia (PDO-GR-A1612)')],
            [EU_ROD]
        ),
        'search': ['Rodos', 'Rhodes', 'PDO Rodos'],
    },
    'gr-rompola-kefallinias': {
        'year': None,
        'history': (
            'Rompola Kefallinias (Robola of Kefalonia) is a dry white PDO on the stony limestone slopes of Kefalonia in the Ionian Islands (EU PDO-GR-A1240). Native Robola yields crisp, mineral, citrus-scented whites alongside oak-aged Réserve and Grande Réserve bottlings.',
            [('EU PDO', 'Greek PDO registered on EU eAmbrosia (PDO-GR-A1240)')],
            [EU_ROM]
        ),
        'search': ['Rompola Kefallinias', 'Robola of Kefalonia', 'Robola of Cephalonia'],
    },
    'gr-zitsa': {
        'year': None,
        'history': (
            'Zitsa is a high-plateau white-only PDO near Ioannina in Epirus, northwestern Greece (EU PDO-GR-A1532). Native Debina yields crisp, floral dry still whites (with Réserve and Grande Réserve oak-aged tiers) alongside dry and semi-dry quality sparkling whites.',
            [('EU PDO', 'Greek PDO registered on EU eAmbrosia (PDO-GR-A1532)')],
            [EU_ZIT]
        ),
        'search': ['Zitsa', 'PDO Zitsa'],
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
    for rid, x in G58.items():
        e = by['region', rid]
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in x['search']) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for rid, x in G58.items():
        apply(rid, x)
    search_names()
    print(len(G58), 'regions')
