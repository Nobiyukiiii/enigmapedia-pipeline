import subprocess
import numpy as np
import json
from faster_whisper import WhisperModel

audio_path = "d:/Video/proyek_molasses/input/vo.mp3"
cmd = [
    "ffmpeg", "-i", audio_path,
    "-f", "f32le", "-ac", "1", "-ar", "16000", "-"
]
process = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
raw_audio, _ = process.communicate()
audio_np = np.frombuffer(raw_audio, dtype=np.float32)

print("Loading Whisper model...")
model = WhisperModel("base", device="cpu", compute_type="int8")

print("Transcribing...")
segments, info = model.transcribe(audio_np, language="id", word_timestamps=True)

words_list = []
full_segments = []
for segment in segments:
    seg_dict = {
        "start": round(segment.start, 2),
        "end": round(segment.end, 2),
        "text": segment.text.strip(),
        "words": []
    }
    for w in segment.words:
        w_dict = {
            "w": w.word.strip(),
            "s": round(w.start, 2),
            "e": round(w.end, 2)
        }
        words_list.append(w_dict)
        seg_dict["words"].append(w_dict)
    full_segments.append(seg_dict)

with open("d:/Video/proyek_molasses/input/words.json", "w", encoding="utf-8") as f:
    json.dump(words_list, f, indent=2, ensure_ascii=False)

with open("d:/Video/proyek_molasses/input/segments.json", "w", encoding="utf-8") as f:
    json.dump(full_segments, f, indent=2, ensure_ascii=False)

print(f"Total words: {len(words_list)}")
print(f"Total segments: {len(full_segments)}")
if words_list:
    print(f"First word: {words_list[0]}")
    print(f"Last word: {words_list[-1]}")
