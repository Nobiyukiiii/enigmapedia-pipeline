import json
ws = json.load(open(r"d:\Video\proyek_antartika\input\whisper_raw.json", encoding="utf-8"))
with open(r"d:\Video\proyek_antartika\input\words_list.txt", "w", encoding="utf-8") as f:
    for i, w in enumerate(ws):
        line = f"{i:03d} [{w['s']:6.2f}-{w['e']:6.2f}] {w['w']}"
        f.write(line + "\n")
for i, w in enumerate(ws):
    if any(k in w["w"].lower() for k in ["700", "antartika", "naik", "4", "cm", "tebal", "26", "litos", "tertekuk", "spring", "cair", "karamel", "rebound", "nasa", "kanada", "tercepat", "lereng", "instability", "positif", "juta", "70", "30", "3,3", "jakarta", "surabaya", "miami", "amsterdam", "ingat", "10.000", "10000", "enigmapedia"]):
        print(f"{i:03d} [{w['s']:6.2f}-{w['e']:6.2f}] {w['w']}")
