import subprocess
from pathlib import Path

proj_dir = Path("d:/Video/proyek_kereta_cepat")
out_dir = proj_dir / "out"
input_dir = proj_dir / "input"
output_dir = Path("d:/Video/Output")
output_dir.mkdir(parents=True, exist_ok=True)

vo_file = input_dir / "vo.mp3"
bgm_file = Path("d:/Video/assets/audio/music/My_Love_Is_A_Mystery_52b913c1.mp3")
video_bisu = out_dir / "video_bisu.mp4"
mix_wav = out_dir / "mix.wav"
final_mp4 = out_dir / "Kereta_Cepat_Ngerem_Final.mp4"
output_final = output_dir / "Kereta_Cepat_Ngerem_Final.mp4"

# Probe VO duration
res = subprocess.run([
    "ffprobe", "-v", "error", "-show_entries", "format=duration",
    "-of", "default=noprint_wrappers=1:nokey=1", str(vo_file)
], stdout=subprocess.PIPE, text=True)
dur = float(res.stdout.strip())
print(f"VO duration: {dur:.2f}s")

# Mix VO and ducked BGM using ffmpeg
# BGM volume 0.18, fade in 1s, fade out last 3s
fade_out_start = max(0, dur - 3)
filter_complex = (
    f"[1:a]volume=0.18,afade=t=in:ss=0:d=1.5,afade=t=out:st={fade_out_start:.2f}:d=3.0[bgm];"
    f"[0:a][bgm]amix=inputs=2:duration=first:dropout_transition=2,"
    f"loudnorm=I=-14:TP=-1:LRA=7[aout]"
)

cmd_mix = [
    "ffmpeg", "-y",
    "-i", str(vo_file),
    "-stream_loop", "-1", "-i", str(bgm_file),
    "-filter_complex", filter_complex,
    "-map", "[aout]",
    "-t", f"{dur:.2f}",
    "-ar", "48000",
    str(mix_wav)
]
print("Mixing audio...")
subprocess.run(cmd_mix, check=True)
print("Audio mix created:", mix_wav)

# Mux video_bisu + mix_wav -> final_mp4
print("Muxing final video...")
cmd_mux = [
    "ffmpeg", "-y",
    "-i", str(video_bisu),
    "-i", str(mix_wav),
    "-c:v", "copy",
    "-c:a", "aac",
    "-b:a", "192k",
    "-t", f"{dur:.2f}",
    "-movflags", "+faststart",
    str(final_mp4)
]
subprocess.run(cmd_mux, check=True)
print("Final video created:", final_mp4)

# Copy to Output folder
import shutil
shutil.copyfile(final_mp4, output_final)
print(f"Copied to output gallery: {output_final}")
