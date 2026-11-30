import subprocess
import json
import numpy as np
from pathlib import Path
from faster_whisper import WhisperModel

video_path = "d:/Video/referensi_visual/_Kapal-tanker-nggak-punya-rem-berhentinya-gimana_001_1080p.mp4"
stills_dir = Path("d:/Video/referensi_visual/stills_tanker")
stills_dir.mkdir(parents=True, exist_ok=True)

# Extract stills
subprocess.run([
    "ffmpeg", "-y", "-i", video_path,
    "-vf", "fps=1/4,scale=540:960",
    str(stills_dir / "shot_%02d.jpg")
], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

# Extract audio via ffmpeg pipe
cmd = [
    "ffmpeg", "-i", video_path,
    "-f", "f32le", "-ac", "1", "-ar", "16000", "-"
]
process = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
raw_audio, _ = process.communicate()
audio_np = np.frombuffer(raw_audio, dtype=np.float32)

print("Loading Whisper...")
model = WhisperModel("base", device="cpu", compute_type="int8")

print("Transcribing...")
segments, info = model.transcribe(audio_np, language="id", word_timestamps=True)

out_segs = []
words_list = []
for s in segments:
    words = [{"w": w.word.strip(), "s": round(w.start, 2), "e": round(w.end, 2)} for w in s.words]
    words_list.extend(words)
    out_segs.append({
        "start": round(s.start, 2),
        "end": round(s.end, 2),
        "text": s.text.strip(),
        "words": words
    })

with open("d:/Video/referensi_visual/tanker_segments.json", "w", encoding="utf-8") as f:
    json.dump(out_segs, f, indent=2, ensure_ascii=False)

with open("d:/Video/referensi_visual/tanker_words.json", "w", encoding="utf-8") as f:
    json.dump(words_list, f, indent=2, ensure_ascii=False)

print("TRANSCRIPTION:")
for s in out_segs:
    print(f"[{s['start']}s - {s['end']}s] {s['text']}")
