import os, wave, subprocess, numpy as np

SR = 44100
DUR = 107.2
N = int(DUR * SR)
t = np.linspace(0, DUR, N, dtype=np.float32)

# 1. Atmospheric Telemetry Drone + Pulse Bass (Satellite Briefing mood)
# Minor/sci-fi harmonic pad (D2, A2, F3, C4)
pad = (
    0.30 * np.sin(2 * np.pi * 73.42 * t) +
    0.22 * np.sin(2 * np.pi * 110.00 * t) +
    0.14 * np.sin(2 * np.pi * 174.61 * t) * (0.5 + 0.5 * np.sin(2 * np.pi * 0.12 * t)) +
    0.10 * np.sin(2 * np.pi * 261.63 * t) * (0.5 + 0.5 * np.cos(2 * np.pi * 0.08 * t))
)
# Gentle rhythmic pulse every 0.75s (80 BPM)
pulse_env = np.exp(-((t % 0.75) * 6.0))
pulse = 0.18 * np.sin(2 * np.pi * 146.83 * t) * pulse_env

# Quiet breath/silence dip right before the turn at 6.1s & 82.8s
mus = (pad + pulse) * 0.45
for dip_t in (6.1, 82.8):
    mask = np.exp(-((t - dip_t) / 0.35) ** 2)
    mus *= (1.0 - 0.8 * mask)

# Fade in/out music
mus *= np.minimum(1.0, t / 1.5) * np.minimum(1.0, (DUR - t) / 2.0)

# 2. Synthesized Telemetry SFX & Sub-bass Hits
sfx = np.zeros(N, dtype=np.float32)

def add_ping(t0, freq=1240.0, amp=0.35, dec=0.45):
    i0 = int(t0 * SR)
    L = min(int(1.2 * SR), N - i0)
    if L <= 0: return
    lt = np.arange(L, dtype=np.float32) / SR
    sfx[i0:i0+L] += amp * np.sin(2 * np.pi * freq * lt) * np.exp(-lt / dec)

def add_hit(t0, f0=95.0, f1=38.0, amp=0.55, dur=0.9):
    i0 = int(t0 * SR)
    L = min(int(dur * SR), N - i0)
    if L <= 0: return
    lt = np.arange(L, dtype=np.float32) / SR
    fr = f0 + (f1 - f0) * (lt / dur)
    sfx[i0:i0+L] += amp * np.sin(2 * np.pi * np.cumsum(fr) / SR) * np.exp(-lt * 4.5)

# Cue pings & impacts synced to key moments
for pt in (0.5, 2.2, 46.5, 49.8, 53.0, 93.0):
    add_ping(pt, 1320.0, 0.30, 0.35)
for ht in (6.4, 18.5, 35.0, 60.0, 73.0, 83.2):
    add_hit(ht, 105.0, 36.0, 0.55, 1.0)

def write_wav(path, sig):
    sig = np.clip(sig, -0.98, 0.98)
    pcm = (sig * 32767).astype(np.int16)
    with wave.open(path, "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(SR)
        wf.writeframes(pcm.tobytes())

out_dir = r"d:\Video\proyek_antartika\out"
mus_wav = os.path.join(out_dir, "musik.wav")
sfx_wav = os.path.join(out_dir, "sfx.wav")
write_wav(mus_wav, mus)
write_wav(sfx_wav, sfx)

vid = os.path.join(out_dir, "video_bisu.mp4")
vo = r"d:\Video\proyek_antartika\input\vo.mp3"
final = r"d:\Video\Output\Antartika_Barat_Naik_3D.mp4"

# Mix VO + ducked music + SFX, normalize to -14 LUFS, mux with 3D video
flt = (
    "[1:a]aresample=44100,aformat=channel_layouts=stereo,apad,asplit=2[vo][key];"
    "[2:a]aresample=44100,aformat=channel_layouts=stereo,volume=0.22[m0];"
    "[m0][key]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=400[mus];"
    "[3:a]aresample=44100,aformat=channel_layouts=stereo,volume=0.45[sx];"
    "[vo][mus][sx]amix=inputs=3:normalize=0:duration=first,atrim=0:107.200,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=44100[a]"
)
subprocess.run([
    "ffmpeg", "-y", "-v", "error",
    "-i", vid, "-i", vo, "-i", mus_wav, "-i", sfx_wav,
    "-filter_complex", flt,
    "-map", "0:v", "-map", "[a]",
    "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
    "-t", "107.200", "-movflags", "+faststart", final
], check=True)
print("FINAL_3D_OK:", final)
