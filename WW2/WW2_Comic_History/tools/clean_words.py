import json
from pathlib import Path

inp = Path(r"d:\Video\WW2\WW2_Comic_History\input")
raw = json.loads((inp / "words_raw.json").read_text(encoding="utf-8"))

cleaned = []
i = 0
while i < len(raw):
    w = raw[i]
    txt = w["w"]
    low = txt.lower().strip(".,?!")
    punct = "".join(c for c in txt if c in ".,?!")

    # Merge "polan" + "dia." -> "Polandia."
    if low == "polan" and i + 1 < len(raw) and raw[i + 1]["w"].lower().startswith("dia"):
        nxt = raw[i + 1]
        p2 = "".join(c for c in nxt["w"] if c in ".,?!")
        cleaned.append({"w": "Polandia" + p2, "s": w["s"], "e": nxt["e"]})
        i += 2
        continue

    # Merge "Enigma" + "Pedia." -> keep as two or Enigmapedia
    if low == "versaise":
        txt = "Versailles" + punct
    elif low == "kuncaknya":
        txt = "Puncaknya" + punct
    elif low == "perang":
        txt = ("Perang" if txt[0].isupper() else "perang") + punct
    elif low == "dunia" and i > 0 and cleaned and cleaned[-1]["w"].lower().startswith("perang"):
        txt = "Dunia" + punct
        if cleaned[-1]["w"][0].islower():
            cleaned[-1]["w"] = "Perang"
    elif low == "rheinland":
        txt = "Rhineland" + punct

    cleaned.append({"w": txt, "s": w["s"], "e": w["e"]})
    i += 1

(inp / "words.json").write_text(
    json.dumps(cleaned, indent=2, ensure_ascii=False), encoding="utf-8"
)
print(f"Cleaned {len(cleaned)} words -> {inp / 'words.json'}")
