"""Tier 2-2 (22 Dec 2026): well-known second names of nine grapes, so that a search for one opens the right page first.
Run after batch16_americas.py. The guides themselves are in build_grape_guides.py."""
import batch13_england_canada as b13

KNOWN_AS = {'pinot-blanc': ['Pinot Bianco', 'Weißburgunder', 'Weissburgunder'], 'mueller-thurgau-weiss': ['Rivaner'],
            'portugieser-blau': ['Portugieser', 'Kékoportó'], 'trebbiano-toscano': ['Trebbiano Toscano', 'Ugni Blanc', 'Procanico'],
            'muscat-ottonel': ['Muskat Ottonel'], 'garnacha-blanca': ['Garnacha Blanca', 'Garnatxa Blanca'], 'roussanne': ['Bergeron']}

if __name__ == '__main__':
    b13.A, b13.KNOWN_AS = {}, KNOWN_AS
    b13.names()
    print(len(KNOWN_AS), 'grapes with second names')
