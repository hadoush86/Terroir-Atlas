#!/usr/bin/env python3
"""Paints a grape's botanical plate as a picture. Everything is worked out from numbers: the grape's own traits
(data/web/grape_plates) over typical ones, and a random source seeded by the grape's id. No picture is read or traced.
Usage: python3 pipeline/src/grape_plates.py --all <file>; python3 pipeline/src/paint_plates.py <file> <grape id> ...   (writes app/img/plates/<id>.webp, about 8 seconds each)
"""
import sys, json, hashlib, math
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
F = np.float32
S = 3                                   # working pixels per plate unit (600 x 700)
W, H = 600 * S, 700 * S
mix = lambda a, b, t: a + (b - a) * t
def sm(a, b, x): x = np.clip((x - a) / (b - a), 0, 1); return x * x * (3 - 2 * x)
def hexc(h): return np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], F) / 255
def blur(a, r): # gaussian by three box passes, float
    r = max(1, int(round(r)))
    for _ in range(3):
        for ax in (0, 1):
            p = np.pad(a, [(r + 1, r) if i == ax else (0, 0) for i in range(a.ndim)], mode='edge')
            c = np.cumsum(p, axis=ax, dtype=np.float64)
            n = a.shape[ax]
            hi = np.take(c, np.arange(2 * r + 1, 2 * r + 1 + n), axis=ax); lo = np.take(c, np.arange(0, n), axis=ax)
            a = ((hi - lo) / (2 * r + 1)).astype(F)
    return a
def noise(rng, h, w, cell, octs=4, gain=.5, sx=1, sy=1):
    out = np.zeros((h, w), F); amp = 1; tot = 0
    for o in range(octs):
        gh, gw = max(2, int(h / (cell * sy)) + 3), max(2, int(w / (cell * sx)) + 3)
        g = Image.fromarray(rng.standard_normal((gh, gw)).astype(F))
        out += amp * np.asarray(g.resize((w, h), Image.BICUBIC)); tot += amp * amp
        amp *= gain; cell = max(1.0, cell / 2)
    return out / math.sqrt(tot)
def tile(seed, cell, sx=1, n=1024, p=1.6): # repeating texture: noise shaped in the frequency plane, so it has no seam
    g = np.fft.fft2(np.random.default_rng(seed).standard_normal((n, n))); fy, fx = np.meshgrid(np.fft.fftfreq(n) * n, np.fft.fftfreq(n) * n, indexing='ij')
    f = np.hypot(fx * sx, fy) * cell / n; a = np.real(np.fft.ifft2(g * f / (1 + f ** 2) ** p)); return (a / a.std()).astype(F)
def ramp(stops, x): # stops: [(pos, colour)]
    p = [s[0] for s in stops]; return np.stack([np.interp(x, p, [s[1][i] for s in stops]) for i in range(3)], -1).astype(F)
def spline(pts, n=200):
    p = np.array(pts, float); p = np.vstack([2 * p[0] - p[1], p, 2 * p[-1] - p[-2]]); out = []
    m = len(p) - 3
    for i in range(m):
        a, b, c, d = p[i:i + 4]; t = np.linspace(0, 1, max(2, n // m), endpoint=(i == m - 1))[:, None]
        out.append(.5 * ((2 * b) + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (-a + 3 * b - 3 * c + d) * t ** 3))
    return np.vstack(out)

TYPICAL = dict(leaf=5, blade='pentagonal', lobes=5, cut=5, sinus='open', teeth=5, bunch=5, form='conical', wings=1, dense=5, berry=4, shape='round')
SHAPES = {'flat': 1.1, 'round': 1, 'short oval': .9, 'blunt oval': .88, 'egg-shaped': .84, 'oval': .8, 'long': .66}
BLADES = {'pentagonal': [1, .9, .74, .58], 'round': [.92, .95, .92, .82], 'wedge': [1, .98, .55, .34], 'heart': [1.1, .74, .74, .74], 'kidney': [.74, .95, 1, .84]}
C = lambda *a: [hexc(x) for x in a]
# dark, body, light, bloom, blush (patches), rim
SKIN = {
 'noir': dict(ramp=[(0, '#0d0e22'), (.22, '#20254f'), (.45, '#3a4279'), (.7, '#6771a8'), (1, '#a3aed6')], bloom='#b9c6e4', blush='#5b2247', rim='#8c92bd', edge='#15132b', b=.68),
 'rouge': dict(ramp=[(0, '#34121f'), (.22, '#6d2c40'), (.45, '#a05468'), (.7, '#c98a96'), (1, '#e8c3c1')], bloom='#e9d3dc', blush='#b98a6a', rim='#dba39c', edge='#421525', b=.44),
 'violet': dict(ramp=[(0, '#1f0f22'), (.22, '#43264f'), (.45, '#694a7c'), (.7, '#977ba4'), (1, '#c9b3cc')], bloom='#c6c3e2', blush='#8a3f52', rim='#b592b4', edge='#27122b', b=.66),
 'rose': dict(ramp=[(0, '#5a2426'), (.25, '#94484a'), (.5, '#c47a70'), (.75, '#dfa48f'), (1, '#f2cdb4')], bloom='#f4dcd8', blush='#c2b264', rim='#f0bfa0', edge='#6b2c2c', b=.3),
 'gris': dict(ramp=[(0, '#37222f'), (.25, '#634656'), (.5, '#91717f'), (.75, '#b799a0'), (1, '#dcc6c4')], bloom='#dcd6e4', blush='#a98a5c', rim='#d2b2a8', edge='#3f2835', b=.45),
 'blanc': dict(ramp=[(0, '#35430f'), (.2, '#7f8f3c'), (.42, '#b4c169'), (.68, '#d5de9b'), (1, '#edf1c6')], bloom='#eff4e2', blush='#c3ad62', rim='#e6eda9', edge='#56681f', b=.32),
}

class Plate:
    def __init__(s, gid, colour, own):
        colour = own.get('tone') or colour      # tone: dark red-violet skin (code 5 of OIV 225), between red and blue-black
        s.id, s.t, s.skin = gid, {**TYPICAL, **own}, SKIN[colour]; s.colour = colour; q = hexc(s.skin['ramp'][1][1]); s.tint = (q / q.max()) ** 1.25 * (.42 if colour in ('blanc', 'rose') else .22)
        s.rng = np.random.default_rng(int.from_bytes(hashlib.sha256(gid.encode()).digest()[:8], 'big'))
        s.img = np.ones((H, W, 3), F); s.a = np.zeros((H, W), F)
        s.tex = tile(7, 20, p=1.25)     # fine pigment texture
        s.tex2 = tile(8, 60, p=1.5)
        s.stroke = tile(9, 6, sx=7, p=1.5)  # long thin brush marks
    def samp(s, tex, u, v):
        a, b = np.floor(u), np.floor(v); p, q = (u - a).astype(F), (v - b).astype(F); a, b = a.astype(int) % 1024, b.astype(int) % 1024; c, d = (a + 1) % 1024, (b + 1) % 1024
        return (tex[b, a] * (1 - p) + tex[b, c] * p) * (1 - q) + (tex[d, a] * (1 - p) + tex[d, c] * p) * q
    def put(s, y0, x0, rgb, al):
        h, w = al.shape; Y0, X0 = max(0, y0), max(0, x0); Y1, X1 = min(H, y0 + h), min(W, x0 + w)
        if Y1 <= Y0 or X1 <= X0: return
        sl = np.s_[Y0 - y0:Y1 - y0, X0 - x0:X1 - x0]; d = np.s_[Y0:Y1, X0:X1]; q = al[sl][..., None]
        s.img[d] = s.img[d] * (1 - q) + rgb[sl] * q; s.a[d] = np.maximum(s.a[d], al[sl])
    def shade(s, y0, x0, k, tint=(.10, .09, .16)): # darken only what is already painted
        h, w = k.shape; Y0, X0 = max(0, y0), max(0, x0); Y1, X1 = min(H, y0 + h), min(W, x0 + w)
        if Y1 <= Y0 or X1 <= X0: return
        q = (k[Y0 - y0:Y1 - y0, X0 - x0:X1 - x0] * s.a[Y0:Y1, X0:X1])[..., None]; d = np.s_[Y0:Y1, X0:X1]
        s.img[d] *= 1 - q * (1 - np.array(tint, F))
    # ---- a round stem along a curve: r is a function of 0..1
    def tube(s, pts, r, stops, bark=0, shadow=.35, nodes=()):
        P = spline(pts, 400) * S; L0 = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]); n = int(max(24, L0[-1] / 1.3)); g = np.linspace(0, L0[-1], n); P = np.stack([np.interp(g, L0, P[:, 0]), np.interp(g, L0, P[:, 1])], -1); u = np.linspace(0, 1, n); R = np.array([r(x) for x in u]) * S
        for q, k, wd in nodes: R = R * (1 + k * np.exp(-((u - q) / wd) ** 2))
        T = np.gradient(P, axis=0); T /= np.linalg.norm(T, axis=1)[:, None] + 1e-9; L = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))])
        m = R.max() + 8 * S; x0, y0 = (P.min(0) - m).astype(int); x1, y1 = (P.max(0) + m).astype(int)
        best = np.full((y1 - y0, x1 - x0), 1e9, F); idx = np.zeros(best.shape, int)
        for i in range(n):
            q = int(R[i] + 6); cx, cy = P[i] - (x0, y0); a, b, c, d = int(max(0, cy - q)), int(cy + q + 1), int(max(0, cx - q)), int(cx + q + 1)
            yy, xx = np.ogrid[a:min(b, best.shape[0]), c:min(d, best.shape[1])]; ds = (xx - cx) ** 2 + (yy - cy) ** 2
            v = best[a:b, c:d]; g = ds < v; v[g] = ds[g]; idx[a:b, c:d][g] = i
        hit = best < 1e8; yy, xx = np.mgrid[0:best.shape[0], 0:best.shape[1]].astype(F)
        dx, dy = xx + x0 - P[idx, 0], yy + y0 - P[idx, 1]; e = (dx * -T[idx, 1] + dy * T[idx, 0]) / R[idx]; ln = L[idx]
        rad = np.sqrt(best) / R[idx]; wob = 0
        if bark: wob = .05 * s.samp(s.tex2, ln * .8, e * 2 + 300)
        along = dx * T[idx, 0] + dy * T[idx, 1]
        if bark: hit = hit & ~((idx == 0) & (along < -1 - 2.5 * s.samp(s.tex, e * 40 + 90, e * 0 + 7))) & ~((idx == n - 1) & (along > 1 + 2.5 * s.samp(s.tex, e * 40, e * 0 + 7)))
        al = np.where(hit, 1 - sm(1 - 1.6 / R[idx], 1 + .6 / R[idx], rad + wob * .6), 0).astype(F)
        nx, ny = -T[idx, 1] * e, T[idx, 0] * e; nz = np.sqrt(np.clip(1 - e * e, 0, 1))
        l = np.clip(nx * -.42 + ny * -.62 + nz * .66, -1, 1); l = .5 + .46 * l
        g1 = s.samp(s.stroke, ln * 1.1 + 40, e * 13 * S / 3 + 500); g2 = s.samp(s.tex, ln, e * 30 + 200)
        l = l + g1 * (.045 + .09 * bark) + g2 * .035
        if bark: l = l - .30 * sm(.7, 1.5, s.samp(s.stroke, ln * .9 + 700, e * 34 + 90)) + .10 * sm(.8, 1.7, s.samp(s.stroke, ln * .7 + 100, e * 22 + 400)); l = np.where((idx < 5) | (idx > n - 6), l + .2, l)
        l = l - .25 * sm(.72, 1, np.abs(e)) * (e * 0 + 1) + .10 * sm(.8, .95, nx * .5 + ny * .6)
        col = ramp([(a, hexc(b)) for a, b in stops], np.clip(l, 0, 1))
        if shadow: 
            k = blur(al, 3 * S); s.shade(y0 + 4 * S, x0 + 3 * S, k * shadow)
        s.put(y0, x0, col, al); return P

    # ---- leaf
    def outline(s, size, rng):
        t = s.t; B = BLADES[t['blade']]; n = t['lobes']; deep = (t['cut'] - 1) / 8
        up = .04 if n == 1 else mix(.09, .46, deep) if n == 3 else mix(.10, .56, deep)
        low = .03 if n <= 3 else mix(.05, .45, deep); extra = mix(.2, .44, deep) if n == 7 else 0
        pet = {'wide': 74, 'open': 36, 'narrow': 17, 'closed': 5, 'overlapping': 3}[t['sinus']]
        j = lambda k: (rng.random() - .5) * k
        tips = {}; sides = []
        for sd in (1, -1):
            T = [(j(3) if sd == 1 else None, B[0]), (sd * (54 + j(6)), B[1] * (1 + j(.07))), (sd * (103 + j(7)), B[2] * (1 + j(.08))), (sd * min(146 + j(6), 168 - pet / 2), B[3] * (1 + j(.08)))]
            if sd == -1: T[0] = (sides[0][0][0][0], B[0])
            V = [(sd * (27 + j(4)), (B[0] + B[1]) * .479 * (1 - up * (1 + j(.14)))), (sd * (79 + j(4)), (B[1] + B[2]) * .488 * (1 - low * (1 + j(.16)))), (sd * (126 + j(4)), (B[2] + B[3]) * .493 * (1 - extra))]
            sides.append((T, V, (sd * (180 - pet / 2), B[3] * .80)))
        def env(sd):
            T, V, end = sides[0 if sd == 1 else 1]; k = [T[0], V[0], T[1], V[1], T[2], V[2], T[3], end]; A, R = [], []
            for i in range(7):
                (a0, r0), (a1, r1) = k[i], k[i + 1]; u = np.arange(60) / 60
                v = u if i % 2 == 0 else 1 - u; tp, nt = (r0, r1) if i % 2 == 0 else (r1, r0)   # 0 = lobe tip, 1 = notch
                sh = max(nt, tp * mix(.86, .72, deep)); q = mix(tp, sh, v ** .85) - (sh - nt) * sm(.52, 1.0, v) ** 1.15     # a full shoulder, then a narrow round notch
                A.append(mix(a0, a1, u)); R.append(q)
            return np.append(np.concatenate(A), end[0]), np.append(np.concatenate(R), end[1])
        s.env = {sd: env(sd) for sd in (1, -1)}
        pol = lambda a, r: np.stack([np.sin(np.radians(a)) * r * size, -np.cos(np.radians(a)) * r * size], -1)
        bite = mix(.040, .116, (t['teeth'] - 1) / 8); step = mix(.10, .15, (t['teeth'] - 1) / 8); poly = {}; s.teeth = []
        for sd in (1, -1):
            a, r = s.env[sd]; p = pol(a, r); L = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(p, axis=0), axis=1))]) / size
            nrm = np.gradient(p, axis=0); nrm = np.stack([nrm[:, 1], -nrm[:, 0]], -1) * -sd; nrm /= np.linalg.norm(nrm, axis=1)[:, None] + 1e-9
            c = pol(a, r); nrm *= np.sign((nrm * c).sum(1))[:, None]
            at = lambda d: (np.array([np.interp(d, L, p[:, 0]), np.interp(d, L, p[:, 1])]), np.array([np.interp(d, L, nrm[:, 0]), np.interp(d, L, nrm[:, 1])]))
            tipd = [np.interp(abs(x[0]), np.abs(a), L) if abs(x[0]) > 5 else 0 for x in sides[0 if sd == 1 else 1][0]]
            notchd = [(np.interp(abs(v[0]), np.abs(a), L), q) for v, q in zip(sides[0 if sd == 1 else 1][1], (up, low, extra))]
            d = 0; out = []; end = L[-1]; big = True
            while d < end - .02:
                big = rng.random() < .42; w = step * (1.14 if big else .82) * mix(.86, 1.14, rng.random()); w = min(w, end - d)
                for q in tipd:                         # a lobe always ends in its own long tooth
                    if not d < q < d + w + .6 * step: continue
                    if q - d > 1.15 * step: w = q - d - .6 * step; break              # leave room for a full tooth at the tip
                    w = (q - d) / .55; big = True; break
                h = bite * (1.22 if big else .84) * mix(.82, 1.18, rng.random())
                if min(abs(d + w * .5 - q) for q in tipd) < .05: h *= 1.3
                if abs(d - end) < .06: h *= .4
                h *= min(1, (w / step) ** .8 * 1.15)                       # a narrow tooth is a short one, so no lone spikes
                for q, dp in notchd: h *= float(1 - sm(.04, .2, dp) * (1 - sm(.05, .13, abs(d + w * .5 - q))))
                k = (np.interp(d + w, L, r) - np.interp(d, L, r)) / w; h *= float(1 - .97 * sm(.35, .8, abs(k)))   # few teeth inside a notch
                # teeth lean towards the lobe tip: slow outer flank, short steep one
                near = min(tipd, key=lambda q: abs(q - d - w / 2)); lean = .34 if near < d + w * .5 else .66
                b0, n0 = at(d); bm, nm = at(d + w * lean); b1, n1 = at(d + w)
                tip = bm + nm * h * size
                for v in np.linspace(0, 1, 7)[:-1]: out.append(mix(b0, tip, v) + nm * size * h * .20 * math.sin(math.pi * v))
                for v in np.linspace(0, 1, 7)[:-1]: out.append(mix(tip, b1, v) + nm * size * h * .13 * math.sin(math.pi * v))
                s.teeth.append((d + w * lean, sd, tip * .985, big)); d += w
            out.append(at(end)[0]); poly[sd] = out
        # base: from the two lower corners back to the point where the stalk joins
        nz = np.array([0, size * .03]); e1, e2 = poly[1][-1], poly[-1][-1]
        # the opening where the stalk joins: a rounded bottom, then the edges run out to the two lower corners (or meet, when it is closed)
        wb, mid, off = {'wide': (.085, 0, 0), 'open': (.075, 0, 0), 'narrow': (.055, 0, 0), 'closed': (.050, .006, .006), 'overlapping': (.044, .0022, -.034)}[t['sinus']]
        def back(e):
            sd = math.copysign(1, e[0]); ex = abs(e[0]) / size; out = []
            for v in np.linspace(0, 1, 40)[1:]:
                w = mix(ex, wb, sm(.0, .75, v)) if not mid else mix(mix(ex, mid, sm(0, .16, v)), wb, sm(.52, .74, v))
                if v > .72: w *= math.sqrt(max(0, 1 - ((v - .72) / .28) ** 2))
                out.append(np.array([sd * w * size + off * size * math.sin(math.pi * v), mix(e[1], nz[1], v)]))
            return out
        ring = np.array(poly[1] + back(e1) + back(e2)[::-1] + poly[-1][::-1]); ring = np.vstack([ring, ring[:1]])
        L = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(ring, axis=0), axis=1))]); n = 2400; g = np.arange(n) * L[-1] / n
        ring = np.stack([np.interp(g, L, ring[:, i]) for i in (0, 1)], -1); w = max(1, .0052 * size / (L[-1] / n)); f = np.fft.fftfreq(n)
        ring = np.fft.ifft(np.fft.fft(ring, axis=0) * np.exp(-2 * (np.pi * f * w) ** 2)[:, None], axis=0).real     # soft corners, as a brush leaves them
        return list(ring), sides
    def leaf(s, at, size, rot):
        """rot: degrees the middle lobe is turned from straight up."""
        rng = np.random.default_rng(s.rng.integers(1 << 31)); size *= S; at = np.array(at) * S
        poly, sides = s.outline(size, rng); c, n = math.cos(math.radians(rot)), math.sin(math.radians(rot)); M = np.array([[c, n], [-n, c]])
        # a gentle bend of the whole blade, so it does not look stamped out
        k1, k2, ph = rng.uniform(-.05, .05), rng.uniform(.012, .022), rng.uniform(0, 6)
        def warp(p):
            p = np.atleast_2d(np.array(p, float)); q = p / size; r = np.hypot(q[:, 0], q[:, 1])
            x = q[:, 0] + k1 * q[:, 1] ** 2 + k2 * np.sin(q[:, 1] * 5 + ph) * r; y = q[:, 1] + k2 * np.sin(q[:, 0] * 6 + ph * 2) * r
            return np.stack([x, y], -1) * size @ M + at
        pw = warp(poly); m = 14 * S; x0, y0 = (pw.min(0) - m).astype(int); x1, y1 = (pw.max(0) + m).astype(int); w, h = x1 - x0, y1 - y0
        im = Image.new('L', (w * 2, h * 2)); ImageDraw.Draw(im).polygon([tuple((q - (x0, y0)) * 2) for q in pw], fill=255)
        mask = np.asarray(im.resize((w, h), Image.LANCZOS), F) / 255
        # veins
        edge = lambda a: float(np.interp(abs(a), np.abs(s.env[1 if a >= 0 else -1][0]), s.env[1 if a >= 0 else -1][1]))
        pol = lambda a, r: np.array([math.sin(math.radians(a)) * r * size, -math.cos(math.radians(a)) * r * size])
        veins = []   # (points, start width, end width, order)
        mains = [(sides[0][0][0][0], 1.)] + [(sd[0][i][0], q) for sd in sides for i, q in ((1, .92), (2, .74), (3, .5))]
        for a, wt in mains:
            r = edge(a) * 1.02; bd = -math.copysign(rng.uniform(5, 11), a) if abs(a) > 8 else rng.uniform(-3.5, 3.5); wv = rng.uniform(.8, 1.8) * (1 if rng.random() < .5 else -1); wp = rng.uniform(0, 6)
            dev = lambda u: a + bd * (1 - u) ** 1.4 + wv * math.sin(wp + u * 7) * (1 - u); pts = np.array([pol(dev(u), r * u) for u in np.linspace(0, 1, 40)]); veins.append((pts, 4.2 * wt, .9 * wt, 1))
            k = {1.: 7, .92: 6, .74: 5, .5: 3}[wt]
            for i in range(k):
                for sd in (-1, 1):
                    u = .16 + (i + (.45 if sd > 0 else 0) + rng.uniform(-.13, .13)) * .76 / k; b = pol(dev(u), r * u)
                    ang = a + sd * (mix(58, 42, u) + rng.uniform(-5, 5)); cv = rng.uniform(22, 36); w1, w2 = rng.uniform(-4, 4), rng.uniform(0, 6); g = [b]; p = b.copy(); st = size * .012; lenmax = r * mix(.62, .22, u) * (1.15 if wt > .7 else .8)
                    for q in range(int(lenmax * size / st)):
                        v_ = q * st / (lenmax * size); aa = ang - sd * cv * v_ + w1 * math.sin(w2 + v_ * 9); p = p + st * np.array([math.sin(math.radians(aa)), -math.cos(math.radians(aa))])
                        th = math.degrees(math.atan2(p[0], -p[1])); rr = np.hypot(*p) / size
                        if rr > edge(th) * 1.0: break
                        # stop half way to the next main vein
                        o = min((abs(((th - x[0] + 180) % 360) - 180) for x in mains if x[0] != a), default=99); me = abs(((th - a + 180) % 360) - 180)
                        if me > o * .90 and rr < edge(th) * .93: break
                        g.append(p.copy())
                    if len(g) > 5:
                        g = np.array(g); veins.append((g, 1.9 * wt ** .5, .55, 2))
                        for f in (rng.uniform(.42, .56), rng.uniform(.64, .8)):     # small forks towards the teeth
                            z = int(len(g) * f); dr = g[min(z + 1, len(g) - 1)] - g[z - 1]; fa = math.atan2(dr[1], dr[0]) + (sd if f != .55 else -sd) * math.radians(rng.uniform(30, 42)); ln = size * rng.uniform(.07, .11) * (1.15 - f * .5)
                            veins.append((np.array([g[z] + ln * v * np.array([math.cos(fa), math.sin(fa)]) for v, fa in zip(np.linspace(0, 1, 12), fa - sd * np.linspace(0, .28, 12))]), .95, .3, 3))
        # nearest vein of the first two orders for every pixel, by brute force on a half grid
        pt, tn, ss, od, vid = [], [], [], [], []
        vw = []
        for vi, (p, a, b, o) in enumerate(veins):
            q = warp(p); vw.append(q)
            if o > 2: continue
            L = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(q, axis=0), axis=1))]); N = max(3, int(L[-1] / (3 * S))); g = np.linspace(0, L[-1], N)
            q2 = np.stack([np.interp(g, L, q[:, 0]), np.interp(g, L, q[:, 1])], -1); T = np.gradient(q2, axis=0); T /= np.linalg.norm(T, axis=1)[:, None] + 1e-9
            pt.append(q2); tn.append(T); ss.append(g + vi * 977); od.append(np.full(N, o)); vid.append(np.full(N, vi))
        pt, tn, ss, od, vid = np.vstack(pt).astype(F), np.vstack(tn).astype(F), np.concatenate(ss).astype(F), np.concatenate(od), np.concatenate(vid)
        hh, hw = (h + 1) // 2, (w + 1) // 2; gy, gx = np.mgrid[0:hh, 0:hw]; X = (gx * 2 + x0).astype(F).ravel(); Y = (gy * 2 + y0).astype(F).ravel(); mk = mask[::2, ::2].ravel() > .003
        jj = np.where(mk)[0]; near = np.zeros(hh * hw, int); nmain = np.zeros(hh * hw, int); mi = np.where(od == 1)[0]
        for i in range(0, len(jj), 6000):
            q = jj[i:i + 6000]; d2 = (X[q, None] - pt[None, :, 0]) ** 2 + (Y[q, None] - pt[None, :, 1]) ** 2; near[q] = d2.argmin(1); nmain[q] = mi[d2[:, mi].argmin(1)]
        up = lambda a: np.repeat(np.repeat(a.reshape(hh, hw), 2, 0), 2, 1)[:h, :w]
        near, nmain = up(near), up(nmain); yy, xx = np.mgrid[y0:y1, x0:x1].astype(F)
        def rel(ix): dx, dy = xx - pt[ix, 0], yy - pt[ix, 1]; return dx * tn[ix, 0] + dy * tn[ix, 1] + ss[ix], dx * -tn[ix, 1] + dy * tn[ix, 0]
        sl, dl = rel(near); _, dm = rel(nmain); ad = np.abs(dl); fr = lambda c, o=4, g=.5: noise(rng, h, w, c * S, o, g)
        # vein drawing: distance layers from stroked lines
        def strokes(ords, wk, extra=0):
            im = Image.new('L', (w * 2, h * 2)); dr = ImageDraw.Draw(im)
            for q, (p, a, b, o) in zip(vw, veins):
                if o not in ords: continue
                q = (q - (x0, y0)) * 2; N = len(q)
                for i in range(N - 1):
                    r = (mix(a, b, i / N) * wk + extra) * S * .5; 
                    dr.line([tuple(q[i]), tuple(q[i + 1])], fill=255, width=max(1, int(round(2 * r)))); dr.ellipse([q[i, 0] - r, q[i, 1] - r, q[i, 0] + r, q[i, 1] + r], fill=255)
            return np.asarray(im.resize((w, h), Image.LANCZOS), F) / 255
        v12, v3 = strokes((1, 2), 1), strokes((3,), 1); wide = strokes((1, 2), 1.5, 1.4)
        # cross veins: rungs between the side veins, bent and broken by noise, then a finer net of cells
        n1, n2, n3 = fr(16), fr(7), fr(30)
        rung = np.abs(((sl / (6.6 * S) + n1 * .55 + ad / (30 * S) + n3 * .5) % 1) - .5) * 6.6 * S
        def cells(c, wob):
            u = xx / (c * S) + n2 * wob; v = yy / (c * S) + n1 * wob; iu, iv = np.floor(u), np.floor(v); f1 = np.full(u.shape, 9, F); f2 = f1.copy(); val = np.zeros(u.shape, F)
            jt = rng.random((64, 64, 3)).astype(F)
            for a in (-1, 0, 1):
                for b in (-1, 0, 1):
                    q = jt[((iv + b).astype(int)) % 64, ((iu + a).astype(int)) % 64]; d = np.sqrt((iu + a + q[..., 0] - u) ** 2 + (iv + b + q[..., 1] - v) ** 2)
                    g = d < f1; f2 = np.where(g, f1, np.minimum(f2, d)); val = np.where(g, q[..., 2], val); f1 = np.where(g, d, f1)
            return f1, f2 - f1, val
        f1, e1, c1 = cells(5.6, .16); _, e2, c2 = cells(2.5, .12)
        # height: blade raised between veins, puckered in each cell; light from upper left
        rel_h = 3.6 * S * (1 - np.exp(-ad / (6.5 * S))) + 1.0 * S * sm(0, 2.2 * S, rung) + .7 * S * sm(0, .5, e1) + .16 * S * sm(0, .4, e2) + 7 * S * np.sin(np.clip(np.abs(dm) / (34 * S), 0, 1.6)) + 9 * S * fr(75, 2)
        hb = blur(rel_h.astype(F), .55 * S); gy_, gx_ = np.gradient(hb); lum = (gx_ * -.62 + gy_ * -.72) * -1; lum = lum / (np.sqrt(1 + gx_ ** 2 + gy_ ** 2))
        lum = np.clip(-(gx_ * -.62 + gy_ * -.72) * -1, -1.2, 1.2)
        big = fr(60, 3); mid = fr(20, 4); fine = fr(1.6, 2); speck = noise(rng, h, w, 1.6, 1)
        l = .575 + .25 * lum + .12 * big + .075 * mid + .028 * fine + .02 * speck + .05 * (c1 - .5) + .03 * (c2 - .5)
        # darker wash gathers beside the veins and in the cross veins, as wet paint does
        l -= .13 * np.exp(-((ad - 2.4 * S) / (2.6 * S)) ** 2) * sm(-.6, .9, mid + big * .5)
        l -= .16 * (1 - sm(0, .9 * S, rung)) * sm(-.5, .7, n2 + .5) + .10 * (1 - sm(.0, .11, e1)) * sm(-.7, .4, mid + .4) + .05 * (1 - sm(0, .1, e2))
        ed = blur(mask, 2.2 * S); l += .05 * sm(.95, .6, ed); l += .10 * sm(.35, 1.0, np.abs(dm) / (60 * S)) * sm(0, 1, big)
        col = ramp([(0, hexc('#14290f')), (.18, hexc('#264a1b')), (.36, hexc('#467037')), (.52, hexc('#6a964d')), (.68, hexc('#92b56c')), (.84, hexc('#bad196')), (1, hexc('#dbe6ba'))], np.clip(l, 0, 1))
        warm = sm(.4, 2, fr(45, 3))[..., None]; cool = sm(.5, 2, fr(38, 3))[..., None]
        col = col * (1 - .34 * warm) + col * np.array([1.18, 1.04, .62], F) * .34 * warm; col = col * (1 - .4 * cool) + col * np.array([.80, .97, 1.08], F) * .4 * cool
        # veins: pale line, shaded on the side away from the light
        sh = np.roll(np.roll(blur(wide, .8 * S), int(1.0 * S), 0), int(.8 * S), 1) * (1 - v12); col *= (1 - .48 * sh)[..., None]
        vcol = ramp([(0, hexc('#8fae5a')), (.5, hexc('#bfd18a')), (1, hexc('#e6ecc0'))], np.clip(.55 + .25 * mid * .5 + .25 * lum + .1 * fine, 0, 1))
        va = (v12 * .92)[..., None]; col = col * (1 - va) + vcol * va; va = (v3 * .4)[..., None]; col = col * (1 - va) + vcol * va
        # margin: an uneven dark line with a thin light one inside
        rim = np.clip(mask - np.asarray(Image.fromarray((mask * 255).astype(np.uint8)).filter(ImageFilter.MinFilter(5)), F) / 255, 0, 1); k = np.clip(.5 + .3 * mid, .1, .95) * rim; col = col * (1 - k[..., None]) + hexc('#2c4a1c') * k[..., None]
        s.put(y0, x0, np.clip(col, 0, 1), mask); return warp([[0, 0]])[0] / S

    # ---- bunch
    def bunch(s, cx, top, bottom):
        t = s.t; rng = np.random.default_rng(s.rng.integers(1 << 31)); ln = mix(235, 455, (t['bunch'] - 1) / 8); br = mix(11.5, 27, (t['berry'] - 1) / 8)
        wide = float(np.clip(ln * {'cylindrical': .2, 'conical': .285, 'funnel': .29}[t['form']], br * 2.3, 118))
        def prof(u):
            cap = np.sqrt(1 - (1 - np.clip(u / .2, 0, 1)) ** 2); tail = np.sqrt(np.clip((1 - u) / .14, 0, 1))
            f = 1 - .12 * u if t['form'] == 'cylindrical' else 1 - .66 * u if t['form'] == 'conical' else np.where(u < .3, 1 - .3 * u, .91 * mix(.72, .42, (u - .3) / .7))
            return wide * f * (.3 + .7 * cap) * (.25 + .75 * tail)
        S0 = -1 if rng.random() < .5 else 1; wn = (1 if rng.random() < .5 else 2) if t['wings'] == 1.5 else int(t['wings'])
        parts = [(0, 0, ln, 0, prof)]
        for i in range(min(wn, 3)):
            q = [.42, .33, .27][i]; sd = S0 * [1, -1, 1][i]; l = ln * q; parts.append((sd * wide * .55, ln * [.06, .09, .22][i], l, sd * 30, lambda u, l=l: l * .33 * (1 - .5 * u) * np.sqrt(np.clip(u / .14, 0, 1)) * np.sqrt(np.clip((1 - u) / .2, 0, 1))))
        sp = mix(1.10, .93, (t['dense'] - 1) / 8) * 2 * br; Ps, Pt = [], []
        fill = mix(.47, .54, (t['dense'] - 1) / 4) if t['dense'] < 5 else mix(.34, .74, (t['dense'] - 1) / 8)      # a loose bunch still hides most of its stalk
        for pi, (px, py, l, tilt, pf) in enumerate(parts):
            us = np.linspace(0, 1, 200); vol = np.trapezoid(np.pi * np.maximum(0, pf(us)) ** 2, us * l); N = int(max(4, fill * vol / (4 / 3 * np.pi * br ** 3)))
            u = rng.choice(us, N, p=(pf(us) + 1e-6) ** 2 / ((pf(us) + 1e-6) ** 2).sum()); a = rng.uniform(0, 2 * np.pi, N); r = pf(u) * np.sqrt(rng.uniform(.25, 1, N))
            loc = np.stack([np.cos(a) * r, u * l, np.sin(a) * r], -1); Ps.append(loc); Pt.append(np.full(N, pi))
        loc = np.vstack(Ps); part = np.concatenate(Pt); T = np.array([p[:4] for p in parts], float); c, n = np.cos(np.radians(T[part, 3])), np.sin(np.radians(T[part, 3]))
        P = np.stack([T[part, 0] + loc[:, 0] * c + loc[:, 1] * n, T[part, 1] + loc[:, 1] * c - loc[:, 0] * n, loc[:, 2]], -1)
        # settle: berries push each other apart and are held in by the shape of the bunch
        for it in range(260):
            D = P[:, None] - P[None]; d = np.sqrt((D ** 2).sum(-1)) + np.eye(len(P)) * 1e6; ov = np.clip(sp - d, 0, None); P = P + (D / d[..., None] * ov[..., None]).sum(1) * .30
            x, y = P[:, 0] - T[part, 0], P[:, 1] - T[part, 1]; lx, ly = x * c - y * n, x * n + y * c; r = np.hypot(lx, P[:, 2]) + 1e-6
            for pi, (px, py, l, tilt, pf) in enumerate(parts):
                g = part == pi; lim = np.maximum(pf(np.clip(ly[g] / l, 0, 1)), br * .15); f = np.minimum(1, lim / r[g]); f = mix(1, f, .5) * (.998 if t['dense'] > 4 else 1); lx[g] *= f; P[g, 2] *= f; ly[g] = np.clip(ly[g], 0, l)
            P[:, 0], P[:, 1] = T[part, 0] + lx * c + ly * n, T[part, 1] - lx * n + ly * c
        g = part == 0; P[g, 1] += br * 1.5 * np.clip(np.abs(P[g, 0]) / wide, 0, 1) ** 2 * (1 - np.clip(P[g, 1] / (ln * .4), 0, 1))    # shoulders fall away from the stalk
        P = P + rng.normal(0, br * .06, P.shape)
        # no berry hangs in the air: small groups that touch nothing are left out
        near = np.hypot(P[:, None, 0] - P[None, :, 0], P[:, None, 1] - P[None, :, 1]) < 2.02 * br; lab = np.arange(len(P))
        for _ in range(len(P)):
            q = np.where(near, lab[None], len(P)).min(1)
            if (q == lab).all(): break
            lab = q
        cnt = np.bincount(lab, minlength=len(P)); lone = near.sum(1) - 1 < 2; g = (cnt[lab] > 5) & ~lone; P, part = P[g], part[g]
        k = min(1, (bottom - top) / (P[:, 1].max() + br)); s.k = k
        zmax = P[:, 2].max(); order = np.argsort(P[:, 2]); q = SHAPES[t['shape']]
        X = P * k; X[:, 0] += cx; X[:, 1] += top; R = br * k
        # stems inside the bunch
        green = [(0, '#2f3a14'), (.3, '#5f6d2b'), (.55, '#8c9a48'), (.8, '#b9c277'), (1, '#dfe2ac')]
        s.tube([(cx, top - 4), (cx + 2, top + ln * k * .3), (cx - 2, top + ln * k * .6), (cx, top + (P[:, 1].max() - br * 1.2) * k)], lambda u: 3.4 * (1 - .55 * u), green)
        for pi, (px, py, l, tilt, pf) in enumerate(parts):
            if pi == 0 or (part == pi).sum() < 4: continue
            l = min(l, (P[part == pi, 1].max() - py) * 1.1)
            s.tube([(cx, top - 8), (cx + px * k * .55, top + (py - 14) * k), (cx + px * k, top + (py + 4) * k), (cx + (px + math.sin(math.radians(tilt)) * l * .6) * k, top + (py + l * .6) * k)], lambda u: 2.8 * (1 - .5 * u), green)
        for i in order: # stalks of the berries first where they can be seen
            if P[i, 2] < 0 or (t['dense'] > 5 and P[i, 1] > br * 2): continue
            px, py, l, tilt, pf = parts[part[i]]; y = max(P[i, 1] - br * 2.4, py - 6); sx = T[part[i], 0] + (y - T[part[i], 1]) * math.tan(math.radians(tilt)) * .9
            s.tube([(cx + sx * k, top + y * k), (cx + mix(sx, P[i, 0], .6) * k, top + (y + (P[i, 1] - y) * .25) * k), (X[i, 0], X[i, 1] - R * .8)], lambda u: 1.15 + .5 * u ** 6, green, shadow=.2)
        depth = np.clip((P[:, 2] + zmax * .75) / (zmax * 1.6), 0, 1)
        for i in order:
            if P[i, 2] < -zmax * .8: continue
            out = np.array([P[i, 0] - 0, P[i, 1] * 0 + br * 1.7, P[i, 2]]); s.berry(X[i, 0], X[i, 1], R * float(np.clip(rng.normal(1, .07), .82, 1.13)), q, out / np.linalg.norm(out), depth[i], rng)
        return X, R
    def berry(s, x, y, r, q, ax, dep, rng):
        """ax: direction of the berry's lower end; q: width to length."""
        K = s.skin; r *= S; x *= S; y *= S; ax = ax + rng.normal(0, .16, 3); ax /= np.linalg.norm(ax); rl, rs = r * q ** -.5, r * q ** .5
        m = int(max(rl, rs) * 1.55 + 4); x0, y0 = int(x) - m, int(y) - m; yy, xx = np.mgrid[y0:y0 + 2 * m + 1, x0:x0 + 2 * m + 1].astype(F); px, py = xx - x, yy - y
        A = np.eye(3) / rs ** 2 + np.outer(ax, ax) * (1 / rl ** 2 - 1 / rs ** 2)
        b = A[0, 2] * px + A[1, 2] * py; c = A[0, 0] * px ** 2 + 2 * A[0, 1] * px * py + A[1, 1] * py ** 2 - 1; dis = b * b - A[2, 2] * c
        e2 = np.clip(1 - dis / A[2, 2], 0, None); e = np.sqrt(e2)               # 0 centre, 1 edge
        al = 1 - sm(1 - 1.3 / r, 1 + .9 / r, e); z = (-b + np.sqrt(np.clip(dis, 0, None))) / A[2, 2]
        N = np.stack([A[0, 0] * px + A[0, 1] * py + A[0, 2] * z, A[0, 1] * px + A[1, 1] * py + A[1, 2] * z, A[0, 2] * px + A[1, 2] * py + A[2, 2] * z], -1); N /= np.linalg.norm(N, axis=-1)[..., None] + 1e-9
        # shadow that falls on the berries behind, then a close dark line of contact
        o = np.hypot(px - r * .16, py - r * .22) / r; s.shade(y0, x0, (.60 * (1 - sm(.78, 1.42, o))).astype(F), s.tint); o = np.hypot(px, py) / r; s.shade(y0, x0, (.45 * (1 - sm(.98, 1.16, o))).astype(F), s.tint)
        ox, oy = rng.integers(0, 1024, 2); L = np.array([-.46, -.58, .67]); d = N @ L
        lat = np.arccos(np.clip(d, -1, 1)); lon = np.arctan2(N[..., 0] * .67 + N[..., 2] * .46, -N[..., 1] * .75 + N[..., 0] * .3)
        st = s.samp(s.stroke, lon * 95 + ox, lat * 34 + oy); g = s.samp(s.tex, px * 1.1 + ox, py * 1.1 + oy); g2 = s.samp(s.tex2, px * .9 + oy, py * .9 + ox)
        l = .17 + .58 * np.clip(d, 0, 1) ** 1.3 + .05 * np.clip(d, -1, 0)
        st = st * sm(.25, .7, lat) * (.7 if s.colour == 'blanc' else 1); l += .04 * st + .016 * g + .022 * g2
        l -= .16 * np.exp(-((e - .86) / .09) ** 2) * sm(.75, -.2, d)          # dark crescent inside the edge
        rimk = np.exp(-((e - .965) / .035) ** 2) * (.35 + .65 * sm(.5, -.3, d))
        l = mix(.5, 1, dep) * l + float(np.clip(rng.normal(0, .045), -.09, .09))
        col = ramp([(a, hexc(h)) for a, h in K['ramp']], np.clip(l, 0, 1))
        if s.colour in ('rose', 'rouge'):       # no two pink berries ripen alike: some greener, some more mauve
            k = float(np.clip(rng.normal(0, .26), -.55, .5)); oth = SKIN['blanc' if k < 0 else 'gris' if s.colour == 'rose' else 'noir']['ramp']
            col = mix(col, ramp([(a, hexc(h)) for a, h in oth], np.clip(l, 0, 1)), abs(k) * (.75 if k < 0 else .8) * (1 if s.colour == 'rose' else .6))
        if s.colour == 'violet':                # the sunny berries stay redder, the ripest turn blue
            k = float(np.clip(rng.normal(0, .3), -.62, .55)); oth = SKIN['rouge' if k < 0 else 'noir']['ramp']
            col = mix(col, ramp([(a, hexc(h)) for a, h in oth], np.clip(l, 0, 1)), abs(k))
        # patches where the skin shows another tint
        bl = sm(.2, 2.0, g2 + rng.normal(0, .8) + .5 * (1 - dep)) * (.55 if s.colour in ('noir', 'violet') else .38) * sm(1, .5, e); col = mix(col, col * .55 + hexc(K['blush']) * .45 * (.35 + l[..., None] * 1.3), bl[..., None])
        if s.colour in ('blanc', 'rose', 'rouge'): # light passes through and gathers on the far side
            gl = np.clip(-(N[..., 0] * -.5 + N[..., 1] * -.62), 0, 1) ** 2 * sm(1, .8, e) * (.36 if s.colour == 'blanc' else .2) * dep; col = mix(col, np.broadcast_to(hexc(K['rim']), col.shape), gl[..., None])
        # bloom: a pale film, rubbed off in places, strongest towards the light
        bm = np.clip(K['b'] * sm(.05, .95, d + .12 * g2 + .04 * g + .07 * st) * (.62 + .20 * g2 + .16 * st), 0, .8) * mix(.35, 1, dep); col = mix(col, np.broadcast_to(hexc(K['bloom']), col.shape), bm[..., None])
        col = mix(col, np.broadcast_to(hexc(K['rim']), col.shape), (rimk * .55 * mix(.35, 1, dep))[..., None])
        # highlight: small, curved, soft edged, broken by the paper
        hx, hy = N[..., 0] + .43, N[..., 1] + .52; a = .62; u, v = hx * math.cos(a) + hy * math.sin(a), -hx * math.sin(a) + hy * math.cos(a); u, v = -hx * .77 + hy * .64, hx * .64 + hy * .77
        hl = np.exp(-((u / .32) ** 2 + ((v + u * u * .9) / .16) ** 2) ** 3.4) * np.clip(1 + .22 * g + .16 * st, .3, 1.2); col = mix(col, np.ones_like(col) * np.array([.985, .985, .97], F), np.clip(hl * mix(.05, .97, dep ** 1.5), 0, 1)[..., None])
        # the dry point where the flower was
        if ax[2] > -.05:
            D = np.stack([px, py, z], -1) - ax * rl; dd = np.sqrt((D ** 2).sum(-1)); tr = max(1.7, r * .058); k = 1 - sm(tr * .7, tr * 1.5, dd); col = mix(col, np.broadcast_to(hexc('#2a1c17'), col.shape), (k * .8)[..., None]); k = np.exp(-((dd - tr * 2) / (tr * .6)) ** 2) * .25; col = mix(col, np.broadcast_to(hexc(K['rim']), col.shape), k[..., None])
        k = sm(.955, 1.0, e) * .42; col = mix(col, np.broadcast_to(hexc(K['edge']), col.shape), k[..., None])
        s.put(y0, x0, np.clip(col, 0, 1).astype(F), al.astype(F))

    def paint(s):
        r = s.rng; t = s.t; f = -1 if r.random() < .5 else 1; size = mix(140, 212, (t['leaf'] - 1) / 8) * r.uniform(.97, 1.03)
        ln = mix(235, 455, (t['bunch'] - 1) / 8); wide = min(118, ln * .285); cx = 300 - f * 104; node = (cx + f * 10, 66); reach = size * 1.0 + 22
        wood = [(0, '#2a1a10'), (.25, '#573822'), (.5, '#8d6440'), (.75, '#bd9468'), (1, '#e6cda6')]; young = [(0, '#3a3c16'), (.3, '#6c7630'), (.55, '#9aa550'), (.8, '#c3c982'), (1, '#e6e7b9')]
        tilt = f * r.uniform(8, 34); lx = float(np.clip(cx + f * (wide * .72 + size * .94), reach, 600 - reach)); up = (BLADES[t['blade']][3] * math.cos(math.radians(34 - abs(tilt))) + .07) * size; la = (lx, max(206, 88 + up) + 12 * r.random()); dy = r.uniform(-9, 9); cw = r.uniform(.88, 1.16)
        tn = (cx - f * 92, 62 - dy * .3); turn = r.uniform(1.3, 3.2); tr, tl = r.uniform(11, 21), r.uniform(-14, 26); tend = [tn, (tn[0] - f * 18, 96 + tl * .3), (tn[0] - f * (22 + tr), 136 + tl)] + [(tn[0] - f * (41 + tr) + f * math.cos(a) * q, 150 + tl + math.sin(a) * q * .8 + i * 1.6) for i in range(1, 19) for a, q in [(i / 18 * turn * 2 * math.pi, tr * (1 - i / 24))]]
        s.tube(tend, lambda u: 1.7 * (1 - .5 * u), young, shadow=0)
        s.leaf(la, size, 180 - tilt)
        s.tube([(node[0] + f * 6, node[1]), (mix(node[0], la[0], .45), node[1] + 34), (la[0] - f * 20, la[1] - 52), (la[0], la[1] + 3)], lambda u: 3.3 - 1.0 * math.sin(math.pi * u) + .6 * u, young)
        s.tube([(cx - f * r.uniform(160, 184), 82 - dy + 12 * r.random()), (cx - f * 90, 62 - dy * .3), node, (cx + f * 120, 54 + dy), (cx + f * r.uniform(236, 268), 60 + dy * 1.6 - 12 * r.random())], lambda u: (7.2 - 2.0 * u) * cw, wood, bark=1, nodes=((r.uniform(.17, .25), .35, .022), (.45, .55, .028), (r.uniform(.76, .9), .35, .02)))
        top = 152; s.tube([(node[0], node[1] + 2), (cx + f * 9, 98), (cx + f * 1, 128), (cx, top + 10)], lambda u: 4.6 - 1.2 * math.sin(math.pi * u), young, nodes=((.5, .28, .05),))
        s.bunch(cx, top, 672)
        return s.finish()
    def finish(s):
        rng = np.random.default_rng(3); g = noise(rng, H, W, 5 * S / 3, 3, .7); fib = noise(rng, H, W, 3, 2, .6, sx=3); big = noise(rng, H, W, 420, 2); grain = np.clip(.6 * g + .4 * fib, -2.5, 2.5)
        paper = hexc('#faf5e8') * (1 + .010 * grain + .006 * big)[..., None]; a = s.a[..., None]
        im = s.img * (1 + (.030 * grain)[..., None]) ; out = paper * (1 - a) + im * paper ** .55 * a          # paint sits on the paper, whose grain shows through
        low = np.where(s.a.max(1) > .5)[0].max(); h = int(min(H, max(low + 34 * S,   .9 * W)))       # the sheet ends a little below the bunch
        return Image.fromarray((np.clip(out[24 * S:h], 0, 1) * 255 + .5).astype(np.uint8))

def stamp(traits, colour):
    """Mark of the traits a picture was painted from; tests/plates_gate.mjs compares it with the data."""
    return 'ta-plate:' + hashlib.sha256(json.dumps([colour, traits], separators=(',', ':'), ensure_ascii=False).encode()).hexdigest()[:16]


if __name__ == '__main__':
    ROOT = Path(__file__).resolve().parents[2]; every = json.loads(Path(sys.argv[1]).read_text())
    out = Path(sys.argv[2]) if len(sys.argv) > 2 and '/' in sys.argv[2] else None      # a folder: full size PNGs to look at, nothing is changed in the app
    for gid in sys.argv[3 if out else 2:]:
        g = json.loads((ROOT / f'data/grapes/{gid}.json').read_text()); e = every[gid]; colour = (e.get('skin') or {}).get('colour') or g['berry_colour']
        im = Plate(gid, colour, e['t']).paint()
        if out: im.save(out / f'{gid}.png'); continue
        d = ROOT / 'app/img/plates'; d.mkdir(exist_ok=True); note = Image.Exif(); note[0x010e] = 'Illustration, not a photo. ' + stamp(e['t'], colour)
        im.resize((1000, round(im.height * 1000 / im.width)), Image.LANCZOS).save(d / f'{gid}.webp', quality=80, method=6, exif=note)
