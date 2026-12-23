#!/usr/bin/env python3
"""P3 pins (23 Dec 2026): a position for areas that had none, and four wrong pins corrected.

Every point is either (a) the published coordinates of a named place, or (b) the mean of points already in
the atlas for the areas the name covers. Nothing is guessed: areas with neither stay without a pin (NOPIN).
Rerunnable; writes data/regions/<id>.json and data/web/regions.json. Without --write it only checks.
"""
import json, math, sys
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parents[2]
REG, WEB = ROOT / "data/regions", ROOT / "data/web/regions.json"
ACC = "2026-12-23"
T, V, R = 0.06, 0.12, 0.25  # half sizes: town or ward, valley or hills, large region

# id: (lat, lon, place, source, half size, extra note). Source: Wikipedia page title, or a GeoNames id.
S = {
 "al-kolonje": (40.3, 20.633, "Kolonjë municipality", "Kolonjë", V, ""),
 "ar-alto-valle-de-rio-negro": (-39.033, -67.583, "General Roca, a town in the valley", "General Roca, Río Negro", V, ""),
 "ar-tafi": (-26.85278, -65.70833, "Tafí del Valle", "Tafí del Valle", T, ""),
 "ar-valle-del-tulum": (-31.53417, -68.52611, "San Juan city, in the Tulum valley", "San Juan, Argentina", V, ""),
 "ar-valles-del-famatina": (-29.167, -67.5, "Chilecito, the main town of the Famatina valleys", "Chilecito", V, ""),
 "ar-valles-templados": (-24.183, -65.3, "San Salvador de Jujuy", "San Salvador de Jujuy", V, ""),
 "at-rosalia": (47.73806, 16.39694, "Mattersburg", "Mattersburg", V, "The area covers the Mattersburg district."),
 "at-ruster-ausbruch": (47.8, 16.66667, "Rust", "Rust, Burgenland", T, ""),
 "au-broke-fordwich": (-32.74833, 151.10111, "Broke", "Broke, New South Wales", T, ""),
 "au-nagambie-lakes": (-36.77028, 145.155, "Nagambie", "Nagambie", T, ""),
 "au-new-england-australia": (-30.5, 151.65, "Armidale, in the New England region", "Armidale", R, ""),
 "au-perth-hills": (-31.897, 116.171, "Mundaring, in the Perth Hills", "Mundaring, Western Australia", V, ""),
 "au-piccadilly-valley": (-34.97778, 138.73028, "Piccadilly", 2063438, T, ""),
 "au-shoalhaven-coast": (-34.77528, 150.69389, "Berry, in the Shoalhaven", "Berry, New South Wales", V, ""),
 "au-southern-fleurieu": (-35.55, 138.61667, "Victor Harbor", "Victor Harbor, South Australia", V, ""),
 "au-upper-goulburn": (-37.19167, 145.70972, "Alexandra, on the upper Goulburn", "Alexandra, Victoria", V, ""),
 "au-upper-hunter-valley": (-32.383, 150.683, "Denman, in the Upper Hunter", "Denman, New South Wales", V, ""),
 "au-the-peninsulas": (-34.73222, 135.85861, "Port Lincoln, on the Eyre Peninsula", "Port Lincoln", R, ""),
 "au-western-plains": (-32.25694, 148.60111, "Dubbo", "Dubbo", R, ""),
 "au-west-australian-south-east-coastal": (-33.86111, 121.89194, "Esperance", "Esperance, Western Australia", R, ""),
 "ca-similkameen-valley": (49.2025, -119.82944, "Keremeos, in the Similkameen valley", "Keremeos", V, ""),
 "de-grossraschener-see": (51.58306, 14.0, "Großräschen", "Großräschen", T, ""),
 "de-mittlere-havel": (52.383, 12.933, "Werder (Havel)", "Werder (Havel)", V, ""),
 "es-tharsys": (39.48611, -1.10167, "Requena", "Requena, Spain", T, ""),
 "es-bolandin": (41.97444, -1.64056, "Ablitas", 3131037, T, "The Spanish specification places the vineyards in Ablitas."),
 "es-urbezo": (41.33722, -1.22444, "Cariñena", 3126278, T, "The Spanish specification places the vineyards in Cariñena."),
 "es-rio-negro": (40.94833, -3.0875, "Cogolludo", "Cogolludo", T, "The Spanish specification places the vineyards in Cogolludo and two neighbouring municipalities."),
 "es-ribeiras-do-morrazo": (42.43272, -8.64128, "the area itself", "Ribeiras do Morrazo", V, ""),
 "es-terras-do-navia": (43.133, -6.9, "Negueira de Muñiz", "Negueira de Muñiz", V, "The Spanish specification names this municipality."),
 "es-norte-de-almeria": (37.65, -2.067, "Vélez-Rubio, one of the four municipalities covered", "Vélez-Rubio", V, ""),
 "nl-de-voerendaalse-bergen": (50.883, 5.933, "Voerendaal", "Voerendaal", T, ""),
 "nl-rivierenland": (51.883, 5.433, "Tiel, between the Waal and the Linge", "Tiel", R, ""),
 "gb-the-crouch-valley": ("TQ948959", None, "Burnham-on-Crouch", "Burnham-on-Crouch", V, "Converted from the Ordnance Survey grid reference."),
 "pl-dolina-dolnej-odry": (53.25306, 14.4875, "Gryfino, on the lower Oder", "Gryfino", V, ""),
 "ua-chabag": (46.12667, 30.38556, "Shabo", 694392, T, ""),
 "ua-novyj-svit-novy-svet": (44.82917, 34.91278, "Novyi Svit", "Novyi Svit", T, ""),
 "it-casauria": (42.217, 13.917, "Tocco da Casauria", "Tocco da Casauria", V, ""),
 "it-bergamasca": (45.695, 9.67, "Bergamo", "Bergamo", R, "The area is in the province of Bergamo."),
 "fr-duche-d-uzes": (44.013, 4.4205, "Uzès", "Uzès", V, ""),
 "fr-coteaux-des-baronnies": (44.2764, 5.2753, "Buis-les-Baronnies", "Buis-les-Baronnies", V, ""),
 "hu-nivegy-volgy": (46.92775, 17.66897, "Balatoncsicsó", "Balatoncsicsó", T, "One of the seven municipalities the single document lists."),
 "hu-mura": (46.43365, 16.72248, "Letenye", "Letenye", V, "One of the eight municipalities the Hungarian specification lists."),
 "sk-racanska-frankovka": (48.2131, 17.1506, "Rača, a district of Bratislava", 3057932, T, ""),
 # Serbia
 "rs-knjazhevachki-knjazevac": (43.5675, 22.2575, "Knjaževac", "Knjaževac", T, ""),
 "rs-oplenachki": (44.24722, 20.68333, "Oplenac hill, Topola", "Oplenac", T, ""),
 "rs-deliblatska-peshchara-deliblato-sands": (44.88361, 21.0925, "the Deliblato Sands", "Deliblatska Peščara", V, ""),
 "rs-potserski-cer": (44.60306, 19.49417, "Cer mountain", "Cer (mountain)", V, ""),
 "rs-rachansko-raca": (44.233, 20.983, "Rača", "Rača, Serbia", T, ""),
 "rs-jovachko-jovac": (43.9019, 21.3175, "Jovac, near Jagodina", "Jovac", T, ""),
 "rs-mikhajlovachko": (44.36528, 22.50028, "Mihajlovac, near Negotin", "Mihajlovac (Negotin)", T, ""),
 "rs-rajachko-rajac": (44.08861, 22.55889, "Rajac, near Negotin", "Rajac (Negotin)", T, ""),
 "rs-zhitkovachko-zitkoac": (43.517, 21.683, "Žitkovac", "Žitkovac", T, ""),
 "rs-resavsko-resava": (44.23556, 21.19639, "Svilajnac, in the Resava area", "Svilajnac", V, ""),
 "rs-vrtogoshko-vrtogos": (42.48944, 21.82111, "Donji Vrtogoš", 791153, T, ""),
 "rs-dzhervinsko": (43.57556, 22.23306, "Džervin, near Knjaževac", 853137, T, ""),
 "rs-kutinsko-kutin": (43.27917, 21.98972, "Prva Kutina, near Niš", 786664, T, ""),
 "rs-severnobanatski": (45.833, 20.45, "Kikinda, in northern Banat", "Kikinda", R, ""),
 "rs-banatsko-potisko-banat-tisa": (45.6, 20.117, "Novi Bečej, on the Banat bank of the Tisa", "Novi Bečej", V, ""),
 "rs-podgorsko-podgorina": (44.267, 19.883, "Valjevo, the main town of the wider wine area", "Valjevo", V, "The sources read name no village for this district."),
 "rs-timochki": (43.917, 22.3, "Zaječar, on the Timok", "Zaječar", R, ""),
 # South Africa
 "za-citrusdal-valley": (-32.58944, 19.01472, "Citrusdal", "Citrusdal", V, ""),
 "za-nieuwoudtville": (-31.37667, 19.1125, "Nieuwoudtville", "Nieuwoudtville", T, ""),
 "za-sutherland-karoo": (-32.39361, 20.66139, "Sutherland", "Sutherland, Northern Cape", V, ""),
 "za-buffeljags": (-34.04611, 20.52694, "Buffeljagsrivier", 1015228, T, ""),
 "za-devon-valley": (-33.89417, 18.80944, "the Devon Valley hotel, in the valley", 6465157, T, ""),
 "za-goudini": (-33.66778, 19.26111, "Goudini Spa", 3367548, T, ""),
 "za-goudmyn": (-33.88167, 20.01139, "Goudmyn farm", 1000686, T, ""),
 "za-goukou-river-valley": (-34.36667, 21.41667, "the Goukou river", 993250, V, ""),
 "za-lower-duivenhoks-river": (-34.36528, 21.00056, "the Duiwenhoks river", 1007502, T, ""),
 "za-klaasvoogds": (-33.83694, 19.9675, "the Klaas Voogds river", 3365931, T, ""),
 "za-vinkrivier-vink-river": (-33.82917, 19.80194, "the Vink river", 3359950, T, ""),
 "za-hoopsrivier-hoops-river": (-33.817, 19.85, "the Hoops river", 3366699, T, ""),
 "za-goree": (-33.83, 19.76944, "De Goree farm", 3368889, T, ""),
 "za-boesmansrivier-boesmans-river": (-34.03583, 19.965, "Boesmansrivier farm, Langeberg municipality", 3369765, T, ""),
 "za-jonkershoek-valley": (-33.96389, 18.93111, "Jonkershoek", 3366448, T, ""),
 "za-simonsberg-stellenbosch": (-33.88556, 18.92889, "Simonsberg mountain", 3361622, T, "The ward lies on the Stellenbosch side of the mountain."),
 "za-simonsberg-paarl": (-33.88556, 18.92889, "Simonsberg mountain", 3361622, T, "The ward lies on the Paarl side of the mountain."),
 "za-paardeberg-south": (-33.60111, 18.8125, "Perdeberg (Paardeberg) mountain", 3362943, T, "The ward lies on the south of the mountain."),
 "za-voor-paardeberg": (-33.62833, 18.83778, "Staart van Paardeberg farm", 3361096, T, ""),
 "za-piket-bo-berg": (-32.7, 18.55, "the Piketberg", 3362872, V, ""),
 "za-kweekvallei": (-33.22528, 22.03, "Prince Albert town", "Prince Albert, South Africa", V, "The ward's official description places it around the town."),
 "za-swartberg": (-33.35222, 22.04611, "the Swartberg Pass", "Swartberg Pass", V, ""),
 "za-st-helena-bay": (-32.75833, 18.02778, "St Helena Bay", "St Helena Bay", T, ""),
 "za-leipoldtville-sandveld": (-32.222, 18.481, "Leipoldtville", "Leipoldtville", V, ""),
 "za-hex-river-valley": (-33.483, 19.683, "De Doorns, in the Hex River valley", "De Doorns", V, ""),
 "za-cape-point": (-34.35722, 18.4975, "Cape Point", "Cape Point", T, ""),
 "za-cango-valley": (-33.39278, 22.21472, "the Cango Caves", "Cango Caves", T, ""),
 "za-tradouw": (-33.97561, 20.70183, "the Tradouw Pass", "Tradouw Pass", T, ""),
 "za-riebeekberg": (-33.38534, 18.89851, "Riebeek-Kasteel", "Riebeek-Kasteel", T, ""),
 "za-theewater": (-33.99083, 19.28944, "Villiersdorp, by the Theewaterskloof dam", "Villiersdorp", V, ""),
 "za-klein-river": (-34.44167, 19.45556, "Stanford, on the Klein River", "Stanford, South Africa", T, ""),
 "za-stanford-foothills": (-34.44167, 19.45556, "Stanford", "Stanford, South Africa", T, ""),
 "za-tygerberg": (-33.85444, 18.58417, "the Tygerberg hills", "Tygerberg", V, ""),
 "za-lutzville-valley": (-31.55, 18.35, "Lutzville", "Lutzville", V, ""),
 "za-nuveld-karoo": (-32.35, 22.583, "Beaufort West, below the Nuweveld mountains", "Beaufort West", R, ""),
 "za-upper-langkloof": (-33.833, 22.45, "Herold, at the western end of the Langkloof", "Herold, Western Cape", V, ""),
 "za-rietrivier-fs": (-29.12833, 24.775, "Jacobsdal, on the Riet River", "Jacobsdal", V, ""),
 "za-koo-plateau": (-33.69111, 19.92003, "Burgers Pass, at the edge of the Koo", "Burgers Pass", V, ""),
 "za-langeberg-garcia": (-34.09694, 21.26222, "Riversdale, below Garcia Pass", "Riversdale, South Africa", V, ""),
 "za-central-drakensberg": (-28.733, 29.367, "Bergville", "Bergville", R, ""),
 "za-groenekloof": (-33.517, 18.467, "Mamre, first called Groene Kloof", "Mamre, Western Cape", V, ""),
 "za-upper-hemel-en-aarde-valley": (-34.35167, 19.26472, "Hemel en Aarde farm, up the valley from Hermanus", 3366895, T, ""),
}
# id: (areas whose positions are averaged, half size)
M = {
 "au-big-rivers": ("au-murray-darling au-perricoota au-riverina au-swan-hill", R),
 "au-central-ranges": ("au-cowra au-mudgee au-orange", R),
 "au-central-victoria": ("au-bendigo au-goulburn-valley au-heathcote au-nagambie-lakes au-strathbogie-ranges au-upper-goulburn", R),
 "au-far-north": ("au-southern-flinders-ranges", R),
 "au-fleurieu": ("au-currency-creek au-kangaroo-island au-langhorne-creek au-mclaren-vale au-southern-fleurieu", R),
 "au-greater-perth": ("au-peel au-perth-hills au-swan-district au-swan-valley", R),
 "au-lower-murray": ("au-riverland", R),
 "au-mount-lofty-ranges": ("au-adelaide-hills au-adelaide-plains au-clare-valley", R),
 "au-north-east-victoria": ("au-alpine-valleys au-beechworth au-glenrowan au-king-valley au-rutherglen", R),
 "au-north-west-victoria": ("au-murray-darling au-swan-hill", R),
 "au-northern-slopes": ("au-new-england-australia", R),
 "au-south-west-australia": ("au-albany au-blackwood-valley au-denmark au-frankland-river au-geographe au-great-southern au-manjimup au-margaret-river au-mount-barker au-pemberton au-porongurup", R),
 "au-southern-new-south-wales": ("au-canberra-district au-gundagai au-hilltops au-tumbarumba", R),
 "au-western-victoria": ("au-grampians au-great-western au-henty au-pyrenees", R),
 "au-south-eastern-australia": ("au-big-rivers au-central-ranges au-central-victoria au-fleurieu au-lower-murray au-mount-lofty-ranges au-north-east-victoria au-north-west-victoria au-southern-new-south-wales au-western-victoria", R),
 "rs-juzhnobanatski-southern-banat": ("rs-vrshachko-vrsac rs-belotsrkvansko-bela-crkva rs-deliblatska-peshchara-deliblato-sands", R),
 "rs-juzhnomoravski": ("rs-nishki rs-leskovachki-leskovac rs-vranjski-vranje rs-pirotsko", R),
 "rs-zapadnomoravski-zapadna-morava": ("rs-chachanski rs-ljubitshko rs-trstenichko rs-jelichko-jelica", R),
 "rs-shumadijsko-velikomoravski": ("rs-kragujevachko-kragujevac rs-krnjevachko-krnjevo rs-smederevsko rs-jagodinski-jagodina rs-kosmajsko-kosmaj", R),
 "rs-subotichko-khorgoshka-peshchara": ("rs-palitshko rs-khorgoshko", V),
 "za-breedekloof": ("za-slanghoek za-goudini", V),
 "za-breede-river-valley": ("za-breedekloof za-robertson za-worcester", R),
 "za-coastal-region": ("za-darling za-franschhoek-valley-franschhoek za-paarl za-stellenbosch za-swartland za-tulbagh za-wellington", R),
 "za-cape-south-coast": ("za-cape-agulhas za-elgin za-herbertsdale za-napier za-overberg za-plettenberg-bay za-still-bay za-swellendam za-walker-bay", R),
 "za-cape-coast": ("za-coastal-region za-cape-south-coast", R),
 "za-ceres-plateau": ("za-ceres", V),
 "za-citrusdal-mountain": ("za-piekenierskloof", V),
 "za-olifants-river": ("za-citrusdal-mountain za-citrusdal-valley za-spruitdrift za-vredendal", R),
 "za-klein-karoo": ("za-calitzdorp za-cango-valley za-koo-plateau za-langeberg-garcia za-montagu za-outeniqua za-tradouw za-upper-langkloof", R),
 "za-greater-cape": ("za-eastern-cape za-northern-cape za-western-cape", R),
 "za-lower-orange-river-central-orange-river": ("za-groblershoop za-grootdrink za-kakamas za-keimoes za-upington", R),
 "za-boberg": ("za-paarl za-wellington za-tulbagh za-franschhoek-valley-franschhoek", R),
 "za-stilbaai-east": ("za-still-bay", T),
 "pt-tejo": ("pt-dotejo", R), "pt-terras-do-dao": ("pt-dao", R), "pt-terras-da-beira": ("pt-beira-interior", R),
 "pt-beira-atlantico": ("pt-bairrada", R), "pt-terras-de-cister": ("pt-tavora-varosa", V),
 "at-wiener-gemischter-satz": ("at-wien", V), "it-ciro-classico": ("it-ciro", T), "it-terre-abruzzesi": ("it-abruzzo", R),
 "hu-etyeki-pezsgo": ("hu-etyek-buda", V), "hu-fured": ("hu-balatonfured-csopak", V),
 "sk-tokajske-vino-zo-slovenskej-oblasti": ("sk-vinohradnicka-oblast-tokaj", V), "fr-terres-du-midi": ("fr-pays-d-oc", R),
 "ro-dealurile-munteniei": ("ro-dealu-mare ro-pietroasa", R), "ro-dealurile-olteniei": ("ro-dragasani ro-samburesti", R),
 "ro-viile-timisului": ("ro-recas ro-banat", R),
 "li-liechtensteiner-unterlander-landwein": ("li-eschen li-gamprin li-mauren li-ruggel li-bendern", T),
 "li-liechtensteiner-oberlander-landwein": ("li-balzers li-schaan li-triesen li-vaduz", T),
 "li-eschnerburg": ("li-eschen li-gamprin li-mauren li-ruggel li-bendern", T), "li-schellenburg": ("li-eschen li-gamprin li-mauren li-ruggel li-bendern", T),
 "rs-banatski-banat": ("rs-severnobanatski rs-banatsko-potisko-banat-tisa rs-juzhnobanatski-southern-banat", R),
}
NOPIN = """au-central-western-australia au-eastern-plains-inland-and-north-of-western-australia es-cercado-de-la-huerta-nueva
rs-oreovachko rs-vrbichko-vrbica za-agter-paarl za-agterkliphoogte za-blouvlei za-groenfontein za-hemel-en-aarde-ridge za-limietberg
za-mid-berg-river za-polkadraai-hills za-prince-albert-valley za-rooikrans za-scherpenheuvel za-springfontein-rim za-sunday-s-glen
za-tradouw-highlands""".split()
FIX = {"ge-vazisubani", "rs-banatski-banat", "us-lake-erie", "us-contra-costa"}
FAR_OK = {"au-shoalhaven-coast"}  # its parent's own pin is only a rough point


def grid(ref):
    """OS grid reference -> WGS84 lat, lon (Airy 1830 + the OS seven-parameter shift, good to ~5 m)."""
    l1, l2 = (ord(c) - 65 - (c > "I") for c in ref[:2])
    e100, n100 = ((l1 - 2) % 5) * 5 + l2 % 5, 19 - (l1 // 5) * 5 - l2 // 5
    d = ref[2:]; h = len(d) // 2
    E, N = e100 * 1e5 + int(d[:h]) * 10 ** (5 - h), n100 * 1e5 + int(d[h:]) * 10 ** (5 - h)
    a, b, F, p0, l0, N0, E0 = 6377563.396, 6356256.909, .9996012717, math.radians(49), math.radians(-2), -1e5, 4e5
    e2, n = 1 - b * b / a / a, (a - b) / (a + b)
    p, m = p0, 0
    while True:
        p = (N - N0 - m) / (a * F) + p
        dp, sp = p - p0, p + p0
        m = b * F * ((1 + n + 1.25 * n * n + 1.25 * n ** 3) * dp - (3 * n + 3 * n * n + 21 / 8 * n ** 3) * math.sin(dp) * math.cos(sp)
                     + (15 / 8 * n * n + 15 / 8 * n ** 3) * math.sin(2 * dp) * math.cos(2 * sp) - 35 / 24 * n ** 3 * math.sin(3 * dp) * math.cos(3 * sp))
        if abs(N - N0 - m) < 1e-4: break
    s, t = math.sin(p), math.tan(p); nu = a * F / math.sqrt(1 - e2 * s * s); rho = a * F * (1 - e2) / (1 - e2 * s * s) ** 1.5; eta = nu / rho - 1
    x = E - E0; c = math.cos(p)
    la = p - t / (2 * rho * nu) * x ** 2 + t / (24 * rho * nu ** 3) * (5 + 3 * t * t + eta - 9 * t * t * eta) * x ** 4
    lo = l0 + x / (c * nu) - x ** 3 / (6 * c * nu ** 3) * (nu / rho + 2 * t * t)
    nu = a / math.sqrt(1 - e2 * math.sin(la) ** 2)
    X, Y, Z = nu * math.cos(la) * math.cos(lo), nu * math.cos(la) * math.sin(lo), nu * (1 - e2) * math.sin(la)
    k = 1 - 20.4894e-6; rx, ry, rz = (math.radians(q / 3600) for q in (.1502, .2470, .8421))
    X, Y, Z = 446.448 + X * k - rz * Y + ry * Z, -125.157 + rz * X + Y * k - rx * Z, 542.060 - ry * X + rx * Y + Z * k
    a, b = 6378137, 6356752.3142; e2 = 1 - b * b / a / a; q = math.hypot(X, Y); la = math.atan2(Z, q * (1 - e2))
    for _ in range(6): la = math.atan2(Z + e2 * a / math.sqrt(1 - e2 * math.sin(la) ** 2) * math.sin(la), q)
    return math.degrees(la), math.degrees(math.atan2(Y, X))


def km(a, b):
    p, q = math.radians(a[1]), math.radians(b[1])
    h = math.sin((q - p) / 2) ** 2 + math.cos(p) * math.cos(q) * math.sin(math.radians(b[0] - a[0]) / 2) ** 2
    return 12742 * math.asin(math.sqrt(h))


def rings(i):
    g = json.loads((ROOT / "boundaries" / i[:2] / f"{i}.geojson").read_text()) if (ROOT / "boundaries").exists() else json.loads((ROOT / "data/boundaries" / i[:2] / f"{i}.geojson").read_text())
    for f in g.get("features", [g]):
        c = f["geometry"]["coordinates"]
        for poly in ([c] if f["geometry"]["type"] == "Polygon" else c): yield poly


def inside(pt, i):
    x, y = pt; r = False
    for poly in rings(i):
        for ring in poly:
            for (x1, y1), (x2, y2) in zip((q[:2] for q in ring), (q[:2] for q in ring[1:])):
                if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1: r = not r
    return r


def deep(i, box, n=60):
    """The point inside the outline that is farthest from its edge (on a grid)."""
    V_ = [q[:2] for poly in rings(i) for ring in poly for q in ring]
    best = (-1, None)
    for a in range(n):
        for b in range(n):
            p = (box[0] + (a + .5) * (box[2] - box[0]) / n, box[1] + (b + .5) * (box[3] - box[1]) / n)
            if inside(p, i):
                d = min((p[0] - q[0]) ** 2 * .6 + (p[1] - q[1]) ** 2 for q in V_)
                if d > best[0]: best = (d, p)
    return best[1]


def wiki(t): return {"url": "https://en.wikipedia.org/wiki/" + quote(t.replace(" ", "_"), safe="_(),'"), "title": t, "publisher": "Wikipedia (CC BY-SA 4.0)", "accessed": ACC, "tier": "secondary"}
def geon(n, p): return {"url": f"https://www.geonames.org/{n}", "title": p, "publisher": "GeoNames (CC BY 4.0)", "accessed": ACC, "tier": "secondary"}


def main(write):
    web = json.loads(WEB.read_text()); w = {r["id"]: r for r in web}; bad = []; done = set()

    def put(i, xy, half, src, note):
        p = REG / f"{i}.json"; r = json.loads(p.read_text()); xy = [round(xy[0], 5), round(xy[1], 5)]
        old = r.get("location") or {}
        if old.get("boundary_file"):
            loc = dict(old, centroid=xy, boundary_note=old["boundary_note"].replace("Point at the coordinates the specification states. ", "").split(" Point moved")[0] + " Point moved on " + ACC + ": " + note)
            loc["sources"] = [s for s in old["sources"] if s["url"] not in {q["url"] for q in src}] + src
        else:
            bb = [round(xy[0] - half, 5), round(xy[1] - half, 5), round(xy[0] + half, 5), round(xy[1] + half, 5)]
            loc = {"boundary_file": None, "boundary_source_tier": "approx", "approx": True, "resolution": "approx", "centroid": xy, "bbox": bb,
                   "sources": src, "boundary_note": note}
        par = w.get(w[i]["parent"] or "", {}).get("xy")
        if par and km(par, xy) > 150 and i not in FAR_OK: print("far from parent", i, round(km(par, xy)))
        q = {}
        for k, v in r.items():
            if k == "gaps" and "location" not in r: q["location"] = loc
            q[k] = v
        q["location"] = loc
        if write: p.write_text(json.dumps(q, ensure_ascii=False, indent=1) + "\n")
        w[i].update(xy=xy, bbox=loc["bbox"], bsrc=loc["boundary_source_tier"]); done.add(i)

    for i, (la, lo, place, s, half, extra) in S.items():
        if lo is None: la, lo = grid(la)
        note = f"Point at {place}. {extra + ' ' if extra else ''}Position approximate, no defined boundary in the data."
        put(i, (lo, la), half, [wiki(s) if isinstance(s, str) else geon(s, place)], note)
    todo = dict(M)
    while todo:
        n = len(todo)
        for i, (ids, half) in list(todo.items()):
            ids = ids.split()
            if any(j in todo or not w[j].get("xy") for j in ids): continue
            xs = [w[j]["xy"] for j in ids]; names = [w[j]["en"] or w[j]["local"] for j in ids]
            srcs, seen = [], set()
            for j in ids:
                for q in (json.loads((REG / f"{j}.json").read_text()).get("location") or {}).get("sources", [])[:3]:
                    if q["url"] not in seen and len(srcs) < 6: seen.add(q["url"]); srcs.append(q)
            note = (f"Point shared with {names[0]}, the area in the atlas on the same ground. " if len(ids) == 1 else
                    f"Middle of the points of {', '.join(names[:-1])} and {names[-1]}. ") + "Position approximate, no defined boundary in the data."
            put(i, (sum(x[0] for x in xs) / len(xs), sum(x[1] for x in xs) / len(xs)), half, srcs, note); del todo[i]
        if len(todo) == n: sys.exit(f"cannot place {list(todo)}")
    b = w["ge-vazisubani"]["bbox"]
    put("ge-vazisubani", ((b[0] + b[2]) / 2, (b[1] + b[3]) / 2), 0, [], "the coordinates printed in the specification fall about 16 km outside its own villages, so the point is now the middle of the outline.")
    put("us-lake-erie", (-79.8337, 42.2134), 0, [wiki("North East, Pennsylvania")], "at North East, Pennsylvania, on land inside the outline; the middle of the outline falls in the lake.")
    put("us-contra-costa", deep("us-contra-costa", w["us-contra-costa"]["bbox"]), 0, [], "inside the outline, at the spot farthest from its edges; the average point fell just outside.")
    for i in ("ge-vazisubani", "us-lake-erie", "us-contra-costa"):
        if not inside(w[i]["xy"], i): bad.append(i + " outside its outline")
    for i in NOPIN:
        if w[i].get("xy"): bad.append(i + " has a pin")
    P = {p[0] for p in json.loads(Path("/tmp/pins.json").read_text())} if Path("/tmp/pins.json").exists() else done | set(NOPIN)
    if P - done - set(NOPIN): bad.append(f"not handled: {sorted(P - done - set(NOPIN))}")
    if done - P: bad.append(f"not asked for: {sorted(done - P)}")
    print(len(done), "placed or corrected;", len(NOPIN), "left without a pin;", "PROBLEMS " + str(bad) if bad else "ok")
    if write and not bad: WEB.write_text(json.dumps(web, ensure_ascii=False, separators=(",", ":")))
    return w, done


if __name__ == "__main__":
    w, done = main("--write" in sys.argv)
    if "--list" in sys.argv:
        for i in sorted(done): print(i, w[i]["xy"])
