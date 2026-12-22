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
        'styles': {'Barbaresco': 'Red, aged at least 26 months, 9 in wood', 'Barbaresco Riserva': 'Red, Riserva: aged at least 50 months, 9 in wood'},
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

# ---------------------------------------------------------------- Chunk 2: Etna, Franciacorta, Soave
ET = 'Consorzio Etna DOC'
ET_T = S('https://thewinesofetna.com/terroir/', 'Terroir', ET)
ET_C = S('https://thewinesofetna.com/consortium/', 'The Consortium', ET)
FC = 'Consorzio per la Tutela del Franciacorta'
FC_H = S('https://franciacorta.wine/en/region/origins-history/', 'Origins and history', FC)
SV = 'Consorzio Tutela Vini Soave'
SV_H = S('https://www.ilsoave.com/la-storia/', 'La storia (history)', SV)


def fix_etna(d):
    """The PDF line “(…spumanti di qualità)” was read as a grape name; it is part of the form, not a variety."""
    d['grapes']['principal_unresolved'] = [n for n in d['grapes'].get('principal_unresolved', []) if 'spumanti' not in n]
    for g in d['gaps']['items']:
        if 'names' in g:
            g['names'] = [n for n in g['names'] if 'spumanti' not in n]


ETNA_RED = 'Nerello Mascalese at least 80%; Nerello Cappuccio up to 20%; other non-aromatic white varieties up to 10%'
R.update({
    'it-etna': {
        'year': (1968, 'The first DOC in Sicily and one of the first in Italy (1968).', [ET_C]),
        'body': ET,
        'history': ('Vines have grown around Etna since the Neolithic, and wine probably since Greek settlers arrived in the 8th century BC. By the 1880s Catania had more vineyard than any other province in Sicily, over 90,000 ha. Phylloxera cut that to about 40,000 ha in the early 1900s. Etna became Sicily’s first DOC in 1968; today just under 1,200 ha count towards it, many on hand-worked lava terraces.',
                    [('1848', 'Almost 26,000 ha of vines cultivated'), ('1885', 'Over 90,000 ha in the province of Catania (1880–1885)'), ('1968', 'DOC Etna, the first in Sicily'), ('1994', 'Consortium founded'), ('2018', 'Consortium recognised by decree to act for the whole appellation')], [ET_T, ET_C]),
        'wine': 'Etna bianco and bianco superiore\n\nColour: straw yellow, sometimes with slight golden or greenish lights. Nose: delicate and characteristic. Palate: dry, fresh, harmonious and soft.\n\nAnalysis: minimum total alcohol 11.5% vol; minimum non-reducing extract 18 g/L; minimum total acidity 5.5 g/L as tartaric acid.\n\nEtna bianco\n\nColour: straw yellow, sometimes with slight golden lights. Nose: delicate and characteristic. Palate: dry, fresh and harmonious. The figures are the same: 11.5% vol, 5.5 g/L acidity and 18 g/L extract.',
        'link': 'The Etna DOC lies in the province of Catania: 20 communes on the slopes of the volcano, where a changeable climate and the soil give wines of high quality. It was the first Sicilian DOC to be recognised. The soil is volcanic and the climate temperate.\n\nNerello Mascalese and Carricante are grown up to high altitudes. On the steepest ground the vines stand on terraces held by dry-stone walls of lava. All the wines have pleasant, harmonious, elegant aromas, and the make-up of the volcanic soils and their minerals helps them live longer.\n\nGrapes ripen later here than anywhere else in Sicily; picking runs from September to the end of October.',
        'styles': {'Etna bianco': None, 'Etna bianco superiore': 'Dry white, Superiore', 'Etna rosso': None, 'Etna rosso riserva': 'Red, Riserva: aged at least 4 years, 12 months in wood', 'Etna rosato': None, 'Etna spumante': 'Sparkling white, brut to extra dry, at least 18 months on the lees', 'Etna rosato spumante': 'Sparkling rosé, brut to extra dry, at least 18 months on the lees'},
        'rule': {'Etna bianco': 'Carricante at least 60%; Catarratto up to 40%; other non-aromatic white varieties up to 15%', 'Etna bianco superiore': 'Carricante at least 80%; other non-aromatic white varieties up to 20%', 'Etna rosso': ETNA_RED, 'Etna rosso riserva': ETNA_RED, 'Etna rosato': ETNA_RED, 'Etna spumante': 'Nerello Mascalese at least 80%; other varieties up to 20%', 'Etna rosato spumante': 'Nerello Mascalese at least 80%; other varieties up to 20%'},
        'drop_grapes': True,
        'note': 'Grape shares and ageing are from the disciplinare. The EU single document separately lists two Catarratto varieties for the sparkling wines.', 'disc': 'Etna',
        'fix': [fix_etna],
    },
    'it-franciacorta': {
        'year': (1967, 'DOC in 1967; DOCG since 1995.', [FC_H]),
        'body': FC,
        'history': ('The name first appears in 1277 and most likely comes from curtes francae, estates of the monasteries that were free of tax. In 1570 the Brescia doctor Girolamo Conforti described the area’s lively wines in Libellus de vino mordaci, one of the earliest books on refermented wine. Modern Franciacorta began in 1961, when the winemaker Franco Ziliani made the first bottles.',
                    [('1277', 'First record of the name Franciacorta'), ('1570', 'Conforti’s Libellus de vino mordaci'), ('1961', 'Franco Ziliani makes the first Franciacorta sparkling wine'), ('1967', 'DOC'), ('1990', 'Consortium founded with 29 producers'), ('1993', 'Second fermentation in bottle becomes the only permitted method'), ('1995', 'DOCG; the Satèn name is registered')], [FC_H, SINGLE('PDO-IT-A1034')]),
        'wine': 'Franciacorta\n\nFine, intense mousse; colour from more or less deep straw yellow to golden yellow, with possible coppery lights in the Riserva. The nose is fine, delicate, broad and complex, with the notes that come from refermentation in bottle; the Riserva has the complex, evolved notes of long ageing in bottle. The palate is savoury, fine and harmonious.\n\nFranciacorta without a vintage may be made at every sweetness level; Millesimato only as zero dosage, extra brut, brut or extra dry; Riserva only as zero dosage, extra brut or brut.\n\nAnalysis: minimum total alcohol 11.5% vol; minimum non-reducing extract 14 g/L (15 g/L for Millesimato and Riserva); minimum total acidity 5 g/L as tartaric acid.\n\nFranciacorta Satèn\n\nPersistent, creamy mousse. Colour: deep straw yellow without a vintage, possibly with golden lights for Millesimato, and more or less deep golden yellow for Riserva. The nose is fine and delicate, with the notes that come from refermentation in bottle.',
        'link': 'Franciacorta lies close to Lake Iseo and benefits from it. In summer the heat is eased by breezes that blow along the corridor of the Camonica valley and the lake; in winter the lake gives back the warmth it has stored and softens the cold. The soils are varied and fall into six zones by their suitability for vines.\n\nMonastery documents from the 9th, 10th and 11th centuries show how widespread the vine was. Libellus de vino mordaci (1570), by the Brescia doctor Gerolamo Conforti, is one of the first publications in the world on how to make refermented wines. The Franciacorta DOC was created in 1967 and already included a sparkling wine.',
        'styles': {'Franciacorta': 'Sparkling white, refermented in bottle, at least 18 months on the lees', 'Franciacorta Satèn': 'Sparkling white, Brut only, at most 5 atmospheres, at least 24 months on the lees', 'Franciacorta Rosè': 'Sparkling rosé, at least 24 months on the lees', 'Franciacorta millesimato': 'Vintage-dated sparkling, zero dosage to extra dry', 'Franciacorta Riserva': 'Vintage-dated sparkling, Riserva: at least 60 months on the lees'},
        'rule': {'Franciacorta': 'Chardonnay and/or Pinot Nero; Pinot Bianco up to 50%; Erbamat up to 10%', 'Franciacorta Satèn': 'Chardonnay at least 50%; Pinot Bianco up to 50%', 'Franciacorta Rosè': 'Pinot Nero at least 35%; Chardonnay up to 65%; Pinot Bianco up to 50%; Erbamat up to 10%', 'Franciacorta millesimato': 'As for the matching type (Franciacorta, Satèn or Rosé)', 'Franciacorta Riserva': 'As for the matching type (Franciacorta, Satèn or Rosé)'},
        'drop_grapes': True,
        'note': 'Grape shares and the Riserva ageing are from the disciplinare; 18 and 24 months on the lees are from the Consorzio’s pages. Millesimato and Riserva versions exist for Franciacorta, Satèn and Rosé.', 'disc': 'Franciacorta',
        'more_src': [S('https://franciacorta.wine/en/wine/types-pairings/franciacorta/', 'Franciacorta (type and pairings)', FC), S('https://franciacorta.wine/en/wine/types-pairings/franciacorta-saten/', 'Franciacorta Satèn', FC), S('https://franciacorta.wine/en/wine/types-pairings/franciacorta-rose/', 'Franciacorta Rosé', FC)],
    },
    'it-soave': {
        'year': (1968, 'Zone officially defined in 1931; DOC since 1968.', [SV_H, SINGLE('PDO-IT-A0472')]),
        'body': SV,
        'history': ('Soave lay on the Roman via Postumia, and in the early 6th century Cassiodorus, minister of King Theodoric, praised Verona’s white wine. A Latin inscription of 1375 on the courthouse describes grapes being trodden here. The name may come from the Svevi (Swabians), who once lived in the area; a legend credits Dante instead. The zone was fixed in 1931 and the Classico boundaries have not changed since.',
                    [('1375', 'Inscription on the courthouse describes grape treading'), ('1816', 'First official map to list Soave’s vineyards'), ('1924', 'First Soave consortium'), ('1931', 'Official zone defined'), ('1968', 'DOC'), ('1998', 'Recioto di Soave becomes a DOCG'), ('2002', 'Soave Superiore becomes a DOCG'), ('2018', 'Traditional vineyards recognised by the FAO as agricultural heritage (GIAHS)')], [SV_H]),
        'wine': 'Soave, including Classico, Colli Scaligeri and spumante\n\nThe wines are straw yellow, sometimes deep, with possible green and gold lights. The nose is broad, characteristic and floral; the palate is full and delicately bitter. Wines matured in wood can be more intense and persistent, with notes of vanilla.\n\nAnalysis: minimum total alcohol 10.5% vol; minimum non-reducing extract 15 g/L; minimum total acidity 4.5 g/L as tartaric acid.',
        'link': 'The mineral soils influence how the musts of Garganega and Trebbiano di Soave ferment and give the wines their typical savoury character. The traditional Pergola Veronese training keeps the grapes healthy and ripens them well, bringing out the almond and white-flower scents found in the wines.\n\nSoave DOC is a balanced wine with scents of exotic fruit, citrus and spice. The Classico has slightly mineral scents and a full, aromatic palate; a few months on the yeasts before bottling can add complexity and roundness. The zone was recognised by royal decree in 1931 and the DOC dates from 1968.',
        'styles': {'Soave': None, 'Soave Classico': 'White, Classico zone (Soave and Monteforte)', 'Soave Colli Scaligeri': 'White, Colli Scaligeri zone', 'Soave spumante': 'Sparkling white, extra brut to dry'},
        'rule': 'Garganega at least 70%; Trebbiano di Soave and Chardonnay up to 30%, including up to 5% other non-aromatic white varieties of the province of Verona',
        'note': 'Grape shares and sweetness styles are from the disciplinare.', 'disc': 'Soave',
    },
})

VIVC_NONE = lambda n, name: f'Not available: VIVC (passport {n}) records no DNA-confirmed parent varieties for {name}, only that it has a parent–offspring link to another variety.'
GRAPES = {
    'corvina-veronese': VIVC_NONE(2863, 'Corvina'),
    'aglianico': VIVC_NONE(121, 'Aglianico'),
    'calabrese': VIVC_NONE(1986, 'Nero d’Avola (Calabrese)'),
    'garganega': VIVC_NONE(4419, 'Garganega'),
    'verdicchio-bianco': VIVC_NONE(12963, 'Verdicchio'),
    'glera': 'one parent confirmed by DNA; VIVC does not identify the other',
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
            if x.get('drop_grapes'):
                s['grapes'] = []  # the rule line now gives the shares
        assert len(x['styles']) == len(w['styles']['list']), rid
        w['styles']['note'] = x['note'] + STYLE_TAIL
        w['styles']['sources'] = [s for s in w['styles']['sources'] if s['title'].startswith('Single document')] + [MASAF(x['disc'])] + x.get('more_src', [])
        (ROOT / p).write_text(json.dumps(w, ensure_ascii=False, separators=(',', ':')))
    for gid, note in GRAPES.items():
        p = f'data/grapes/{gid}.json'
        d = load(p)
        d['origin']['pedigree_note'] = note
        (ROOT / p).write_text(json.dumps(d, ensure_ascii=False, indent=1))
    print(len(R), 'regions,', len(GRAPES), 'grapes')
