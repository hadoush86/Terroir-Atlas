"""Rule changes of late 2026 (user request of 23 December), each checked at its official source on 23 December 2026
(the US Farm Bill again on 24 December, after it was signed; an item's own `checked` date wins over DAY).

`rule_updates` on a region holds dated changes for Expert: status 'in_force' (with the act and its date) or 'pending' (not law
yet, shown with that label). Where the grape lists change, the lists change too. `effective` is a start date: before it the page says when the rule takes effect.
Beginner changes in one place: the wine colours of the Villages page and its named villages.
Not a full rebuild of the web indexes: only the entries touched here are patched.
Recheck the pending items at their sources before each release. Safe to run again.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DAY = '2026-12-23'
BO = 'https://info.agriculture.gouv.fr/boagri/document_administratif-'


def src(url, title, publisher, tier='official', note=None):
    return {'url': url, 'title': title, 'publisher': publisher, 'accessed': DAY, 'tier': tier, **({'note': note} if note else {})}


MIN = 'INAO / Ministère de l’Agriculture (Bulletin officiel)'
CDR = src(BO + '2b3c1d61-4ea1-402b-896b-048876002f81/telechargement', 'Cahier des charges: Côtes du Rhône (arrêté of 27 November 2026)', MIN)
CDRV = src(BO + '74366017-ee33-4789-9d4b-725123bcefc2/telechargement', 'Cahier des charges: Côtes du Rhône Villages (arrêté of 27 November 2026)', MIN)
CDRV24 = src('https://extranet.inao.gouv.fr/fichier/PNO2024CotesduRhoneVillages.pdf', 'Côtes du Rhône Villages: the earlier rules and their 2024 changes (Rolle as a trial grape; main white grapes at least 80%)', 'INAO (national opposition procedure)')
CDR26P = src('https://extranet.inao.gouv.fr/fichier/PNO2026CDCAOPCotesduRhone.pdf', 'Côtes du Rhône: the changes of 2026 against the earlier rules (Rolle from trial grape to accessory grape)', 'INAO (national opposition procedure)')
VINETUR = src('https://www.vinetur.com/en/20261209112886/france-adds-vineyards-around-vienne-to-the-cotes-du-rhone-appellation.html', 'France Adds Vineyards Around Vienne to the Côtes du Rhône Appellation', 'Vinetur (trade press)', 'reliable')
REUSSIR = src('https://www.reussir.fr/articles/vins-de-la-vallee-du-rhone-les-aop-souvrent-de-nouveaux-terroirs-et-couleurs', 'Vins de la vallée du Rhône : les AOP s’ouvrent à de nouveaux terroirs et couleurs', 'Réussir Vigne (trade press)', 'reliable')
CHAMP25 = src('https://www.sgv-champagne.fr/wp-content/uploads/2025/08/CDC_Champagne_.pdf', 'Cahier des charges: Champagne (arrêté of 31 July 2025), with Chardonnay Rose', 'Ministère de l’Agriculture (Bulletin officiel), copy at the Syndicat général des vignerons')
CHAMP = src(BO + 'f02f0133-1e1a-4ad1-b47f-8051af71ae8c/telechargement', 'Cahier des charges: Champagne (arrêté of 24 November 2026)', MIN)
BOURG = src(BO + 'ec178d00-67b7-43a8-8f37-7f79bedf3a3d/telechargement', 'Cahier des charges: Bourgogne (arrêté of 27 October 2026)', MIN)
EU33 = src('https://eur-lex.europa.eu/eli/reg_del/2019/33/oj', 'Delegated Regulation (EU) 2019/33, article 50(4) and Annex IV, part B', 'European Union, EUR-Lex')
LEGGE = src('https://www.gazzettaufficiale.it/eli/gu/2026/12/09/286/sg/pdf', 'Law no. 228 of 27 November 2026, article 23(1)(c), Gazzetta Ufficiale no. 286 of 9 December 2026', 'Gazzetta Ufficiale della Repubblica Italiana')
VITI = src('https://www.vitisphere.com/actualite-107788-sacy-tressot-cesar-pinot-kors-les-vins-de-bourgogne-veulent-elargir-leur-boite-a-outils-.html', 'Burgundy growers ask for forgotten grapes and a resistant Pinot', 'Vitisphere (trade press)', 'reliable', 'Headline and search summary read; the page itself could not be opened.')
MEIN = src('https://www.meininger.de/en/news/sancerre-aims-sharpen-its-profile', 'Sancerre Aims to Sharpen Its Profile', 'Meininger’s (trade press)', 'reliable')
ECO = src('https://eco.sapo.pt/2026/12/18/parlamento-aprova-uso-exclusivo-de-aguardente-do-douro-no-vinho-do-porto-e-moscatel/', 'Parliament approves the exclusive use of Douro spirit in Port and Moscatel', 'ECO (Portuguese press)', 'reliable')
FARM_DAY = '2026-12-24'
SIGNED = dict(src('https://www.whitehouse.gov/briefings-statements/2026/12/congressional-bill-h-r-11270-signed-into-law/', 'Congressional Bill H.R. 11270 Signed into Law (23 December 2026)', 'The White House'), accessed=FARM_DAY)
BILL = dict(src('https://www.govinfo.gov/content/pkg/BILLS-119hr11270enr/xhtml/BILLS-119hr11270enr.html', 'H.R. 11270, Farm, Food, and National Security Act of 2026, text as passed by both houses, section 3202', 'U.S. Government Publishing Office, govinfo'), accessed=FARM_DAY)
NAMES = dict(src('https://www.ecfr.gov/current/title-27/chapter-I/subchapter-A/part-4/subpart-J/section-4.91', '27 CFR 4.91, List of approved names (grape names for American wines)', 'Electronic Code of Federal Regulations'), accessed=FARM_DAY)

ROLLE = {'status': 'in_force', 'title': 'Vermentino (Rolle) is allowed',
         'text': 'The rules of 27 November 2026 make Vermentino, known in France as Rolle, an accessory grape for white, red and rosé wines. Before, it was only a trial grape, listed under the name Rolle. In whites the six main grapes must fill at least 60% of the vineyard, '
                 'so accessory grapes together stay at 40% or less. In reds and rosés, white grapes may fill at most 10%. '
                 'On the label: EU law lets only wines from Italy, Australia, the United States and Croatia name the grape Vermentino. The EU table does not mention the name Rolle, so whether a label may use it is not settled here.'}
SHARE = 'In whites the six main grapes must fill at least 60% of the vineyard'
ROLLE_V = dict(ROLLE, text=ROLLE['text'].replace(SHARE, SHARE + ', down from 80%'))
MORE_RED = {'status': 'in_force', 'title': 'Caladoc, Couston and Marselan for reds and rosés',
            'text': 'The rules of 27 November 2026 list Caladoc, Couston and Marselan among the accessory grapes for red and rosé wines. The main grapes, Grenache, Syrah and Mourvèdre, must fill at least 80% of the vineyard.', 'sources': [CDRV]}
ALL = ['chusclan', 'roaix', 'rochegude', 'rousset-les-vignes', 'sablet', 'saint-gervais', 'saint-maurice', 'saint-pantaleon-les-vignes', 'seguret', 'valreas']
RED_WHITE = ['gadagne', 'massif-d-uchaux', 'nyons', 'plan-de-dieu', 'puymeras', 'saint-andeol', 'sainte-cecile', 'signargues', 'suze-la-rousse', 'vaison-la-romaine']
# Section 3202 prints no grape names: it points to the list in 27 CFR 4.91, where all six names below were read. No public law number was out on 24 December.
FARM = {'status': 'in_force', 'checked': FARM_DAY, 'title': 'United States: “{0}” as a “priority term”',
        'text': 'The US Farm Bill of 2026 (H.R. 11270) was signed into law on 23 December 2026. Its section 3202 is about keeping foreign markets open to American goods sold under “priority terms”. '
                'For wine, these include the grape names approved for American wine labels, and {0} is on that official list. '
                'The law tells the US agriculture secretary to support efforts to win the right to use such terms abroad through trade agreements, and it counts a foreign ban on them as an unfair trade practice. '
                'The section gives no date for such agreements. It does not change the rules of this area.'}
FARM_ON = {'it-montepulciano-d-abruzzo': 'Montepulciano', 'it-barbera-d-asti': 'Barbera', 'it-barbera-d-alba': 'Barbera', 'it-lambrusco-di-sorbara': 'Lambrusco',
           'it-lambrusco-grasparossa-di-castelvetro': 'Lambrusco', 'it-lambrusco-salamino-di-santa-croce': 'Lambrusco', 'it-aglianico-del-vulture': 'Aglianico', 'it-fiano-di-avellino': 'Fiano', 'it-sicilia': 'Nero d’Avola'}
PORT = {'status': 'pending', 'title': 'Only Douro spirit for Port and Moscatel do Douro',
        'text': 'On 18 December 2026 the Portuguese Parliament passed a bill (236/XVII) that would allow only grape spirit made from Douro grapes to fortify Port and Moscatel do Douro. '
                'We found no publication as law and no start date when this was checked on 23 December 2026, so today’s rules still stand.', 'sources': [ECO]}
BURG = {'status': 'pending', 'title': 'Request for more grapes',
        'text': 'The growers’ union has asked the INAO to allow more grapes, among them the old varieties Sacy and Tressot and a disease-resistant one, Pinot Kors, in small shares. This is a request, reported by the trade press.'}

UPDATES = {
    'fr-cotes-du-rhone': [dict(ROLLE, sources=[CDR, CDR26P, EU33]),
        {'status': 'in_force', 'title': 'Seyssuel and Vienne join the area',
         'text': 'The rules of 27 November 2026 add three communes in Isère, Chasse-sur-Rhône, Seyssuel and Vienne, and Flaviac in Ardèche. Wine from there is plain Côtes du Rhône: the rules give no right to put the name Seyssuel on the label as an appellation. '
                 'Our map outline is an INAO file of 30 November 2026 and does not reach Seyssuel yet.', 'sources': [CDR]},
        {'status': 'pending', 'title': 'A cru of its own for Seyssuel',
         'text': 'The growers around Vienne and Seyssuel want a cru of their own later on. This is a plan reported by the trade press: we found no application or decision at the INAO, and the name is not settled.', 'sources': [VINETUR, REUSSIR]}],
    'fr-cotes-du-rhone-villages': [dict(ROLLE_V, sources=[CDRV, CDRV24, EU33]), MORE_RED,
        {'status': 'in_force', 'title': 'All 21 named villages may now make white wine',
         'text': 'The rules of 27 November 2026 open white wine to eleven more names: Chusclan, Gadagne, Massif d’Uchaux, Nyons, Plan de Dieu, Puyméras, Saint-Andéol, Sainte-Cécile, Signargues, Suze-la-Rousse and Vaison-la-Romaine. '
                 'Chusclan may now make white, red and rosé; the other ten make white and red, not rosé.', 'sources': [CDRV]}],
    'fr-champagne': [{'status': 'in_force', 'title': 'Orellis and Serelis on trial',
         'text': 'The rules of 24 November 2026 allow two more disease-resistant white grapes, Orellis and Serelis, beside Voltis. That makes 11 grapes in the rules: eight main ones and three on trial. The three trial grapes together may fill at most 5% of a grower’s vineyard and 10% of a blend, so no Champagne can be made from them alone. The grower must sign an agreement with the INAO and the growers’ union first.', 'sources': [CHAMP]}],
    'it-chianti-classico': [{'status': 'in_force', 'effective': '2026-12-24', 'title': 'Gran Selezione is reserved',
         'text': 'From 24 December 2026, Italian law (no. 228 of 27 November 2026) keeps the words “Gran Selezione” for wines whose rules already used them before 1 January 2026. The law does not name Chianti Classico, but this wine’s own rules already have a Gran Selezione, so it keeps the term. '
                 'For the other DOCG wines the law now offers the word “Supremo” instead.', 'sources': [LEGGE]}],
    'fr-bourgogne': [dict(BURG, text=BURG['text'] + ' The rules in force, of 27 October 2026, do not list Sacy or Pinot Kors, and allow Tressot only in plots planted before 31 July 2009.', sources=[BOURG, VITI])],
    'fr-coteaux-bourguignons': [dict(BURG, sources=[VITI])],
    'fr-sancerre': [{'status': 'pending', 'title': 'Bottling inside the area',
         'text': 'The Sancerre growers’ union has asked the INAO to make bottling in Sancerre and its immediate surroundings compulsory. The trade press reports that the INAO has set up a commission to study it. We found no decision and no date for one.', 'sources': [MEIN]}],
    'pt-porto': [PORT], 'pt-douro': [PORT],
    **{r: [dict(FARM, title=FARM['title'].format(n), text=FARM['text'].format(n), sources=[SIGNED, BILL, NAMES])] for r, n in FARM_ON.items()},
}
for v in ALL + RED_WHITE:
    new = v == 'chusclan' or v in RED_WHITE
    col = 'white, red and rosé wine' if v in ALL else 'white and red wine, not rosé'
    UPDATES[f'fr-cotes-du-rhone-villages-{v}'] = [
        *([{'status': 'in_force', 'title': 'White wine is allowed', 'text': f'The rules of 27 November 2026 open this name to white wine. It may now stand on {col}.', 'sources': [CDRV]}] if new else []),
        dict(ROLLE_V, sources=[CDRV, CDRV24, EU33]), MORE_RED]

N = {'grenache': 'garnacha-tinta', 'mourvèdre': 'monastrell', 'syrah': 'syrah', 'bourboulenc': 'bourboulenc', 'clairette': 'clairette-blanche', 'grenache blanc': 'garnacha-blanca', 'marsanne': 'marsanne',
     'roussanne': 'roussanne', 'viognier': 'viognier', 'clairette rose': 'clairette-rose', 'grenache gris': 'garnacha-roja', 'piquepoul blanc': 'piquepoul-blanc', 'ugni blanc': 'trebbiano-toscano', 'Vermentino': 'vermentino',
     'brun argenté': 'brun-argente', 'caladoc': 'caladoc', 'carignan': 'carignan-noir', 'cinsaut': 'cinsaut', 'counoise': 'counoise', 'couston': 'plant-de-couston', 'marselan': 'marselan', 'muscardin': 'muscardin',
     'piquepoul noir': 'piquepoul-noir', 'terret noir': 'terret-noir'}
WHITE = ['bourboulenc', 'clairette', 'grenache blanc', 'marsanne', 'roussanne', 'viognier']
RED_ACC = ['bourboulenc', 'brun argenté', 'caladoc', 'carignan', 'cinsaut', 'clairette', 'clairette rose', 'counoise', 'couston', 'grenache blanc', 'grenache gris', 'marsanne', 'marselan', 'muscardin', 'piquepoul blanc',
           'piquepoul noir', 'roussanne', 'terret noir', 'ugni blanc', 'Vermentino', 'viognier']


def role(names):
    return [{'name': n[0].upper() + n[1:], 'id': N[n]} for n in names]


def write(p, d, raw, compact=False):
    p.write_text(json.dumps(d, ensure_ascii=False, **({'separators': (',', ':')} if compact else {'indent': 1})) + ('\n' if raw.endswith('\n') else ''))


def add(g, ids, names):
    g['permitted'] = sorted(set(g['permitted']) | set(ids))
    if 'spec_names' in g:
        g['spec_names'].update(names)


def main():
    facets_p = ROOT / 'data/web/facets.json'
    fraw = facets_p.read_text()
    facets = json.loads(fraw)
    added = {}
    for rid, ups in UPDATES.items():
        p = ROOT / f'data/regions/{rid}.json'
        raw = p.read_text()
        d = json.loads(raw)
        d['rule_updates'] = [{**u, 'checked': u.get('checked', DAY)} for u in ups]
        g = d.get('grapes') or {}
        before = set(g.get('permitted') or [])
        if rid == 'fr-cotes-du-rhone' or rid.startswith('fr-cotes-du-rhone-villages'):
            s = CDR if rid == 'fr-cotes-du-rhone' else CDRV
            add(g, ['vermentino'] if s is CDR else ['vermentino', 'caladoc', 'marselan', 'plant-de-couston'],
                {'vermentino': 'Vermentino'} if s is CDR else {'vermentino': 'Vermentino', 'caladoc': 'Caladoc', 'marselan': 'Marselan', 'plant-de-couston': 'Couston'})
            g['sources'] = [x for x in g.get('sources', []) if x['url'] != s['url']] + [s]
        if rid == 'fr-cotes-du-rhone-villages':
            red = {'principal': role(['grenache', 'mourvèdre', 'syrah']), 'accessory': role(RED_ACC)}
            g['roles'] = [{'wine': 'blancs', 'wine_en': 'white wines', 'principal': role(WHITE), 'accessory': role(['clairette rose', 'grenache gris', 'piquepoul blanc', 'ugni blanc', 'Vermentino'])},
                          {'wine': 'rouges', 'wine_en': 'red wines', **red}, {'wine': 'rosés', 'wine_en': 'rosé wines', **red}]
            g['roles_version'] = '27 November 2026'
            g['roles_source'] = CDRV
            g.pop('proportion_rules', None)
            ru = d['styles']['rules']
            ru['note'] = ('Share of the vineyard: in whites the main grapes fill at least 60%; in reds and rosés at least 80%, with white grapes at most 10%. '
                          'A red blend holds at least two grapes, always with Grenache, and the main grapes make up at least two thirds of it. '
                          'Trial grapes (Carignan Blanc and Floréal, and Vidoc in reds and rosés) need a signed agreement and may fill at most 5% of the vineyard (20% below 3 hectares) and 10% of a blend.')
            ru['yields_source'] = {**CDRV, 'note': 'Version of 2026; later amendments may change these figures.'}
            d['classification']['spec_version'] = {'text': 'Cahier des charges approved by the arrêté of 27 November 2026', 'year': 2026, 'sources': [CDRV], 'note': 'Later amendments may exist.'}
        if rid == 'fr-champagne':
            add(g, ['chardonnay-rose'], {'chardonnay-rose': 'Chardonnay Rose'})
            g['sources'] = [x for x in g.get('sources', []) if x['url'] != CHAMP['url']] + [CHAMP]
            v = d['styles']['rules']['varieties_note']
            if 'Orellis' not in v:
                a = v.index(' Voltis B,')
                d['styles']['rules']['varieties_note'] = v[:a] + (' Three disease-resistant varieties are allowed on trial, ‘of interest for adaptation’: Voltis B since 2023, Orellis B and Serelis B since November 2026. '
                    'Together they may fill at most 5 % of the holding’s plantings and 10 % of a blend, never alone.')
            d['styles']['rules']['varieties_note'] = d['styles']['rules']['varieties_note'].replace('Chardonnay Rose was added in 2026.', 'Chardonnay Rose was added in 2025.')
            s = d['sommelier']['note']
            s['expert'] = s['expert'].replace('Chardonnay Rose since 2026', 'Chardonnay Rose since 2025')
            g['sources'] = [x for x in g['sources'] if x['url'] != CHAMP25['url']] + [CHAMP25]
        if rid.startswith('fr-cotes-du-rhone-villages'):  # Beginner sees the colours too
            st = d.get('styles') or {}
            st['colours'] = ['red', 'white'] if rid.removeprefix('fr-cotes-du-rhone-villages-') in RED_WHITE else ['red', 'white', 'rose']
            st['colours_source'] = CDRV
            d['styles'] = st
        new = set(g.get('permitted') or []) - before
        for x in new:
            added.setdefault(x, set()).add(rid)
        if new and rid in facets and 'g' in facets[rid]:
            facets[rid]['g'] = [*facets[rid]['g'], *sorted(new)]
        write(p, d, raw)
    write(facets_p, facets, fraw, True)
    gp = ROOT / 'data/web/grapes.json'
    sp = ROOT / 'data/web/search.json'
    graw, sraw = gp.read_text(), sp.read_text()
    G, S = json.loads(graw), json.loads(sraw)
    for x, rs in added.items():
        p = ROOT / f'data/grapes/{x}.json'
        raw = p.read_text()
        d = json.loads(raw)
        n = len(d['regions'])
        d['regions'] = sorted(set(d['regions']) | rs)
        n = len(d['regions']) - n
        write(p, d, raw)
        G[x][2] += n
        for e in S:
            if e['k'] == 'grape' and e['id'] == x and 'w' in e:
                e['w'] += n
    for e in S:  # Seyssuel has no page: the name leads to Côtes du Rhône
        if e['k'] == 'region' and e['id'] == 'fr-cotes-du-rhone':
            e['n'] = [*dict.fromkeys([*e['n'], 'seyssuel', 'vienne seyssuel'])]
    yp = ROOT / 'data/web/styles.json'
    yraw = yp.read_text()
    Y = json.loads(yraw)
    for y in Y['styles']:
        if y['key'] in ('red', 'white', 'rose'):
            y['ids'] = sorted(set(y['ids']) | {f'fr-cotes-du-rhone-villages-{v}' for v in ALL + (RED_WHITE if y['key'] != 'rose' else [])})
    write(yp, Y, yraw, True)
    write(gp, G, graw, True)
    write(sp, S, sraw, True)
    print(len(UPDATES), 'regions;', {k: len(v) for k, v in added.items()})


if __name__ == '__main__':
    main()
