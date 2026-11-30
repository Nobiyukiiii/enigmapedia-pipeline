import subprocess
import json
import numpy as np
from pathlib import Path
from faster_whisper import WhisperModel

proj = Path(r"d:\Video\WW2\WW2_Comic_History")
vo = proj / "input" / "vo.mp3"

proc = subprocess.Popen(
    ["ffmpeg", "-i", str(vo), "-f", "f32le", "-ac", "1", "-ar", "16000", "-"],
    stdout=subprocess.PIPE,
    stderr=subprocess.DEVNULL,
)
raw, _ = proc.communicate()
audio_np = np.frombuffer(raw, dtype=np.float32)

print("Loading Whisper small...")
model = WhisperModel("small", device="cpu", compute_type="int8")
segments, info = model.transcribe(audio_np, language="id", word_timestamps=True)

words_list = []
full_segments = []
for seg in segments:
    sd = {
        "start": round(seg.start, 2),
        "end": round(seg.end, 2),
        "text": seg.text.strip(),
        "words": [],
    }
    for w in seg.words:
        wc = w.word.strip()
        if wc:
            wd = {"w": wc, "s": round(w.start, 2), "e": round(w.end, 2)}
            words_list.append(wd)
            sd["words"].append(wd)
    full_segments.append(sd)

(proj / "input" / "words_raw.json").write_text(
    json.dumps(words_list, indent=2, ensure_ascii=False), encoding="utf-8"
)
(proj / "input" / "segments.json").write_text(
    json.dumps(full_segments, indent=2, ensure_ascii=False), encoding="utf-8"
)
print(f"Words: {len(words_list)}, Segments: {len(full_segments)}")
for s in full_segments:
    print(f"[{s['start']}s - {s['end']}s] {s['text']}")
