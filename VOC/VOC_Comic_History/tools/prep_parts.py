"""Refine extracted paper-puppet parts:
- Crop L-shaped forearms (10, 11) for both `de` and `civ` into clean straight forearms with rounded inked elbows
- Create `uk` (Diplomat Observer) paper-cut parts by tailoring `de` coat/arms/legs to navy blue + adding bowler hat + teacup
- Detect all brass split-pin pivots & render `parts/pivots_contact.jpg` for visual verification.
"""
import json
import os
from collections import deque
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PARTS = os.path.join(HERE, "parts")


def paper_edge(crop: np.ndarray, px: int = 7) -> np.ndarray:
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
    mask = (a > 200) & (r > 115) & (g > 90) & (b < 95) & ((r - b) > 40) & ((g - b) > 25)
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
        if 35 <= len(pts) <= 2500:
            arr_pts = np.array(pts)
            clusters.append((float(arr_pts[:, 0].mean()), float(arr_pts[:, 1].mean()), len(pts)))
    clusters.sort(key=lambda c: -c[2])
    return clusters


def crop_forearm(fn_in: str, fn_out: str, elbow_side: str):
    """Remove vertical upper-arm stump above the horizontal forearm while preserving rounded elbow + pin."""
    im = Image.open(fn_in).convert("RGBA")
    arr = np.asarray(im).copy()
    clusters = find_brass_clusters(arr)
    # Elbow pin has the largest Y among the two pins on the forearm
    ex, ey, _ = sorted(clusters, key=lambda c: c[1], reverse=True)[0]
    h, w = arr.shape[:2]
    yy, xx = np.mgrid[0:h, 0:w]
    dist_elbow = np.hypot(xx - ex, yy - ey)

    # Keep the horizontal forearm band (y >= ey - 48) + hand fingers sticking up (beyond 240px from elbow)
    # Plus rounded cap of radius 50 around the elbow pin
    if elbow_side == "L":
        keep = (yy >= ey - 48) | (xx >= ex + 240) | (dist_elbow <= 50)
        upper_stump = (yy < ey - 42) & (xx < ex + 235) & (dist_elbow > 50)
    else:
        keep = (yy >= ey - 48) | (xx <= ex - 240) | (dist_elbow <= 50)
        upper_stump = (yy < ey - 42) & (xx > ex - 235) & (dist_elbow > 50)

    keep = keep & (~upper_stump)
    arr[..., 3] = np.where(keep, arr[..., 3], 0)

    # Add a subtle dark ink outline along the cut arc of the elbow cap (dist 44..50 above y < ey - 38)
    arc_ink = (arr[..., 3] > 180) & (dist_elbow >= 43) & (dist_elbow <= 50) & (yy < ey - 30)
    arr[arc_ink, 0] = 32
    arr[arc_ink, 1] = 28
    arr[arc_ink, 2] = 24

    ys_k, xs_k = np.where(arr[..., 3] > 20)
    y0 = max(0, int(ys_k.min()) - 18)
    y1 = min(h, int(ys_k.max()) + 18)
    x0 = max(0, int(xs_k.min()) - 18)
    x1 = min(w, int(xs_k.max()) + 18)
    cropped = paper_edge(arr[y0:y1, x0:x1], px=6)
    Image.fromarray(cropped).save(fn_out)
    return im.size, (x0, y0, x1 - x0, y1 - y0)


def tint_grey_fabric(arr: np.ndarray, target_rgb: tuple) -> np.ndarray:
    out = arr.copy()
    r, g, b, a = out[..., 0].astype(np.float32), out[..., 1].astype(np.float32), out[..., 2].astype(np.float32), out[..., 3]
    lum = 0.299 * r + 0.587 * g + 0.114 * b
    chroma = np.maximum(np.maximum(r, g), b) - np.minimum(np.minimum(r, g), b)
    is_fabric = (a > 120) & (chroma < 32) & (lum >= 48) & (lum <= 165)
    scale = lum / 108.0
    tr, tg, tb = target_rgb
    out[..., 0] = np.where(is_fabric, np.clip(tr * scale, 0, 255), r).astype(np.uint8)
    out[..., 1] = np.where(is_fabric, np.clip(tg * scale, 0, 255), g).astype(np.uint8)
    out[..., 2] = np.where(is_fabric, np.clip(tb * scale, 0, 255), b).astype(np.uint8)
    return out


def make_bowler_hat(base_hat_path: str, out_path: str):
    base = Image.open(base_hat_path).convert("RGBA")
    w, h = base.size
    c = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    dr = ImageDraw.Draw(c)
    cx, cy = w // 2, int(h * 0.62)
    dr.ellipse([cx - 175, cy - 170, cx + 175, cy + 52], fill=(44, 52, 68, 255), outline=(28, 24, 20, 255), width=10)
    dr.rectangle([cx - 172, cy - 34, cx + 172, cy + 4], fill=(140, 48, 44, 255), outline=(28, 24, 20, 255), width=6)
    dr.ellipse([cx - 245, cy - 8, cx + 245, cy + 56], fill=(34, 40, 52, 255), outline=(28, 24, 20, 255), width=10)
    arr = np.asarray(c).astype(np.float32)
    rng = np.random.default_rng(77)
    n = rng.standard_normal((h, w)) * 5.0
    m = arr[..., 3] > 200
    for ch in range(3):
        arr[..., ch] = np.where(m, np.clip(arr[..., ch] + n, 0, 255), arr[..., ch])
    edged = paper_edge(arr.astype(np.uint8), px=8)
    Image.fromarray(edged).save(out_path)


def add_monocle_to_head(src_path: str, out_path: str):
    im = Image.open(src_path).convert("RGBA")
    dr = ImageDraw.Draw(im)
    w, h = im.size
    # Right eye sits around x=0.59*w, y=0.45*h
    ex, ey, er = int(w * 0.59), int(h * 0.45), int(w * 0.082)
    dr.ellipse([ex - er, ey - er, ex + er, ey + er], fill=(220, 242, 248, 85), outline=(185, 145, 58, 255), width=6)
    dr.line([(ex + er, ey + 4), (ex + er + 28, ey + 95), (ex + er + 14, ey + 175)], fill=(185, 145, 58, 255), width=4)
    im.save(out_path)


def main():
    idx = json.load(open(os.path.join(PARTS, "index.json"), encoding="utf-8"))

    # 1. Crop L-shaped forearms for both de and civ (extract fresh from original extract? Re-crop safely from current)
    # Note: re-run extract first if needed, or crop idempotently; also flip leg #9 horizontally so L points left & R points right
    for sh in ("de", "civ"):
        crop_forearm(os.path.join(PARTS, f"{sh}_10.png"), os.path.join(PARTS, f"{sh}_10.png"), "L")
        crop_forearm(os.path.join(PARTS, f"{sh}_11.png"), os.path.join(PARTS, f"{sh}_11.png"), "R")
        leg9_path = os.path.join(PARTS, f"{sh}_9.png")
        Image.open(leg9_path).transpose(Image.FLIP_LEFT_RIGHT).save(leg9_path)
        for p in idx[sh]["parts"]:
            im = Image.open(os.path.join(PARTS, f"{sh}_{p['id']}.png"))
            p["w"], p["h"] = im.width, im.height

    # 2. Build uk (Western/Allied Diplomat Observer: navy-blue suit #4E6EA0 + bowler hat + monocle)
    uk_parts = []
    for p in idx["de"]["parts"]:
        pid = p["id"]
        src = os.path.join(PARTS, f"de_{pid}.png")
        dst = os.path.join(PARTS, f"uk_{pid}.png")
        if pid == 4:
            make_bowler_hat(src, dst)
        elif pid in (0, 1, 2, 3):
            # Use civ heads 0, 3, 1, 2 so uk has hair & distinct face from bald de!
            head_map = {0: 0, 1: 3, 2: 1, 3: 2}
            c_src = os.path.join(PARTS, f"civ_{head_map[pid]}.png")
            add_monocle_to_head(c_src, dst)
        else:
            arr = np.asarray(Image.open(src).convert("RGBA"))
            tinted = tint_grey_fabric(arr, (74, 102, 152))
            Image.fromarray(tinted).save(dst)
        im = Image.open(dst)
        uk_parts.append({"id": pid, "x": p["x"], "y": p["y"], "w": im.width, "h": im.height})
    idx["uk"] = {"scale": 2, "srcW": idx["de"]["srcW"], "srcH": idx["de"]["srcH"], "parts": uk_parts}

    # 3. Extract brass pin centers & render contact verification sheet
    pivots = {}
    rows = []
    for sh in ("de", "civ", "uk"):
        pivots[sh] = {}
        thumbs = []
        for p in idx[sh]["parts"]:
            pid = p["id"]
            im = Image.open(os.path.join(PARTS, f"{sh}_{pid}.png")).convert("RGBA")
            arr = np.asarray(im)
            pins = find_brass_clusters(arr)
            pivots[sh][str(pid)] = {"w": im.width, "h": im.height, "pins": [[round(x, 1), round(y, 1)] for x, y, _ in pins]}
            # Draw debug crosshairs on a cream tile
            tile = Image.new("RGB", im.size, (241, 232, 210))
            tile.paste(im, None, im)
            dr = ImageDraw.Draw(tile)
            for px, py, _ in pins:
                dr.ellipse([px - 10, py - 10, px + 10, py + 10], outline=(220, 0, 180), width=3)
                dr.line([(px - 18, py), (px + 18, py)], fill=(220, 0, 180), width=3)
                dr.line([(px, py - 18), (px, py + 18)], fill=(220, 0, 180), width=3)
            # Scale tile to height 240
            th = 240
            tw = max(1, int(tile.width * th / tile.height))
            tile = tile.resize((tw, th), Image.LANCZOS)
            dr2 = ImageDraw.Draw(tile)
            dr2.text((4, 4), f"{sh}_{pid}", fill=(200, 0, 160))
            thumbs.append(tile)
        total_w = sum(t.width + 8 for t in thumbs) + 16
        row_im = Image.new("RGB", (total_w, 260), (235, 224, 198))
        cx = 8
        for t in thumbs:
            row_im.paste(t, (cx, 10))
            cx += t.width + 8
        rows.append(row_im)

    sheet_w = max(r.width for r in rows)
    sheet = Image.new("RGB", (sheet_w, 260 * len(rows)), (235, 224, 198))
    for i, r in enumerate(rows):
        sheet.paste(r, (0, i * 260))
    sheet.save(os.path.join(PARTS, "pivots_contact.jpg"), quality=90)

    with open(os.path.join(PARTS, "index.json"), "w", encoding="utf-8") as f:
        json.dump(idx, f, indent=1)
    with open(os.path.join(PARTS, "pivots.json"), "w", encoding="utf-8") as f:
        json.dump(pivots, f, indent=1)
    print("Refined parts, built uk diplomat, saved pivots.json & pivots_contact.jpg")


if __name__ == "__main__":
    main()
