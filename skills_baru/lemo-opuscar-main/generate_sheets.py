#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Generate character sheets for Comic History Cartoon style (WW2 film)
Uses fal.ai Flux Schnell API
"""
import os
import sys
import fal_client

# Set API key
os.environ["FAL_KEY"] = "fal_sk_5ee622fd8d1948769141103a2f370e08:8da79748178c6779c87aaf88f57533c7"

PROMPT_A = """Paper puppet character sheet, comic history cartoon style, equirectangular old map aesthetic,
CHROMA GREEN #00FF00 background (full, no gradient), NO TEXT, NO FLAGS, NO POLITICAL SYMBOLS,
paper cut-out style, jointed at shoulders/elbows/knees with brass split pins visible,
oversized round head (paper card), 4 expression heads: neutral, determined, concerned, serious,
separate body parts (each on green):
  - torso (uniform coat with medals)
  - upper arms (x2), forearms with hands (x2, one pointing, one holding scroll)
  - legs (x2, one standing, one stepping)
  - props: scroll/document, brass pin, top hat (optional)
flat studio lighting, isolated on green screen, crisp edges for keying,
render at 2048x2048, PNG format, paper texture subtle"""

PROMPT_B = """Paper puppet character sheet, comic history cartoon style, equirectangular old map aesthetic,
CHROMA GREEN #00FF00 background (full, no gradient), NO TEXT, NO FLAGS, NO POLITICAL SYMBOLS,
paper cut-out style, jointed at shoulders/elbows/knees with brass split pins visible,
oversized round head (paper card), 4 expression heads: neutral, aggressive/smirk, angry/shouting, fanatical,
separate body parts (each on green):
  - torso (military greatcoat with epaulettes)
  - upper arms (x2), forearms with hands (x2, one saluting, one holding baton/sword)
  - legs (x2, goose-step pose, one standing)
  - props: baton/sword, brass pin, peaked cap (optional)
flat studio lighting, isolated on green screen, crisp edges for keying,
render at 2048x2048, PNG format, paper texture subtle"""

def generate(prompt, filename):
    print(f"Generating {filename}...")
    handler = fal_client.submit(
        "fal-ai/flux/schnell",
        arguments={
            "prompt": prompt,
            "image_size": "square_hd",
            "num_images": 1,
            "enable_safety_checker": False
        }
    )
    result = handler.get()
    url = result["images"][0]["url"]
    print(f"  URL: {url}")

    # Download
    import urllib.request
    urllib.request.urlretrieve(url, filename)
    print(f"  Saved: {filename}")

if __name__ == "__main__":
    os.makedirs("films/ww2-why", exist_ok=True)
    generate(PROMPT_A, "films/ww2-why/parts_A_001.png")
    generate(PROMPT_B, "films/ww2-why/parts_B_001.png")
    print("\n✅ DONE - 2 sheets generated in films/ww2-why/")