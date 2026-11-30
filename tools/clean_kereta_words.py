import json
from pathlib import Path

input_dir = Path("d:/Video/proyek_kereta_cepat/input")
words_path = input_dir / "words.json"
segments_path = input_dir / "segments.json"

with open(words_path, "r", encoding="utf-8") as f:
    words = json.load(f)

with open(segments_path, "r", encoding="utf-8") as f:
    segments = json.load(f)

# Word replacements for display
replacements = {
    "rem": "ngerem",
    "ketemur": "ketemu",
    "el": "rel",
    "anjlog": "anjlok",
    "nozo": "nozel",
    "penola": "penolak",
    "selik": "selip",
    "dasyat": "dahsyat",
    "3": "tiga",
    "3,5": "3,5",
    "2": "dua",
}

for w in words:
    clean_w = w["w"].lower().strip(".,?!")
    if clean_w in replacements:
        # keep case or punctuation
        punct = "".join(c for c in w["w"] if c in ".,?!")
        w["w"] = replacements[clean_w] + punct

for s in segments:
    for w in s["words"]:
        clean_w = w["w"].lower().strip(".,?!")
        if clean_w in replacements:
            punct = "".join(c for c in w["w"] if c in ".,?!")
            w["w"] = replacements[clean_w] + punct

with open(words_path, "w", encoding="utf-8") as f:
    json.dump(words, f, indent=2, ensure_ascii=False)

with open(segments_path, "w", encoding="utf-8") as f:
    json.dump(segments, f, indent=2, ensure_ascii=False)

print("Words and segments cleaned successfully!")
