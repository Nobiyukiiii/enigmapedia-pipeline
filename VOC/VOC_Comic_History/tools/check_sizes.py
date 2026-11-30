import json
from pathlib import Path
from PIL import Image

parts = Path(r"d:\Video\VOC\VOC_Comic_History\parts")
for sh in ("voc", "nus", "uk"):
    print(f"=== {sh} ===")
    for i in range(12):
        im = Image.open(parts / f"{sh}_{i}.png")
        print(f"  {sh}_{i}: {im.size}")
