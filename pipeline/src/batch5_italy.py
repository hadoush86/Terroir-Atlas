"""Batch 5 (Italy, 22 Dec 2026): region, wine-list and grape-record facts read from the wine bodies and official texts.

The machine translations of the EU single documents for these regions are replaced by plain English translations made for
the atlas from the Italian original (kept next to them; only the form's own page footers are taken out of it).
Safe to run again: every value is set, not appended. Run after build_regions/build_wines and before build_curated.
"""
import json, re, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]
ACC = '2026-12-22'
S = lambda url, title, pub, tier='official': {'url': url, 'title': title, 'publisher': pub, 'accessed': ACC, 'tier': tier}
MASAF = lambda name: {**S('https://www.masaf.gov.it/flex/cm/pages/ServeBLOB.php/L/IT/IDPagina/4625', f'Disciplinare di produzione: {name}', "Ministero dell'agricoltura, della sovranità alimentare e delle foreste (MASAF)"), 'accessed': '2026-12-13'}
SINGLE = lambda reg: {**S('https://ec.europa.eu/agriculture/eambrosia/geographical-indications-register/', f'eAmbrosia single document {reg}', 'European Commission, eAmbrosia (EU geographical indications register)'), 'accessed': '2026-12-12'}
STYLE_TAIL = ' Style names are as the specification gives them; the English labels and grape rules are our translation.'


def load(p):
    return json.loads((ROOT / p).read_text())


def clean_original(t):
    """Drop the e-form page footer that the PDF extraction left inside sentences."""
    return re.sub(r'\s*Data di creazione \d\d-\d\d-\d{4} \d\d:\d\d:\d\d Domanda di una nuova modifica \d+ ?/\d+\s*', ' ', t)


# ---------------------------------------------------------------- Chunk 1: Barbaresco, Brunello di Montalcino, Valpolicella
LV = 'Consorzio di Tutela Barolo Barbaresco Alba Langhe e Dogliani'
BB = S('https://www.langhevini.it/en/le-denominazioni-tutelate-dal-consorzio/barbaresco-docg/', 'Barbaresco DOCG', LV)
BB_ST = S('https://www.langhevini.it/en/storia/', 'The History of the Consortium', LV)
BM = 'Consorzio del Vino Brunello di Montalcino'
BM_T = S('https://www.consorziobrunellodimontalcino.it/en/567/territory', 'Montalcino: territory and history', BM)
VP = 'Consorzio Tutela Vini Valpolicella'
VP_ST = S('https://consorziovalpolicella.it/storia-della-viticoltura-della-valpolicella', 'Storia della viticoltura della Valpolicella', VP)

R = {
    'it-barbaresco': {
        'year': (1966, 'DOC in 1966, then one of Italy’s first DOCGs in 1980.', [BB, BB_ST]),
        'body': LV,
        'history': ('The Romans called this forested hill barbarica silva, “barbarian wood”, because the Ligurians held out there; the name became Barbaritium and then Barbaresco. In the second half of the 19th century Domizio Cavazza, first head of the Royal Oenological School of Alba, was among those who defined the wine, while Barolo was taking shape on the other side of Alba. A consortium to protect both wines was founded in 1934.',
                    [('1934', 'Consortium for Barolo and Barbaresco founded'), ('1966', 'DOC'), ('1980', 'DOCG'), ('2010', 'Additional Geographical Mentions (named vineyard areas) delimited')], [BB, BB_ST]),
        'wine': 'Barbaresco, including Riserva and wines with an additional geographical mention and/or a vineyard name\n\nBarbaresco is a red wine made from Nebbiolo, a vine widely grown in southern Piedmont, where it finds its natural home and shows its character best. Colour: garnet red. Nose: intense and characteristic. Palate: dry, full and harmonious.\n\nAnalysis: minimum total alcohol 12.5% vol; minimum non-reducing extract 22 g/L; minimum total acidity 4.5 g/L as tartaric acid.',
        'link': 'Barbaresco comes from the Langhe, hills that go back geologically to the Tertiary era, about 70 million years ago. The land belongs to the Tortonian formation, one of the 14 layers of sediment that make up Piedmont’s Tertiary basin, and consists of sandy marls and layered sands. The marls form whitish hills that suit the vine very well.\n\nBarbaresco is made from Nebbiolo alone and is grown in three communes north-east of Alba, where the grape gives balanced wines with an excellent aptitude for ageing.',
        'styles': {'Barbaresco': 'Red, aged at least 26 months (9 in wood)', 'Barbaresco Riserva': 'Red, Riserva: aged at least 50 months (9 in wood)'},
        'rule': '100% Nebbiolo',
        'note': 'Ageing periods are from the disciplinare. Additional geographical mentions and “vigna” are labelling options, not styles.', 'disc': 'Barbaresco',
    },
    'it-brunello-di-montalcino': {
        'year': (1966, 'DOC in 1966; in 1980 the first wine to become a DOCG.', [BM_T]),
        'body': BM,
        'history': ('Etruscan finds suggest wine has been made at Montalcino for over two thousand years. Brunello itself dates from the 19th century, when local growers singled out a Sangiovese they called Brunello or Brunellino. The Consorzio names Clemente Santi as its founding father: his 1865 vintage won a silver medal in 1869. The EU single document credits Ferruccio Biondi Santi’s work with Sangiovese and dates the oldest surviving bottle to 1888. The wine stayed a rarity until the second half of the 20th century.',
                    [('1869', 'Clemente Santi’s 1865 vintage wins a silver medal at Montepulciano'), ('1888', 'Date of the oldest bottle, according to the EU single document'), ('1966', 'DOC'), ('1967', 'Consorzio founded'), ('1980', 'DOCG, the first in Italy')], [BM_T, SINGLE('PDO-IT-A1199')]),
        'wine': 'Brunello di Montalcino (DOCG)\n\nA clear, bright wine of intense ruby colour, turning garnet with age. The nose is intense, persistent, broad and ethereal, with undergrowth, small berries, light vanilla and mixed-fruit jam. The body is elegant and harmonious, dry, with a long aromatic finish.\n\nIt takes long ageing well, improving for 10 to 30 years. It goes with red meat, game and cheese, and is best served at about 18–20 °C in wide glasses that bring out its character.\n\nAnalysis: minimum total alcohol 12.5% vol; minimum non-reducing extract 24 g/L; minimum total acidity 5 g/L as tartaric acid; maximum volatile acidity 20 milliequivalents per litre.',
        'link': 'Brunello was born at the end of the 19th century thanks to the passion, skill and insight of Ferruccio Biondi Santi, who took up farming in 1866 and worked on the Sangiovese vine; the oldest bottle is dated 1888.\n\nBy 1929 there were 925 hectares of specialised vineyard and 1,243 hectares of vines grown alongside other crops. In the 1930s phylloxera wiped out all the vineyards, just as the first legal protection arrived in 1932: only wine produced and bottled in the commune of Montalcino could be called Brunello.',
        'styles': {'Brunello di Montalcino': 'Red, at least 2 years in oak and 4 months in bottle', 'Brunello di Montalcino Riserva': 'Red, Riserva: at least 2 years in oak and 6 months in bottle, sold a year later'},
        'rule': '100% Sangiovese',
        'note': 'Ageing periods and the 100% Sangiovese rule are from the disciplinare.', 'disc': 'Brunello di Montalcino',
    },
    'it-valpolicella': {
        'year': (1968, 'DOC in 1968. Amarone became a DOCG of its own in 2010.', [VP_ST]),
        'body': VP,
        'history': ('Grape pips from a 5th-century-BC house at Castelrotto show how old wine is here. Roman writers praised the local “Retic” wine, and Cassiodorus described its dried-grape wine, Acinatico, around the time of King Theodoric. The word Recioto is first documented in 1888 and the name Amarone goes back to 1936: it began as the dry version of sweet Recioto and got its own rules in 1990.',
                    [('1888', 'First document to use the word Recioto'), ('1936', 'Origin of the name Amarone'), ('1968', 'DOC Valpolicella'), ('1990', 'Amarone separated from Recioto in the rules'), ('2010', 'Amarone della Valpolicella becomes a DOCG')], [VP_ST]),
        'wine': 'Valpolicella, including Superiore, Valpantena, Valpantena Superiore, Classico and Classico Superiore\n\nThe wine of the latest vintage is young, fine and ruby red. The nose is vinous and subtle with notes of cherry and rose; the palate is fresh, dry or fairly soft, lively, with pleasant tannins and a slight bitterness.\n\nWith age the red turns towards garnet, the palate becomes savoury and the nose sometimes recalls bitter almonds.\n\nAnalysis: minimum total alcohol 11% vol; minimum non-reducing extract 18 g/L; minimum total acidity 5 g/L as tartaric acid.',
        'link': 'The mild climate, without too much rain, gives steady ripening and grapes with good sugar levels and phenolic content. The medium-textured, lime-rich soils of the low and middle hills give the wines their typical profile, from rose to cherry, with pleasant tannins.\n\nThe southern parts and tops of the ridges ripen very well and give wines with good extract and polyphenols and with fruit and flower notes. The marly limestones of the highest slopes give excellent phenolic ripeness and deeply coloured, well-structured wines with flowers and red fruit. The name has been protected since 1968.',
        'styles': {'Valpolicella': None, 'Valpolicella Superiore': 'Red, Superiore: aged at least 1 year', 'Valpolicella Valpantena': 'Red, Valpantena zone', 'Valpolicella Valpantena Superiore': 'Red, Valpantena zone, Superiore: aged at least 1 year', 'Valpolicella Classico': 'Red, Classico zone', 'Valpolicella Classico Superiore': 'Red, Classico zone, Superiore: aged at least 1 year'},
        'rule': 'Corvina and/or Corvinone 45–95%, Rondinella 5–30%; up to 25% other red varieties (at most 15% non-aromatic varieties allowed in the province of Verona, 10% each; the rest native Italian varieties)',
        'note': 'Grape shares and the Superiore ageing are from the disciplinare. Ripasso, Amarone and Recioto are separate appellations with pages of their own.', 'disc': 'Valpolicella',
    },
}

VIVC_NONE = lambda n, name: f'Not available: VIVC (passport {n}) records no DNA-confirmed parent varieties for {name}, only that it has a parent–offspring link to another variety.'
GRAPES = {
    'corvina-veronese': VIVC_NONE(2863, 'Corvina'),
    'aglianico': VIVC_NONE(121, 'Aglianico'),
    'calabrese': VIVC_NONE(1986, 'Nero d’Avola (Calabrese)'),
}

if __name__ == '__main__':
    for rid, x in R.items():
        p = f'data/regions/{rid}.json'
        d = load(p)
        y, note, src = x['year']
        d['classification']['year_created'] = {'value': y, 'unit': 'year', 'sources': src, 'note': note}
        d['classification']['governing_body'] = x['body']
        text, dates, src = x['history']
        d['history'] = {'text': text, 'key_dates': [{'year': int(a), 'event': b} for a, b in dates], 'sources': src}
        for k in ('wine', 'link'):
            t = d['official_texts'][k]
            t['text'], t['translated_by'] = x[k], 'editorial'
            t['original'] = clean_original(t['original'])
            for s in t['sources']:
                if s.get('note'):
                    s['note'] = re.sub(r'Machine translation \(Argos Translate, offline\) of the official Italian text;', 'Translated for this atlas from the official Italian text;', s['note'])
        d['gaps']['items'] = [g for g in d['gaps']['items'] if g['what'] != 'Year the name was first recognised']
        d['gaps']['checked'] = ACC
        for f in x.get('fix', []):
            f(d)
        (ROOT / p).write_text(json.dumps(d, ensure_ascii=False, indent=1))
        p = f'data/wines/{rid}.json'
        w = load(p)
        for s in w['styles']['list']:
            s['name_en'] = x['styles'][s['name']]
            rule = x['rule'][s['name']] if isinstance(x['rule'], dict) else x['rule']
            s['grapes_rule'] = rule
        assert len(x['styles']) == len(w['styles']['list']), rid
        w['styles']['note'] = x['note'] + STYLE_TAIL
        w['styles']['sources'] = [s for s in w['styles']['sources'] if 'Disciplinare' not in s['title']] + [MASAF(x['disc'])]
        (ROOT / p).write_text(json.dumps(w, ensure_ascii=False, separators=(',', ':')))
    for gid, note in GRAPES.items():
        p = f'data/grapes/{gid}.json'
        d = load(p)
        d['origin']['pedigree_note'] = note
        (ROOT / p).write_text(json.dumps(d, ensure_ascii=False, indent=1))
    print(len(R), 'regions,', len(GRAPES), 'grapes')
