import os
import math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

OUTPUT_DIR = r"d:\Video\assets\scenes"
os.makedirs(OUTPUT_DIR, exist_ok=True)

# We draw at 2x resolution (2160x3840) and resize to 1080x1920 with LANCZOS for super clean vector/editorial quality
W2 = 2160
H2 = 3840

def create_base(color_top, color_bottom):
    """Creates a smooth vertical gradient base with subtle paper/canvas grain."""
    base = Image.new("RGB", (W2, H2))
    # Vertical gradient
    top_r, top_g, top_b = color_top
    bot_r, bot_g, bot_b = color_bottom
    y = np.linspace(0, 1, H2)[:, None]
    r = (top_r * (1 - y) + bot_r * y).astype(np.uint8)
    g = (top_g * (1 - y) + bot_g * y).astype(np.uint8)
    b = (top_b * (1 - y) + bot_b * y).astype(np.uint8)
    arr = np.repeat(np.concatenate([r, g, b], axis=1)[:, :, None], 1, axis=2).reshape(H2, 1, 3)
    arr = np.repeat(arr, W2, axis=1)
    
    # Subtle canvas grain noise
    noise = np.random.normal(0, 4.0, (H2, W2, 3))
    arr = np.clip(arr.astype(np.float32) + noise, 0, 255).astype(np.uint8)
    return Image.fromarray(arr, "RGB")

def add_glow_circle(img, center, radius, color, blur_radius=60):
    glow_layer = Image.new("RGBA", (W2, H2), (0, 0, 0, 0))
    d = ImageDraw.Draw(glow_layer)
    x, y = center
    d.ellipse([x - radius, y - radius, x + radius, y + radius], fill=color)
    glow_layer = glow_layer.filter(ImageFilter.GaussianBlur(blur_radius))
    return Image.alpha_composite(img.convert("RGBA"), glow_layer).convert("RGB")

def draw_vignette(img, intensity=0.3):
    vignette = Image.new("RGBA", (W2, H2), (0, 0, 0, 0))
    d = ImageDraw.Draw(vignette)
    d.rectangle([0, 0, W2, H2], fill=(10, 15, 25, int(255 * intensity * 0.3)))
    d.ellipse([-W2*0.2, -H2*0.2, W2*1.2, H2*1.2], fill=(0, 0, 0, 0))
    vignette = vignette.filter(ImageFilter.GaussianBlur(150))
    return Image.alpha_composite(img.convert("RGBA"), vignette).convert("RGB")

def save_scene(img, filename):
    final_img = draw_vignette(img, 0.25)
    final_1080 = final_img.resize((1080, 1920), Image.Resampling.LANCZOS)
    out_path = os.path.join(OUTPUT_DIR, filename)
    final_1080.save(out_path, quality=95)
    print(f"Saved: {out_path}")

# ==================== SCENE BUILDERS ====================

def gen_scene_01():
    # Scene 01: Character in dark room lit by blue glow of smartphone
    img = create_base((12, 18, 36), (6, 9, 20)) # Dark navy
    # Add room elements: bed outline, window with cold city light outside
    draw = ImageDraw.Draw(img, "RGBA")
    # Soft moonlight window on the left
    draw.rectangle([W2*0.1, H2*0.15, W2*0.35, H2*0.45], fill=(30, 45, 75, 120), outline=(70, 100, 140, 180), width=8)
    draw.line([W2*0.225, H2*0.15, W2*0.225, H2*0.45], fill=(70, 100, 140, 180), width=6)
    draw.line([W2*0.1, H2*0.30, W2*0.35, H2*0.30], fill=(70, 100, 140, 180), width=6)
    
    # Bed mattress and pillow
    draw.rounded_rectangle([W2*0.15, H2*0.55, W2*0.85, H2*0.80], radius=40, fill=(20, 28, 50, 230))
    draw.ellipse([W2*0.25, H2*0.50, W2*0.50, H2*0.62], fill=(35, 45, 70, 255)) # Pillow
    
    # Character lying down: Head and torso silhouette
    draw.ellipse([W2*0.32, H2*0.51, W2*0.45, H2*0.61], fill=(210, 180, 155, 255)) # Face in warm beige
    # Hair
    draw.chord([W2*0.30, H2*0.49, W2*0.45, H2*0.60], 120, 310, fill=(25, 20, 30, 255))
    # Eye looking wistfully down at phone
    draw.line([W2*0.38, H2*0.55, W2*0.41, H2*0.55], fill=(40, 30, 35, 255), width=6)
    
    # Hand holding smartphone
    draw.rounded_rectangle([W2*0.42, H2*0.42, W2*0.58, H2*0.56], radius=24, fill=(15, 20, 30, 255), outline=(100, 180, 240, 220), width=8) # Phone body
    # Glowing screen
    draw.rounded_rectangle([W2*0.435, H2*0.43, W2*0.565, H2*0.55], radius=16, fill=(180, 235, 255, 255))
    
    # Cold blue screen glow cast onto face and chest
    img = add_glow_circle(img, (int(W2*0.50), int(H2*0.49)), int(W2*0.25), (60, 180, 255, 140), blur_radius=90)
    save_scene(img, "scene_01.png")

def gen_scene_02():
    # Scene 02: Floating social media achievement cards (graduation, dream job)
    img = create_base((18, 25, 48), (10, 15, 30))
    draw = ImageDraw.Draw(img, "RGBA")
    
    # Background subtle phone frame
    draw.rounded_rectangle([W2*0.12, H2*0.12, W2*0.88, H2*0.88], radius=60, fill=(25, 35, 65, 100), outline=(50, 75, 120, 180), width=10)
    
    # Card 1: Graduation Card (top-center)
    c1_x1, c1_y1, c1_x2, c1_y2 = W2*0.18, H2*0.18, W2*0.82, H2*0.38
    draw.rounded_rectangle([c1_x1, c1_y1, c1_x2, c1_y2], radius=36, fill=(245, 240, 230, 240), outline=(230, 130, 60, 200), width=8)
    # Mortarboard hat icon
    draw.polygon([(W2*0.50, H2*0.22), (W2*0.62, H2*0.26), (W2*0.50, H2*0.30), (W2*0.38, H2*0.26)], fill=(30, 35, 60, 255))
    draw.rectangle([W2*0.44, H2*0.28, W2*0.56, H2*0.32], fill=(30, 35, 60, 255))
    # Confetti & stars
    for offset in [(-120, -20), (140, -10), (-90, 40), (120, 50)]:
        draw.ellipse([W2*0.50 + offset[0] - 12, H2*0.26 + offset[1] - 12, W2*0.50 + offset[0] + 12, H2*0.26 + offset[1] + 12], fill=(240, 140, 50, 255))
    # Celebration text bar
    draw.rounded_rectangle([W2*0.30, H2*0.34, W2*0.70, H2*0.36], radius=10, fill=(50, 60, 90, 180))
    
    # Card 2: Dream Job Offer Card (middle)
    c2_x1, c2_y1, c2_x2, c2_y2 = W2*0.16, H2*0.42, W2*0.84, H2*0.62
    draw.rounded_rectangle([c2_x1, c2_y1, c2_x2, c2_y2], radius=36, fill=(240, 235, 225, 245), outline=(70, 150, 220, 200), width=8)
    # Briefcase / Office badge
    draw.rounded_rectangle([W2*0.43, H2*0.46, W2*0.57, H2*0.54], radius=18, fill=(40, 70, 110, 255))
    draw.arc([W2*0.47, H2*0.44, W2*0.53, H2*0.48], 180, 0, fill=(40, 70, 110, 255), width=8)
    # Likes & comments icon row
    draw.ellipse([W2*0.25, H2*0.57, W2*0.31, H2*0.60], fill=(230, 70, 80, 240)) # Heart
    draw.rounded_rectangle([W2*0.34, H2*0.58, W2*0.55, H2*0.595], radius=8, fill=(80, 95, 125, 180))
    draw.rounded_rectangle([W2*0.60, H2*0.58, W2*0.76, H2*0.595], radius=8, fill=(80, 95, 125, 180))
    
    # Ambient floating glows
    img = add_glow_circle(img, (int(W2*0.50), int(H2*0.27)), int(W2*0.30), (255, 170, 80, 90), blur_radius=70)
    save_scene(img, "scene_02.png")

def gen_scene_03():
    # Scene 03: Contrast cafe/startup vs contemplative character reflection
    img = create_base((20, 25, 45), (10, 12, 25))
    draw = ImageDraw.Draw(img, "RGBA")
    
    # Right side: Warm bustling cafe/startup window
    draw.rounded_rectangle([W2*0.48, H2*0.18, W2*0.92, H2*0.65], radius=40, fill=(245, 220, 180, 220), outline=(220, 140, 60, 220), width=10)
    # Warm cafe lights
    for cx in [W2*0.60, W2*0.80]:
        draw.line([cx, H2*0.18, cx, H2*0.25], fill=(120, 80, 40, 200), width=6)
        draw.ellipse([cx - 25, H2*0.25 - 15, cx + 25, H2*0.25 + 20], fill=(255, 200, 100, 255))
    # Startup entrepreneur silhouette at desk with laptop
    draw.ellipse([W2*0.70, H2*0.34, W2*0.78, H2*0.42], fill=(60, 45, 40, 255)) # Head
    draw.polygon([(W2*0.65, H2*0.42), (W2*0.83, H2*0.42), (W2*0.86, H2*0.56), (W2*0.62, H2*0.56)], fill=(60, 45, 40, 255))
    # Glowing laptop
    draw.polygon([(W2*0.58, H2*0.52), (W2*0.66, H2*0.47), (W2*0.67, H2*0.53)], fill=(220, 240, 255, 255))
    
    # Left side: Our character in rain/dark glass reflection
    draw.ellipse([W2*0.18, H2*0.30, W2*0.38, H2*0.50], fill=(30, 42, 68, 240)) # Head silhouette
    draw.polygon([(W2*0.10, H2*0.50), (W2*0.46, H2*0.50), (W2*0.48, H2*0.75), (W2*0.08, H2*0.75)], fill=(22, 32, 54, 240))
    # Subtle question mark in dark atmosphere
    draw.arc([W2*0.22, H2*0.16, W2*0.34, H2*0.24], 180, 360, fill=(90, 120, 165, 200), width=10)
    draw.line([W2*0.34, H2*0.20, W2*0.28, H2*0.26], fill=(90, 120, 165, 200), width=10)
    draw.ellipse([W2*0.26, H2*0.28, W2*0.30, H2*0.30], fill=(90, 120, 165, 200))
    
    img = add_glow_circle(img, (int(W2*0.70), int(H2*0.35)), int(W2*0.32), (255, 180, 80, 100), blur_radius=80)
    save_scene(img, "scene_03.png")

def gen_scene_04():
    # Scene 04: The Iceberg Metaphor (Golden trophy on tip, massive struggle below water)
    img = create_base((28, 42, 70), (8, 14, 28))
    draw = ImageDraw.Draw(img, "RGBA")
    
    # Waterline across H2*0.36
    water_y = H2 * 0.36
    # Deep underwater iceberg mass
    iceberg_pts = [
        (W2*0.42, water_y - H2*0.10), # Tip above
        (W2*0.58, water_y - H2*0.10),
        (W2*0.72, water_y),          # Water intersect
        (W2*0.86, water_y + H2*0.22), # Bulging underwater
        (W2*0.76, water_y + H2*0.42),
        (W2*0.50, water_y + H2*0.50), # Bottom point
        (W2*0.24, water_y + H2*0.42),
        (W2*0.14, water_y + H2*0.22),
        (W2*0.28, water_y)
    ]
    # Draw underwater body
    draw.polygon(iceberg_pts, fill=(18, 30, 52, 240), outline=(55, 90, 135, 220), width=8)
    
    # Above water portion (bright iceberg tip)
    tip_pts = [(W2*0.42, water_y - H2*0.10), (W2*0.58, water_y - H2*0.10), (W2*0.72, water_y), (W2*0.28, water_y)]
    draw.polygon(tip_pts, fill=(235, 245, 255, 255), outline=(180, 215, 245, 255), width=8)
    
    # Glowing Golden Trophy on top
    trophy_y = water_y - H2*0.16
    draw.polygon([(W2*0.46, trophy_y), (W2*0.54, trophy_y), (W2*0.52, trophy_y + H2*0.04), (W2*0.48, trophy_y + H2*0.04)], fill=(245, 175, 45, 255))
    draw.rectangle([W2*0.45, trophy_y + H2*0.04, W2*0.55, trophy_y + H2*0.055], fill=(225, 150, 30, 255))
    
    # Water surface glowing line
    draw.line([W2*0.05, water_y, W2*0.95, water_y], fill=(90, 180, 230, 240), width=12)
    
    # Metaphors underwater: crumpled failure notes, alarm clock
    for cy in [water_y + H2*0.12, water_y + H2*0.24, water_y + H2*0.34]:
        draw.rounded_rectangle([W2*0.35, cy - 25, W2*0.65, cy + 25], radius=15, fill=(35, 55, 85, 200))
        draw.line([W2*0.40, cy, W2*0.60, cy], fill=(90, 120, 160, 200), width=6)
        
    img = add_glow_circle(img, (int(W2*0.50), int(trophy_y)), int(W2*0.22), (255, 200, 60, 150), blur_radius=65)
    save_scene(img, "scene_04.png")

def gen_scene_05():
    # Scene 05: Spiral winding staircase ascending through shadows to spotlight
    img = create_base((22, 30, 52), (10, 14, 26))
    draw = ImageDraw.Draw(img, "RGBA")
    
    # Winding path / steps ascending
    steps = [
        (W2*0.20, H2*0.72, W2*0.45, H2*0.76),
        (W2*0.40, H2*0.62, W2*0.75, H2*0.66),
        (W2*0.55, H2*0.52, W2*0.80, H2*0.56),
        (W2*0.35, H2*0.42, W2*0.65, H2*0.46),
        (W2*0.25, H2*0.32, W2*0.50, H2*0.36),
        (W2*0.40, H2*0.22, W2*0.60, H2*0.26),
    ]
    for s in steps:
        draw.rounded_rectangle([s[0], s[1], s[2], s[3]], radius=20, fill=(38, 52, 82, 230), outline=(80, 110, 160, 180), width=8)
        
    # Silhouette climbing at bottom
    draw.ellipse([W2*0.28, H2*0.65, W2*0.34, H2*0.71], fill=(18, 24, 38, 255))
    draw.polygon([(W2*0.26, H2*0.71), (W2*0.36, H2*0.71), (W2*0.38, H2*0.78), (W2*0.24, H2*0.78)], fill=(18, 24, 38, 255))
    
    # Warm spotlight at the peak
    img = add_glow_circle(img, (int(W2*0.50), int(H2*0.18)), int(W2*0.30), (255, 220, 130, 180), blur_radius=85)
    save_scene(img, "scene_05.png")

def gen_scene_06():
    # Scene 06: Phone viewfinder cropping only the perfect golden corner of a messy room
    img = create_base((18, 24, 40), (10, 15, 28))
    draw = ImageDraw.Draw(img, "RGBA")
    
    # Messy background items (books, tangled cables, half-drunk mug)
    draw.rounded_rectangle([W2*0.10, H2*0.55, W2*0.35, H2*0.68], radius=15, fill=(30, 40, 60, 160)) # books
    draw.arc([W2*0.65, H2*0.58, W2*0.85, H2*0.75], 0, 360, fill=(45, 60, 85, 150), width=8) # cable loop
    
    # Glowing Smartphone Viewfinder in center
    vw_x1, vw_y1, vw_x2, vw_y2 = W2*0.24, H2*0.22, W2*0.76, H2*0.58
    # Inside the viewfinder: warm, golden, peaceful aesthetic plant and coffee
    draw.rounded_rectangle([vw_x1, vw_y1, vw_x2, vw_y2], radius=32, fill=(245, 230, 205, 245), outline=(235, 145, 60, 230), width=10)
    # Inside flower vase & warm steam
    draw.ellipse([W2*0.45, H2*0.42, W2*0.55, H2*0.52], fill=(210, 120, 60, 255))
    draw.line([W2*0.50, H2*0.30, W2*0.50, H2*0.42], fill=(60, 140, 80, 255), width=8)
    draw.ellipse([W2*0.46, H2*0.26, W2*0.54, H2*0.32], fill=(240, 180, 80, 255))
    
    # Viewfinder target brackets
    b_len = 50
    draw.line([vw_x1 + 40, vw_y1 + 40, vw_x1 + 40 + b_len, vw_y1 + 40], fill=(255, 150, 50, 255), width=8)
    draw.line([vw_x1 + 40, vw_y1 + 40, vw_x1 + 40, vw_y1 + 40 + b_len], fill=(255, 150, 50, 255), width=8)
    draw.line([vw_x2 - 40, vw_y2 - 40, vw_x2 - 40 - b_len, vw_y2 - 40], fill=(255, 150, 50, 255), width=8)
    draw.line([vw_x2 - 40, vw_y2 - 40, vw_x2 - 40, vw_y2 - 40 - b_len], fill=(255, 150, 50, 255), width=8)
    
    img = add_glow_circle(img, (int(W2*0.50), int(H2*0.40)), int(W2*0.26), (255, 190, 90, 120), blur_radius=70)
    save_scene(img, "scene_06.png")

def gen_scene_07():
    # Scene 07: Conceptual Social Comparison - Profile Head + Neural Network + Balance Scales
    img = create_base((24, 34, 56), (12, 18, 32))
    draw = ImageDraw.Draw(img, "RGBA")
    
    # Head profile silhouette in center
    cx, cy = W2*0.50, H2*0.42
    draw.ellipse([cx - W2*0.22, cy - H2*0.14, cx + W2*0.22, cy + H2*0.14], fill=(36, 50, 78, 230), outline=(80, 120, 180, 200), width=8)
    
    # Neural nodes inside head
    nodes = [(cx - 150, cy - 80), (cx + 120, cy - 120), (cx - 80, cy + 90), (cx + 140, cy + 80), (cx, cy - 20)]
    for n1 in nodes:
        for n2 in nodes:
            if n1 != n2:
                draw.line([n1[0], n1[1], n2[0], n2[1]], fill=(100, 180, 240, 120), width=5)
    for n in nodes:
        draw.ellipse([n[0]-16, n[1]-16, n[0]+16, n[1]+16], fill=(245, 160, 60, 240))
        
    # Artistic Balance Scale suspended below
    scale_y = H2*0.62
    draw.line([cx, scale_y - 120, cx, scale_y + 120], fill=(210, 180, 140, 220), width=10) # Center pole
    draw.line([cx - 260, scale_y - 80, cx + 260, scale_y - 40], fill=(210, 180, 140, 220), width=8) # Crossbar tilted
    # Left pan & Right pan
    draw.line([cx - 260, scale_y - 80, cx - 290, scale_y + 40], fill=(160, 140, 110, 200), width=6)
    draw.line([cx - 260, scale_y - 80, cx - 230, scale_y + 40], fill=(160, 140, 110, 200), width=6)
    draw.ellipse([cx - 310, scale_y + 35, cx - 210, scale_y + 65], fill=(240, 180, 80, 240))
    
    draw.line([cx + 260, scale_y - 40, cx + 230, scale_y + 80], fill=(160, 140, 110, 200), width=6)
    draw.line([cx + 260, scale_y - 40, cx + 290, scale_y + 80], fill=(160, 140, 110, 200), width=6)
    draw.ellipse([cx + 210, scale_y + 75, cx + 310, scale_y + 105], fill=(240, 180, 80, 240))
    
    img = add_glow_circle(img, (int(cx), int(cy)), int(W2*0.28), (70, 160, 240, 100), blur_radius=75)
    save_scene(img, "scene_07.png")

def gen_scene_08():
    # Scene 08: Motivation spark & ascending footsteps towards morning light
    img = create_base((30, 45, 75), (210, 130, 60)) # Transition to warm beige/orange
    draw = ImageDraw.Draw(img, "RGBA")
    
    # Sun rising at the horizon
    sun_x, sun_y = W2*0.50, H2*0.35
    draw.ellipse([sun_x - 180, sun_y - 180, sun_x + 180, sun_y + 180], fill=(255, 235, 170, 255))
    
    # Rolling green/earth hill
    hill_pts = [(0, H2*0.55), (W2*0.50, H2*0.48), (W2, H2*0.58), (W2, H2), (0, H2)]
    draw.polygon(hill_pts, fill=(50, 70, 60, 240))
    
    # Footprints climbing upward
    footsteps = [(W2*0.35, H2*0.78), (W2*0.40, H2*0.70), (W2*0.43, H2*0.63), (W2*0.48, H2*0.56)]
    for fp in footsteps:
        draw.ellipse([fp[0]-18, fp[1]-28, fp[0]+18, fp[1]+28], fill=(230, 175, 110, 200))
        
    img = add_glow_circle(img, (int(sun_x), int(sun_y)), int(W2*0.32), (255, 210, 120, 170), blur_radius=90)
    save_scene(img, "scene_08.png")

def gen_scene_09():
    # Scene 09: Giant golden measuring ruler casting heavy shadow over small person
    img = create_base((22, 28, 48), (12, 16, 28))
    draw = ImageDraw.Draw(img, "RGBA")
    
    # Giant golden ruler vertically in the middle-right
    r_x1, r_y1, r_x2, r_y2 = W2*0.55, H2*0.12, W2*0.80, H2*0.80
    draw.rounded_rectangle([r_x1, r_y1, r_x2, r_y2], radius=24, fill=(240, 185, 65, 255), outline=(190, 130, 30, 255), width=8)
    # Ruler tick marks
    for y in range(int(r_y1 + 60), int(r_y2 - 60), 60):
        length = 60 if (y % 180 == 0) else 30
        draw.line([r_x1 + 10, y, r_x1 + 10 + length, y], fill=(130, 80, 20, 255), width=6)
        
    # Long heavy shadow stretching to the left
    shadow_pts = [(r_x1, r_y2 - 40), (r_x1, r_y1 + 100), (W2*0.10, r_y2), (W2*0.55, r_y2)]
    draw.polygon(shadow_pts, fill=(12, 16, 30, 180))
    
    # Small character silhouette standing in the shadow looking up
    px, py = W2*0.32, H2*0.68
    draw.ellipse([px - 30, py - 60, px + 30, py], fill=(180, 160, 140, 255)) # Head
    draw.polygon([(px - 35, py), (px + 35, py), (px + 45, py + 120), (px - 45, py + 120)], fill=(30, 40, 60, 255))
    
    img = add_glow_circle(img, (int(W2*0.68), int(H2*0.35)), int(W2*0.25), (255, 210, 100, 110), blur_radius=70)
    save_scene(img, "scene_09.png")

def gen_scene_10():
    # Scene 10: Diverse paths across stylized landscape (river, mountain, forest)
    img = create_base((210, 230, 240), (240, 225, 200)) # Warm beige & soft sky
    draw = ImageDraw.Draw(img, "RGBA")
    
    # Mountains in background
    draw.polygon([(0, H2*0.38), (W2*0.35, H2*0.22), (W2*0.70, H2*0.38)], fill=(130, 150, 180, 220))
    draw.polygon([(W2*0.40, H2*0.38), (W2*0.75, H2*0.20), (W2, H2*0.38)], fill=(150, 170, 200, 220))
    
    # Path 1: River trail (blue winding ribbon)
    draw.line([W2*0.15, H2*0.85, W2*0.25, H2*0.65, W2*0.18, H2*0.48, W2*0.35, H2*0.38], fill=(70, 160, 220, 240), width=18)
    # Path 2: Mountain trail (terracotta / soft orange winding)
    draw.line([W2*0.50, H2*0.85, W2*0.55, H2*0.65, W2*0.48, H2*0.48, W2*0.65, H2*0.35], fill=(230, 120, 70, 240), width=18)
    # Path 3: Forest trail (gentle olive green)
    draw.line([W2*0.85, H2*0.85, W2*0.78, H2*0.65, W2*0.85, H2*0.50, W2*0.80, H2*0.38], fill=(90, 160, 100, 240), width=18)
    
    # Stylized minimalist trees
    for tx, ty in [(W2*0.75, H2*0.58), (W2*0.88, H2*0.68), (W2*0.12, H2*0.72)]:
        draw.line([tx, ty, tx, ty + 40], fill=(80, 60, 50, 255), width=6)
        draw.ellipse([tx - 35, ty - 50, tx + 35, ty + 10], fill=(100, 170, 110, 240))
        
    save_scene(img, "scene_10.png")

def gen_scene_11():
    # Scene 11: Two travelers - one sprinting with speed, one walking calmly
    img = create_base((235, 230, 215), (220, 205, 185)) # Warm editorial beige
    draw = ImageDraw.Draw(img, "RGBA")
    
    # Two tracks side by side
    draw.line([W2*0.30, H2*0.20, W2*0.30, H2*0.85], fill=(190, 175, 155, 180), width=12)
    draw.line([W2*0.70, H2*0.20, W2*0.70, H2*0.85], fill=(190, 175, 155, 180), width=12)
    
    # Left: Fast Runner (leaning forward, motion lines)
    rx, ry = W2*0.30, H2*0.38
    draw.ellipse([rx - 28, ry - 70, rx + 28, ry - 14], fill=(210, 80, 60, 255))
    draw.line([rx, ry - 14, rx + 25, ry + 50], fill=(210, 80, 60, 255), width=18)
    # Speed trails
    for dy in [-40, 0, 40]:
        draw.line([rx - 120, ry + dy, rx - 40, ry + dy], fill=(230, 120, 90, 160), width=8)
        
    # Right: Calm Walker with walking stick taking time
    wx, wy = W2*0.70, H2*0.62
    draw.ellipse([wx - 28, wy - 70, wx + 28, wy - 14], fill=(60, 110, 160, 255)) # Head
    draw.line([wx, wy - 14, wx, wy + 60], fill=(60, 110, 160, 255), width=20) # Body
    draw.line([wx + 30, wy, wx + 40, wy + 90], fill=(120, 90, 70, 255), width=8) # Walking stick
    
    save_scene(img, "scene_11.png")

def gen_scene_12():
    # Scene 12: Close-up of calm walker smiling, touching a blooming flower in warm sunlight
    img = create_base((250, 235, 200), (235, 190, 140)) # Warm golden morning
    draw = ImageDraw.Draw(img, "RGBA")
    
    # Sunbeams streaming from upper-right
    for angle in range(-20, 60, 12):
        rad = math.radians(angle)
        x2 = W2 + math.cos(rad) * 2000
        y2 = math.sin(rad) * 2000
        draw.line([W2*0.90, H2*0.15, x2, y2], fill=(255, 245, 210, 70), width=45)
        
    # Calm smiling character profile in warm tones
    cx, cy = W2*0.35, H2*0.48
    draw.ellipse([cx - 140, cy - 180, cx + 140, cy + 100], fill=(240, 205, 175, 255)) # Face
    draw.chord([cx - 150, cy - 200, cx + 140, cy + 50], 120, 310, fill=(50, 40, 45, 255)) # Hair
    draw.arc([cx + 20, cy - 20, cx + 80, cy + 30], 20, 160, fill=(180, 80, 60, 255), width=8) # Peaceful smile
    
    # Blooming wildflower held in hand
    fx, fy = W2*0.62, H2*0.62
    draw.line([fx, fy + 80, fx, fy + 220], fill=(70, 140, 80, 255), width=10) # Stem
    draw.ellipse([fx - 50, fy - 50, fx + 50, fy + 50], fill=(245, 120, 80, 255)) # Petals
    draw.ellipse([fx - 22, fy - 22, fx + 22, fy + 22], fill=(255, 210, 80, 255)) # Center
    
    img = add_glow_circle(img, (int(W2*0.75), int(H2*0.30)), int(W2*0.35), (255, 220, 130, 140), blur_radius=90)
    save_scene(img, "scene_12.png")

def gen_scene_14():
    # Scene 14: Metaphor of growth - Young sprout with lush green leaves above, vast sturdy roots below
    img = create_base((235, 245, 230), (55, 42, 35)) # Sky above, rich dark soil below
    draw = ImageDraw.Draw(img, "RGBA")
    
    ground_y = H2 * 0.44
    draw.rectangle([0, ground_y, W2, H2], fill=(65, 48, 38, 255)) # Rich soil
    draw.line([0, ground_y, W2, ground_y], fill=(110, 160, 90, 255), width=14) # Grass line
    
    # Sprout Stem and fresh green leaves in sunlight
    sx = W2 * 0.50
    draw.line([sx, ground_y, sx, ground_y - 280], fill=(75, 165, 80, 255), width=16)
    # Leaves
    draw.ellipse([sx - 140, ground_y - 260, sx, ground_y - 190], fill=(100, 195, 95, 255))
    draw.ellipse([sx, ground_y - 320, sx + 140, ground_y - 250], fill=(120, 215, 110, 255))
    
    # Deep, sprawling, powerful root network beneath soil
    def draw_roots(x, y, length, angle, depth):
        if depth <= 0:
            return
        rad = math.radians(angle)
        x2 = x + math.cos(rad) * length
        y2 = y + math.sin(rad) * length
        draw.line([x, y, x2, y2], fill=(215, 190, 150, 230), width=max(4, int(depth * 3.5)))
        draw_roots(x2, y2, length * 0.75, angle - 25, depth - 1)
        draw_roots(x2, y2, length * 0.75, angle + 25, depth - 1)
        
    draw_roots(sx, ground_y + 10, 220, 85, 4)
    draw_roots(sx, ground_y + 10, 200, 95, 4)
    
    img = add_glow_circle(img, (int(sx), int(ground_y - 320)), int(W2*0.25), (255, 230, 130, 140), blur_radius=75)
    save_scene(img, "scene_14.png")

def gen_scene_15():
    # Scene 15: Putting phone down face down on table, turning to look out sunlit window
    img = create_base((240, 225, 200), (210, 180, 145))
    draw = ImageDraw.Draw(img, "RGBA")
    
    # Large bright sunlit window
    draw.rounded_rectangle([W2*0.35, H2*0.12, W2*0.90, H2*0.55], radius=40, fill=(255, 248, 230, 255), outline=(190, 150, 110, 220), width=10)
    # Blue sky & golden clouds in window
    draw.ellipse([W2*0.50, H2*0.22, W2*0.80, H2*0.38], fill=(255, 210, 130, 200))
    
    # Table surface
    draw.polygon([(0, H2*0.62), (W2, H2*0.55), (W2, H2), (0, H2)], fill=(120, 85, 60, 255))
    
    # Phone placed face down calmly on table
    draw.rounded_rectangle([W2*0.15, H2*0.68, W2*0.36, H2*0.82], radius=24, fill=(45, 55, 75, 255), outline=(75, 90, 120, 255), width=8)
    # Camera lenses on back of phone
    draw.ellipse([W2*0.18, H2*0.70, W2*0.22, H2*0.74], fill=(25, 30, 45, 255))
    
    # Character profile looking toward the window with genuine smile
    draw.ellipse([W2*0.48, H2*0.45, W2*0.64, H2*0.60], fill=(235, 195, 165, 255)) # Head
    draw.chord([W2*0.46, H2*0.42, W2*0.62, H2*0.58], 130, 310, fill=(45, 35, 40, 255)) # Hair
    
    img = add_glow_circle(img, (int(W2*0.65), int(H2*0.28)), int(W2*0.32), (255, 225, 140, 160), blur_radius=85)
    save_scene(img, "scene_15.png")

def gen_scene_16():
    # Scene 16: Two Seasons - Spring cherry blossom blooming on left, majestic autumn tree on right
    img = create_base((235, 240, 245), (240, 220, 200))
    draw = ImageDraw.Draw(img, "RGBA")
    
    # Left: Pink Spring Cherry Blossom Tree
    draw.line([W2*0.28, H2*0.75, W2*0.28, H2*0.45], fill=(90, 70, 60, 255), width=24)
    for bx, by in [(W2*0.20, H2*0.40), (W2*0.36, H2*0.42), (W2*0.28, H2*0.32)]:
        draw.ellipse([bx - 120, by - 90, bx + 120, by + 90], fill=(255, 185, 205, 240))
        
    # Right: Golden Autumn Maple Tree
    draw.line([W2*0.72, H2*0.75, W2*0.72, H2*0.45], fill=(80, 60, 50, 255), width=24)
    for bx, by in [(W2*0.64, H2*0.40), (W2*0.80, H2*0.42), (W2*0.72, H2*0.32)]:
        draw.ellipse([bx - 120, by - 90, bx + 120, by + 90], fill=(245, 145, 55, 240))
        
    # Dividing gentle curved hill
    draw.arc([W2*0.05, H2*0.68, W2*0.95, H2*0.95], 180, 360, fill=(150, 175, 130, 255), width=16)
    
    save_scene(img, "scene_16.png")

def gen_scene_17():
    # Scene 17: Character walking along hilltop ridge towards breathtaking golden sunset horizon
    img = create_base((245, 140, 60), (255, 210, 110)) # Majestic golden sunset sky
    draw = ImageDraw.Draw(img, "RGBA")
    
    # Huge glowing setting sun
    sun_x, sun_y = W2*0.50, H2*0.38
    draw.ellipse([sun_x - 300, sun_y - 300, sun_x + 300, sun_y + 300], fill=(255, 240, 180, 255))
    
    # Flying birds in distance
    for bx, by in [(W2*0.30, H2*0.25), (W2*0.36, H2*0.22), (W2*0.72, H2*0.28)]:
        draw.arc([bx - 25, by - 15, bx, by + 15], 180, 360, fill=(60, 35, 25, 220), width=6)
        draw.arc([bx, by - 15, bx + 25, by + 15], 180, 360, fill=(60, 35, 25, 220), width=6)
        
    # Hilltop ridge silhouette
    ridge_pts = [(0, H2*0.65), (W2*0.45, H2*0.56), (W2, H2*0.68), (W2, H2), (0, H2)]
    draw.polygon(ridge_pts, fill=(35, 25, 30, 255))
    
    # Character walking away into sunset (silhouette)
    cx, cy = W2*0.48, H2*0.54
    draw.ellipse([cx - 25, cy - 65, cx + 25, cy - 15], fill=(35, 25, 30, 255)) # Head
    draw.polygon([(cx - 30, cy - 15), (cx + 30, cy - 15), (cx + 35, cy + 55), (cx - 35, cy + 55)], fill=(35, 25, 30, 255))
    
    img = add_glow_circle(img, (int(sun_x), int(sun_y)), int(W2*0.40), (255, 210, 90, 180), blur_radius=110)
    save_scene(img, "scene_17.png")

def main():
    print("Generating scene illustrations...")
    gen_scene_01()
    gen_scene_02()
    gen_scene_03()
    gen_scene_04()
    gen_scene_05()
    gen_scene_06()
    gen_scene_07()
    gen_scene_08()
    gen_scene_09()
    gen_scene_10()
    gen_scene_11()
    gen_scene_12()
    # scene_13 already generated by AI
    gen_scene_14()
    gen_scene_15()
    gen_scene_16()
    gen_scene_17()
    print("All scene illustrations created successfully!")

if __name__ == "__main__":
    main()
