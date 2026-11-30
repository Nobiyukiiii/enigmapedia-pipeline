import json
from pathlib import Path

inp = Path(r"d:\Video\VOC\VOC_Comic_History\input")
raw = json.loads((inp / "words_raw.json").read_text(encoding="utf-8"))

replacements = {
    "menaklukan": "menaklukkan",
    "musantara": "Nusantara",
    "dibantan": "di Banten",
    "tomerintah": "pemerintah",
    "ngeluas": "meluas",
    "jayakarta": "Jayakarta",
}

cleaned = []
i = 0
while i < len(raw):
    w = raw[i]
    txt = w["w"]
    low = txt.lower().strip(".,?!")
    punct = "".join(c for c in txt if c in ".,?!")

    # Multi-word fixes
    if low == "cornelis" and i + 2 < len(raw) and raw[i+1]["w"].lower() == "the" and raw[i+2]["w"].lower().startswith("houtman"):
        cleaned.append({"w": "Cornelis", "s": w["s"], "e": w["e"]})
        cleaned.append({"w": "de", "s": raw[i+1]["s"], "e": raw[i+1]["e"]})
        p2 = "".join(c for c in raw[i+2]["w"] if c in ".,?!")
        cleaned.append({"w": "Houtman" + p2, "s": raw[i+2]["s"], "e": raw[i+2]["e"]})
        i += 3
        continue

    if low == "verenich" and i + 3 < len(raw) and raw[i+1]["w"].lower() == "de":
        cleaned.append({"w": "Vereenigde", "s": w["s"], "e": raw[i+1]["e"]})
        cleaned.append({"w": "Oostindische", "s": raw[i+2]["s"], "e": raw[i+2]["e"]})
        p3 = "".join(c for c in raw[i+3]["w"] if c in ".,?!")
        cleaned.append({"w": "Compagnie" + p3, "s": raw[i+3]["s"], "e": raw[i+3]["e"]})
        i += 4
        continue

    if low == "jan" and i + 3 < len(raw) and raw[i+1]["w"].lower() == "peter":
        cleaned.append({"w": "Jan", "s": w["s"], "e": w["e"]})
        cleaned.append({"w": "Pieterszoon", "s": raw[i+1]["s"], "e": raw[i+2]["e"]})
        p3 = "".join(c for c in raw[i+3]["w"] if c in ".,?!")
        cleaned.append({"w": "Coen" + p3, "s": raw[i+3]["s"], "e": raw[i+3]["e"]})
        i += 4
        continue

    if low == "jaya" and i + 1 < len(raw) and raw[i+1]["w"].lower().startswith("karta"):
        p2 = "".join(c for c in raw[i+1]["w"] if c in ".,?!")
        cleaned.append({"w": "Jayakarta" + p2, "s": w["s"], "e": raw[i+1]["e"]})
        i += 2
        continue

    if low == "membahun":
        cleaned.append({"w": "membangun" + punct, "s": w["s"], "e": w["e"]})
        i += 1
        continue

    if low == "meraja" and i + 1 < len(raw) and raw[i+1]["w"].lower().startswith("lela"):
        p2 = "".join(c for c in raw[i+1]["w"] if c in ".,?!")
        cleaned.append({"w": "merajalela" + p2, "s": w["s"], "e": raw[i+1]["e"]})
        i += 2
        continue

    if low == "dibantan":
        mid = round((w["s"] + w["e"]) / 2, 2)
        cleaned.append({"w": "di", "s": w["s"], "e": mid})
        cleaned.append({"w": "Banten" + punct, "s": mid, "e": w["e"]})
        i += 1
        continue

    if low == "enigma" and i + 1 < len(raw) and raw[i+1]["w"].lower().startswith("peria"):
        p2 = "".join(c for c in raw[i+1]["w"] if c in ".,?!")
        cleaned.append({"w": "Enigmapedia" + p2, "s": w["s"], "e": raw[i+1]["e"]})
        i += 2
        continue

    if low in replacements:
        rep = replacements[low]
        if txt[0].isupper() and rep[0].islower():
            rep = rep[0].upper() + rep[1:]
        txt = rep + punct

    cleaned.append({"w": txt, "s": w["s"], "e": w["e"]})
    i += 1

(inp / "words.json").write_text(
    json.dumps(cleaned, indent=2, ensure_ascii=False), encoding="utf-8"
)
print(f"Cleaned {len(cleaned)} words -> {inp / 'words.json'}")
