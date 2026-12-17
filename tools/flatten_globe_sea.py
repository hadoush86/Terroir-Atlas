"""Even out the sea in the shipped globe pictures (app/img/earth, NASA Blue Marble with bathymetry).

The bathymetry shading made deep basins dark navy and shelves pale, which on the round globe read as cut slices
(review, 17 Dec). Water pixels are pulled most of the way towards one ocean colour, keeping 7 % of the original
picture; land and ice are left alone. The top and bottom pixel rows of the polar tiles are set to one ice colour,
because the globe stretches those rows over the poles and differing pixels showed as a pinwheel.
Run once on the original tiles: python3 tools/flatten_globe_sea.py <source dir> <output dir>
"""
import sys, pathlib
import numpy as np
from PIL import Image

SEA = np.array([13, 34, 66], dtype=np.float32)
src, dst = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
# one colour for each pole, from the whole-world tile's edge rows, so every tile's edge matches
w0 = np.asarray(Image.open(src / '0/0/0.jpg').convert('RGB')).astype(np.float32)
NORTH, SOUTH = w0[1:4].mean(axis=(0, 1)), w0[-4:-1].mean(axis=(0, 1))
for f in sorted(src.rglob('*.jpg')):
    z, y = int(f.parts[-3]), int(f.parts[-2])
    a = np.asarray(Image.open(f).convert('RGB')).astype(np.float32)
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    # water: blue clearly above red and not below green; soft edge so coasts do not get a hard rim
    w = np.clip((b - np.maximum(r, g * 0.85) - 4) / 14, 0, 1)
    # very dark bluish pixels are deep sea too (they showed as blotches)
    w = np.maximum(w, ((b >= g) & (g >= r * 0.9) & (np.maximum(np.maximum(r, g), b) < 70)).astype(np.float32))[..., None] * 0.93
    lum = a.mean(axis=2, keepdims=True)
    tex = SEA
    lum = a.mean(axis=2, keepdims=True)
    out = a * (1 - w) + tex * w
    n = 2 ** z
    # Antarctica: the source's sea-ice layer left blocky blue-grey squares inside the white; south of 64 S those become ice
    my = (y + (np.arange(a.shape[0]) + 0.5) / a.shape[0]) / n
    lat = np.degrees(np.arctan(np.sinh(np.pi * (1 - 2 * my))))[:, None]
    ice = ((lat < -64) & (b - r > 4) & (lum[..., 0] > 60)).astype(np.float32)[..., None]
    out = out * (1 - ice) + SOUTH * ice
    if y == 0: out[:3] = NORTH       # top edge: one colour (stretched over the North Pole)
    if y == n - 1: out[-3:] = SOUTH  # bottom edge: one colour (South Pole)
    p = dst / f.relative_to(src); p.parent.mkdir(parents=True, exist_ok=True)
    Image.fromarray(out.clip(0, 255).astype(np.uint8)).save(p, quality=88)
print('done')
