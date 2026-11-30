import json

# Correct script words in order, matched to whisper word segments
# We will construct a clean, 100% accurately spelled word-level alignment file.

with open("d:/Video/proyek_molasses/input/words.json", "r", encoding="utf-8") as f:
    raw = json.load(f)

# Let's map raw indices to corrected Indonesian words:
corrections = {
    12: "api",
    15: "melainkan",
    16: None, # merged into 15
    17: "tsunami",
    18: "sirup",
    19: None, # merged into 18
    26: "1919",
    31: "baja", # we can split 'baja' and 'raksasa'
    35: "delapan",
    37: "liter",
    38: "molase",
    39: "kental.",
    52: "mengecat",
    58: "cokelat",
    70: "meledak",
    75: "bom!",
    77: "bukankah",
    78: None,
    79: "sirup",
    80: None,
    87: "liter",
    90: "dilepaskan",
    91: None,
    95: "tujuh",
    99: "melesat",
    102: "56",
    103: "km/jam.",
    104: None,
    105: None,
    106: "Molase",
    107: "yang",
    114: "kereta,",
    119: "orang-orang",
    120: None,
    125: "perekat.",
    126: "Saat",
    128: "terkena",
    130: "dingin",
    137: "perangkap",
    138: "maut.",
    141: "puluhan",
    144: "tragedi",
    145: None,
    152: "mencium",
    153: "aroma",
    164: "kisah",
    166: "fakta"
}

cleaned = []
i = 0
while i < len(raw):
    w_obj = raw[i]
    if i in corrections:
        correct_word = corrections[i]
        if correct_word is None:
            # Merged into previous
            if cleaned:
                cleaned[-1]["e"] = max(cleaned[-1]["e"], w_obj["e"])
            i += 1
            continue
        elif i == 31: # 'bajaraksasa'
            s = w_obj["s"]
            e = w_obj["e"]
            mid = (s + e) / 2
            cleaned.append({"w": "baja", "s": round(s, 2), "e": round(mid, 2)})
            cleaned.append({"w": "raksasa", "s": round(mid, 2), "e": round(e, 2)})
            i += 1
            continue
        elif i == 124: # 'atas'
            cleaned.append({"w": "di", "s": raw[123]["s"], "e": raw[123]["e"]})
            cleaned.append({"w": "atas", "s": w_obj["s"], "e": w_obj["e"]})
            cleaned.append({"w": "lem", "s": round(w_obj["e"], 2), "e": round(raw[125]["s"] + 0.2, 2)})
            cleaned.append({"w": "perekat.", "s": round(raw[125]["s"] + 0.2, 2), "e": raw[125]["e"]})
            i += 2 # skip 125
            continue
        elif i == 153: # 'aromamanis'
            s = w_obj["s"]
            e = w_obj["e"]
            mid = (s + e) / 2
            cleaned.append({"w": "aroma", "s": round(s, 2), "e": round(mid, 2)})
            cleaned.append({"w": "manis", "s": round(mid, 2), "e": round(e, 2)})
            i += 1
            continue
        else:
            w_obj["w"] = correct_word
    
    # Strip any trailing question marks or periods that look weird inside sentence
    cleaned.append({
        "w": w_obj["w"],
        "s": round(w_obj["s"], 2),
        "e": round(w_obj["e"], 2)
    })
    i += 1

# Check for duplicates or clean formatting
with open("d:/Video/proyek_molasses/input/words_clean.json", "w", encoding="utf-8") as f:
    json.dump(cleaned, f, indent=2, ensure_ascii=False)

print(f"Original count: {len(raw)}, Cleaned count: {len(cleaned)}")
for idx in range(min(40, len(cleaned))):
    print(f"{idx:02d}: {cleaned[idx]['w']} [{cleaned[idx]['s']} - {cleaned[idx]['e']}]")
