"""Re-extract voc_8 and voc_9 from sheet-voc.png and crop cleanly at the elbow pin."""
import json, os, copy
import numpy as np
from PIL import Image, ImageDraw
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from extract import key, connected_components, paper_edge
from prep_voc_parts import find_brass_clusters, tint_navy_to_redcoat

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(HERE, "src")
PARTS = os.path.join(HERE, "parts")

im = Image.open(os.path.join(SRC, "sheet-voc.png")).convert("RGB")
im = im.resize((im.width * 2, im.height * 2), Image.LANCZOS)
rgba, alpha = key(im)
lab, boxes = connected_components(alpha > 0.35)
boxes = [b for b in boxes if b[1] > 1800]
boxes.sort(key=lambda b: (round(b[2] / 120.0), b[4]))

for idx in (8, 9):
    cid, area, y0, y1, x0, x1 = boxes[idx]
    pad = 14
    y0p, y1p = max(0, y0 - pad), min(rgba.shape[0], y1 + pad)
    x0p, x1p = max(0, x0 - pad), min(rgba.shape[1], x1 + pad)
    crop = rgba[y0p:y1p, x0p:x1p].copy()
    mask = (lab[y0p:y1p, x0p:x1p] == cid)
    crop[..., 3] = np.where(mask, crop[..., 3], 0)

    # Find the elbow pin (the pin near the upper-middle of the arm, below the top shoulder pin)
    cl = find_brass_clusters(crop)
    # Sort by Y ascending: top pin = shoulder, second = elbow (around 35%-55% height)
    cl_y = sorted(cl, key=lambda c: c[1])
    h, w = crop.shape[:2]
    elbow_candidates = [c for c in cl_y if h * 0.28 <= c[1] <= h * 0.62]
    ex, ey, _ = elbow_candidates[0] if elbow_candidates else (w * 0.5, h * 0.44, 0)

    yy, xx = np.mgrid[0:h, 0:w]
    dist_elbow = np.hypot(xx - ex, yy - ey)
    keep = (yy >= ey) | (dist_elbow <= 44)
    crop[..., 3] = np.where(keep, crop[..., 3], 0)
    arc_ink = (crop[..., 3] > 180) & (dist_elbow >= 37) & (dist_elbow <= 44) & (yy < ey)
    crop[arc_ink, 0] = 32
    crop[arc_ink, 1] = 28
    crop[arc_ink, 2] = 24

    ys_k, xs_k = np.where(crop[..., 3] > 20)
    cy0, cy1 = max(0, int(ys_k.min()) - 14), min(h, int(ys_k.max()) + 14)
    cx0, cx1 = max(0, int(xs_k.min()) - 14), min(w, int(xs_k.max()) + 14)
    final = paper_edge(crop[cy0:cy1, cx0:cx1], px=6)
    Image.fromarray(final).save(os.path.join(PARTS, f"voc_{idx}.png"))

    # Also update uk_8, uk_9
    uk_arr = tint_navy_to_redcoat(final)
    Image.fromarray(uk_arr).save(os.path.join(PARTS, f"uk_{idx}.png"))
    print(f"Fixed voc_{idx}.png & uk_{idx}.png -> size {final.shape[1]}x{final.shape[0]}")

# Update index.json sizes
index_path = os.path.join(PARTS, "index.json")
index = json.loads(open(index_path, encoding="utf-8").read())
for idx in (8, 9):
    im_v = Image.open(os.path.join(PARTS, f"voc_{idx}.png"))
    index["voc"]["parts"][idx]["w"], index["voc"]["parts"][idx]["h"] = im_v.size
    index["uk"]["parts"][idx]["w"], index["uk"]["parts"][idx]["h"] = im_v.size
with open(index_path, "w", encoding="utf-8") as f:
    json.dump(index, f, indent=2)

# Re-save contact sheet for row voc & uk
import prep_voc_parts
prep_voc_parts.main()
