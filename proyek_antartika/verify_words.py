import json

with open("d:/Video/proyek_antartika/input/words.json", "r", encoding="utf-8") as f:
    words = json.load(f)

print(f"Total words: {len(words)}")

# Check any typos in whisper words:
# For example:
# "S" -> "Es"
# "Nungukurnya" -> "Mengukurnya"
# "lering" -> "lereng"
# "FONASA" -> "NASA"
# "Enigma Peria" -> "Enigmapedia"

fixes = {
    "S": "Es",
    "Satellit": "Satelit",
    "Cryoset": "CryoSat",
    "Nungukurnya": "Mengukurnya",
    "lering": "lereng",
    "FONASA": "NASA",
    "Enigma": "Enigma-",
    "Peria": "pedia."
}

cleaned = []
for i, w in enumerate(words):
    word_text = w["w"]
    if word_text in fixes:
        word_text = fixes[word_text]
    cleaned.append({
        "w": word_text,
        "s": round(w["s"], 2),
        "e": round(w["e"], 2)
    })

# Merge "Enigma-" and "pedia." if needed, or keep clean
with open("d:/Video/proyek_antartika/input/words_clean.json", "w", encoding="utf-8") as f:
    json.dump(cleaned, f, indent=2, ensure_ascii=False)

print(f"Cleaned {len(cleaned)} words!")
for idx in range(min(30, len(cleaned))):
    print(f"{idx:03d}: '{cleaned[idx]['w']}' [{cleaned[idx]['s']} - {cleaned[idx]['e']}]")
