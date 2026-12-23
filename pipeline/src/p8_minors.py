#!/usr/bin/env python3
"""P8 for ta-v10-152 (23 Dec 2026). Safe to run again; without --write it only prints. Two small data fixes from the review:
1. Mainland Greek areas whose pin stood at the middle of a whole district (Agio Oros and Sithonia in the middle of Chalkidiki)
   now stand on the place they are named after, or on the place their official text names. Coordinates only from Wikipedia or
   GeoNames, named in the source. The rough outline on the map is unchanged and still labelled approximate.
2. Riesling and Riesling Italico (Welschriesling) are two grapes. Each page now lists the one, or both, that its rules name.
Then run: python3 tools/area_thumbs.py --only <the ids this prints>
"""
import json, math, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]; WEB = ROOT / "data/web"; W = "--write" in sys.argv; DAY = "2026-12-23"
wp = lambda slug, title: (f"https://en.wikipedia.org/wiki/{slug}", title, "Wikipedia (CC BY-SA 4.0)")
gn = lambda gid, title: (f"https://www.geonames.org/{gid}", title, "GeoNames (CC BY 4.0)")
town = lambda n, x="the town the area is named after": f"{n}, {x}"
KOR = (37.900, 23.8733); MAR = (37.883, 23.933); PAI = (37.950, 23.850); PAL = (38.000, 23.883); SPA = (37.967, 23.917)
# id: (lat, lon, what the point is, source, km across the photo or None = keep the photo's own framing)
PINS = {
 "metsovo": (39.77028, 21.18389, town("Metsovo"), wp("Metsovo", "Metsovo"), 24),
 "letrinoi": (37.667, 21.433, "Pyrgos, the town the official text identifies with ancient Letrinoi", wp("Pyrgos,_Elis", "Pyrgos, Elis"), 24),
 "siatista": (40.2583, 21.550, town("Siatista"), wp("Siatista", "Siatista"), 24),
 "velvento": (40.250, 22.067, town("Velventos"), wp("Velventos", "Velventos"), 24),
 "meteora": (39.71417, 21.63111, "Meteora, the rocks and monasteries the area is named after", wp("Meteora", "Meteora"), 24),
 "plagies-aigialeias": (38.25056, 22.08111, "Aigio, the main town of Aigialeia", wp("Aigio", "Aigio"), 30),
 "pylia": (36.91389, 21.69639, "Pylos, the main town of the old province of Pylia", wp("Pylos", "Pylos"), 30),
 "trifylia": (37.250, 21.667, "Kyparissia, the main town of Trifylia", wp("Kyparissia", "Kyparissia"), 30),
 "koilada-atalantis": (38.650, 23.000, "Atalanti, the town the valley is named after", wp("Atalanti", "Atalanti"), 24),
 "opountia-lokridas": (38.650, 23.000, "Atalanti, the town the official text places in ancient Opountian Locris", wp("Atalanti", "Atalanti"), 24),
 "martino": (38.567, 23.217, town("Martino", "the village the area is named after"), wp("Martino,_Phthiotis", "Martino, Phthiotis"), 20),
 "plagies-knimidas": (38.783, 22.783, "Kamena Vourla, the town below the Knimis mountains", wp("Kamena_Vourla", "Kamena Vourla"), 30),
 "tegea": (37.45533, 22.42050, "Tegea, the place the area is named after", wp("Tegea", "Tegea"), 24),
 "parnassos": (38.633, 22.583, "Amfikleia, one of the villages at the foot of Mount Parnassos that the official text names", wp("Amfikleia", "Amfikleia"), 30),
 "elassona": (39.883, 22.183, town("Elassona"), wp("Elassona", "Elassona"), 30),
 "krania": (39.92801, 22.56326, "Krania, the village on lower Mount Olympus, near Rapsani, that the area is named after", gn(258883, "Kraniá"), 20),
 "krannona": (39.517, 22.350, town("Krannonas", "the village the area is named after"), wp("Krannonas", "Krannonas"), 20),
 "tyrnavos": (39.733, 22.283, town("Tyrnavos"), wp("Tyrnavos", "Tyrnavos"), 24),
 "plagies-kithairona": (38.217, 23.317, "Erythres, the town below Mount Kithaironas that the official text names; it is just outside the rough outline drawn here", wp("Erythres", "Erythres"), 24),
 "klimenti": (37.96014, 22.56351, town("Klimenti", "the village the area is named after"), gn(259662, "Kliméndi"), 20),
 "plagies-paikou": (40.933, 22.450, "Goumenissa, the town on the slopes of Mount Paiko", wp("Goumenissa", "Goumenissa"), 30),
 "epanomi": (40.433, 22.933, town("Epanomi"), wp("Epanomi", "Epanomi"), 20),
 "nea-mesimvria": (40.75131, 22.77079, town("Nea Mesimvria"), wp("Nea_Mesimvria", "Nea Mesimvria"), 20),
 "plagies-vertiskou": (40.8367, 23.2050, "Ossa, the village where the official text places the vineyards", wp("Ossa,_Thessaloniki", "Ossa, Thessaloniki"), 24),
 "thiva": (38.32083, 23.31778, "Thiva (Thebes), the town the area is named after", wp("Thebes,_Greece", "Thebes, Greece"), 24),
 "retsina-thivon-voiotias": (38.32083, 23.31778, "Thiva (Thebes), the town the wine is named after", wp("Thebes,_Greece", "Thebes, Greece"), 24),
 "agio-oros": (40.15833, 24.32722, "Mount Athos (Agio Oros). The rough outline drawn here is Chalkidiki and stops short of the Athos peninsula", wp("Mount_Athos", "Mount Athos"), None),
 "sithonia": (40.100, 23.875, "Sithonia, the peninsula the area is named after", wp("Sithonia", "Sithonia"), None),
 "plagies-parnithas": (38.200, 23.833, "Afidnes, one of the places the official text names", wp("Afidnes", "Afidnes"), None),
 "anavyssos": (37.733, 23.950, town("Anavyssos"), wp("Anavyssos", "Anavyssos"), None),
 "geraneia": (38.021, 23.1352, "the Geraneia mountains, which the area is named after", wp("Geraneia", "Geraneia"), None),
 "retsina-koropiou": (*KOR, town("Koropi", "the town the wine is named after"), wp("Koropi", "Koropi"), None),
 "retsina-markopoulou-attikis": (*MAR, town("Markopoulo", "the town the wine is named after"), wp("Markopoulo_Mesogaias", "Markopoulo Mesogaias"), None),
 "markopoulo": (*MAR, town("Markopoulo"), wp("Markopoulo_Mesogaias", "Markopoulo Mesogaias"), 18),
 "retsina-megaron": (37.99639, 23.34444, town("Megara", "the town the wine is named after"), wp("Megara", "Megara"), None),
 "retsina-mesogeion-attikis": (*SPA, "Spata, the main town of the Mesogeia plain", wp("Spata", "Spata"), None),
 "retsina-paianias": (*PAI, town("Paiania", "the town the wine is named after"), wp("Paiania", "Paiania"), None),
 "retsina-pallinis": (*PAL, town("Pallini", "the town the wine is named after"), wp("Pallini", "Pallini"), None),
 "pallini": (*PAL, town("Pallini"), wp("Pallini", "Pallini"), 18),
 "retsina-pikermiou": (38.000, 23.933, town("Pikermi", "the town the wine is named after"), wp("Pikermi", "Pikermi"), None),
 "retsina-spaton": (*SPA, town("Spata", "the town the wine is named after"), wp("Spata", "Spata"), None),
 "spata": (*SPA, town("Spata"), wp("Spata", "Spata"), None),
 "ilion": (38.033, 23.700, "Ilion, the town on the edge of Athens the area is named after", wp("Ilion,_Greece", "Ilion, Greece"), 18),
 "plagies-pentelikou": (38.117, 23.867, "Stamata, a town on the north side of Mount Penteli", wp("Stamata", "Stamata"), 18),
 "ritsona": (38.41083, 23.52319, town("Ritsona", "the village the area is named after"), gn(254309, "Ritsóna"), 20),
 "pangaio": (40.917, 24.250, "Eleftheroupoli, the main town of the municipality of Pangaio", wp("Eleftheroupoli", "Eleftheroupoli"), None),
 "avdira": (40.933, 24.967, town("Avdira"), wp("Avdira", "Avdira"), 24),
 "ismaros": (40.900, 25.517, "Maroneia, the village on the slope of Mount Ismaros", wp("Maroneia", "Maroneia"), 24),
}
OTHER_TILE = {"plagies-kithairona": "gr-thiva", "ritsona": "gr-thiva"}      # a closer view than the page's own, wider photo
KEEP = {"pisatis": "the official text gives it the whole of Ileia", "korinthos": "a wide zone across Korinthia",
        "agora": "the official text speaks only of Drama and no reliable source says where the name belongs"}


def save(p, d, compact=False):
    raw = p.read_text()
    s = json.dumps(d, ensure_ascii=False, separators=(",", ":")) if compact else json.dumps(d, ensure_ascii=False, indent=1)
    if W: p.write_text(s + ("\n" if raw.endswith("\n") else ""))


tp = ROOT / "tools/area_thumbs.json"; T = json.loads(tp.read_text())
regs = json.loads((WEB / "regions.json").read_text()); R = {r["id"]: r for r in regs}
lp = WEB / "borders/labels.json"; L = json.loads(lp.read_text()); F = {f["properties"]["id"]: f for f in L["features"]}
far = []
for s, (lat, lon, what, (url, title, pub), km) in PINS.items():
    i = "gr-" + s; p = ROOT / f"data/regions/{i}.json"; d = json.loads(p.read_text()); l = d["location"]; k = 1 / math.cos(math.radians(lat))
    if km: T[i] = {"km": float(km), "xy": [lon, lat], **({"tile": OTHER_TILE[s]} if s in OTHER_TILE else {})}
    (cx, cy), h = T[i]["xy"], T[i]["km"] / 2 / 110.9
    b = [round(v, 5) for v in (min(cx - h * k, lon - .03), min(cy - h, lat - .03), max(cx + h * k, lon + .03), max(cy + h, lat + .03))]
    old = R[i]["xy"]; base = l["boundary_note"].split(" The pin stands on ")[0]
    l.update(centroid=[lon, lat], bbox=b, boundary_note=f"{base} The pin stands on {what}.",
             sources=[{"url": url, "title": title, "publisher": pub, "accessed": DAY, "tier": "secondary"}] + [x for x in l["sources"] if x["url"] != url])
    R[i].update(xy=[lon, lat], bbox=b); F[i]["geometry"]["coordinates"] = [lon, lat]; save(p, d)
    far.append((round(math.hypot((old[0] - lon) / k, old[1] - lat) * 111.2), s))
save(WEB / "regions.json", regs, True); save(lp, L, True)
if W: tp.write_text("{\n" + ",\n".join(f"{json.dumps(a)}: {json.dumps(T[a], separators=(',', ':'))}" for a in sorted(T)) + "\n}\n")
print(len(PINS), "pins; km moved", sorted(far, reverse=True)[:60]); print("left", KEEP)
print("photos", ",".join("gr-" + s for s in PINS if PINS[s][4]))

# 2. Riesling (riesling-weiss) and Riesling Italico (welschriesling). r: what the rules name, in the permitted list; m: change to the main list.
RW, WR = "riesling-weiss", "welschriesling"; RI = {WR: "Riesling Italico"}
FIX = {
 "it-colli-martani": ([RW], {RW: "Riesling"}, None), "it-abruzzo": ([RW], {RW: "Riesling"}, "swap"), "it-vernaccia-di-san-gimignano": ([RW], {RW: "Riesling"}, None),
 "it-merlara": ([RW, WR], {RW: "Riesling", **RI}, None), "it-alto-adige": ([RW, WR], {RW: "Riesling", **RI}, "drop"), "it-oltrepo-pavese": ([RW, WR], {RW: "Riesling", **RI}, "drop"),
 "it-friuli-colli-orientali": ([RW], {RW: "Riesling Renano"}, None), "it-colli-di-conegliano": ([RW], {RW: "Riesling Renano"}, None),
 # the three grapes chosen for these pages had Riesling Italico added behind them by a list-matching script
 "it-collio-goriziano": ([RW, WR], {RW: "Riesling Renano", **RI}, "drop"), "it-trentino": ([RW, WR], {RW: "Riesling Renano", **RI}, "drop"),
 "it-colli-tortonesi": ([RW, WR], {RW: "Riesling Renano", **RI}, "add"),
}
fp = WEB / "facets.json"; fj = json.loads(fp.read_text()); gp = WEB / "grapes.json"; gj = json.loads(gp.read_text())
G = {g: json.loads((ROOT / f"data/grapes/{g}.json").read_text()) for g in (RW, WR)}; was = {g: len(G[g]["regions"]) for g in G}
for i, (rules, names, main) in FIX.items():
    p = ROOT / f"data/regions/{i}.json"; d = json.loads(p.read_text()); g = d["grapes"]; n0, m0 = len(g["permitted"]), len(g.get("principal") or [])
    had = [x for x in g["permitted"] if x in (RW, WR)]
    g["permitted"] = sorted([x for x in g["permitted"] if x not in (RW, WR)] + rules)
    sn = {k: v for k, v in g.get("spec_names", {}).items() if k not in (RW, WR)}; sn.update(names); g["spec_names"] = sn
    pr = g.get("principal")
    if main == "swap" and WR in pr: pr[pr.index(WR)] = RW
    if main == "drop" and WR in pr: pr.remove(WR)
    if main == "add" and RW not in pr:
        pr.append(RW); left = [x for x in g["principal_unresolved"] if x != "Riesling Renano"]; g["principal_unresolved"] = left
        g["note"] = g["note"].replace(" 2 names in that list could not be matched to a variety in the atlas: Bonarda, Riesling Renano.", " 1 name in that list could not be matched to a variety in the atlas: Bonarda.")
        for it in (d.get("gaps") or {}).get("items") or []:
            if "Riesling Renano" in (it.get("names") or []): it["names"].remove("Riesling Renano")
    for x in (RW, WR):
        rs = G[x]["regions"]; on = x in g["permitted"] or x in (pr or [])
        if on and i not in rs: rs.append(i); rs.sort()
        if not on and i in rs: rs.remove(i)
    fj[i]["g"] = g["permitted"]; save(p, d)
    print(f"{i}: allowed {n0} -> {len(g['permitted'])} {had} -> {[x for x in g['permitted'] if x in (RW, WR)]}; main {m0} -> {len(pr or [])}")
for x in G: gj[x][2] = len(G[x]["regions"]); save(ROOT / f"data/grapes/{x}.json", G[x]); print(x, "pages", was[x], "->", gj[x][2])
save(fp, fj, True); save(gp, gj, True)
