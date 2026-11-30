import numpy as np
import subprocess
import os

sample_rate = 44100
total_duration = 75.96
num_samples = int(total_duration * sample_rate)
t = np.linspace(0, total_duration, num_samples, endpoint=False)

audio = np.zeros(num_samples, dtype=np.float32)

# 1. Atmospheric Ambient Drone (Warm historical cello/organ drone in D minor: D2=73.4Hz, A2=110Hz, F2=87.3Hz)
drone_d = np.sin(2 * np.pi * 73.41 * t) * 0.12
drone_a = np.sin(2 * np.pi * 110.0 * t) * 0.08
drone_f = np.sin(2 * np.pi * 87.31 * t) * 0.06
ambience = drone_d + drone_a + drone_f

# Subtle pulse rhythm (108 BPM = 0.555s per beat)
pulse = (np.sin(2 * np.pi * (108/60) * t) * 0.5 + 0.5) ** 4 * 0.05
ambience += pulse

# 2. Key Dynamic Transitions (Tension & Explosion & Climax)
# - Detik 6.0 - 11.5: Tsunami wave rise (low rumble crescendo)
rumble_mask = (t >= 6.0) & (t <= 11.5)
rumble_env = np.sin(np.pi * (t[rumble_mask] - 6.0) / 5.5)
rumble = np.random.normal(0, 0.25, np.sum(rumble_mask)) * rumble_env
ambience[rumble_mask] += rumble

# - Detik 28.0 - 32.0: TANK EXPLOSION IMPACT (Sub-bass boom + decaying noise burst)
exp_mask = (t >= 28.0) & (t <= 33.0)
exp_t = t[exp_mask] - 28.0
exp_boom = np.sin(2 * np.pi * (45 * np.exp(-exp_t * 1.5)) * exp_t) * np.exp(-exp_t * 0.9) * 0.45
exp_noise = np.random.normal(0, 0.3, np.sum(exp_mask)) * np.exp(-exp_t * 2.0)
ambience[exp_mask] += exp_boom + exp_noise

# - Detik 40.0 - 54.0: Heavy viscous flow surge (churning liquid foley simulation)
surge_mask = (t >= 40.0) & (t <= 54.0)
surge_t = t[surge_mask] - 40.0
surge = np.sin(2 * np.pi * 55 * surge_t) * 0.15 + np.random.normal(0, 0.12, np.sum(surge_mask)) * (0.8 + 0.2 * np.sin(surge_t * 3))
ambience[surge_mask] += surge

# - Detik 59.0 - 68.0: High melodic wistful glass chime / pizzicato (sweet scent payoff)
chime_mask = (t >= 59.0) & (t <= 68.0)
chime_t = t[chime_mask] - 59.0
chime = (np.sin(2 * np.pi * 587.33 * chime_t) + np.sin(2 * np.pi * 880.0 * chime_t)) * 0.08 * (np.sin(chime_t * 2) * 0.5 + 0.5)
ambience[chime_mask] += chime

# Normalization & Master Limiting
ambience = np.clip(ambience, -0.9, 0.9)

# Export as 16-bit PCM WAV
audio_int16 = (ambience * 32767).astype(np.int16)
wav_path = "d:/Video/proyek_molasses/out/bgm.wav"
with open(wav_path, "wb") as f:
    import wave
    with wave.open(f, "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(sample_rate)
        wf.writeframes(audio_int16.tobytes())

print(f"BGM generated successfully: {wav_path}")
