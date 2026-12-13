"""Rebuild the web indexes that need no GIS libraries (regions.json, search.json, grapes.json, facets.json,
countries.q.json) by calling the pure-Python parts of build_web.py. Use it when shapely/pyshp are not installed;
build_web.py stays the full build (globe texture, country outlines from Natural Earth, tiles)."""
import pathlib
import sys
import types

sys.path.insert(0, str(pathlib.Path(__file__).parent))
for name in ("shapely", "shapely.geometry", "shapefile"):
    if name not in sys.modules:
        try:
            __import__(name)
        except ImportError:
            m = types.ModuleType(name)
            m.mapping = m.shape = None
            sys.modules[name] = m
import build_web as bw  # noqa: E402

if __name__ == "__main__":
    bw.countries_q()
    regs = bw.regions()
    bw.search(regs)
    bw.grapes()
    bw.facets(regs)
