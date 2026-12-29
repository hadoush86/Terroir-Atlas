"""Tier 13, France DGC Pack 44 (Corse), group 145 (29 Dec 2026): 5 geographic denominations (2,910 curated total).

Parent: fr-corse. Curates all 5 official geographic denominations (5/5 match both directions, exact DGC spelling
5/5, no generic child needed — no-DGC form is parent fr-corse): Calvi, Coteaux du Cap Corse, Figari,
Porto-Vecchio, Sartène. Still dry white, red and rosé (arrêté of 6 December 2019, JORF 8 December 2019,
BO Agri 12 December 2019; PDO-FR-A0145). Separate Corsican AOCs Patrimonio, Ajaccio and Muscat du Cap Corse
are not merged.
Run after t13_fr40_g144.py, before build_curated.py. Safe to run again: every value is set, not appended.
All BO Agri, Légifrance, INAO and CIV Corse records cited here were read on 28 December 2026.
"""
import json

import batch11_spain_italy as b11
from batch9_usa import ROOT, load

ACC = "2026-12-28"
S = lambda u, t, p, tier="official": {"url": u, "title": t, "publisher": p, "accessed": ACC, "tier": tier}

CDC_CORSE = S(
    "https://info.agriculture.gouv.fr/boagri/document_administratif-e04c94be-3623-4c86-890a-ab1dbfd4ab59/telechargement",
    "Cahier des charges de l’AOC « Vin de Corse » ou « Corse » (arrêté du 6 décembre 2019, JORF 8 décembre 2019, BO Agri 12 décembre 2019)",
    "Ministère de l’Agriculture (BO Agri) / INAO",
)
ARR_CORSE_2017 = S(
    "https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000034379584",
    "Arrêté du 30 mars 2017 modifiant le cahier des charges de l’AOC « Vin de Corse » ou « Corse » (JORF n° 0083, 7 avril 2017)",
    "Légifrance / Journal officiel",
)
INAO_CORSE = S(
    "https://www.inao.gouv.fr/node/5646/printable/pdf",
    "Vin de Corse ou Corse rosé — fiche produit INAO",
    "INAO",
)
CIV_CORSE = S(
    "https://www.vinsdecorse.com/fr/naturellement-singulier/aop-igp-et-vsig",
    "Vins de Corse – AOP, IGP et VSIG (in French)",
    "Conseil Interprofessionnel des Vins de Corse (CIV Corse)",
)

STD_GRAPES = [
    'vermentino', 'sangiovese', 'sciaccarello', 'garnacha-tinta',
    'trebbiano-toscano', 'carignan-noir', 'syrah', 'monastrell',
    'cinsaut', 'barbaroux', 'biancu-gentile', 'cudiverta',
    'genovese', 'aleatico', 'parraleta', 'graciano',
]
# Coteaux du Cap Corse omits morrastel (graciano) in cahier V.
COTEAUX_GRAPES = [g for g in STD_GRAPES if g != 'graciano']

# (region_id, dgc_name, display_name, is_coteaux, communes_txt, parcel_dates, rules_txt, x_taste, civ_note, aliases)
DGCS = [
    (
        'fr-vin-de-corse-calvi-ou-corse-calvi',
        'Calvi',
        'Corse Calvi (Vin de Corse Calvi)',
        False,
        '32 Haute-Corse communes in the Balagne (cahier IV.1: Algajola, Aregno, Avapessa, Belgodère, Calenzana, Calvi, Cateri, Corbara, Costa, Feliceto, Galéria, L’Ile-Rousse, Lama, Lavatoggio, Lumio, Manso, Moncale, Montegrosso, Monticello, Muro, Nessa, Novella, Occhiatana, Palasca, Pietralba, Pigna, Sant’Antonino, Santa-Reparata-di-Balagna, Speloncato, Urtaca, Ville-di-Paraso, Zilia).',
        '2 June 1983 and 19 June 2019',
        'yield 45 hl/ha all colours (ceiling 50); parcel load ≤8,500 kg/ha; must sugar white/rosé ≥187 g/l (≥11.5% natural — strictest white/rosé threshold in the AOC), red ≥198 g/l (≥11.5% natural); all enrichment prohibited; fermentable sugar ≤4 g/l (≤5 g/l if natural alcohol >14%); élevage all colours until at least 15 December of harvest year and consumer release from 1 January following (ageing before sale, not Keeps for).',
        'Cahier X describes Calvi wines from the dry, windswept Balagne amphitheatre as upright, frank and strongly characterised (« droits, francs, riches d’un caractère forgé »). CIV Corse notes clear rosés drunk young, aromatic citrus whites and structured reds.',
        'CIV Corse counts the 5 denominations as “appellations village”, but legally Calvi is a DGC within AOC Vin de Corse / Corse (not a separate PDO).',
        ['Vin de Corse Calvi ou Corse Calvi', 'Vin de Corse Calvi', 'Corse Calvi', 'Calvi'],
    ),
    (
        'fr-vin-de-corse-coteaux-du-cap-corse-ou-corse-coteaux-du-cap-corse',
        'Coteaux du Cap Corse',
        'Corse Coteaux du Cap Corse (Vin de Corse Coteaux du Cap Corse)',
        True,
        '21 Haute-Corse communes on Cap Corse (cahier IV.1: Barrettali, Brando, Cagnano, Canari, Centuri, Ersa, Luri, Meria, Morsiglia, Nonza, Ogliastro, Olcani, Olmeta-di-Capocorso, Pietracorbara, Pino, Rogliano, San-Martino-di-Lota, Santa-Maria-di-Lota, Sisco, Tomino, Ville-di-Pietrabugno); shares Cap communes with separate fortified AOC Muscat du Cap Corse (do not merge).',
        '14 February 1985',
        'stricter planting rules (whites ≥80% Vermentino B, Codivarta + Ugni Blanc ≤20%; reds/rosés ≥60% Grenache/Nielluccio/Sciaccarello, no Morrastel); yield 45 hl/ha all colours (ceiling 50); parcel load ≤7,500 kg/ha (lowest in the AOC); must sugar rosé ≥178 g/l (11.0%), white ≥178 g/l (Codivarta 161, 11.0%), red ≥198 g/l (11.5%); all enrichment prohibited; reds élevage until at least 15 December of harvest year and consumer release from 1 January following (ageing before sale, not Keeps for).',
        'Cahier X describes Coteaux du Cap Corse reds from the steep terraced schist slopes as ageworthy (« de longue garde », a character statement rather than a keeping duration) and whites as « d’une rare élégance ». CIV Corse notes structured reds and floral, mineral whites.',
        'Official cahier II spelling is « Coteaux du Cap Corse » (no circumflex, no hyphen); distinct from separate fortified AOC Muscat du Cap Corse and adjacent AOC Patrimonio.',
        ['Vin de Corse Coteaux du Cap Corse ou Corse Coteaux du Cap Corse', 'Vin de Corse Coteaux du Cap Corse', 'Corse Coteaux du Cap Corse', 'Coteaux du Cap Corse', 'Côteaux du Cap Corse', 'Coteaux du Cap-Corse'],
    ),
    (
        'fr-vin-de-corse-ou-corse-figari',
        'Figari',
        'Corse Figari (Vin de Corse Figari)',
        False,
        '3 Corse-du-Sud communes in southernmost Corsica (cahier IV.1: Figari, Monacia-d’Aullène, Pianottoli-Caldarello).',
        '14 February 1985, 19 January 2017 and 19 June 2019',
        'yield white/rosé 50 hl/ha, red 45 hl/ha (ceiling 50); parcel load ≤8,000 kg/ha; must sugar white/rosé ≥178 g/l (11.0%), red ≥198 g/l (11.5%, no Barbaroux/Cinsaut reduction); all enrichment prohibited; fermentable sugar ≤4 g/l (≤5 g/l if >14% natural); reds élevage until at least 15 March of the year after harvest and consumer release from 1 April (longest élevage in the AOC; ageing before sale, not Keeps for).',
        'Cahier X describes Figari wines from dry granitic soils swept by east winds as wines of « grande finesse ». CIV Corse notes floral whites with exotic hints, lively coloured rosés and deep, well-structured reds.',
        'Legally a DGC within AOC Vin de Corse / Corse (cahier II; not a separate PDO).',
        ['Vin de Corse ou Corse Figari', 'Vin de Corse Figari ou Corse Figari', 'Vin de Corse Figari', 'Corse Figari', 'Figari'],
    ),
    (
        'fr-vin-de-corse-porto-vecchio-ou-corse-porto-vecchio',
        'Porto-Vecchio',
        'Corse Porto-Vecchio (Vin de Corse Porto-Vecchio)',
        False,
        '8 Corse-du-Sud communes along the south-east coast (cahier IV.1: Bonifacio, Conca, Lecci, Porto-Vecchio, San-Gavino-di-Carbini, Sari-Solenzara, Sotta, Zonza).',
        '7 November 1984 and 19 June 2019',
        'yield white/rosé 50 hl/ha, red 45 hl/ha (ceiling 50); parcel load ≤8,500 kg/ha; must sugar white/rosé ≥178 g/l (11.0%), red ≥198 g/l (Barbaroux/Cinsaut 153, 11.5%); all enrichment prohibited; fermentable sugar ≤4 g/l (≤5 g/l if >14% natural); reds élevage until at least 15 December of harvest year and consumer release from 1 January following (ageing before sale, not Keeps for).',
        'Cahier X and CIV Corse describe Porto-Vecchio wines from arid, wind-swept granitic land as elegant, round reds, fine aromatic rosés and dry fruity Vermentino whites.',
        'Legally a DGC within AOC Vin de Corse / Corse (cahier II; not a separate PDO).',
        ['Vin de Corse Porto-Vecchio ou Corse Porto-Vecchio', 'Vin de Corse Porto-Vecchio', 'Corse Porto-Vecchio', 'Porto-Vecchio'],
    ),
    (
        'fr-vin-de-corse-sartene-ou-corse-sartene',
        'Sartène',
        'Corse Sartène (Vin de Corse Sartène)',
        False,
        '16 Corse-du-Sud communes in the granitic Sartenais (cahier IV.1: Arbellara, Belvédère-Campomoro, Bilia, Fozzano, Granace, Grossa, Giuncheto, Loreto-di-Tallano, Mela, Olmeto, Olmiccia, Propriano, Santa-Lucia-di-Tallano, Sartène, Sollacaro, Viggianello).',
        '20 September 1984, 19 January 2017 and 19 June 2019',
        'yield white/rosé 50 hl/ha, red 45 hl/ha (ceiling 50); parcel load ≤8,500 kg/ha; must sugar white/rosé ≥178 g/l (11.0%), red ≥198 g/l (Barbaroux/Cinsaut 171, higher than parent 153, 11.5%); all enrichment prohibited; fermentable sugar ≤4 g/l (≤5 g/l if >14% natural); reds élevage until at least 15 February of the year after harvest and consumer release from 1 March (ageing before sale, not Keeps for).',
        'Cahier X describes Sartène reds from the mountain-sheltered granitic Sartenais as « remarquablement puissants » alongside dry fruity whites. CIV Corse notes light whites, pale fruity rosés and supple spicy reds.',
        'Official cahier II spelling carries the grave accent « Sartène »; legally a DGC within AOC Vin de Corse / Corse (not a separate PDO).',
        ['Vin de Corse Sartène ou Corse Sartène', 'Vin de Corse Sartène', 'Corse Sartène', 'Sartène', 'Corse Sartene', 'Sartene'],
    ),
]


def apply_dgc(rid, dgc, display_name, is_coteaux, communes_txt, parcel_dates, rules_txt, x_taste, civ_note, _aliases):
    p = f'data/regions/{rid}.json'
    d = load(p)
    srcs = [CDC_CORSE, INAO_CORSE]
    d['classification']['year_created'] = {
        'value': 1972,
        'note': (
            'AOC « Vin de Corse » / « Corse » initially recognised by decree of 22 December 1972 (cahier I; INAO '
            'fiche 1972); note cahier X dates AOC recognition with the 5 denominations to 1976. Parcel area for '
            f'{dgc} approved {parcel_dates} (IV.2); current cahier homologated by arrêté of 6 December 2019 '
            '(JORF 8 December 2019, BO Agri 12 December 2019).'
        ),
    }
    d['grapes']['permitted'] = COTEAUX_GRAPES if is_coteaux else STD_GRAPES
    if is_coteaux:
        d['grapes']['note'] = (
            'Still dry white, red and rosé (cahier III & V, stricter Coteaux du Cap Corse regime): whites ≥80% '
            'Vermentino B (principal), Codivarta B + Ugni Blanc B ≤20%, Biancu Gentile B + Genovèse B ≤10%; '
            'reds/rosés ≥60% Grenache N + Nielluccio N + Sciaccarello N (with Nielluccio + Sciaccarello ≥1/3), '
            'Carignan N ≤20%, Vermentino B ≤20%, Aléatico N + Carcajolo N ≤10% (no Morrastel), plus accessory '
            'Barbaroux Rs, Cinsaut N, Mourvèdre N, Syrah N.'
        )
    else:
        d['grapes']['note'] = (
            'Still dry white, red and rosé (cahier III & V): whites ≥75% Vermentino B (principal), Ugni Blanc B '
            '≤25%, Biancu Gentile B + Codivarta B + Genovèse B ≤10%; reds/rosés ≥50% Grenache N + Nielluccio N + '
            'Sciaccarello N (with Nielluccio + Sciaccarello ≥1/3), Carignan N ≤20%, Vermentino B ≤20%, Aléatico N '
            '+ Carcajolo N + Morrastel N ≤10%, plus accessory Barbaroux Rs, Cinsaut N, Mourvèdre N, Syrah N.'
        )
    d['grapes']['sources'] = srcs
    d['history'] = {
        'text': (
            f'{dgc} is one of 5 official geographic denominations (DGCs) within AOC « Vin de Corse » / « Corse » '
            f'(cahier II; 5/5 mapped; not a separate PDO). {civ_note} AOC Vin de Corse / Corse was initially '
            f'recognised by decree of 22 December 1972 (cahier I; cahier X dates AOC recognition with the 5 '
            f'denominations to 1976); {dgc} parcel area approved {parcel_dates}; current cahier homologated by '
            'arrêté of 6 December 2019 (JORF 8 December 2019, BO Agri 12 December 2019).'
        ),
        'key_dates': [
            {'year': 1972, 'event': 'AOC Vin de Corse / Corse initially recognised (decree of 22 December 1972 per cahier I)'},
            {'year': 1976, 'event': 'AOC recognition with the 5 geographic denominations noted in cahier X'},
            {'year': 2019, 'event': 'Current cahier homologated (arrêté of 6 December 2019, JORF 8 December 2019, BO Agri 12 December 2019)'},
        ],
        'sources': srcs,
    }
    d['completeness']['missing'] = [
        m for m in d['completeness']['missing'] if m in ('boundary', 'hierarchy')
    ] + ['sommelier layer', 'soil units from an official soil map']
    (ROOT / p).write_text(json.dumps(d, ensure_ascii=False, indent=1), 'utf8')


def search_names():
    s = load('data/web/search.json')
    by = {(e['k'], e['id']): e for e in s}
    for rid, _dgc, _disp, _ic, _ct, _pd, _rt, _xt, _cn, aliases in DGCS:
        e = by['region', rid]
        e['n'] += [k for k in dict.fromkeys(b11.norm(n) for n in aliases) if k not in e['n']]
    (ROOT / 'data/web/search.json').write_text(json.dumps(s, ensure_ascii=False, separators=(',', ':')), 'utf8')


if __name__ == '__main__':
    for row in DGCS:
        apply_dgc(*row)
    search_names()
    print(len(DGCS), 'regions')
