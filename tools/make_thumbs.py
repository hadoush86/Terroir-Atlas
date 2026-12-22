# Round "photos" of each terrain tile: a centre crop of the tile's satellite image, 192 px, for the place strip.
import json, sys, io, pathlib, urllib.request, concurrent.futures as cf
from PIL import Image, ImageEnhance
root = pathlib.Path(sys.argv[1]); web = root / "data/web"; out = web / "thumbs"; out.mkdir(exist_ok=True)
regs = json.loads((web / "regions.json").read_text())
sites = json.loads((web / "tile_sites.json").read_text()); base = {**{t: sites["remote_base"] for t in sites["remote"]}, **{t: sites["third_base"] for t in sites["third"]}}
tiles = sorted({r.get("tile") or r.get("sat") for r in regs if r.get("tile") or r.get("sat")})  # sat: flat satellite views (bake_sat.py)
def one(t):
    dst = out / f"{t}.webp"
    if dst.exists(): return "skip"
    loc = web / "tiles" / t / "image.webp"
    try:
        if loc.exists(): data = loc.read_bytes()
        else:
            req = urllib.request.Request(base[t] + t + "/image.webp", headers={"User-Agent": "terroir-atlas-build"})
            data = urllib.request.urlopen(req, timeout=60).read()
        im = Image.open(io.BytesIO(data)).convert("RGB")
        w, h = im.size; s = int(min(w, h) * 0.62)
        im = im.crop(((w - s) // 2, (h - s) // 2, (w + s) // 2, (h + s) // 2)).resize((192, 192), Image.LANCZOS)
        im = ImageEnhance.Color(im).enhance(1.12); im = ImageEnhance.Contrast(im).enhance(1.06)
        im.save(dst, "WEBP", quality=72, method=6)
        return "ok"
    except Exception as e:
        return f"fail {t} {e}"
with cf.ThreadPoolExecutor(8) as ex:
    res = list(ex.map(one, tiles))
print({k: sum(1 for r in res if r.startswith(k)) for k in ("ok", "skip", "fail")})
print([r for r in res if r.startswith("fail")][:10])
