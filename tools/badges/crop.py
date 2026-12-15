import json, sys, pathlib
from PIL import Image, ImageEnhance, ImageDraw
P = json.load(open(sys.argv[1])); out = pathlib.Path(sys.argv[2]); out.mkdir(exist_ok=True)
tiles = []
for iso, (f, src, name, cx, cy, sf) in P.items():
    im = Image.open(f).convert("RGB"); w, h = im.size; s = int(min(w, h) * sf)
    x = min(max(int(cx * w - s / 2), 0), w - s); y = min(max(int(cy * h - s / 2), 0), h - s)
    im = im.crop((x, y, x + s, y + s)).resize((192, 192), Image.LANCZOS)
    im = ImageEnhance.Sharpness(im).enhance(1.15)
    im.save(out / f"{iso.lower()}.webp", "WEBP", quality=80, method=6)
    m = Image.new("L", (192, 192), 0); ImageDraw.Draw(m).ellipse((0, 0, 191, 191), fill=255)
    c = Image.new("RGB", (192, 192), (40, 30, 30)); c.paste(im, (0, 0), m); tiles.append((iso, c, s))
sheet = Image.new("RGB", (8 * 200, ((len(tiles) + 7) // 8) * 220), (40, 30, 30)); d = ImageDraw.Draw(sheet)
for i, (iso, c, s) in enumerate(tiles):
    sheet.paste(c, ((i % 8) * 200, (i // 8) * 220)); d.text(((i % 8) * 200 + 80, (i // 8) * 220 + 196), f"{iso} {s}px", fill="white")
sheet.save(sys.argv[3], quality=85)
