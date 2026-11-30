import json

with open("d:/Video/proyek_molasses/input/words.json", "r", encoding="utf-8") as f:
    words = json.load(f)

for i, w in enumerate(words):
    print(f"{i:03d}: '{w['w']}' [{w['s']:.2f}s - {w['e']:.2f}s]")
