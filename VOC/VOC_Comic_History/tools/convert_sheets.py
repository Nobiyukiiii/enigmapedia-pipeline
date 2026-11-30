from PIL import Image
from pathlib import Path

src_dir = Path(r"d:\Video\VOC\VOC_Comic_History\src")
src_dir.mkdir(parents=True, exist_ok=True)

voc_jpg = Path(r"C:\Users\arinu\.gemini\antigravity\brain\ad2b559f-c524-44d8-954c-bedebbbb8127\sheet_voc_v2_1796035476504.jpg")
nus_jpg = Path(r"C:\Users\arinu\.gemini\antigravity\brain\ad2b559f-c524-44d8-954c-bedebbbb8127\sheet_nus_fixed_1796035473114.jpg")

im_v = Image.open(voc_jpg)
im_v.save(src_dir / "sheet-voc.png")
print("Saved sheet-voc.png:", im_v.size)

im_n = Image.open(nus_jpg)
im_n.save(src_dir / "sheet-nus.png")
print("Saved sheet-nus.png:", im_n.size)
