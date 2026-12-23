#!/usr/bin/env python3
"""P7 for ta-v10-150 (23 Dec 2026). Safe to run again; without --write it only prints.
Island areas whose pin stood at the middle of a whole district or group of islands (Kos beside Rhodes, Epomeo beside Vesuvius)
now stand on their own island, or on the named place on it. Coordinates only from Wikipedia or GeoNames, named in the source.
The rough district outline on the map is unchanged and still labelled approximate; the box the map opens on follows the pin.
"""
import json, math, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]; WEB = ROOT / "data/web"; W = "--write" in sys.argv; DAY = "2026-12-23"
wp = lambda slug, title: (f"https://en.wikipedia.org/wiki/{slug}", title, "Wikipedia (CC BY-SA 4.0)")
gn = lambda gid, title: (f"https://www.geonames.org/{gid}", title, "GeoNames (CC BY 4.0)")
KAR = (38.0133, 24.4161, "Karystos, the town in the south of Evia the area is named after", gn(260935, "Kárystos"), 0)
# id: (lat, lon, what the point is, source, half width of the box in degrees or 0 = the area's photo square)
PINS = {
 "gr-kos": (36.850, 27.233, "the island of Kos", wp("Kos", "Kos"), (26.90, 36.65, 27.38, 36.93)),
 "gr-ikaria": (37.583, 26.167, "the island of Ikaria", wp("Ikaria", "Ikaria"), 0),
 "gr-thasos": (40.683, 24.650, "the island of Thasos", wp("Thasos", "Thasos"), 0),
 "it-salina": (38.56528, 14.83333, "the island of Salina", wp("Salina,_Sicily", "Salina, Sicily"), 0),
 "it-epomeo": (40.7148, 13.8959, "Serrara Fontana, the village on the slope of Mount Epomeo on Ischia", gn(3166657, "Serrara Fontana"), 0),
 "cy-pafos": (34.7768, 32.4245, "Pafos, the town the district is named after", gn(146214, "Paphos"), 0),
 "cy-lemesos": (34.6841, 33.0379, "Lemesos (Limassol), the town the district is named after", gn(146384, "Limassol"), 0),
 "cy-larnaka": (34.9221, 33.6279, "Larnaka, the town the district is named after", gn(146400, "Larnaca"), 0),
 "gr-karystos": KAR, "gr-retsina-karystou": KAR,
 "gr-retsina-gialtron": (38.8631, 22.9761, "Gialtra, the village in the north of Evia the wine is named after", gn(251357, "Giáltra"), 0),
 "gr-retsina-chalkidas-evvoias": (38.4635, 23.6028, "Chalkida, the town the wine is named after", gn(260133, "Chalkída"), 0),
 "gr-lilantio-pedio": (38.4259, 23.6719, "Vasiliko, a town on the Lelantine plain between Chalkida and Eretria", gn(252190, "Vasilikón"), 0),
 "gr-kissamos": (35.4946, 23.6537, "Kissamos, the town in the west of Crete the area is named after", gn(259718, "Kíssamos"), 0),
 "gr-thapsana": (37.067, 25.200, "the middle of Paros, where the area lies between Paroikia and Lefkes", wp("Paros", "Paros"), 0),
 "gr-mantzavinata": (38.1783, 20.4083, "Mantzavinata, the village on Kefalonia the area is named after", wp("Mantzavinata", "Mantzavinata"), 0),
 "gr-metaxaton": (38.117, 20.533, "Metaxata, the village on Kefalonia the area is named after", wp("Metaxata", "Metaxata"), 0),
 "gr-plagies-ainou": (38.13722, 20.67278, "Mount Ainos on Kefalonia, whose slopes the area is named after", wp("Mount_Ainos", "Mount Ainos"), 0),
 "gr-chalikouna": (39.44611, 19.90694, "the Korission lagoon on Corfu, beside Chalikounas", wp("Korission_Lagoon", "Korission Lagoon"), 0),
 "it-ogliastra": (39.8793, 9.5402, "Lanusei, a main town of Ogliastra", gn(2524454, "Lanusei"), 0),
 "it-romangia": (40.7995, 8.5757, "Sorso, one of the towns of the Romangia", gn(3166346, "Sorso"), .12),
 "it-nurra": (40.65156, 8.38021, "Olmedo, a town in the Nurra, between Sassari, Porto Torres and Alghero", gn(3172042, "Olmedo"), .2),
 "it-planargia": (40.2993, 8.4983, "Bosa, the main town of the Planargia", gn(3181706, "Bosa"), .12),
 "it-tharros": (39.87330, 8.43972, "the ancient town of Tharros, which the area is named after", wp("Tharros", "Tharros"), .15),
 "it-trexenta": (39.53341, 9.13168, "Senorbì, a main town of the Trexenta", gn(2523159, "Senorbì"), .15),
 "it-valli-di-porto-pino": (39.0062, 8.6424, "Sant'Anna Arresi, the municipality of Porto Pino", gn(2523298, "Sant'Anna Arresi"), .12),
 "it-marmilla": (39.67255, 8.88815, "Siddi, a village in the Marmilla", gn(2523114, "Siddi"), .15),
 "it-colli-del-limbara": (40.9007, 9.1046, "Tempio Pausania, the town at the foot of Mount Limbara", gn(3165828, "Tempio Pausania"), .2),
}
T = json.loads((ROOT / "tools/area_thumbs.json").read_text())


def save(p, d, compact=False):
    raw = p.read_text()
    s = json.dumps(d, ensure_ascii=False, separators=(",", ":")) if compact else json.dumps(d, ensure_ascii=False, indent=1)
    if W: p.write_text(s + ("\n" if raw.endswith("\n") else ""))


def box(i, lat, lon, h):
    if isinstance(h, tuple): return list(h)
    k = 1 / math.cos(math.radians(lat))
    if h: b = [lon - h * k, lat - h, lon + h * k, lat + h]
    else:
        (cx, cy), s = T[i]["xy"], T[i]["km"] / 2 / 110.9
        b = [min(cx - s * k, lon - .03), min(cy - s, lat - .03), max(cx + s * k, lon + .03), max(cy + s, lat + .03)]
    return [round(v, 5) for v in b]


regs = json.loads((WEB / "regions.json").read_text()); R = {r["id"]: r for r in regs}
lp = WEB / "borders/labels.json"; L = json.loads(lp.read_text()); F = {f["properties"]["id"]: f for f in L["features"]}
for i, (lat, lon, what, (url, title, pub), h) in PINS.items():
    p = ROOT / f"data/regions/{i}.json"; d = json.loads(p.read_text()); l = d["location"]; b = box(i, lat, lon, h)
    old = R[i]["xy"]; src = {"url": url, "title": title, "publisher": pub, "accessed": DAY, "tier": "secondary"}
    base = l["boundary_note"].split(" The pin stands on ")[0]
    l.update(centroid=[lon, lat], bbox=b, boundary_note=f"{base} The pin stands on {what}.",
             sources=[src] + [s for s in l["sources"] if s["url"] != url])
    R[i].update(xy=[lon, lat], bbox=b); F[i]["geometry"]["coordinates"] = [lon, lat]
    if W: save(p, d)
    print(i, old, "->", [lon, lat], round(math.hypot((old[0] - lon) * math.cos(math.radians(lat)), old[1] - lat) * 111.2), "km", b)
save(WEB / "regions.json", regs, True); save(lp, L, True); print(len(PINS), "pins")
