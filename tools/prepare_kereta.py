import shutil
import subprocess
import json
import numpy as np
from pathlib import Path
from faster_whisper import WhisperModel

proj_dir = Path("d:/Video/proyek_kereta_cepat")
input_dir = proj_dir / "input"
out_dir = proj_dir / "out"
stills_dir = proj_dir / "stills"

input_dir.mkdir(parents=True, exist_ok=True)
out_dir.mkdir(parents=True, exist_ok=True)
stills_dir.mkdir(parents=True, exist_ok=True)

src_vo = Path(r"C:\Users\arinu\.gemini\antigravity\brain\ad2b559f-c524-44d8-954c-bedebbbb8127\.user_uploaded\uploaded_media_1795787803006.mp3")
dest_vo = input_dir / "vo.mp3"
shutil.copyfile(src_vo, dest_vo)
print(f"VO copied to {dest_vo}")

# Probe duration
cmd_probe = ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "default=noprint_wrappers=1:nokey=1", str(dest_vo)]
res = subprocess.run(cmd_probe, stdout=subprocess.PIPE, text=True)
dur = float(res.stdout.strip())
print(f"Duration: {dur:.2f} seconds")

# Decode audio for faster-whisper
cmd_audio = ["ffmpeg", "-i", str(dest_vo), "-f", "f32le", "-ac", "1", "-ar", "16000", "-"]
proc = subprocess.Popen(cmd_audio, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
raw_audio, _ = proc.communicate()
audio_np = np.frombuffer(raw_audio, dtype=np.float32)

print("Loading Whisper...")
model = WhisperModel("small", device="cpu", compute_type="int8")

print("Transcribing with word timestamps...")
segments, info = model.transcribe(audio_np, language="id", word_timestamps=True)

words_list = []
full_segments = []
for seg in segments:
    seg_dict = {
        "start": round(seg.start, 2),
        "end": round(seg.end, 2),
        "text": seg.text.strip(),
        "words": []
    }
    for w in seg.words:
        w_clean = w.word.strip()
        if w_clean:
            w_dict = {
                "w": w_clean,
                "s": round(w.start, 2),
                "e": round(w.end, 2)
            }
            words_list.append(w_dict)
            seg_dict["words"].append(w_dict)
    full_segments.append(seg_dict)

with open(input_dir / "words.json", "w", encoding="utf-8") as f:
    json.dump(words_list, f, indent=2, ensure_ascii=False)

with open(input_dir / "segments.json", "w", encoding="utf-8") as f:
    json.dump(full_segments, f, indent=2, ensure_ascii=False)

print(f"Total words: {len(words_list)}")
print(f"Total segments: {len(full_segments)}")
for s in full_segments:
    print(f"[{s['start']}s - {s['end']}s] {s['text']}")
