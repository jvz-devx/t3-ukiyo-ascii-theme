# Ukiyo aurora strip for the effort key, adapted from Nyx's art.py (MIT, Deepusleepy/t3-nyx-theme).
# Horizontally tileable; rows go ice-cyan (top) -> wisteria (middle) -> sakura (bottom).
import base64, io, sys
import numpy as np
from PIL import Image

W, H, SS = 160, 40, 3
PALETTE_HEX = [
    "#000000", "#0a0c16", "#121626", "#1e253b", "#2e354d",   # ink
    "#1f4a5c", "#5fb4cc", "#8fd4e8", "#a8e6f8",              # ice cyan
    "#3b2e63", "#8a72cc", "#c9b3ff", "#dccaff",              # wisteria
    "#4a1f33", "#c25a74", "#f07c92", "#ffadc0",              # sakura
    "#faf8ff",                                               # star
]
BAYER_8 = np.array([
    [0,32,8,40,2,34,10,42],[48,16,56,24,50,18,58,26],[12,44,4,36,14,46,6,38],[60,28,52,20,62,30,54,22],
    [3,35,11,43,1,33,9,41],[51,19,59,27,49,17,57,25],[15,47,7,39,13,45,5,37],[63,31,55,23,61,29,53,21],
]) / 64 - 0.5
rgb = lambda h: np.array([int(h[i:i+2], 16) for i in (1, 3, 5)], float)
PAL = np.stack([rgb(h) for h in PALETTE_HEX])

def paint():
    ys, xs = np.mgrid[0:H*SS, 0:W*SS]
    u = (xs + 0.5) / (W*SS); v = (ys + 0.5) / (H*SS)
    tau = 2*np.pi
    # hue band by row: cyan -> wisteria -> sakura
    c_cyan, c_wis, c_sak = rgb("#8fd4e8"), rgb("#c9b3ff"), rgb("#f07c92")
    sm = lambda e0, e1: (lambda x: x*x*(3-2*x))(np.clip((v-e0)/(e1-e0), 0, 1))[..., None]
    hue = c_cyan + (c_wis-c_cyan)*sm(0.26, 0.42)
    hue = hue + (c_sak-c_wis)*sm(0.58, 0.74)
    # a wavy aurora ribbon that repeats every row block (periodic in u -> tileable)
    lines = 0.0
    for k, (cyc, amp, ph, w, per) in enumerate([(2, 0.16, 0.0, 0.16, 5), (3, 0.12, 1.7, 0.12, 5), (1, 0.20, 3.1, 0.10, 4)]):
        centre = (v*per + 0.37*k) % 1 - (0.5 + amp*np.sin(u*tau*cyc + ph))
        lines = lines + np.exp(-(centre/w)**2) * (1.0, 0.7, 0.5)[k]
    streak = 0.6 + 0.4*np.sin(u*tau*11 + v*9)*np.sin(u*tau*4 + 2)
    curtain = (0.5 + 0.5*np.sin(u*tau*23 + np.sin(u*tau*2)*2.5))**2
    glow = np.clip(lines*streak*(0.7 + 0.5*curtain) + 0.06, 0, 1.2)
    base = rgb("#0a0c16")
    img = base + (hue - base) * glow[..., None]
    return img.reshape(H, SS, W, SS, 3).mean(axis=(1, 3))

def dither(img, seed=11):
    rng = np.random.default_rng(seed)
    thr = np.tile(BAYER_8, (H//8+1, W//8+1))[:H, :W]
    j = img + thr[..., None]*38
    idx = ((j[:, :, None, :] - PAL[None, None])**2).sum(-1).argmin(-1).astype(np.uint8)
    dark = img.sum(-1) < 60
    stars = dark & (rng.random((H, W)) < 0.012)
    idx[stars] = rng.choice([8, 12, 16, 17], size=stars.sum())
    return idx

idx = dither(paint())
im = Image.fromarray(idx, "P"); im.putpalette([int(c) for r in PAL for c in r]); im = im.convert("RGB")
buf = io.BytesIO(); im.save(buf, "WEBP", lossless=True, quality=100, method=6, exact=True)
out = sys.argv[1]
open(out + ".webp", "wb").write(buf.getvalue())
im.resize((W*6, H*6), Image.NEAREST).save(out + "-preview.png")
open(out + ".datauri", "w").write("data:image/webp;base64," + base64.b64encode(buf.getvalue()).decode())
print("webp bytes", len(buf.getvalue()))
