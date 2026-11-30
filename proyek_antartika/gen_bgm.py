import numpy as np
import wave

sample_rate = 44100
total_duration = 106.60
num_samples = int(total_duration * sample_rate)
t = np.linspace(0, total_duration, num_samples, endpoint=False)

audio = np.zeros(num_samples, dtype=np.float32)

# 1. Deep Space Atmospheric Drone (Sub-bass in C minor: C2=65.4Hz, G2=98.0Hz, Eb2=77.8Hz)
drone_c = np.sin(2 * np.pi * 65.41 * t) * 0.12
drone_g = np.sin(2 * np.pi * 97.99 * t) * 0.08
drone_eb = np.sin(2 * np.pi * 77.78 * t) * 0.06
ambience = drone_c + drone_g + drone_eb

# Telemetry heartbeat pulse (100 BPM = 0.60s per beat)
pulse = (np.sin(2 * np.pi * (100/60) * t) * 0.5 + 0.5) ** 4 * 0.06
ambience += pulse

# 2. Key Dynamic Science Beats
# - Orbit Satellite Radar Beeps (0 - 9s)
for beep_time in [1.5, 3.0, 4.5, 7.5]:
    beep_mask = (t >= beep_time) & (t <= beep_time + 0.18)
    bt = t[beep_mask] - beep_time
    beep = np.sin(2 * np.pi * 1760.0 * bt) * np.exp(-bt * 22) * 0.08
    ambience[beep_mask] += beep

# - Subterranean Mantle Viscous Caramel Flow Rumble (25 - 45s)
mantle_mask = (t >= 25.0) & (t <= 45.0)
mt = t[mantle_mask] - 25.0
mantle_rumble = np.sin(2 * np.pi * (38 + 5 * np.sin(mt * 0.5)) * mt) * 0.16 + np.random.normal(0, 0.08, np.sum(mantle_mask)) * 0.5
ambience[mantle_mask] += mantle_rumble

# - Runaway Feedback Loop Escalation (58 - 72s)
loop_mask = (t >= 58.0) & (t <= 72.0)
lt = t[loop_mask] - 58.0
loop_synth = np.sin(2 * np.pi * (130.81 + lt * 3) * lt) * 0.10 * (np.sin(lt * 4) * 0.5 + 0.5)
ambience[loop_mask] += loop_synth

# - Global Ocean Surge (72 - 92s)
ocean_mask = (t >= 72.0) & (t <= 92.0)
ot = t[ocean_mask] - 72.0
ocean_swell = np.sin(2 * np.pi * 48 * ot) * 0.15 + np.random.normal(0, 0.12, np.sum(ocean_mask)) * (0.6 + 0.4 * np.sin(ot * 0.8))
ambience[ocean_mask] += ocean_swell

# - 10,000-Year Future Cosmic Chime & Outro (92 - 106.6s)
future_mask = (t >= 92.0) & (t <= 106.6)
ft = t[future_mask] - 92.0
future_chime = (np.sin(2 * np.pi * 523.25 * ft) + np.sin(2 * np.pi * 659.25 * ft) + np.sin(2 * np.pi * 783.99 * ft)) * 0.06 * (np.sin(ft * 1.5) * 0.5 + 0.5)
ambience[future_mask] += future_chime

# Limiter & Master Normalize
ambience = np.clip(ambience, -0.9, 0.9)

# Export WAV
audio_int16 = (ambience * 32767).astype(np.int16)
wav_path = "d:/Video/proyek_antartika/out/bgm.wav"
with open(wav_path, "wb") as f:
    with wave.open(f, "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(sample_rate)
        wf.writeframes(audio_int16.tobytes())

print(f"Antarctica BGM generated: {wav_path}")
