import json, re, difflib, os

proj_dir = r"d:\Video\proyek_danau_nyos"
proyek_path = os.path.join(proj_dir, "proyek.json")
raw_path = os.path.join(proj_dir, "input", "whisper_raw.json")
out_words_path = os.path.join(proj_dir, "input", "words.json")

p = json.load(open(proyek_path, encoding="utf-8"))
raw = json.load(open(raw_path, encoding="utf-8"))

def clean(w):
    return re.sub(r"[^a-z0-9]", "", w.lower())

script_words = []
scene_word_ranges = []
for idx, sc in enumerate(p["adegan"]):
    ws = [w for w in re.split(r"\s+", (sc.get("narasi") or "").strip()) if w]
    start_i = len(script_words)
    for w in ws:
        script_words.append(w)
    scene_word_ranges.append((start_i, len(script_words)))

a = [clean(w) for w in script_words]
b = [clean(x["w"]) for x in raw]

sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
aligned = [None] * len(a)
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag == "equal":
        for k in range(i2 - i1):
            aligned[i1 + k] = (raw[j1 + k]["s"], raw[j1 + k]["e"])
    elif tag == "replace" and (i2 - i1) > 0 and (j2 - j1) > 0:
        t0 = raw[j1]["s"]
        t1 = raw[j2 - 1]["e"]
        cnt = i2 - i1
        dt = (t1 - t0) / cnt
        for k in range(cnt):
            aligned[i1 + k] = (round(t0 + k * dt, 3), round(t0 + (k + 1) * dt, 3))

# Fill any remaining None (insertions/deletions) by interpolating between nearest neighbors
n = len(aligned)
for i in range(n):
    if aligned[i] is None:
        # find prev and next
        prev_t = 0.0
        for pi in range(i - 1, -1, -1):
            if aligned[pi] is not None:
                prev_t = aligned[pi][1]
                break
        next_t = raw[-1]["e"]
        next_cnt = 1
        for ni in range(i + 1, n):
            if aligned[ni] is not None:
                next_t = aligned[ni][0]
                next_cnt = ni - i + 1
                break
        dt = max(0.08, (next_t - prev_t) / next_cnt)
        aligned[i] = (round(prev_t, 3), round(prev_t + dt, 3))

words_json = [{"w": script_words[i], "s": aligned[i][0], "e": aligned[i][1]} for i in range(n)]
json.dump(words_json, open(out_words_path, "w", encoding="utf-8"), ensure_ascii=False, indent=2)

# Set exact "mulai" for scenes 1..end
for i in range(1, len(p["adegan"])):
    prev_end = aligned[scene_word_ranges[i - 1][1] - 1][1]
    curr_start = aligned[scene_word_ranges[i][0]][0]
    p["adegan"][i]["mulai"] = round((prev_end + curr_start) / 2.0, 3)

json.dump(p, open(proyek_path, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print(f"Aligned {n} script words against {len(raw)} Whisper words! Updated {len(p['adegan'])} scene start times.")
