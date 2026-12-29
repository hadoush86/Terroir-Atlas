"""Tier 5, fifth list, group 26 (27 Dec 2026): nine Mediterranean, Caucasus & Northern Europe appellations (482 curated total).

Greece (2): Goumenissa PDO, Paros PDO.
Cyprus (1): Krasochoria Lemesou PDO.
Romania (2): Drăgășani DOC, Recaș DOC.
Bulgaria (1): Melnik PDO.
Georgia (1): Napareuli PDO (Kakheti).
Netherlands (1): Mergelland BOB/PDO.
Denmark (1): Dons PDO.

Run after t5_cee5.py, before build_curated.py. Safe to run again: every value is set, not appended.
All official Greek, Romanian, Bulgarian, Georgian, Dutch and EU eAmbrosia records cited here were read on 27 December 2026.
"""
import json

import batch11_spain_italy as b11
import doc_only
from batch9_usa import ROOT, load

S = lambda url, title, pub, tier='official': {'url': url, 'title': title, 'publisher': pub, 'accessed': '2026-12-27', 'tier': tier}

EAMB = lambda code, title: S(
    'https://ec.europa.eu/agriculture/eambrosia/geographical-indications-register/',
    f'{title} ({code}, EU eAmbrosia register)',
    'European Commission, DG AGRI (eAmbrosia)'
)

GR_MIN = S(
    'https://www.minagric.gr/images/stories/docs/agrotis/POP-PGE/2021/lista_POP_170122.pdf',
    'List of Greek Wine PDOs and Presidential Decrees (in Greek)',
    'Ministry of Rural Development and Food (MinAgric), Greece'
)
EU_GOU = EAMB('PDO-GR-A1251', 'Goumenissa (Γουμένισσα)')
EU_PAR = EAMB('PDO-GR-A1570', 'Paros (Πάρος)')
EU_KRA = EAMB('PDO-CY-A1628', 'Krasochoria Lemesou (Κρασοχώρια Λεμεσού)')

RO_DRA = S(
    'https://www.onvpv.ro/ro/doc/dragasani',
    'Caiet de sarcini DOC Drăgășani (in Romanian)',
    'Oficiul Național al Viei și Produselor Vitivinicole (ONVPV), Romania'
)
EU_DRA = EAMB('PDO-RO-A0286', 'Drăgășani')

RO_REC = S(
    'https://www.onvpv.ro/ro/doc/recas',
    'Caiet de sarcini DOC Recaș (in Romanian)',
    'Oficiul Național al Viei și Produselor Vitivinicole (ONVPV), Romania'
)
EU_REC = EAMB('PDO-RO-A0027', 'Recaș')

BG_MZH = S(
    'https://www.mzh.government.bg/media/filer_public/2022/01/17/bg_publicationvineyardstructuresurvey2020_Eu6EPSZ.pdf',
    'Structure of Vineyards in Bulgaria (PDO/PGI survey, in Bulgarian)',
    'Ministry of Agriculture and Food (MZH), Bulgaria'
)
EU_MEL = EAMB('PDO-BG-A1472', 'Melnik (Мелник)')

GE_NAP = S(
    'https://wine.gov.ge/En/Wine/12',
    'Appellation of Origin Specification: Napareuli (Sakpatenti AO No. 790)',
    'National Wine Agency of Georgia (LEPL, Ministry of Environmental Protection and Agriculture)'
)
UK_NAP = S(
    'https://www.gov.uk/protected-food-drink-names/napareuli-napareuli',
    'ნაფარეული Napareuli: UK protected wine name and product specification',
    'Department for Environment, Food & Rural Affairs (UK GI register)'
)

NL_RVO = S(
    'https://www.rvo.nl/onderwerpen/landbouwproducten-verwerken-verhandelen-produceren/kwaliteitsaanduidingen/wijn',
    'Kwaliteitsaanduidingen voor wijn: BOB Mergelland (in Dutch)',
    'Rijksdienst voor Ondernemend Nederland (RVO), Netherlands'
)
EU_MER = EAMB('PDO-NL-02114', 'Mergelland')

EU_DON = EAMB('PDO-DK-N1635', 'Dons')

MED5 = {
    'gr-goumenissa': {
        'year': (1981, 'Protected as EU PDO Goumenissa on 11 June 1981 (PDO-GR-A1251); Greek PD 13/28.12.1981', GR_MIN),
        'history': (
            'Goumenissa lies on the south-eastern foothills of Mount Paiko in Kilkis, Central Macedonia (northern Greece), where sandy-clay and alluvial slopes carry both Xinomavro and local Negoska. Protected as a Greek PDO since 1981, it is dedicated exclusively to dry red blends pairing Xinomavro’s firm tannin and acidity with Negoska’s softer dark-fruit flesh.',
            [(1981, 'Goumenissa protected as EU PDO (PDO-GR-A1251) and Greek Presidential Decree 13/28.12.1981')],
            [GR_MIN, EU_GOU],
        ),
        'search': ['Goumenissa', 'Γουμένισσα', 'Goumenissa PDO'],
    },
    'gr-paros': {
        'year': (1982, 'Protected as EU PDO Paros on 20 February 1982 (PDO-GR-A1570; updated Greek PD 93/2011)', GR_MIN),
        'history': (
            'Paros is a Cycladic Aegean island where bush-trained vines grow on terraced granite and limestone hillsides buffeted by Meltemi winds. Protected as a PDO since 1982, it is unusual among Greek appellations for producing both dry Monemvasia whites and dry red blends combining red Mandilaria with white Monemvasia.',
            [(1982, 'Paros protected as EU PDO (PDO-GR-A1570)'),
             (2011, 'Updated Greek PDO specification published under PD 93/7.10.2011')],
            [GR_MIN, EU_PAR],
        ),
        'search': ['Paros', 'Πάρος', 'Paros PDO', 'Monemvasia Paros'],
    },
    'cy-krasochoria-lemesou': {
        'year': (2006, 'Protected as EU PDO Krasochoria Lemesou on 17 February 2006 (PDO-CY-A1628)', EU_KRA),
        'history': (
            'Krasochoria Lemesou ("the wine villages of Limassol") covers twenty high-altitude limestone and chalk villages on the southern slopes of the Troodos Mountains in Cyprus, including the sub-zones of Afames and Laona-Akamas. Protected as an EU PDO since 2006, its dry whites centre on Xynisteri and its reds on indigenous Maratheftiko and Mavro alongside international varieties.',
            [(2006, 'Protected as an EU Protected Designation of Origin (PDO-CY-A1628)')],
            [EU_KRA],
        ),
        'search': ['Krasochoria Lemesou', 'Κρασοχώρια Λεμεσού', 'Limassol Wine Villages'],
    },
    'ro-dragasani': {
        'year': (2007, 'Protected as EU PDO Drăgășani on 10 May 2007 (PDO-RO-A0286); ONVPV DOC caiet de sarcini', RO_DRA),
        'history': (
            'Drăgășani stretches along the clay-and-gravel hills overlooking the Olt river in Oltenia (southern Romania), where viticulture has been documented since antiquity. Protected as a Romanian DOC and EU PDO since 2007, it is the home of the native Crâmpoșie Selecționată white grape and the Negru de Drăgășani and Novac red crossings.',
            [(2007, 'Protected as an EU Protected Designation of Origin (PDO-RO-A0286)'),
             (2021, 'Amended ONVPV DOC Drăgășani specification published in the EU Official Journal')],
            [RO_DRA, EU_DRA],
        ),
        'search': ['Drăgășani', 'Dragasani', 'DOC Drăgășani'],
    },
    'ro-recas': {
        'year': (2007, 'Protected as EU PDO Recaș on 10 May 2007 (PDO-RO-A0027); ONVPV DOC caiet de sarcini', RO_REC),
        'history': (
            'Recaș occupies rolling foothills in the Banat region of western Romania near Timișoara, where warm Pannonian summers and clay-loam terraces ripen both local and international grapes. Protected as a Romanian DOC and EU PDO since 2007, it covers still reds, whites, rosés and quality sparkling wines.',
            [(2007, 'Protected as an EU Protected Designation of Origin (PDO-RO-A0027)'),
             (2021, 'Updated DOC Recaș specification approved under Reg. (EU) 2021/950')],
            [RO_REC, EU_REC],
        ),
        'search': ['Recaș', 'Recas', 'DOC Recaș', 'Banat Recas'],
    },
    'bg-melnik': {
        'year': (2007, 'Protected as EU PDO Melnik on 10 May 2007 (PDO-BG-A1472)', EU_MEL),
        'history': (
            'Melnik sits in the warm Struma River valley in south-western Bulgaria beneath the Pirin Mountains, where sandy-clay pyramids and Mediterranean air currents reach inland from the Aegean. Protected as an EU PDO since 2007, the historic town gives its name to Bulgaria’s indigenous Broad-Leaved Melnik grape alongside Merlot in the registered EU specification.',
            [(2007, 'Protected as an EU Protected Designation of Origin (PDO-BG-A1472)')],
            [BG_MZH, EU_MEL],
        ),
        'search': ['Melnik', 'Мелник', 'Melnik PDO', 'Struma Valley Melnik'],
    },
    'ge-napareuli': {
        'year': None,  # already has verified 2007 Sakpatenti AO No. 790 in data/regions/ge-napareuli.json
        'history': (
            'Napareuli is a Georgian appellation of origin (Sakpatenti AO No. 790, registered 10 December 2007) on the left bank of the Alazani River in Kakheti at 450–750 m elevation beneath the Greater Caucasus. Its official specification covers dry white wines from Rkatsiteli (with up to 15% Kakhuri Mtsvane) and dry red wines from Saperavi.',
            [(2007, 'Registered as Georgian Appellation of Origin Napareuli (Sakpatenti AO No. 790, 10 December 2007)'),
             (2020, 'Protected in the UK geographical indications register (31 December 2020)')],
            [GE_NAP, UK_NAP],
        ),
        'search': ['Napareuli', 'ნაფარეული', 'Napareuli Kakheti'],
    },
    'nl-mergelland': {
        'year': (2018, 'Registered as EU PDO / Dutch BOB Mergelland on 14 February 2018 (PDO-NL-02114)', NL_RVO),
        'history': (
            'Mergelland covers the hilly chalk-marl (mergel) and loess landscape of South Limburg in the southern Netherlands around Maastricht, Valkenburg and Gulpen. Registered as a Dutch BOB and EU PDO in February 2018, it produces crisp cool-climate still and quality sparkling wines from Pinot Blanc, Auxerrois, Pinot Gris, Chardonnay, Riesling and Pinot Noir.',
            [(2018, 'Registered as an EU Protected Designation of Origin / BOB (PDO-NL-02114, 14 February 2018)')],
            [NL_RVO, EU_MER],
        ),
        'search': ['Mergelland', 'Mergelland BOB', 'Limburg Netherlands'],
    },
    'dk-dons': {
        'year': (2018, 'Registered as EU PDO Dons on 20 April 2018 (PDO-DK-N1635), Denmark’s first wine PDO', EU_DON),
        'history': (
            'Dons is a tiny village near Kolding in southern Jutland, registered in April 2018 as Denmark’s first EU Protected Designation of Origin for wine. Set on sandy-clay glacial moraine at 55° N, the specification is dedicated exclusively to traditional-method quality sparkling wine with a strict 30 hl/ha maximum yield.',
            [(2018, 'Registered as Denmark’s first EU wine PDO (PDO-DK-N1635, 20 April 2018)')],
            [EU_DON],
        ),
        'search': ['Dons', 'Dons PDO', 'Dons Denmark'],
    },
}


def apply(rid, x):
    p = f'data/regions/{rid}.json'
    d = load(p)
    text, dates, src = x['history']
    d['history'] = {'text': text, 'key_dates': [{'year': a, 'event': b} for a, b in dates], 'sources': src}
    if x['year'] is not None:
        y, note, s = x['year']
        d['classification']['year_created'] = {'value': y, 'unit': 'year', 'sources': [s], 'note': note}
        if isinstance(d.get('gaps'), dict) and isinstance(d['gaps'].get('items'), list):
            d['gaps']['items'] = [g for g in d['gaps']['items'] if g.get('what') != 'Year the name was first recognised']
    d['completeness']['missing'] = [m for m in d['completeness']['missing'] if m in ('boundary', 'hierarchy')] + ['sommelier layer', 'soil units from an official soil map']
    doc_only.history(rid, d)
    (ROOT / p).write_text(json.dumps(d, ensure_ascii=False, indent=1), 'utf8')


def search_names():
    s = load('data/web/search.json')
    by = {(e['k'], e['id']): e for e in s}
    for rid, x in MED5.items():
        e = by['region', rid]
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in x['search']) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for rid, x in MED5.items():
        apply(rid, x)
    search_names()
    print(len(MED5), 'regions')
