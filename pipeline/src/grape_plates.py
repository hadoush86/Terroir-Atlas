"""Shape traits behind the botanical plates of the grape pages (painted by paint_plates.py, put into words by app/plate.js).

Every trait is typed in by hand from the page named beside it (read on the date in D), never copied from a picture.
Where the source is a photo in an official collection, only what it plainly shows is typed in (outline, wings, teeth).
Scales follow the OIV descriptors, 1 to 9 (3 small, 5 medium, 7 large). A trait nobody describes is left out: the
plate then shows a typical value and its caption says so. A grape gets a plate on its page only once it is listed here AND
painted (app/img/plates/<id>.webp); the others wait. After a change of traits, paint that grape again and run this once more.
Output: data/web/grape_plates/<first letter>.json. Check: node tests/plates_gate.mjs
Usage: python3 pipeline/src/grape_plates.py [--all <file>]   (--all: also write every listed grape, painted or not, to one file for the painter)
"""
import json, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "data/web/grape_plates"
# What the photos of this federal research collection show, looked at only: nothing is copied or traced.
VIVC = lambda n: ('Julius Kühn-Institut, photos in the Vitis International Variety Catalogue', f'https://vivc.de/index.php?r=passport%2Fview&id={n}')
D='2026-12-24'
PG=lambda n:(f'Plantgrape, the French grapevine catalogue (IFV, INRAE, Institut Agro)',f'https://plantgrape.plantnet-project.org/en/cepage/{n}')
IT=lambda c:('Italian national register of vine varieties (Ministry of Agriculture)',f'http://catalogoviti.politicheagricole.it/scheda.php?codice={c}')
G={
'verdejo-blanco':(dict(leaf=3,blade='round',lobes=5,teeth=3,bunch=5,dense=7,berry=5,shape='oval',sinus='open'),[('leaf bunch berry',*PG('Verdejo'))]),
'parellada':(dict(leaf=7,blade='round',lobes=5,cut=2,teeth=3,bunch=8,wings=1,berry=5,shape='round'),[('leaf bunch berry',*PG('Parellada'))]),
'chambourcin':(dict(blade='round',lobes=3,sinus='open',teeth=7,bunch=6,berry=5,shape='round',form='conical',wings=1.5,dense=5),[('leaf bunch berry',*PG('Chambourcin')),('bunch',*VIVC(2436))]),
'godello':(dict(leaf=6,blade='pentagonal',lobes=5,cut=3,sinus='open',teeth=5,bunch=4,form='conical',wings=1.5,dense=7,berry=3,shape='short oval'),[('leaf bunch berry','Spanish Ministry of Agriculture, variety sheet','https://servicio.mapa.gob.es/ministerio/pags/exposiciones/vid/www/imagenes/pdf/GODELLO.pdf'),('bunch','Madrid Region, El Encín vine collection','https://www.comunidad.madrid/info/coleccion-vid/esp080-bgvcam1666')]),
'vidiano':(dict(leaf=5,blade='pentagonal',lobes=5,cut=4,bunch=6,form='cylindrical',dense=6,berry=4,shape='oval'),[('leaf bunch berry','Agricultural University of Athens, thesis (Daskalaki)','http://dspace.aua.gr/xmlui/bitstream/handle/10329/8224/Daskalaki%20E.pdf?sequence=3')]),
'cayuga-white':(dict(bunch=6,form='cylindrical',dense=5,berry=6,shape='short oval',blade='round',lobes=5,cut=4,sinus='closed',teeth=5,wings=1),[('bunch berry','Cornell University, New York State Agricultural Experiment Station bulletin','https://blogs.cornell.edu/grapes/files/2024/09/cayuga_white.pdf'),('leaf bunch',*VIVC(2359))]),
'blanc-du-bois':(dict(leaf=3,blade='pentagonal',dense=5,berry=5,shape='round',wings=2),[('leaf bunch berry','University of Florida IFAS, Circular S-340 (1987)','https://vintagetexas.com/wp-content/uploads/2019/08/Blanc-Du-Bois-circularS-340-1987.pdf'),('bunch',*VIVC(14458))]),
'arneis':(dict(blade='wedge',lobes=5,cut=5,sinus='closed',form='conical',wings=1.5,shape='round'),[('leaf bunch berry','National Research Council of Italy (CNR), Grinzane Cavour vine collection','https://vitisgrinzane.ipsp.cnr.it/node/9322')]),
'chinuri':(dict(leaf=5,blade='round',bunch=5,form='cylindrical',dense=4,berry=5,shape='round',lobes=3,cut=1,sinus='closed',teeth=5,wings=1),[('leaf bunch berry','National Parliamentary Library of Georgia, from Georgian Ampelography','https://www.nplg.gov.ge/wikidict/index.php/Chinuri'),('leaf bunch',*VIVC(2576))]),
'malvasia-istriana':(dict(leaf=6,blade='pentagonal',lobes=3,cut=2,sinus='open',teeth=7,bunch=5,form='cylindrical',wings=1,dense=4,berry=5,shape='round'),[('leaf bunch berry',*IT('138'))]),
'l-acadie-blanc':(dict(dense=3,blade='round',lobes=3,cut=1,sinus='open',teeth=4,form='conical',wings=1.5,shape='round'),[('bunch','Perennia, Nova Scotia Grape Production Guide (2022)','https://www.perennia.ca/wp-content/uploads/2022/05/Grape-Production-Guide-2022-MAY-web.pdf'),('leaf bunch berry',*VIVC(17638))]),
'longyan':(dict(leaf=7,lobes=5,cut=3,bunch=8,form='conical',wings=1.5,dense=7,berry=7,shape='short oval'),[('leaf bunch berry','Science China, China Association for Science and Technology','https://www.kepuchina.cn/xc/201712/t20171218_307515.shtml')]),
'beichun':(dict(bunch=5,form='conical',dense=7,berry=3,shape='round',blade='pentagonal',lobes=3,cut=2,sinus='open',teeth=5),[('bunch berry','Science China, China Association for Science and Technology','https://cloud.kepuchina.cn/newSearch/imgText?id=6974134804312227840'),('leaf',*VIVC(1086))]),
'susumaniello':(dict(leaf=5,blade='pentagonal',lobes=5,bunch=5,form='conical',wings=1,dense=7,berry=5,shape='round'),[('leaf bunch berry',*IT('229')),('bunch','Italian Academy of Vine and Wine, De Palma','https://www.aivv.it/download/atti/r029_1003_2038_depalma.pdf')]),
'criolla-grande-sanjuanina':(dict(blade='round',lobes=5,cut=5,bunch=7,dense=3,shape='round',sinus='open',teeth=4,form='conical',wings=2),[('leaf bunch berry','National Institute of Viticulture (INV), Argentina, 2019','https://www.argentina.gob.ar/sites/default/files/criolla_grande.pdf'),('leaf bunch',*VIVC(3241))]),
'moscatel-rosado':(dict(bunch=7,dense=7,shape='round',form='conical',blade='pentagonal',lobes=5,cut=4,sinus='open',teeth=6),[('bunch berry','National Institute of Viticulture (INV), Argentina','https://www.argentina.gob.ar/noticias/moscatel-rosado-en-argentina-ampelografia-superficie-produccion-y-usos'),('leaf bunch',*VIVC(8040))]),
'ancellotta':(dict(leaf=5,lobes=5,cut=7,sinus='wide',teeth=7,bunch=5,form='conical',wings=1,dense=3,berry=3,shape='round'),[('leaf bunch berry',*IT('012'))]),
'regner':(dict(leaf=5,lobes=5,sinus='overlapping',bunch=5,dense=8,berry=4,shape='round',cut=6,teeth=6,form='cylindrical'),[('leaf bunch berry','German Federal Plant Variety Office (Bundessortenamt), vine list 2024','https://www.bundessortenamt.de/bsa/media/Files/BSL/bsl_rebe_2024.pdf'),('leaf bunch',*VIVC(10000))]),
'muscat-bailey-a':(dict(berry=7,shape='round',form='conical',wings=1,dense=5,blade='pentagonal',lobes=3,cut=1,sinus='open',teeth=5),[('berry','American Journal of Enology and Viticulture, volume 76 (2025)','https://www.ajevonline.org/content/76/1/0760011'),('leaf bunch berry',*VIVC(8189))]),
'frappato-di-vittoria':(dict(bunch=5,form='cylindrical',wings=1.5,dense=8,berry=4,shape='short oval'),[('bunch berry','Sicilian Regional Department of Agriculture, Marsala unit, variety sheet','https://progettoinnovazione.wordpress.com/wp-content/uploads/2015/05/frappato.pdf')]),
'cereza':(dict(blade='pentagonal',lobes=3,cut=2,sinus='open',teeth=5,bunch=7,form='conical',wings=1,dense=4,berry=5,shape='round'),[('leaf bunch berry',*VIVC(2390))]),
}
# Berry colour used on the plate where a national wine body and VIVC disagree (the page shows both).
INV=('National Institute of Viticulture (INV), Argentina, vineyard yearbook 2016','https://argentina.gob.ar/sites/default/files/anuario_superficie_2016_compaginado.pdf')
VDB='Italian Vitis Database (National Research Council of Italy and partner universities)'
SKIN={'mayolet':('noir',VDB,'https://vitisdb.it/varieties/ampelography/1014'),'cereza':('rose',*INV),'criolla-grande-sanjuanina':('rose',*INV)}


# Larger groups read from one structured official source: {grape: {"t": traits, "s": sources}} per file.
for f in sorted((ROOT / "pipeline/raw/grape_plates").glob("*.json")):
    for gid, e in json.loads(f.read_text()).items():
        if gid in G and G[gid][0]:
            continue   # read by hand above
        G[gid] = (e["t"], [(" ".join(x["for"]), x["name"], x["url"]) for x in e["s"]])


def bucket(gid):
    return gid[0] if "a" <= gid[0] <= "z" else "_"   # same rule as grapeBucket() in app/panel.js


def size(gid):
    """Width and height of the painted picture, or None when the grape is not painted yet."""
    f = ROOT / f"app/img/plates/{gid}.webp"
    if not f.exists():
        return None
    b = f.read_bytes()
    assert b[12:16] == b"VP8X", f
    return [1 + int.from_bytes(b[24:27], "little"), 1 + int.from_bytes(b[27:30], "little")]


def main():
    files, every = {}, {}
    photos = {k for k in json.loads((ROOT / "data/web/grape_images.json").read_text())}   # a grape with a picture needs no painting
    for gid, (traits, sources) in sorted(G.items()):
        e = {"t": traits, "s": [{"for": f.split(), "name": n, "url": u, "checked": D} for f, n, u in sources]}
        if gid in SKIN:
            colour, name, url = SKIN[gid]
            e["skin"] = {"colour": colour, "name": name, "url": url, "checked": D}
        every[gid] = dict(e)
        if size(gid) and gid not in photos:
            files.setdefault(bucket(gid), {})[gid] = {"pic": size(gid), **e}
    OUT.mkdir(exist_ok=True)
    for old in OUT.glob("*.json"):
        if old.stem not in files:
            old.unlink()
    for b, d in files.items():
        (OUT / f"{b}.json").write_text("{\n" + ",\n".join(json.dumps(k) + ": " + json.dumps(v, ensure_ascii=False, separators=(",", ":")) for k, v in d.items()) + "\n}\n")
    if "--all" in sys.argv:
        Path(sys.argv[sys.argv.index("--all") + 1]).write_text(json.dumps(every))
    print(f"{sum(map(len, files.values()))} painted plates in {len(files)} files; {len(G)} grapes listed")


if __name__ == "__main__":
    main()
