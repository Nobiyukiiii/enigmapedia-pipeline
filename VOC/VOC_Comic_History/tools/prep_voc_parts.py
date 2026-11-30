"""Refine VOC & NUS parts, create UK Redcoat variant, and detect brass pin pivots."""
import json
import os
from collections import deque
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PARTS = os.path.join(HERE, "parts")


def paper_edge(crop: np.ndarray, px: int = 6) -> np.ndarray:
    a_img = Image.fromarray(crop[..., 3], mode="L")
    rim_img = a_img.filter(ImageFilter.MaxFilter(size=px * 2 + 1))
    rim_blur = rim_img.filter(ImageFilter.GaussianBlur(radius=0.9))
    a = crop[..., 3].astype(np.float32) / 255.0
    rimf = np.asarray(rim_blur).astype(np.float32) / 255.0
    h, w = a.shape
    rng = np.random.default_rng(h * 7 + w)
    n_img = Image.fromarray(
        np.clip(rng.standard_normal((h, w)) * 12.0 + 128, 0, 255).astype(np.uint8), mode="L"
    ).filter(ImageFilter.GaussianBlur(radius=1.1))
    n = np.asarray(n_img).astype(np.float32) - 128.0
    card = np.dstack([241.0 + n, 233.0 + n, 214.0 + n * 0.9]).clip(0, 255)
    rgb = crop[..., :3].astype(np.float32)
    core_blur = np.asarray(a_img.filter(ImageFilter.GaussianBlur(radius=1.4))).astype(np.float32) / 255.0
    edge = np.clip(core_blur - a, 0.0, 1.0)[..., None]
    out_rgb = rgb * a[..., None] + card * (1.0 - a[..., None])
    out_rgb = out_rgb * (1.0 - 0.20 * edge)
    out_a = np.maximum(a, rimf)
    return np.dstack([out_rgb, out_a * 255.0]).clip(0, 255).astype(np.uint8)


def find_brass_clusters(arr: np.ndarray):
    r, g, b, a = arr[..., 0].astype(int), arr[..., 1].astype(int), arr[..., 2].astype(int), arr[..., 3]
    mask = (a > 200) & (r > 130) & (g > 100) & (b < 100) & ((r - b) > 50) & ((g - b) > 30)
    h, w = mask.shape
    vis = np.zeros_like(mask, dtype=bool)
    clusters = []
    ys, xs = np.where(mask)
    for y0, x0 in zip(ys, xs):
        if vis[y0, x0]:
            continue
        q = deque([(int(y0), int(x0))])
        vis[y0, x0] = True
        pts = []
        while q:
            cy, cx = q.popleft()
            pts.append((cx, cy))
            for dy in (-1, 0, 1):
                for dx in (-1, 0, 1):
                    ny, nx = cy + dy, cx + dx
                    if 0 <= ny < h and 0 <= nx < w and mask[ny, nx] and not vis[ny, nx]:
                        vis[ny, nx] = True
                        q.append((ny, nx))
        if 20 <= len(pts) <= 1800:
            arr_pts = np.array(pts)
            clusters.append((float(arr_pts[:, 0].mean()), float(arr_pts[:, 1].mean()), len(pts)))
    clusters.sort(key=lambda c: -c[2])
    return clusters


def crop_vertical_forearm(fn_in: str, fn_out: str):
    """For voc_8 and voc_9 where upper arm goes straight up from the elbow pin."""
    im = Image.open(fn_in).convert("RGBA")
    arr = np.asarray(im).copy()
    clusters = find_brass_clusters(arr)
    # Elbow pin is the lower pin (largest Y)
    ex, ey, _ = sorted(clusters, key=lambda c: c[1], reverse=True)[0]
    h, w = arr.shape[:2]
    yy, xx = np.mgrid[0:h, 0:w]
    dist_elbow = np.hypot(xx - ex, yy - ey)
    keep = (yy >= ey) | (dist_elbow <= 44)
    arr[..., 3] = np.where(keep, arr[..., 3], 0)
    arc_ink = (arr[..., 3] > 180) & (dist_elbow >= 37) & (dist_elbow <= 44) & (yy < ey)
    arr[arc_ink, 0] = 32
    arr[arc_ink, 1] = 28
    arr[arc_ink, 2] = 24

    ys_k, xs_k = np.where(arr[..., 3] > 20)
    y0 = max(0, int(ys_k.min()) - 14)
    y1 = min(h, int(ys_k.max()) + 14)
    x0 = max(0, int(xs_k.min()) - 14)
    x1 = min(w, int(xs_k.max()) + 14)
    cropped = paper_edge(arr[y0:y1, x0:x1], px=6)
    Image.fromarray(cropped).save(fn_out)


def tint_navy_to_redcoat(arr: np.ndarray) -> np.ndarray:
    """Recolour VOC navy-blue coat pixels into 18th-century British Redcoat crimson."""
    out = arr.copy()
    r, g, b, a = out[..., 0].astype(np.float32), out[..., 1].astype(np.float32), out[..., 2].astype(np.float32), out[..., 3]
    is_navy = (a > 120) & (b > r + 10) & (b > g + 5) & (b < 150)
    lum = (0.299 * r + 0.587 * g + 0.114 * b) / 68.0
    out[..., 0] = np.where(is_navy, np.clip(148 * lum, 0, 255), r).astype(np.uint8)
    out[..., 1] = np.where(is_navy, np.clip(52 * lum, 0, 255), g).astype(np.uint8)
    out[..., 2] = np.where(is_navy, np.clip(48 * lum, 0, 255), b).astype(np.uint8)
    return out


def main():
    # 1. Forearm crop handled by rebuild_parts.py if needed

    # 2. Generate UK Redcoat parts from VOC
    index_path = os.path.join(PARTS, "index.json")
    index = json.loads(open(index_path, encoding="utf-8").read())
    import copy
    index["uk"] = copy.deepcopy(index["voc"])
    for i in range(12):
        src_p = os.path.join(PARTS, f"voc_{i}.png")
        dst_p = os.path.join(PARTS, f"uk_{i}.png")
        im = Image.open(src_p).convert("RGBA")
        arr = np.asarray(im)
        if i in (4, 5, 6, 7, 8, 9, 10, 11):
            arr = tint_navy_to_redcoat(arr)
        Image.fromarray(arr).save(dst_p)
        index["voc"]["parts"][i]["w"], index["voc"]["parts"][i]["h"] = im.size
        index["uk"]["parts"][i]["w"], index["uk"]["parts"][i]["h"] = im.size

    with open(index_path, "w", encoding="utf-8") as f:
        json.dump(index, f, indent=2)

    # 3. Detect pivots for voc, nus, uk
    pivots = {}
    for sh in ("voc", "nus", "uk"):
        pivots[sh] = {}
        for i in range(12):
            p = os.path.join(PARTS, f"{sh}_{i}.png")
            im = Image.open(p).convert("RGBA")
            arr = np.asarray(im)
            cl = find_brass_clusters(arr)
            pivots[sh][str(i)] = {
                "size": list(im.size),
                "pins": [[round(cx, 1), round(cy, 1), cnt] for cx, cy, cnt in cl],
            }

    with open(os.path.join(PARTS, "pivots.json"), "w", encoding="utf-8") as f:
        json.dump(pivots, f, indent=2)
    print("Saved parts/pivots.json")

    # 4. Visual contact sheet
    cw, ch = 120, 140
    canvas = Image.new("RGB", (cw * 12, ch * 3), (241, 232, 210))
    draw = ImageDraw.Draw(canvas)
    for row, sh in enumerate(("voc", "nus", "uk")):
        for i in range(12):
            p = os.path.join(PARTS, f"{sh}_{i}.png")
            im = Image.open(p).convert("RGBA")
            sc = min((cw - 14) / im.width, (ch - 22) / im.height)
            nw, nh = max(1, int(im.width * sc)), max(1, int(im.height * sc))
            rim = im.resize((nw, nh), Image.LANCZOS)
            ox = i * cw + (cw - nw) // 2
            oy = row * ch + (ch - nh) // 2 + 8
            canvas.paste(rim, (ox, oy), rim)
            for cx, cy, _ in pivots[sh][str(i)]["pins"]:
                px, py = ox + cx * sc, oy + cy * sc
                draw.ellipse([px - 4, py - 4, px + 4, py + 4], fill=(255, 40, 40), outline=(255, 255, 255))
            draw.text((i * cw + 4, row * ch + 2), f"{sh}_{i}", fill=(43, 34, 25))
    canvas.save(os.path.join(PARTS, "pivots_contact.jpg"), quality=90)
    print("Saved parts/pivots_contact.jpg")


if __name__ == "__main__":
    main()
