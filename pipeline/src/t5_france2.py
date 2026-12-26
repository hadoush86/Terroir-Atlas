"""Tier 5, second list, group 5 (26 Dec 2026): nine wine areas of France, from Bandol to Corse.

Run after t5_italy2.py, before build_curated.py. Safe to run again: every value is set, not appended.
The official INAO, Légifrance, interprofession and syndicat pages used here were read on 26 December 2026.
EU rule-book texts on these pages stay as they are; history, missing AOC creation years (Banyuls and Jurançon),
producers (Jurançon and Corse, plus clarified notes for the other seven) and search names are set here.
"""
import json

import batch11_spain_italy as b11
from batch9_usa import ROOT, load

S = lambda url, title, pub, tier='official': {'url': url, 'title': title, 'publisher': pub, 'accessed': '2026-12-26', 'tier': tier}

INAO = lambda slug, title: S(f'https://www.inao.gouv.fr/produit/{slug}', f'{title} (in French)',
                             'Institut national de l’origine et de la qualité (INAO)')
LEGI = lambda path, title: S(f'https://www.legifrance.gouv.fr/{path}', f'{title} (in French)',
                             'Légifrance (French official legal database)')
BDL = lambda path, title: S(f'https://vinsdebandol.com/{path}', f'{title} (in French)',
                            'ODG Les Vins de Bandol (Maison des Vins de Bandol)')
VR = lambda path, title: S(f'https://www.vins-rhone.com/{path}', title,
                           'Inter Rhône (Interprofession des Vins AOC Côtes du Rhône et Vallée du Rhône)')
RAS = lambda path, title: S(f'https://www.vins-rasteau.com/{path}', f'{title} (in French)',
                            'Syndicat des vignerons de Rasteau (Vins de Rasteau)')
LMX = lambda path, title: S(f'https://www.limoux-aoc.com/{path}', title,
                            'Syndicat des vins AOC de Limoux')
JUR = lambda path, title: S(f'https://www.vins-jurancon.fr/{path}', f'{title} (in French)',
                            'Association Sur la Route des Vins du Jurançon (Vignerons du Jurançon)')
JV = lambda path, title: S(f'https://www.jura-vins.com/{path}', f'{title} (in French)',
                           'Comité Interprofessionnel des Vins du Jura (CIVJ)')
COR = lambda path, title: S(f'https://www.vinsdecorse.com/{path}', f'{title} (in French)',
                            'Conseil Interprofessionnel des Vins de Corse (CIV Corse)')

BDL_HIST = BDL('vins-vignobles-histoire', 'Vins & vignobles – Histoire')
BDL_TERR = BDL('vins-vignobles-terroir', 'Vins & vignobles – Terroir')
BDL_GEO = BDL('vins-vignobles-geographie', 'Vins & vignobles – Géographie')
BDL_3C = BDL('vins-vignobles-3-couleurs', 'Vins & vignobles – 3 couleurs')
BDL_CEP = BDL('vins-vignobles-cepages', 'Vins & vignobles – Cépages')
BDL_CDC = BDL('pages/77-cahier-des-charges', 'Cahier des charges')
BDL_PDF = BDL('img/cms/CDC%20AOC%20BANDOL%20Bandol_2022.pdf', 'Cahier des charges de l’AOC Bandol (arrêté du 20 juin 2022)')
CIVP_ROSE = S('https://www.vinsdeprovence.com/en/a-table-neutral/les-5-regles-pour-un-aperitif-rose-reussi',
              'The 5 rules of a successful rosé aperitif (temperature and glass)',
              'CIVP (Conseil Interprofessionnel des Vins de Provence)')

VR_TAV = VR('en/cotes-du-rhone-cru-aoc-tavel', 'Côtes du Rhône Cru AOC Tavel')
INAO_TAV = INAO('tavel-18167', 'Tavel')

VR_RAS = VR('fr/aoc-cru-des-cotes-du-rhone-rasteau', 'AOC Cru des Côtes du Rhône Rasteau (in French)')
RAS_H = RAS('fr/histoire', 'L’histoire de Rasteau')
RAS_T = RAS('fr/terroir', 'Terroir – Vins de Rasteau')
RAS_G = RAS('fr/des-vins-de-gastronomie', 'Des vins de gastronomie – Vins de Rasteau')
INAO_RAS = INAO('rasteau-rouge-sec-17650', 'Rasteau rouge sec')

INAO_BAN = INAO('banyuls-traditionnel-20062', 'Banyuls traditionnel')
LEGI_BAN = LEGI('loda/article_lc/LEGIARTI000021157305/2009-10-16', 'Cahier des charges AOC Banyuls (décret du 6 août 1936)')
ROU_FP = S('http://winesofroussillon.com/food-pairing/', 'Food pairing and serving temperatures',
           'Wines of Roussillon (CIVR – Conseil Interprofessionnel des Vins du Roussillon)')
ROU_BP = S('https://uk.winesofroussillon.com/2021/06/07/banyuls-wines-and-food-pairing/', 'Banyuls wines and food pairing (7 June 2021)',
           'Wines of Roussillon (CIVR – Conseil Interprofessionnel des Vins du Roussillon)')
BAN_OT = S('https://www.banyuls-sur-mer.com/tourisme/decouvrir/un-vignoble-dexception/', 'Un vignoble d’exception (in French)',
           'Office de Tourisme de Banyuls-sur-Mer', 'reliable')

LMX_VIN = LMX('en/vineyards', 'The vineyards – AOC Limoux')
LMX_BLQ = LMX('en/aoc-limoux-blanquette-de-limoux', 'AOC Limoux Blanquette de Limoux')
LMX_MA = LMX('en/aoc-limoux-methode-ancestrale', 'AOC Limoux Méthode Ancestrale')
LMX_W = LMX('en/aoc-limoux-blanc', 'AOC Limoux blanc')
LMX_R = LMX('en/aoc-limoux-rouge', 'AOC Limoux rouge')

INAO_JUR = INAO('jurancon-vendanges-tardives-23321', 'Jurançon vendanges tardives')
LEGI_JUR = LEGI('loda/article_lc/LEGIARTI000021207365', 'Cahier des charges AOC Jurançon (décret du 8 décembre 1936)')
JUR_TYP = JUR('page/8-decouvrez-les-typicites-du-jurancon-sec-moelleux', 'Découvrez les typicités du Jurançon : sec, moelleux')
JUR_VIG = JUR('vignerons', 'Les vignerons du Jurançon')

JV_ARB = JV('aoc-arbois.htm', 'AOC Arbois')
JV_CC = JV('aoc-chateau-chalon.htm', 'AOC Château-Chalon')
JV_HIST = JV('une-histoire-prestigieuse.htm', 'Une histoire prestigieuse')
JV_PAT = JV('une-variete-de-patrimoines-viticoles-uniques.htm', 'Une variété de patrimoines viticoles uniques')
JV_FOOD = JV('quel-plat-avec-mon-vin-du-jura.htm', 'Quel plat avec mon vin du Jura')
JV_G15 = JV('medias/nos-vins/3-guide-vins-jura/VDJ-guide2015new-V2-Francais.pdf', 'Guide des Vins du Jura (CIVJ)')
INAO_CC = INAO('chateau-chalon-25656', 'Château-Chalon')

COR_H = COR('fr/bande-originale/une-histoire-millenaire', 'Une histoire millénaire')
COR_AOP = COR('fr/naturellement-singulier/aop-igp-et-vsig', 'Vins de Corse – AOP, IGP et VSIG')
COR_VIG = COR('fr/le-comptoir-des-createurs/les-vignerons', 'Les vignerons de Corse')

FRANCE2 = {
    'fr-bandol': {
        'history': ('Viticulture took root on Bandol’s coastal hills in antiquity, and maritime wine trade later spurred construction of the port of Bandol. Vineyard area peaked around 1870 before phylloxera destroyed the vines. Growers rebuilt around traditional varieties — led by late-ripening Mourvèdre — and pioneers including Comtesse Portalis and the Peyraud, de Pissy and Roethlisberger families pressed for strict quality rules. Bandol was recognised as an AOC by decree of 11 November 1941.',
                    [(1870, 'Bandol vineyard area reaches its pre-phylloxera peak'), (1941, 'Bandol becomes an AOC (11 November)')],
                    [BDL_HIST, BDL_PDF]),
        'year': None,  # keep existing eAmbrosia 1941 record
        'search': ['vin de bandol'],
    },
    'fr-tavel': {
        'history': ('Vines were planted around Tavel by Greeks in the 5th century BC and expanded by the Romans along the route between Roquemaure and Nîmes. “Villa Tavellis” appears in 13th-century documents, and in the 14th century Pope Innocent VI served Tavel wines from Prieuré de Montézargues at the papal court. Growers formed a syndicat in 1902, petitioned the Gard civil court in 1927 to delimit the area at the urging of Baron Pierre Le Roy de Boiseaumarié, and won AOC recognition on 15 May 1936 as France’s first rosé appellation.',
                    [(1902, 'Tavel winegrowers form a syndicat'), (1927, 'Forty growers petition the Gard court to delimit the production area'), (1936, 'Tavel becomes an AOC (15 May), France’s first rosé AOC')],
                    [VR_TAV, INAO_TAV]),
        'year': None,  # keep existing eAmbrosia 1936 record
        'search': ['tavel rose'],
    },
    'fr-rasteau': {
        'history': ('Roman remains point to viticulture around Rasteau from antiquity, and from the late 13th century the bishops of Vaison-la-Romaine made the village a major wine supplier. After frosts damaged olives and phylloxera destroyed the vineyards in 1870, growers replanted on American rootstocks and founded Rasteau’s first cooperative cellar and private estates in 1925. They began making Vin Doux Naturel again in 1935, winning AOC status on 5 January 1944. Dry reds became Côtes du Rhône Villages Rasteau in 1966 and gained Cru status within AOC Rasteau on 24 November 2010.',
                    [(1870, 'Phylloxera destroys Rasteau’s vineyards'), (1925, 'First cooperative cellar and private estates are founded'), (1935, 'Growers revive Vin Doux Naturel production'), (1944, 'Rasteau Vin Doux Naturel becomes an AOC (5 January)'), (1966, 'Dry reds enter Côtes du Rhône Villages Rasteau'), (2010, 'Rasteau dry reds gain AOC Cru status (24 November)')],
                    [RAS_H, VR_RAS, INAO_RAS]),
        'year': None,  # keep existing eAmbrosia 1944 record
        'search': ['rasteau vdn', 'vin doux naturel rasteau'],
    },
    'fr-banyuls': {
        'history': ('Colonists planted vines on this rocky Mediterranean coast around the 7th–5th centuries BC, and over the centuries growers built more than 6,000 km of dry-stone schist walls and Templar-initiated stone drainage channels (“peus de gall”) across the steep slopes of the Côte Vermeille. Centred on Grenache and fortified Vins Doux Naturels, Banyuls was among the first French appellations recognised by decree on 6 August 1936.',
                    [(1936, 'Banyuls becomes an AOC (6 August)')],
                    [INAO_BAN, LEGI_BAN, BAN_OT]),
        'year': (1936, 'AOC initially recognised by decree of 6 August 1936 (cahier des charges, chapter I).', LEGI_BAN),
        'search': ['banyuls sur mer', 'banyuls rimage'],
    },
    'fr-limoux': {
        'history': ('Mentioned by the Roman historian Livy, the Limoux vineyards became famous when Benedictine monks at Saint-Hilaire Abbey mastered bottle-fermented sparkling wine, making Blanquette de Limoux the oldest sparkling wine documented in France. It became Languedoc’s earliest AOC in 1938 (for Blanquette de Limoux and Méthode Ancestrale), followed by still AOC Limoux blanc on 21 February 1959, Crémant de Limoux in 1990 and Limoux rouge in 2004.',
                    [(1938, 'Blanquette de Limoux and Méthode Ancestrale recognised as AOC'), (1959, 'Still AOC Limoux blanc recognised (21 February)'), (1990, 'AOC Crémant de Limoux recognised'), (2004, 'AOC Limoux rouge recognised')],
                    [LMX_VIN]),
        'year': None,  # keep existing eAmbrosia 1959 record
        'search': ['blanquette de limoux', 'limoux methode ancestrale'],
    },
    'fr-jurancon': {
        'history': ('Vines have grown on the Pyrenean foothills of Béarn since at least the Middle Ages, trained high on steep terraced slopes to suit local late-ripening white grapes. Sweet and moelleux Jurançon wines were recognised as an AOC by decree of 8 December 1936; dry Jurançon sec gained AOC recognition in 1975. In 1986 independent growers formed the Association Sur la Route des Vins du Jurançon.',
                    [(1936, 'Sweet Jurançon recognised as an AOC (8 December)'), (1975, 'Dry Jurançon sec recognised in the AOC'), (1986, 'Route des Vins du Jurançon association founded')],
                    [INAO_JUR, LEGI_JUR, JUR_VIG]),
        'year': (1936, 'AOC initially recognised by decree of 8 December 1936 (for sweet wines); dry Jurançon sec added in 1975.', LEGI_JUR),
        'search': ['jurancon sec', 'jurancon vendanges tardives'],
    },
    'fr-arbois': {
        'history': ('Named from Celtic roots meaning “fertile land”, Arbois became France’s very first wine AOC on 15 May 1936. The town is closely tied to Louis Pasteur’s 19th-century fermentation studies and to the annual Biou grape-offering festival to Saint Just, inscribed on France’s inventory of intangible cultural heritage. Arbois remains the Jura’s largest appellation by output.',
                    [(1936, 'Arbois becomes France’s first wine AOC (15 May)')],
                    [JV_ARB, JV_PAT, JV_HIST]),
        'year': None,  # keep existing eAmbrosia 1936 record
        'search': ['arbois pupillin'],
    },
    'fr-chateau-chalon': {
        'history': ('Legend credits the Abbesses of Château-Chalon with inventing Vin Jaune on the steep marl slopes below the medieval cliff-top village. Château-Chalon was recognised as an AOC by decree of 29 May 1936 exclusively for Vin Jaune from Savagnin. Since 1958 a special pre-harvest commission inspects the vineyards every year to decide whether the vintage may carry the appellation; the 62 cl clavelin bottle won official European protection on 21 October 1993.',
                    [(1936, 'Château-Chalon becomes an AOC for Vin Jaune (29 May)'), (1958, 'Annual pre-harvest vineyard inspection commission established'), (1993, 'The 62 cl clavelin bottle receives official European recognition (21 October)')],
                    [JV_CC, INAO_CC]),
        'year': None,  # keep existing eAmbrosia 1936 record
        'search': ['chateau-chalon', 'vin jaune chateau chalon'],
    },
    'fr-corse': {
        'history': ('Phocaean Greeks founded Alalia (modern Aléria) on Corsica’s east coast in 565 BC, leaving pottery and wine remains from 2,600 years of viticulture. After phylloxera and the two world wars shifted the island toward bulk wine, ampelographers and growers began conserving native varieties in the 1950s and 1960s — including collections at Domaine de Vassal (1959) and Domaine Comte Abbatucci (1966). Patrimonio gained AOC status in 1968, and AOC Corse (Vin de Corse) was recognised by decree of 22 December 1972 (with its five village denominations confirmed in 1976).',
                    [(1959, 'First native Corsican varieties collected at Domaine de Vassal'), (1968, 'Patrimonio becomes Corsica’s first AOC'), (1972, 'AOC Corse / Vin de Corse recognised (22 December)'), (1976, 'Vin de Corse and its five village denominations confirmed')],
                    [COR_H, COR_AOP]),
        'year': None,  # keep existing eAmbrosia 1972 record
        'search': ['vin de corse', 'vins de corse', 'corsica'],
    },
}

# Verified official producer lists (verbatim from official grower/interprofession directories)
PRODUCERS = {
    'fr-jurancon': (
        ['Clos Lapeyre', 'Château de Cuqueron', 'Domaine Vignau La Juscle', 'Clos Mazangé',
         'Domaine Bayard', 'Domaine Bellegarde', 'Domaine Nigri', 'Clos Larrouyat',
         'Domaine Peyrette', 'Domaine Bordenave', 'Clos Cancaillaü & Clos de la Vierge',
         'Domaine Tinou', 'Domaine Bazaillacq', 'Domaine Coustarret', 'Cru Larose',
         'Confrérie du Jurançon', 'Domaine Ekoto', 'Clos Thou', 'Jardins de Babylone',
         'Domaine de Sarros', 'Domaine Le Dôme', 'Domaine de Cabarrouy', 'Domaine du Cinquau',
         'Domaine Bousquet', 'Clos Bellevue', 'Domaine Capdevielle', 'Domaine Ganadé',
         'Domaine Naba', 'Domaine Burgué-Séré', 'Domaine Montaut', 'Vignobles de Pyrénaïa',
         'Château de Rousse', 'Domaine Nomboly-Traydou', 'Domaine Carduus',
         'Domaine de Malarrode', 'Domaine Reyau', 'Domaine Larroudé', 'Le Bois Sacré',
         'Domaine Haut Berba', 'Camin Larredya', 'Clos Laplume', 'Domaine de Bourrassot',
         'Domaine Bellauc', 'Domaine Castéra', 'Domaine Lajibe', 'Domaine de Souch',
         'Domaine Bru-Baché', 'Domaine Bory', 'Domaine Guirardel', 'Domaine Haugarot',
         'Domaine Latapy', 'Clos Labrée', 'Domaine Montesquiou', 'Clos Gassiot',
         'Clos Castet', 'Clos Marie Louise & Château Lapuyade'],
        JUR_VIG,
        'The 56 entries on the member directory of the Association Sur la Route des Vins du Jurançon (Vignerons du Jurançon), read in December 2026; the list itself carries no date.',
        {},
    ),
    'fr-corse': (
        ['Cave Coopérative de Saint Antoine', 'Cave d’Aléria', 'Clos Canereccia', 'Domaine Andriella',
         'Domaine Inzaïna', 'Domaine Marquiliani', 'Domaine Terra Vecchia / Clos Poggiale',
         'Les Vignerons d’Aghione'],
        COR_VIG,
        'A selection of eight producers from the undated directory of the Conseil Interprofessionnel des Vins de Corse (CIV Corse), read in December 2026. The directory covers all Corsican appellations; being listed does not confirm that every wine an estate makes carries the AOP Corse name.',
        {},
    ),
}

# Areas that keep their existing official-sourced short lists; the note above them is clarified with source & date status
SHORT = {
    'fr-bandol': 'A selection of five estates from the undated Caves & domaines directory of the Maison des Vins de Bandol (ODG Les Vins de Bandol), read in December 2026.',
    'fr-tavel': 'Five estates listed on Inter Rhône’s undated wine-tourism portal (read in December 2026). That portal covers the whole Rhône Valley, so being listed does not confirm that every wine a producer makes is Tavel.',
    'fr-rasteau': 'Five estates featured in the undated Portraits section of the Vins de Rasteau appellation site, read in December 2026. This is a small part of the appellation’s producers.',
    'fr-banyuls': 'Four producers named in 2018, 2019, 2021 and 2022 articles on the Wines of Roussillon (CIVR) site. This is a small part of the appellation’s producers.',
    'fr-limoux': 'A selection of five producers from the undated directory of the Syndicat des vins AOC de Limoux, read in December 2026. Being listed does not mean every wine a producer makes carries every Limoux style.',
    'fr-arbois': 'Five estates listed on the undated directory of the Comité Interprofessionnel des Vins du Jura (CIVJ), read in December 2026. The directory covers all Jura appellations; being listed does not confirm that every wine carries the Arbois name.',
    'fr-chateau-chalon': 'Five estates listed on the undated directory of the Comité Interprofessionnel des Vins du Jura (CIVJ), read in December 2026. The directory covers all Jura appellations; it does not confirm that each estate makes Château-Chalon.',
}


def apply(rid, x):
    p = f'data/regions/{rid}.json'
    d = load(p)
    text, dates, src = x['history']
    d['history'] = {'text': text, 'key_dates': [{'year': a, 'event': b} for a, b in dates], 'sources': src}
    if x['year']:
        y, note, s = x['year']
        d['classification']['year_created'] = {'value': y, 'unit': 'year', 'sources': [s], 'note': note}
        if isinstance(d.get('gaps'), dict) and isinstance(d['gaps'].get('items'), list):
            d['gaps']['items'] = [g for g in d['gaps']['items'] if g.get('what') != 'Year the name was first recognised']
    d['completeness']['missing'] = [m for m in d['completeness']['missing'] if m in ('boundary', 'hierarchy')] + ['sommelier layer', 'soil units from an official soil map']
    (ROOT / p).write_text(json.dumps(d, ensure_ascii=False, indent=1), 'utf8')


def wines_and_producers():
    ix = load('data/web/wines.json')
    for rid, (names, src, note, webs) in PRODUCERS.items():
        assert len(names) == len(set(names)), rid
        p = ROOT / f'data/wines/{rid}.json'
        w = json.loads(p.read_text('utf8'))
        old = {e['name']: e for e in (w.get('producers') or {}).get('list', [])}
        s = {k: src[k] for k in ('url', 'title', 'publisher', 'accessed')}
        w['producers'] = {
            'list': [{'name': n, 'website': webs.get(n) or old.get(n, {}).get('website'), 'photo': old.get(n, {}).get('photo'), 'source': s} for n in names],
            'selection_note': note, 'note': None,
        }
        p.write_text(json.dumps(w, ensure_ascii=False, separators=(',', ':')), 'utf8')
        ix[rid] = {**ix.get(rid, {'s': 0}), 'p': len(names)}

    for rid, note in SHORT.items():
        p = ROOT / f'data/wines/{rid}.json'
        w = json.loads(p.read_text('utf8'))
        w['producers']['selection_note'] = note
        p.write_text(json.dumps(w, ensure_ascii=False, separators=(',', ':')), 'utf8')

    (ROOT / 'data/web/wines.json').write_text(json.dumps(dict(sorted(ix.items())), ensure_ascii=False, separators=(',', ':')), 'utf8')


def search_names():
    s = load('data/web/search.json')
    by = {(e['k'], e['id']): e for e in s}
    for rid, x in FRANCE2.items():
        e = by['region', rid]
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in x['search']) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for rid, x in FRANCE2.items():
        apply(rid, x)
    wines_and_producers()
    search_names()
    print(len(FRANCE2), 'regions')
