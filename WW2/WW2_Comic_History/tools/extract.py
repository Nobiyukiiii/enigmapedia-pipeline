"""Chroma-key puppet part sheets and cut every part into its own PNG (pure numpy + PIL, no scipy).

Usage: python tools/extract.py
Reads src/sheet-*.png, writes parts/<sheet>_<n>.png, parts/index.json, and parts/<sheet>_debug.jpg.
"""
import json
import os
from collections import deque
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(HERE, "src")
OUT = os.path.join(HERE, "parts")
os.makedirs(OUT, exist_ok=True)

SHEETS = {"de": "sheet-de.png", "uk": "sheet-uk.png", "civ": "sheet-civ.png"}
UP = 2


def key(img: Image.Image):
    a = np.asarray(img).astype(np.float32)
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    d = g - np.maximum(r, b)
    lo, hi = 24.0, 68.0
    t = np.clip((d - lo) / (hi - lo), 0.0, 1.0)
    alpha = 1.0 - t * t * (3.0 - 2.0 * t)
    spill = np.clip((d - 4.0) / 40.0, 0.0, 1.0)
    g2 = g - spill * np.maximum(d - 4.0, 0.0)
    out = np.dstack([r, g2, b, alpha * 255.0]).clip(0, 255).astype(np.uint8)
    return out, alpha


def connected_components(mask: np.ndarray):
    """Fast 4-connected component labeling on downsampled grid, mapped back to full res."""
    # Downsample 2x for super fast labeling (still plenty of resolution for separated pieces)
    h, w = mask.shape
    ds = mask[::2, ::2]
    dh, dw = ds.shape
    lab = np.zeros((dh, dw), dtype=np.int32)
    cur = 0
    boxes = []
    for y in range(dh):
        row = ds[y]
        if not row.any():
            continue
        for x in range(dw):
            if row[x] and lab[y, x] == 0:
                cur += 1
                q = deque([(y, x)])
                lab[y, x] = cur
                y0 = y1 = y
                x0 = x1 = x
                cnt = 0
                while q:
                    cy, cx = q.popleft()
                    cnt += 1
                    if cy < y0: y0 = cy
                    if cy > y1: y1 = cy
                    if cx < x0: x0 = cx
                    if cx > x1: x1 = cx
                    if cy > 0 and ds[cy - 1, cx] and lab[cy - 1, cx] == 0:
                        lab[cy - 1, cx] = cur; q.append((cy - 1, cx))
                    if cy + 1 < dh and ds[cy + 1, cx] and lab[cy + 1, cx] == 0:
                        lab[cy + 1, cx] = cur; q.append((cy + 1, cx))
                    if cx > 0 and ds[cy, cx - 1] and lab[cy, cx - 1] == 0:
                        lab[cy, cx - 1] = cur; q.append((cy, cx - 1))
                    if cx + 1 < dw and ds[cy, cx + 1] and lab[cy, cx + 1] == 0:
                        lab[cy, cx + 1] = cur; q.append((cy, cx + 1))
                boxes.append((cur, cnt * 4, y0 * 2, min(h, (y1 + 1) * 2), x0 * 2, min(w, (x1 + 1) * 2)))
    # Upsample label map back to full res
    full_lab = np.repeat(np.repeat(lab, 2, axis=0), 2, axis=1)[:h, :w]
    return full_lab, boxes


def paper_edge(crop: np.ndarray, px: int = 7) -> np.ndarray:
    """Ensure a subtle warm cream cut-paper rim with organic fibre noise."""
    a_img = Image.fromarray(crop[..., 3], mode="L")
    # Dilate alpha slightly for cream card edge
    rim_img = a_img.filter(ImageFilter.MaxFilter(size=px * 2 + 1))
    rim_blur = rim_img.filter(ImageFilter.GaussianBlur(radius=0.9))
    a = crop[..., 3].astype(np.float32) / 255.0
    rimf = np.asarray(rim_blur).astype(np.float32) / 255.0
    h, w = a.shape
    rng = np.random.default_rng(h * 7 + w)
    noise_raw = rng.standard_normal((h, w)) * 12.0
    noise_img = Image.fromarray(np.clip(noise_raw + 128, 0, 255).astype(np.uint8), mode="L").filter(
        ImageFilter.GaussianBlur(radius=1.1)
    )
    n = np.asarray(noise_img).astype(np.float32) - 128.0
    card = np.dstack([241.0 + n, 233.0 + n, 214.0 + n * 0.9]).clip(0, 255)
    rgb = crop[..., :3].astype(np.float32)
    core_blur = np.asarray(a_img.filter(ImageFilter.GaussianBlur(radius=1.4))).astype(np.float32) / 255.0
    edge = np.clip(core_blur - a, 0.0, 1.0)[..., None]
    out_rgb = rgb * a[..., None] + card * (1.0 - a[..., None])
    out_rgb = out_rgb * (1.0 - 0.20 * edge)
    out_a = np.maximum(a, rimf)
    return np.dstack([out_rgb, out_a * 255.0]).clip(0, 255).astype(np.uint8)


def main():
    index = {}
    for name, fn in SHEETS.items():
        src_path = os.path.join(SRC, fn)
        if not os.path.exists(src_path):
            print(f"Skipping missing {src_path}")
            continue
        img = Image.open(src_path).convert("RGB")
        img = img.resize((img.width * UP, img.height * UP), Image.LANCZOS)
        rgba, alpha = key(img)

        # Clean small specks & bridge tiny internal pin gaps via PIL MinFilter/MaxFilter
        mask_u8 = ((alpha > 0.5) * 255).astype(np.uint8)
        m_img = Image.fromarray(mask_u8, mode="L")
        m_img = m_img.filter(ImageFilter.MinFilter(3))   # opening
        m_img = m_img.filter(ImageFilter.MaxFilter(9))   # bridge small gaps inside one part
        solid = np.asarray(m_img) > 127

        lab, boxes = connected_components(solid)
        parts = []
        dbg = Image.fromarray(rgba).convert("RGB").resize((img.width // UP, img.height // UP))
        dr = ImageDraw.Draw(dbg)

        # Sort parts roughly top-to-bottom, left-to-right
        boxes.sort(key=lambda b: (b[2] // 180, b[4]))

        for cid, area, ys0, ys1, xs0, xs1 in boxes:
            if area < 4500:
                continue
            pad = 24
            y0, y1 = max(ys0 - pad, 0), min(ys1 + pad, img.height)
            x0, x1 = max(xs0 - pad, 0), min(xs1 + pad, img.width)
            m = (lab[y0:y1, x0:x1] == cid).astype(np.float32)
            # Smooth component mask slightly so dilated parts don't clip crisp edges
            m_dil = np.asarray(
                Image.fromarray((m * 255).astype(np.uint8), mode="L").filter(ImageFilter.MaxFilter(5))
            ).astype(np.float32) / 255.0
            crop = rgba[y0:y1, x0:x1].copy()
            crop[..., 3] = (crop[..., 3].astype(np.float32) * m_dil).clip(0, 255).astype(np.uint8)
            crop = paper_edge(crop, px=6)
            k = len(parts)
            Image.fromarray(crop).save(os.path.join(OUT, f"{name}_{k}.png"))
            parts.append({"id": k, "x": int(x0), "y": int(y0), "w": int(x1 - x0), "h": int(y1 - y0)})
            dr.rectangle([x0 / UP, y0 / UP, x1 / UP, y1 / UP], outline=(255, 0, 255), width=2)
            dr.text((x0 / UP + 6, y0 / UP + 4), str(k), fill=(255, 0, 255))

        dbg.save(os.path.join(OUT, f"{name}_debug.jpg"), quality=90)
        index[name] = {"scale": UP, "srcW": img.width // UP, "srcH": img.height // UP, "parts": parts}
        print(f"{name}: {len(parts)} parts extracted")

    with open(os.path.join(OUT, "index.json"), "w", encoding="utf-8") as f:
        json.dump(index, f, indent=1)
    print("Saved parts/index.json")


if __name__ == "__main__":
    main()
