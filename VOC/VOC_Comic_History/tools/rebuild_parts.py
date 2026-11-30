"""Extract cleanly via extract.py, then crop voc_8 and voc_9 at elbow pin, then run prep_voc_parts."""
import os, sys, json
import numpy as np
from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import extract
import prep_voc_parts

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PARTS = os.path.join(HERE, "parts")

# 1. Run fresh extract
extract.main()

# 2. Crop voc_8 and voc_9 at the elbow pin (between 25% and 60% height)
for idx in (8, 9):
    p = os.path.join(PARTS, f"voc_{idx}.png")
    im = Image.open(p).convert("RGBA")
    arr = np.asarray(im).copy()
    h, w = arr.shape[:2]
    cl = prep_voc_parts.find_brass_clusters(arr)
    elbow_cands = [c for c in cl if h * 0.25 <= c[1] <= h * 0.62]
    elbow_cands.sort(key=lambda c: c[1])
    ex, ey, _ = elbow_cands[0] if elbow_cands else (w * 0.5, h * 0.43, 0)
    print(f"voc_{idx}: size={w}x{h}, elbow pin at ({ex:.1f}, {ey:.1f})")

    yy, xx = np.mgrid[0:h, 0:w]
    dist_elbow = np.hypot(xx - ex, yy - ey)
    keep = (yy >= ey) | (dist_elbow <= 44)
    arr[..., 3] = np.where(keep, arr[..., 3], 0)
    arc_ink = (arr[..., 3] > 180) & (dist_elbow >= 37) & (dist_elbow <= 44) & (yy < ey)
    arr[arc_ink, 0] = 32
    arr[arc_ink, 1] = 28
    arr[arc_ink, 2] = 24

    ys_k, xs_k = np.where(arr[..., 3] > 20)
    cy0, cy1 = max(0, int(ys_k.min()) - 14), min(h, int(ys_k.max()) + 14)
    cx0, cx1 = max(0, int(xs_k.min()) - 14), min(w, int(xs_k.max()) + 14)
    final = prep_voc_parts.paper_edge(arr[cy0:cy1, cx0:cx1], px=6)
    Image.fromarray(final).save(p)

# 3. Run prep_voc_parts (skips forearm crop if 1 pin, builds uk, pivots.json, pivots_contact.jpg)
prep_voc_parts.main()
