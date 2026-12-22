"""Batch 12 (Georgia, Lebanon, Hungary, Romania, Croatia, 22 Dec 2026): facts read from the rule books and the wine bodies.

G holds areas without an EU rule book (Georgia keeps its own specifications, Lebanon has no appellation law): history and land.
R holds the EU areas; they go through the same steps as Batch 11. Also corrects “Obaideh”, which pointed to Chardonnay.
Safe to run again: every value is set, not appended. Run after batch11_spain_italy and before build_curated.
"""
import json
import batch8_portugal_greece as b8
import batch11_spain_italy as b11
from batch9_usa import ROOT, S, RULE, load
from batch11_spain_italy import style, wine, norm, STILL, SPARK, FORT, OXI

NWA = 'National Wine Agency of Georgia'
KA_PC = S('https://assets.publishing.service.gov.uk/media/641461b6d3bf7f79dbd3db34/Kakheti__Kakhuri_wine.pdf', 'Product specification: Kakheti (Kakhuri)', NWA + '; copy in the UK register')
AT_PC = S('https://assets.publishing.service.gov.uk/media/64145fad8fa8f5556ef304a5/Ateni__Atenuri_wine.pdf', 'Product specification: Ateni (Atenuri)', NWA + '; copy in the UK register')
GE_R = S('https://wine.gov.ge/En/WineMakingRegions', 'Winemaking regions', NWA)
GE_Q = S('https://wine.gov.ge/En/KvevriWine', 'Qvevri wine', NWA)
LB_H = S('https://shs.hal.science/halshs-00759834v1/document', 'Aux origines de la viticulture méditerranéenne : le vignoble du Mont Liban (R. Harfouche, 2012, in French)', 'HAL open archive (CNRS)', 'scholarly')
LB_B = S('https://shs.hal.science/halshs-00992404/document', 'Food-processing industry and local development: wine in the Bekaa (L. Bou-Antoun, 2014)', 'HAL open archive (CNRS)', 'scholarly')
LB_D = S('https://www.mdpi.com/2073-4425/15/12/1617', 'Exploring Lost Autochthonous Vitis vinifera Varieties in Lebanon (Genes, 2024)', 'MDPI', 'scholarly')

G = {
    'ge-kakheti-kakhuri': {
        'history': ('Research and digs show that people have made wine in Georgia for 8,000 years. The first important written study of Kakheti’s vines dates from the 18th century. In the 19th century, princely estates such as that of A. Chavchavadze became famous. Phylloxera, a pest that kills vines, then struck, and growers replanted with grafted vines from the 1920s. A research station opened at Gurjaani in 1922. In 2013, UNESCO listed the Georgian way of making wine in qvevri, large clay jars buried in the ground.',
                    [(1922, 'A wine research station opens in Kakheti'), (2007, 'Kakheti is registered as an appellation of origin'), (2013, 'UNESCO lists qvevri winemaking as living heritage')], [KA_PC, GE_Q]),
        'land': ('Kakheti is the south-east corner of Georgia. The Caucasus mountains close it off to the north-east. Vines grow at 200 to 750 metres, along two rivers, the Alazani and the Iori.\n\nSummers are hot, and their second half is often dry. Winters are mild, with little snow. Rainfall is 400 to 800 mm a year.\n\nSoils change from place to place: dark, rich earth, brown earth, and river soils that can be stony.', [KA_PC, GE_R]),
        'search': ['kakheti', 'kakhetia', 'kacheti'],
    },
    'ge-atenuri': {
        'history': ('A “royal vineyard” is known at Ateni from the 11th century. An 18th-century writer called Ateni’s wine the best in Georgia. The juice fermented slowly in clay jars in a cold cellar, which kept natural bubbles in the wine. A modern winery opened in the 1950s and closed in the early 1990s. Winemaking in the gorge began to grow again in 2010.',
                    [(2007, 'Atenuri is registered as an appellation of origin'), (2010, 'Winemaking returns to the Ateni gorge')], [AT_PC]),
        'land': ('Ateni is a gorge south of the city of Gori, in the heart of the Kartli wine region. Vines grow at 580 to 750 metres, on brown and river soils.\n\nSummers are hot and winters cold. August averages 22 °C and January −1.5 °C. Rainfall is about 560 mm a year. July and August are so dry that the vines need watering. Hills on both sides keep strong winds out.', [AT_PC, GE_R]),
        'search': ['kartli', 'shida kartli', 'ateni', 'inner kartli'],
    },
    'lb-bekaa-valley': {
        'history': ('The Roman temple of Bacchus at Baalbek shows how old wine is in this valley. Under Ottoman rule, wine was allowed only for religious use. In 1857 Jesuit priests founded a house at Ksara, near Zahlé, and planted vines for their own wine. The first commercial wine followed about ten years later, made by a French engineer, François-Eugène Brun. Trade grew from 1920, when many French soldiers were stationed here.',
                    [(1857, 'Jesuit priests found Ksara and plant vines'), (1868, 'The first commercial winery opens at Chtaura'), (1920, 'Wine sales grow under the French mandate')], [LB_H, LB_B]),
        'land': ('The Bekaa is a high plain, and the large vineyards lie on the slopes at its edges, at 900 to 1,400 metres. Near Aïnata, in the district of Baalbek, vines grow even at 1,700 metres.\n\nMost vines today are western varieties, first brought by the Jesuits. Syrah and Cabernet Sauvignon are gaining ground. Grapes are still picked by hand.', [LB_H]),
        'search': ['bekaa', 'beqaa', 'bekaa valley', 'beqaa valley', 'obaideh', 'obeideh', 'obeidi', 'obeidy'],
    },
}

R = {
    # ---- chunk 2 ----
    # ---- chunk 3 ----
}
REGION_NAMES = {}
KNOWN_AS = {}


def area(rid, x):
    p = ROOT / f'data/regions/{rid}.json'
    d = json.loads(p.read_text())
    text, dates, src = x['history']
    d['history'] = {'text': text, 'key_dates': [{'year': a, 'event': b} for a, b in dates], 'sources': src}
    text, src = x['land']
    d['official_texts'] = {**(d.get('official_texts') or {}), 'link': {'text': text, 'lang': 'en', 'machine_translated': False, 'sources': src}}
    if 'all content groups' in d['completeness'].get('missing', []):
        d['completeness'] = {**d['completeness'], 'missing': ['boundary', 'grape list set by law (there is none)', 'soil units from an official soil map']}
    p.write_text(json.dumps(d, ensure_ascii=False, indent=1))


def obaideh():
    """VIVC files OBAIDEH under Chardonnay; a DNA study of Lebanese vines (Genes, 2024) finds it a native variety of its own."""
    p = ROOT / 'data/grapes/chardonnay-blanc.json'
    d = json.loads(p.read_text())
    for s in d['synonyms']:
        if s['name'] == 'OBAIDEH':
            s['search'] = False
            s['curated_note'] = 'VIVC lists it here; a DNA study of 2024 finds Obeidi (Obaideh) to be a separate Lebanese variety'
    p.write_text(json.dumps(d, ensure_ascii=False, indent=1))


def names():
    s = load('data/web/search.json')
    by = {(e['k'], e['id']): e for e in s}
    for rid, ns in [*((r, x['search']) for r, x in G.items()), *REGION_NAMES.items()]:
        e = by['region', rid]
        e['n'] += [k for k in (norm(n) for n in ns) if k not in e['n']]
    for gid, ns in KNOWN_AS.items():
        e = by['grape', gid]
        e['a'] = sorted({*e.get('a', []), *[n for n in ns if n != e['t']]})
        e['n'] += [k for k in (norm(n) for n in ns) if k not in e['n']]
    ch = by['grape', 'chardonnay-blanc']
    for k in ('n', 'a'):
        if k in ch:
            ch[k] = [n for n in ch[k] if 'obaideh' not in n.lower()]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')))


if __name__ == '__main__':
    for rid, x in G.items():
        area(rid, x)
    b11.run(R)
    obaideh()
    names()
    print(len(G) + len(R), 'regions')
