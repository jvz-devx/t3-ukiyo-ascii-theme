# Sparse LED sparkle tiles (one art pixel = one 4px dot), transparent elsewhere.
import base64, io, sys
import numpy as np
from PIL import Image
def tile(seed, density, size=64):
    rng = np.random.default_rng(seed)
    a = np.zeros((size, size, 4), np.uint8)
    cols = [(250,248,255), (168,230,248), (255,173,192), (220,202,255)]
    m = rng.random((size, size)) < density
    for y, x in zip(*np.nonzero(m)):
        c = cols[rng.integers(len(cols))]
        a[y, x] = (*c, int(rng.choice([140, 200, 255])))
    im = Image.fromarray(a, "RGBA"); buf = io.BytesIO()
    im.save(buf, "WEBP", lossless=True, quality=100, method=6, exact=True)
    return "data:image/webp;base64," + base64.b64encode(buf.getvalue()).decode(), len(buf.getvalue())
out = sys.argv[1]
for name, seed, dens in [("spark-a", 21, 0.035), ("spark-b", 34, 0.06), ("spark-c", 47, 0.03)]:
    uri, n = tile(seed, dens); open(f"{out}/{name}.datauri", "w").write(uri); print(name, n, "bytes")
