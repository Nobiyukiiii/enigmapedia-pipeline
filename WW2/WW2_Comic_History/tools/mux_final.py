import subprocess, json, re, shutil
from pathlib import Path

proj = Path(r"d:\Video\WW2\WW2_Comic_History")
v = proj / "out" / "video_bisu.mp4"
a = proj / "out" / "mix.wav"
o = proj / "out" / "final.mp4"

r1 = subprocess.run(
    ["ffmpeg", "-hide_banner", "-nostats", "-i", str(a),
     "-af", "loudnorm=I=-14:TP=-1.2:LRA=11:print_format=json", "-f", "null", "-"],
    capture_output=True, text=True, check=True
)
m = re.search(r"\{.*?\}", r1.stderr, re.S)
st = json.loads(m.group(0))
print("Input measured:", st["input_i"], "LUFS, TP:", st["input_tp"])

ln = (
    f"loudnorm=I=-14:TP=-1.2:LRA=11:"
    f"measured_I={st['input_i']}:measured_TP={st['input_tp']}:"
    f"measured_LRA={st['input_lra']}:measured_thresh={st['input_thresh']}:"
    f"offset={st['target_offset']}:linear=true"
)
lim_val = 10 ** (-1.6 / 20)
af = f"{ln},aresample=192000,alimiter=limit={lim_val:.4f}:attack=10:release=200:level=disabled:latency=1,aresample=48000"
vf = "fps=30,noise=c0s=2:allf=t,format=yuv420p"

cmd = [
    "ffmpeg", "-y", "-loglevel", "error", "-i", str(v), "-i", str(a),
    "-filter_complex", f"[0:v]{vf}[v];[1:a]{af}[a]",
    "-map", "[v]", "-map", "[a]",
    "-c:v", "libx264", "-preset", "slow", "-crf", "19", "-r", "30",
    "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", "-shortest", str(o)
]
print("Encoding final.mp4...")
subprocess.run(cmd, check=True)

# Measure final ebur128
r2 = subprocess.run(
    ["ffmpeg", "-hide_banner", "-nostats", "-i", str(o), "-vn", "-af", "ebur128=peak=true", "-f", "null", "-"],
    capture_output=True, text=True
)
for line in r2.stderr.splitlines():
    if any(k in line for k in ["I:", "LRA:", "Peak:"]):
        print(line.strip())

# Copy to d:\Video\Output\
out_gallery = Path(r"d:\Video\Output\WW2_Comic_History_final.mp4")
out_gallery.parent.mkdir(parents=True, exist_ok=True)
shutil.copyfile(o, out_gallery)
print("Copied to:", out_gallery)

# Generate poster.jpg
poster = proj / "poster.jpg"
subprocess.run([
    "ffmpeg", "-v", "error", "-y", "-ss", "9.9", "-i", str(o),
    "-frames:v", "1", "-q:v", "3", str(poster)
], check=True)
print("Poster created:", poster)
