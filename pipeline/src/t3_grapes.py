"""Tier 3-4 (23 Dec 2026): well-known second names of nine grapes, so that a search for one opens the right page first.
Run after t2_grapes.py. The guides themselves are in build_grape_guides.py."""
import batch13_england_canada as b13

KNOWN_AS = {'chasselas-blanc': ['Gutedel', 'Perlan'], 'arvine-petite': ['Arvine'], 'savagnin-blanc': ['Savagnin Blanc'], 'poulsard-noir': ['Ploussard'],
            'trousseau-noir': ['Bastardo', 'Merenzao', 'Maturana Tinta'], 'mondeuse-noire': ['Mondeuse']}

if __name__ == '__main__':
    b13.A, b13.KNOWN_AS = {}, KNOWN_AS
    b13.names()
    print(len(KNOWN_AS), 'grapes with second names')
