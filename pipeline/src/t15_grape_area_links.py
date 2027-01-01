"""Grape pages and area pages agree again (30 December 2026).

A grape page lists the areas whose rules allow it ("regions"). When an area page was corrected to its rule book in force, the grape
pages and the Filter page kept the older 2021 list. 51 French areas, 480 links: each grape below is not named in the rule
book its area page cites, so the link goes. In the other direction, grapes the official text names were missing from the area page:
  Bardolino (Molinara, at most 15%), Eger (Karat) and Blagny (Cesar, under a signed agreement, order of 8 June 2026) are added here;
  Cabrieres, Saint-Saturnin (t13_fr35_g139) and Cru Sainte-Victoire (t13_fr52_g156) are corrected in their own steps.
Batches 1-3 audit resolution (ta-v10-426, 30 confirmed-wrong links removed + hu-nagy-somlo OEM sync):
  fr-barsac (savagnin-blanc), it-alto-adige + 18 non-curated IT regions (muscat-a-petits-grains-roses: Italian Moscato Rosa is VIVC 8057, not 8194),
  it-alto-adige / pt-biscoitos / pt-pico / cz-morava (malvasia-22968: white Malvasia de Colares ≠ Alto Adige Malvasia N / Azores / Morava),
  it-etna / it-bolgheri / it-montefalco (trebbiano-toscano), it-civitella-d-agliano / it-colli-cimini (maturana-blanca: Lazio Maturano B ≠ Rioja Maturana Blanca),
  it-carmignano (vernaccia-di-san-gimignano: Canaiolo Bianco = Drupeggio).
  hu-nagy-somlo: permitted synced to all 41 varieties in its official eAmbrosia PDO-HU-A1501 principal list (restoring Juhfark, Furmint, etc.).
Verified confirmed-right links kept (4):
  Spergola = Vernaccia di Oristano (VIVC 12997, it-colli-di-scandiano-e-di-canossa),
  Verdello B (253) = Verdicchio Bianco B (254) (MASAF Decree 30 May 2018 / VIVC 12963, it-bianco-di-pitigliano),
  Nerello Cappuccio = Magliocco Dolce (VIVC 8478, it-lamezia),
  Sanforte = Maiolica (VIVC 7136, it-sant-antimo).
Run after the t13 and t14 steps, before build_curated.py. Safe to run again.
"""
import json

from batch9_usa import ROOT, load
from t13_fr36_g140 import CDC_BLG, EURL_BLG_AM01
from t3_france import edit

GONE = {k: v.split() for k, v in (row.split(': ') for row in """
fr-alsace-bergheim: auxerrois chasselas-blanc chasselas-rose muscat-a-petits-grains-blancs muscat-a-petits-grains-roses muscat-ottonel pinot-blanc pinot-gris pinot-noir riesling-weiss savagnin-rose silvaner-gruen
fr-alsace-blienschwiller: auxerrois chasselas-blanc chasselas-rose gewuerztraminer muscat-a-petits-grains-blancs muscat-a-petits-grains-roses muscat-ottonel pinot-blanc pinot-gris pinot-noir riesling-weiss savagnin-rose
fr-alsace-cote-de-rouffach: auxerrois chasselas-blanc chasselas-rose muscat-a-petits-grains-blancs muscat-a-petits-grains-roses muscat-ottonel pinot-blanc savagnin-rose silvaner-gruen
fr-alsace-coteaux-du-haut-koenigsbourg: auxerrois chasselas-blanc chasselas-rose muscat-a-petits-grains-blancs muscat-a-petits-grains-roses muscat-ottonel pinot-blanc pinot-gris pinot-noir savagnin-rose silvaner-gruen
fr-alsace-cotes-de-barr: auxerrois chasselas-blanc chasselas-rose gewuerztraminer muscat-a-petits-grains-blancs muscat-a-petits-grains-roses muscat-ottonel pinot-blanc pinot-gris pinot-noir riesling-weiss savagnin-rose
fr-alsace-klevener-de-heiligenstein: auxerrois chasselas-blanc chasselas-rose gewuerztraminer muscat-a-petits-grains-blancs muscat-a-petits-grains-roses muscat-ottonel pinot-blanc pinot-gris pinot-noir riesling-weiss silvaner-gruen
fr-alsace-ottrott: auxerrois chasselas-blanc chasselas-rose gewuerztraminer muscat-a-petits-grains-blancs muscat-a-petits-grains-roses muscat-ottonel pinot-blanc pinot-gris riesling-weiss savagnin-rose silvaner-gruen
fr-alsace-rodern: auxerrois chasselas-blanc chasselas-rose gewuerztraminer muscat-a-petits-grains-blancs muscat-a-petits-grains-roses muscat-ottonel pinot-blanc pinot-gris riesling-weiss savagnin-rose silvaner-gruen
fr-alsace-saint-hippolyte: auxerrois chasselas-blanc chasselas-rose gewuerztraminer muscat-a-petits-grains-blancs muscat-a-petits-grains-roses muscat-ottonel pinot-blanc pinot-gris riesling-weiss savagnin-rose silvaner-gruen
fr-alsace-scherwiller: auxerrois chasselas-blanc chasselas-rose gewuerztraminer muscat-a-petits-grains-blancs muscat-a-petits-grains-roses muscat-ottonel pinot-blanc pinot-gris pinot-noir savagnin-rose silvaner-gruen
fr-alsace-val-saint-gregoire: chasselas-blanc chasselas-rose gewuerztraminer muscat-a-petits-grains-blancs muscat-a-petits-grains-roses muscat-ottonel pinot-noir riesling-weiss savagnin-rose silvaner-gruen
fr-alsace-vallee-noble: auxerrois chasselas-blanc chasselas-rose muscat-a-petits-grains-blancs muscat-a-petits-grains-roses muscat-ottonel pinot-blanc pinot-noir savagnin-rose silvaner-gruen
fr-alsace-wolxheim: auxerrois chasselas-blanc chasselas-rose gewuerztraminer muscat-a-petits-grains-blancs muscat-a-petits-grains-roses muscat-ottonel pinot-blanc pinot-gris pinot-noir savagnin-rose silvaner-gruen
fr-bordeaux-haut-benauge: alvarinho arinarnoa cabernet-franc cabernet-sauvignon carmenere castets colombard cot liliorila marselan merlot-blanc merlot-noir touriga-nacional trebbiano-toscano verdot-petit
fr-bugey-cerdon: aligote altesse chardonnay-blanc jacquere molette mondeuse-blanche mondeuse-noire pinot-gris pinot-noir
fr-bugey-manicle: aligote altesse gamay-noir jacquere molette mondeuse-blanche mondeuse-noire pinot-gris poulsard-noir
fr-bugey-montagnieu: aligote mondeuse-blanche pinot-gris poulsard-noir
fr-cotes-d-auvergne-boudes: chardonnay-blanc
fr-cotes-d-auvergne-chanturgue: chardonnay-blanc
fr-cotes-d-auvergne-chateaugay: chardonnay-blanc
fr-cotes-d-auvergne-corent: chardonnay-blanc
fr-cotes-d-auvergne-madargues: chardonnay-blanc
fr-cotes-de-bordeaux-cadillac: colombard muscadelle sauvignon-blanc sauvignon-gris semillon trebbiano-toscano
fr-cotes-de-bordeaux-castillon: colombard muscadelle sauvignon-blanc sauvignon-gris semillon trebbiano-toscano
fr-cotes-de-provence-la-londe: barbaroux calitor-noir
fr-cotes-de-provence-sainte-victoire: barbaroux calitor-noir
fr-cotes-du-roussillon-villages-caramany: monastrell
fr-cotes-du-roussillon-villages-les-aspres: garnacha-peluda
fr-cotes-du-roussillon-villages-lesquerde: monastrell
fr-entre-deux-mers-haut-benauge: mauzac-blanc merlot-blanc
fr-ladoix-premier-cru-en-naget: pinot-noir
fr-ladoix-premier-cru-le-rognet-et-corton: pinot-noir
fr-ladoix-premier-cru-les-grechons-et-foutrieres: pinot-noir
fr-languedoc-cabrieres: agiorgitiko aspiran-blanc aspiran-gris aspiran-noir assyrtiko calabrese carignan-blanc carignan-gris clairette-rose counoise garnacha-peluda garnacha-roja marselan muscat-a-petits-grains-blancs piquepoul-blanc piquepoul-gris piquepoul-noir terret-gris terret-noir tourbat viura
fr-languedoc-la-mejanelle: agiorgitiko aspiran-blanc aspiran-gris aspiran-noir assyrtiko bourboulenc calabrese carignan-blanc carignan-gris clairette-blanche clairette-rose counoise garnacha-blanca garnacha-peluda garnacha-roja marsanne marselan muscat-a-petits-grains-blancs piquepoul-blanc piquepoul-gris piquepoul-noir roussanne terret-blanc terret-gris terret-noir tourbat vermentino viognier viura
fr-languedoc-quatourze: agiorgitiko aspiran-blanc aspiran-gris aspiran-noir assyrtiko bourboulenc calabrese carignan-blanc carignan-gris clairette-blanche clairette-rose counoise garnacha-blanca garnacha-roja graciano marsanne marselan muscat-a-petits-grains-blancs piquepoul-blanc piquepoul-gris piquepoul-noir roussanne terret-blanc terret-gris terret-noir tourbat vermentino viognier viura
fr-languedoc-saint-christol: agiorgitiko aspiran-blanc aspiran-gris aspiran-noir assyrtiko bourboulenc calabrese carignan-blanc carignan-gris clairette-blanche clairette-rose garnacha-blanca garnacha-peluda garnacha-roja marsanne marselan muscat-a-petits-grains-blancs piquepoul-blanc piquepoul-gris roussanne terret-blanc terret-gris terret-noir tourbat vermentino viognier viura
fr-languedoc-saint-drezery: agiorgitiko aspiran-blanc aspiran-gris aspiran-noir assyrtiko bourboulenc calabrese carignan-blanc carignan-gris clairette-blanche clairette-rose counoise garnacha-blanca garnacha-peluda garnacha-roja graciano marsanne marselan muscat-a-petits-grains-blancs piquepoul-blanc piquepoul-gris piquepoul-noir roussanne terret-blanc terret-gris terret-noir tourbat vermentino viognier viura
fr-languedoc-saint-georges-d-orques: agiorgitiko aspiran-blanc aspiran-gris aspiran-noir assyrtiko bourboulenc calabrese carignan-blanc carignan-gris clairette-blanche clairette-rose counoise garnacha-blanca garnacha-peluda garnacha-roja graciano marsanne marselan muscat-a-petits-grains-blancs piquepoul-blanc piquepoul-gris piquepoul-noir roussanne terret-blanc terret-gris terret-noir tourbat vermentino viognier viura
fr-languedoc-saint-saturnin: agiorgitiko aspiran-blanc aspiran-gris aspiran-noir assyrtiko bourboulenc calabrese carignan-gris clairette-rose counoise graciano marselan muscat-a-petits-grains-blancs piquepoul-blanc piquepoul-gris piquepoul-noir terret-blanc terret-gris terret-noir tourbat viognier viura
fr-pernand-vergelesses-premier-cru-clos-berthet: pinot-noir
fr-pernand-vergelesses-premier-cru-sous-fretille: pinot-noir
fr-pernand-vergelesses-premier-cru-village-de-pernand: pinot-noir
fr-saint-chinian-berlou: carignan-blanc cinsaut clairette-blanche garnacha-blanca garnacha-peluda marsanne roussanne vermentino viognier
fr-saint-chinian-roquebrun: carignan-blanc cinsaut clairette-blanche garnacha-blanca garnacha-peluda marsanne roussanne vermentino viognier
fr-touraine-amboise: arbois-blanc cabernet-franc cabernet-sauvignon chardonnay-blanc grolleau-gris grolleau-noir pineau-d-aunis pinot-gris pinot-meunier pinot-noir sauvignon-blanc sauvignon-gris
fr-touraine-azay-le-rideau: arbois-blanc chardonnay-blanc grolleau-gris pineau-d-aunis pinot-gris pinot-meunier pinot-noir sauvignon-blanc sauvignon-gris
fr-touraine-chenonceaux: arbois-blanc cabernet-sauvignon chardonnay-blanc chenin-blanc gamay-noir grolleau-gris grolleau-noir pineau-d-aunis pinot-gris pinot-meunier pinot-noir sauvignon-gris
fr-touraine-mesland: arbois-blanc cabernet-sauvignon grolleau-gris grolleau-noir pineau-d-aunis pinot-gris pinot-meunier pinot-noir sauvignon-gris
fr-touraine-oisly: arbois-blanc cabernet-franc cabernet-sauvignon chardonnay-blanc chenin-blanc cot gamay-noir grolleau-gris grolleau-noir pineau-d-aunis pinot-gris pinot-meunier pinot-noir sauvignon-gris
fr-vin-de-corse-coteaux-du-cap-corse-ou-corse-coteaux-du-cap-corse: graciano
cz-morava: malvasia-22968
fr-barsac: savagnin-blanc
it-alpi-retiche: muscat-a-petits-grains-roses
it-alto-adige: malvasia-22968 muscat-a-petits-grains-roses
it-alto-livenza: muscat-a-petits-grains-roses
it-alto-mincio: muscat-a-petits-grains-roses
it-basilicata: muscat-a-petits-grains-roses
it-bolgheri: trebbiano-toscano
it-carmignano: vernaccia-di-san-gimignano
it-civitella-d-agliano: maturana-blanca muscat-a-petits-grains-roses
it-collina-del-milanese: muscat-a-petits-grains-roses
it-colli-cimini: maturana-blanca
it-etna: trebbiano-toscano
it-frusinate: muscat-a-petits-grains-roses
it-lazio: muscat-a-petits-grains-roses
it-mitterberg: muscat-a-petits-grains-roses
it-montefalco: trebbiano-toscano
it-provincia-di-mantova: muscat-a-petits-grains-roses
it-provincia-di-pavia: muscat-a-petits-grains-roses
it-quistello: muscat-a-petits-grains-roses
it-sabbioneta: muscat-a-petits-grains-roses
it-sebino: muscat-a-petits-grains-roses
it-terre-lariane: muscat-a-petits-grains-roses
it-trevenezie: muscat-a-petits-grains-roses
it-vallagarina: muscat-a-petits-grains-roses
it-vigneti-delle-dolomiti: muscat-a-petits-grains-roses
pt-biscoitos: malvasia-22968
pt-pico: malvasia-22968
""".strip().split('\n'))}
PREMIERS = ['fr-blagny-premier-cru-' + x for x in ('hameau-de-blagny', 'la-garenne-ou-sur-la-garenne', 'la-jeunellotte',
            'la-piece-sous-le-bois', 'sous-blagny', 'sous-le-dos-d-ane', 'sous-le-puits')]
ADD = {'it-bardolino': ('molinara', 'Molinara'), 'hu-eger': ('karat', 'Karát'), 'fr-blagny': ('cesar', 'César')}
OWN = ['fr-languedoc-cabrieres', 'fr-languedoc-saint-saturnin', 'fr-cotes-de-provence-sainte-victoire', 'hu-nagy-somlo', 'es-sierra-norte-de-sevilla', 'es-serra-de-tramuntana-costa-nord', 'bg-dunavska-ravnina', 'bg-trakiyska-nizina', 'it-ortona', 'be-cotes-de-sambre-et-meuse', 'it-puglia', 'it-umbria', 'it-valle-d-itria', 'it-veneto-orientale']   # corrected in their own steps
SKIN = {'blanc': 'white', 'noir': 'black', 'rouge': 'black', 'rose': 'grey/pink', 'gris': 'grey/pink'}   # as in build_web.py


def areas():
    for rid, (gid, name) in ADD.items():
        def add(d):
            g = d['grapes']
            g['permitted'] = sorted({*g['permitted'], gid})
            g['spec_names'][gid] = name
            if rid == 'fr-blagny':   # the roles shown are read from the 2011 text; Cesar came with the 2026 one
                g['roles_not_in_version'] = [gid]
                g['sources'] = [s for s in g['sources'] if s['url'] not in (CDC_BLG['url'], EURL_BLG_AM01['url'])] + [CDC_BLG, EURL_BLG_AM01]
        edit(rid, add)
    SYNC_OFFICIAL = (
        'hu-nagy-somlo', 'es-sierra-norte-de-sevilla', 'es-serra-de-tramuntana-costa-nord', 'bg-dunavska-ravnina', 'bg-trakiyska-nizina', 'it-ortona', 'be-cotes-de-sambre-et-meuse', 'it-puglia', 'it-umbria', 'it-valle-d-itria', 'it-veneto-orientale',
    )
    def sync_official(d):
        g = d['grapes']
        g['permitted'] = sorted({*g['permitted'], *g.get('principal', []), *(g.get('spec_names') or {}).keys()})
        if 'trebbiano-toscano' in g['permitted'] and 'trebbiano-toscano' not in (g.get('spec_names') or {}):
            g.setdefault('spec_names', {})['trebbiano-toscano'] = 'Trebbiano Toscano'
        if (g.get('spec_names') or {}).get('siegerrebe') == 'Sieger':
            g['spec_names']['siegerrebe'] = 'Siegerrebe'
    for rid in SYNC_OFFICIAL:
        edit(rid, sync_official)
    sp = ROOT / 'data/somm/be-cotes-de-sambre-et-meuse.json'
    if sp.exists():
        sd = json.loads(sp.read_text())
        changed_somm = False
        for sh in sd.get('shares') or []:
            for gr in sh.get('grapes') or []:
                if gr.get('name') == 'sieger':
                    gr['name'] = 'Siegerrebe'
                    changed_somm = True
        if changed_somm:
            sp.write_text(json.dumps(sd, ensure_ascii=False, separators=(',', ':')))


def links():
    web, fam, fac = load('data/web/grapes.json'), load('data/web/families.json'), load('data/web/facets.json')
    s, gi = load('data/web/search.json'), load('data/grapes/index.json')
    find, idx = {e['id']: e for e in s if e['k'] == 'grape'}, {e['id']: e for e in gi}
    touched = [*GONE, *ADD, *PREMIERS, *OWN]
    allowed = {r: set(load(f'data/regions/{r}.json')['grapes']['permitted']) for r in touched}
    bad = [(r, g) for r, gs in GONE.items() for g in gs if g in allowed[r]]
    assert not bad, f'the area page allows these, so the links stay: {bad}'
    out, new = {}, {}
    for r, gs in GONE.items():
        for g in gs:
            out.setdefault(g, set()).add(r)
    for r in (*ADD, *PREMIERS, *OWN):
        for g in ([ADD[r][0]] if r in ADD else ['cesar'] if r in PREMIERS else allowed[r]):
            new.setdefault(g, set()).add(r)
    for gid in sorted({*out, *new}):
        p = ROOT / f'data/grapes/{gid}.json'
        raw = p.read_text('utf8')
        g = json.loads(raw)
        want = sorted(({*g['regions']} - out.get(gid, set())) | new.get(gid, set()))
        if want != g['regions']:
            g['regions'] = want
            p.write_text(json.dumps(g, ensure_ascii=False, indent=1) + ('\n' if raw.endswith('\n') else ''), 'utf8')
        web[gid][2] = idx[gid]['n_regions'] = len(want)
        if 'w' in find[gid]:
            find[gid]['w'] = len(want)
        for f in fam['families']:
            for m in f['members']:
                if m['id'] == gid:
                    m['regions'] = want
    for r in touched:
        fac[r].update(g=sorted(allowed[r]), sk=sorted({SKIN[web[g][1]] for g in allowed[r] if web[g][1] in SKIN}))
    p = ROOT / 'data/grapes/index.json'
    end = '\n' if p.read_text('utf8').endswith('\n') else ''
    p.write_text(json.dumps(gi, ensure_ascii=False, separators=(',', ':')) + end, 'utf8')
    for name, o in (('grapes', web), ('families', fam), ('facets', fac), ('search', s)):
        (ROOT / f'data/web/{name}.json').write_text(json.dumps(o, ensure_ascii=False, separators=(',', ':')), 'utf8')
    return sum(map(len, out.values())), sum(map(len, new.values()))


if __name__ == '__main__':
    areas()
    print('links taken off: %d, links the area pages need: %d' % links())
