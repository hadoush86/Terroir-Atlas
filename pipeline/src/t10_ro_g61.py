"""Tier 10, tenth list (Non-Italy EU 186), group 61 (27 Dec 2026): Romania — final 25 Romanian PDOs (1,048 curated total — completes all RO data/somm regions).

Run after t10_cz_hr_si_g60.py, before build_curated.py. Safe to run again: every value is set, not appended.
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

EU_AIUD = EAMB('PDO-RO-A0366', 'Aiud')
EU_ALBA = EAMB('PDO-RO-A0368', 'Alba Iulia')
EU_BABA = EAMB('PDO-RO-A1424', 'Babadag')
EU_BANA = EAMB('PDO-RO-A0028', 'Banat')
EU_BANU = EAMB('PDO-RO-A1558', 'Banu Mărăcine')
EU_BOHO = EAMB('PDO-RO-A0138', 'Bohotin')
EU_COTE = EAMB('PDO-RO-A1577', 'Coteşti')
EU_CRIS = EAMB('PDO-RO-A0105', 'Crişana')
EU_DBUJ = EAMB('PDO-RO-A0132', 'Dealu Bujorului')
EU_HUSI = EAMB('PDO-RO-A1583', 'Huşi')
EU_IANA = EAMB('PDO-RO-A0136', 'Iana')
EU_IASI = EAMB('PDO-RO-A0139', 'Iaşi')
EU_LECH = EAMB('PDO-RO-A0369', 'Lechinţa')
EU_MEHE = EAMB('PDO-RO-A1072', 'Mehedinţi')
EU_MINI = EAMB('PDO-RO-A0029', 'Miniş')
EU_NICO = EAMB('PDO-RO-A0133', 'Nicoreşti')
EU_ODOB = EAMB('PDO-RO-A1586', 'Odobeşti')
EU_OLTI = EAMB('PDO-RO-A0611', 'Oltina')
EU_PANC = EAMB('PDO-RO-A1093', 'Panciu')
EU_PIET = EAMB('PDO-RO-A0134', 'Pietroasa')
EU_SAMB = EAMB('PDO-RO-A0282', 'Sâmbureşti')
EU_SARI = EAMB('PDO-RO-A1575', 'Sarica Niculiţel')
EU_SEBE = EAMB('PDO-RO-A0371', 'Sebeş-Apold')
EU_SEGA = EAMB('PDO-RO-A1214', 'Segarcea')
EU_STEF = EAMB('PDO-RO-A1309', 'Ştefăneşti')

G61 = {
    'ro-aiud': {
        'year': None,
        'history': (
            'Aiud is a Transylvanian white-wine DOC in Alba County along the Mureş valley in central Romania (EU PDO-RO-A0366). Cool continental hills yield fresh, high-acid varietal whites including Fetească regală, Sauvignon blanc, Riesling italian, Muscat Ottonel and Traminer roz.',
            [('EU PDO', 'Romanian DOC wine registered on EU eAmbrosia (PDO-RO-A0366)')],
            [EU_AIUD]
        ),
        'search': ['Aiud', 'DOC Aiud'],
    },
    'ro-alba-iulia': {
        'year': None,
        'history': (
            'Alba Iulia is a Transylvanian white-wine DOC in central Romania along the Mureş corridor (EU PDO-RO-A0368). Its cool continental slopes produce lively varietal whites led by Fetească regală, Sauvignon, Muscat Ottonel, Traminer roz and citrus-toned Neuburger.',
            [('EU PDO', 'Romanian DOC wine registered on EU eAmbrosia (PDO-RO-A0368)')],
            [EU_ALBA]
        ),
        'search': ['Alba Iulia', 'DOC Alba Iulia'],
    },
    'ro-babadag': {
        'year': None,
        'history': (
            'Babadag is a Dobrogea DOC in southeastern Romania near the Black Sea and Danube Delta (EU PDO-RO-A1424). Warm coastal and plateau conditions produce crisp whites from Muscat Ottonel, Chardonnay and Columna alongside velvety Merlot and plum-scented Fetească neagră.',
            [('EU PDO', 'Romanian DOC wine registered on EU eAmbrosia (PDO-RO-A1424)')],
            [EU_BABA]
        ),
        'search': ['Babadag', 'DOC Babadag'],
    },
    'ro-banat': {
        'year': None,
        'history': (
            'Banat is a western Romanian DOC across the hilly foothills of Timiş and Caraş-Severin counties (EU PDO-RO-A0028). It covers varietal whites such as Muscat Ottonel, Sauvignon, Fetească regală and Majarcă alongside structured Cabernet Sauvignon, Merlot, Pinot noir and Burgund mare.',
            [('EU PDO', 'Romanian DOC wine registered on EU eAmbrosia (PDO-RO-A0028)')],
            [EU_BANA]
        ),
        'search': ['Banat', 'DOC Banat'],
    },
    'ro-banu-maracine': {
        'year': None,
        'history': (
            'Banu Mărăcine is an Oltenian DOC on the Jiu terraces near Craiova in southwestern Romania (EU PDO-RO-A1558). Warm southern exposures produce floral Fetească albă, Sauvignon and Tămâioasă Românească alongside fruity, spicy Novac, Negru de Drăgăşani and Cabernet Sauvignon.',
            [('EU PDO', 'Romanian DOC wine registered on EU eAmbrosia (PDO-RO-A1558)')],
            [EU_BANU]
        ),
        'search': ['Banu Mărăcine', 'Banu Maracine', 'DOC Banu Mărăcine'],
    },
    'ro-bohotin': {
        'year': None,
        'history': (
            'Bohotin is a Moldavian hills DOC in Iaşi County, northeastern Romania (EU PDO-RO-A0138). Its defining wine is aromatic rosé and natural sweet Busuioacă de Bohotin scented of rose petals and basil, alongside fresh varietal whites and garnet-ruby reds.',
            [('EU PDO', 'Romanian DOC wine registered on EU eAmbrosia (PDO-RO-A0138)')],
            [EU_BOHO]
        ),
        'search': ['Bohotin', 'DOC Bohotin'],
    },
    'ro-cotesti': {
        'year': None,
        'history': (
            'Coteşti is a Vrancea hills DOC in southern Moldavia, eastern Romania (EU PDO-RO-A1577). Sub-Carpathian slopes yield crisp Fetească regală, Galbenă de Odobeşti, aromatic Şarba and sweet Tămâioasă românească alongside plum-toned Fetească neagră, Merlot and Cabernet Sauvignon.',
            [('EU PDO', 'Romanian DOC wine registered on EU eAmbrosia (PDO-RO-A1577)')],
            [EU_COTE]
        ),
        'search': ['Coteşti', 'Cotești', 'Cotesti', 'DOC Cotesti'],
    },
    'ro-crisana': {
        'year': None,
        'history': (
            'Crişana is a northwestern Romanian DOC spanning the western hills of Bihor, Sălaj and Satu Mare counties (EU PDO-RO-A0105). It produces floral, fresh whites from Fetească albă, Fetească regală, Mustoasă de Măderat and Riesling alongside ruby-garnet reds.',
            [('EU PDO', 'Romanian DOC wine registered on EU eAmbrosia (PDO-RO-A0105)')],
            [EU_CRIS]
        ),
        'search': ['Crişana', 'Crișana', 'Crisana', 'DOC Crisana'],
    },
    'ro-dealu-bujorului': {
        'year': None,
        'history': (
            'Dealu Bujorului is a southern Moldavian DOC in Galaţi County, eastern Romania (EU PDO-RO-A0132). Rolling loess hills yield fresh dry whites from Aligoté, Fetească regală, Riesling italian and Băbească gri alongside fruity Băbească neagră and dried-plum Fetească neagră.',
            [('EU PDO', 'Romanian DOC wine registered on EU eAmbrosia (PDO-RO-A0132)')],
            [EU_DBUJ]
        ),
        'search': ['Dealu Bujorului', 'DOC Dealu Bujorului'],
    },
    'ro-husi': {
        'year': None,
        'history': (
            'Huşi is a Moldavian DOC in Vaslui County near the Prut valley in eastern Romania (EU PDO-RO-A1583). Cool-night hillsides yield crisp, high-acid local Zghihară de Huşi, elderflower Sauvignon, rose-and-basil Busuioacă de Bohotin and forest-fruit reds.',
            [('EU PDO', 'Romanian DOC wine registered on EU eAmbrosia (PDO-RO-A1583)')],
            [EU_HUSI]
        ),
        'search': ['Huşi', 'Huși', 'Husi', 'DOC Husi'],
    },
    'ro-iana': {
        'year': None,
        'history': (
            'Iana is a Moldavian hills DOC in southern Vaslui County, eastern Romania (EU PDO-RO-A0136). It covers varietal still wines including aromatic Muscat Ottonel, crisp Sauvignon and Aligoté, rose-and-basil Busuioacă de Bohotin rosé, and reds from Merlot, Cabernet Sauvignon and Fetească neagră.',
            [('EU PDO', 'Romanian DOC wine registered on EU eAmbrosia (PDO-RO-A0136)')],
            [EU_IANA]
        ),
        'search': ['Iana', 'DOC Iana'],
    },
    'ro-iasi': {
        'year': None,
        'history': (
            'Iaşi is a northern Moldavian DOC centered on the hills around Iaşi in northeastern Romania (EU PDO-RO-A0139). It produces pronounced Muscat Ottonel, elderflower Sauvignon, rose-petal Traminer roz and Aligoté alongside velvety Fetească neagră, Pinot noir and Cabernet Sauvignon.',
            [('EU PDO', 'Romanian DOC wine registered on EU eAmbrosia (PDO-RO-A0139)')],
            [EU_IASI]
        ),
        'search': ['Iaşi', 'Iași', 'Iasi', 'DOC Iasi'],
    },
    'ro-lechinta': {
        'year': None,
        'history': (
            'Lechinţa is a northern Transylvanian white-wine DOC in Bistriţa-Năsăud and Mureş counties, Romania (EU PDO-RO-A0369). Cool northern hills yield lively, high-acid varietal whites from Fetească regală, Sauvignon, Riesling italian, Traminer roz, Muscat Ottonel and Neuburger.',
            [('EU PDO', 'Romanian DOC wine registered on EU eAmbrosia (PDO-RO-A0369)')],
            [EU_LECH]
        ),
        'search': ['Lechinţa', 'Lechința', 'Lechinta', 'DOC Lechinta'],
    },
    'ro-mehedinti': {
        'year': None,
        'history': (
            'Mehedinţi is an Oltenian DOC along the Danube hills of southwestern Romania (EU PDO-RO-A1072). Warm southern slopes yield elderflower Sauvignon, buttery Chardonnay, Tămâioasă Românească and structured reds led by Cabernet Sauvignon, Negru de Drăgăşani and Novac.',
            [('EU PDO', 'Romanian DOC wine registered on EU eAmbrosia (PDO-RO-A1072)')],
            [EU_MEHE]
        ),
        'search': ['Mehedinţi', 'Mehedinți', 'Mehedinti', 'DOC Mehedinti'],
    },
    'ro-minis': {
        'year': None,
        'history': (
            'Miniş is a western Romanian DOC on the volcanic and granite foothills of the Zarand Mountains in Arad County (EU PDO-RO-A0029). It produces crisp Mustoasă de Măderat, Furmint and aromatic whites alongside age-worthy Cabernet Sauvignon, Pinot noir, Kadarka and sparkling wines.',
            [('EU PDO', 'Romanian DOC wine registered on EU eAmbrosia (PDO-RO-A0029)')],
            [EU_MINI]
        ),
        'search': ['Miniş', 'Miniș', 'Minis', 'DOC Minis'],
    },
    'ro-nicoresti': {
        'year': None,
        'history': (
            'Nicoreşti is a southern Moldavian DOC on the Siret terraces in Galaţi County, eastern Romania (EU PDO-RO-A0133). Its continental hills yield fresh Sauvignon, Fetească regală and Muscat Ottonel alongside raspberry-toned Merlot, Băbească neagră and blackcurrant-plum Fetească neagră.',
            [('EU PDO', 'Romanian DOC wine registered on EU eAmbrosia (PDO-RO-A0133)')],
            [EU_NICO]
        ),
        'search': ['Nicoreşti', 'Nicorești', 'Nicoresti', 'DOC Nicoresti'],
    },
    'ro-odobesti': {
        'year': None,
        'history': (
            'Odobeşti is a Vrancea foothills DOC in southern Moldavia, eastern Romania (EU PDO-RO-A1586). Sub-Carpathian slopes produce sprightly Fetească regală, light Galbenă de Odobeşti, rose-and-basil Şarba and sweet Tămâioasă românească alongside dried-plum Fetească neagră and Pinot noir.',
            [('EU PDO', 'Romanian DOC wine registered on EU eAmbrosia (PDO-RO-A1586)')],
            [EU_ODOB]
        ),
        'search': ['Odobeşti', 'Odobești', 'Odobesti', 'DOC Odobesti'],
    },
    'ro-oltina': {
        'year': None,
        'history': (
            'Oltina is a Dobrogea DOC along the Danube terraces of Constanţa County in southeastern Romania (EU PDO-RO-A0611). Warm continental riverbanks yield full, fruity Chardonnay and Fetească albă alongside vigorous Cabernet Sauvignon, raspberry Merlot and velvety Fetească neagră.',
            [('EU PDO', 'Romanian DOC wine registered on EU eAmbrosia (PDO-RO-A0611)')],
            [EU_OLTI]
        ),
        'search': ['Oltina', 'DOC Oltina'],
    },
    'ro-panciu': {
        'year': None,
        'history': (
            'Panciu is a Vrancea hills sparkling-wine DOC in southern Moldavia, eastern Romania (EU PDO-RO-A1093). It covers white, rosé and red quality sparkling wines with citrus freshness, autolytic character and fine perlage made from dry, high-acid base wines.',
            [('EU PDO', 'Romanian DOC sparkling wine registered on EU eAmbrosia (PDO-RO-A1093)')],
            [EU_PANC]
        ),
        'search': ['Panciu', 'DOC Panciu'],
    },
    'ro-pietroasa': {
        'year': None,
        'history': (
            'Pietroasa is a Muntenian hills DOC on the limestone slopes of Istriţa in Buzău County, eastern Romania (EU PDO-RO-A0134). Its defining style is natural sweet Tămâioasă românească with honey and raisin notes, alongside Grasă de Cotnari, Busuioacă de Bohotin rosé, stony Riesling italian and oak-aged reds.',
            [('EU PDO', 'Romanian DOC wine registered on EU eAmbrosia (PDO-RO-A0134)')],
            [EU_PIET]
        ),
        'search': ['Pietroasa', 'DOC Pietroasa'],
    },
    'ro-samburesti': {
        'year': None,
        'history': (
            'Sâmbureşti is an Oltenian DOC along the Olt valley in Olt and Argeş counties, southern Romania (EU PDO-RO-A0282). Warm hilly terraces yield structured Cabernet Sauvignon, velvety Merlot, garnet Fetească neagră and Negru de Drăgăşani alongside fresh floral whites.',
            [('EU PDO', 'Romanian DOC wine registered on EU eAmbrosia (PDO-RO-A0282)')],
            [EU_SAMB]
        ),
        'search': ['Sâmbureşti', 'Sâmburești', 'Samburesti', 'DOC Samburesti'],
    },
    'ro-sarica-niculitel': {
        'year': None,
        'history': (
            'Sarica Niculiţel is a northern Dobrogea DOC in Tulcea County near the Danube bends in southeastern Romania (EU PDO-RO-A1575). It produces floral and full-bodied whites from Aligoté, Fetească albă, Muscat Ottonel and Pinot gris alongside deeply coloured Merlot and Cabernet Sauvignon.',
            [('EU PDO', 'Romanian DOC wine registered on EU eAmbrosia (PDO-RO-A1575)')],
            [EU_SARI]
        ),
        'search': ['Sarica Niculiţel', 'Sarica Niculițel', 'Sarica Niculitel', 'DOC Sarica Niculitel'],
    },
    'ro-sebes-apold': {
        'year': None,
        'history': (
            'Sebeş-Apold is a southern Transylvanian white-wine DOC in Alba and Sibiu counties, central Romania (EU PDO-RO-A0371). Cool continental slopes yield high-acid Fetească regală, herbaceous Sauvignon, floral Muscat Ottonel, age-worthy Rhine Riesling and spicy Traminer roz.',
            [('EU PDO', 'Romanian DOC wine registered on EU eAmbrosia (PDO-RO-A0371)')],
            [EU_SEBE]
        ),
        'search': ['Sebeş-Apold', 'Sebeș-Apold', 'Sebes-Apold', 'Sebes Apold'],
    },
    'ro-segarcea': {
        'year': None,
        'history': (
            'Segarcea is an Oltenian DOC in Dolj County in southwestern Romania (EU PDO-RO-A1214). Warm southern terraces focus on deep-ruby Cabernet Sauvignon, Merlot, Marselan and spiced Fetească neagră alongside floral, honeyed whites and aromatic Tămâioasă Românească and Tămâioasă Roză.',
            [('EU PDO', 'Romanian DOC wine registered on EU eAmbrosia (PDO-RO-A1214)')],
            [EU_SEGA]
        ),
        'search': ['Segarcea', 'DOC Segarcea'],
    },
    'ro-stefanesti': {
        'year': None,
        'history': (
            'Ştefăneşti is a Muntenian hills DOC in Argeş County near Piteşti, southern Romania (EU PDO-RO-A1309). Southern Carpathian foothills produce fresh floral whites from Fetească regală, Sauvignon, Muscat Ottonel and Tămâioasă alongside garnet Fetească neagră, Cabernet Sauvignon and Burgund Mare.',
            [('EU PDO', 'Romanian DOC wine registered on EU eAmbrosia (PDO-RO-A1309)')],
            [EU_STEF]
        ),
        'search': ['Ştefăneşti', 'Ștefănești', 'Stefanesti', 'DOC Stefanesti'],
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
    for rid, x in G61.items():
        e = by['region', rid]
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in x['search']) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')



def fix_somm():
    p = ROOT / 'data/somm/ro-pietroasa.json'
    t = p.read_text('utf8')
    if 'beehives and beeswax' in t:
        p.write_text(t.replace('beehives and beeswax', 'honeycomb and beeswax'), 'utf8')


if __name__ == '__main__':
    for rid, x in G61.items():
        apply(rid, x)
    search_names()
    fix_somm()
    print(len(G61), 'regions')
