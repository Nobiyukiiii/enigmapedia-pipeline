import math
import wave
import struct
import numpy as np

def create_ambient_bgm(output_path, duration=138.0, sample_rate=44100):
    total_samples = int(duration * sample_rate)
    t = np.linspace(0, duration, total_samples, endpoint=False)
    
    # 4-chord ambient progression: Am (A-C-E), F (F-A-C), C (C-E-G), G (G-B-D)
    # Slow tempo: each chord lasts ~8 seconds (16s cycle or 32s cycle)
    chord_duration = 8.625 # 16 chords total for 138s
    
    chords = [
        [220.0, 261.63, 329.63, 440.0],  # Am
        [174.61, 220.0, 261.63, 349.23], # F
        [130.81, 196.0, 261.63, 329.63], # C
        [196.0, 246.94, 293.66, 392.0],  # G
    ]
    
    left_channel = np.zeros(total_samples, dtype=np.float32)
    right_channel = np.zeros(total_samples, dtype=np.float32)
    
    num_chords = int(np.ceil(duration / chord_duration))
    
    for i in range(num_chords):
        chord = chords[i % len(chords)]
        start_idx = int(i * chord_duration * sample_rate)
        end_idx = min(int((i + 1) * chord_duration * sample_rate) + int(sample_rate * 2.0), total_samples) # smooth overlap
        chunk_len = end_idx - start_idx
        if chunk_len <= 0:
            continue
            
        t_chunk = np.linspace(0, chunk_len / sample_rate, chunk_len, endpoint=False)
        
        # Soft envelope (slow attack, long release)
        attack_time = 2.0
        decay_time = (chunk_len / sample_rate) - attack_time
        env = np.ones(chunk_len, dtype=np.float32)
        attack_samples = int(attack_time * sample_rate)
        if attack_samples > 0:
            env[:attack_samples] = np.sin(np.linspace(0, np.pi/2, attack_samples)) ** 2
        release_samples = int(2.5 * sample_rate)
        if release_samples > 0 and chunk_len > release_samples:
            env[-release_samples:] = np.cos(np.linspace(0, np.pi/2, release_samples)) ** 2
            
        # Add notes with warm harmonic overtones
        chord_audio_l = np.zeros(chunk_len, dtype=np.float32)
        chord_audio_r = np.zeros(chunk_len, dtype=np.float32)
        
        for idx, freq in enumerate(chord):
            detune = 1.002
            # warm sine + soft 2nd & 3rd harmonic
            note_l = (0.5 * np.sin(2 * np.pi * freq * t_chunk) + 
                      0.2 * np.sin(2 * np.pi * freq * 2 * t_chunk) +
                      0.08 * np.sin(2 * np.pi * freq * 3 * t_chunk))
            note_r = (0.5 * np.sin(2 * np.pi * (freq * detune) * t_chunk) + 
                      0.2 * np.sin(2 * np.pi * (freq * detune) * 2 * t_chunk) +
                      0.08 * np.sin(2 * np.pi * (freq * detune) * 3 * t_chunk))
                      
            pan = (idx / (len(chord) - 1)) * 0.4 + 0.3 # soft stereo spread
            chord_audio_l += note_l * (1.0 - pan)
            chord_audio_r += note_r * pan
            
        left_channel[start_idx:end_idx] += chord_audio_l * env * 0.25
        right_channel[start_idx:end_idx] += chord_audio_r * env * 0.25
        
    # Overall fade in and fade out
    fade_in_samples = int(3.0 * sample_rate)
    left_channel[:fade_in_samples] *= np.linspace(0, 1, fade_in_samples)
    right_channel[:fade_in_samples] *= np.linspace(0, 1, fade_in_samples)
    
    fade_out_samples = int(5.0 * sample_rate)
    left_channel[-fade_out_samples:] *= np.linspace(1, 0, fade_out_samples)
    right_channel[-fade_out_samples:] *= np.linspace(1, 0, fade_out_samples)
    
    # Normalize peak to -12 dB (around 0.25) so voiceover sits clearly on top
    max_peak = max(np.max(np.abs(left_channel)), np.max(np.abs(right_channel)))
    if max_peak > 0:
        norm_factor = 0.22 / max_peak
        left_channel *= norm_factor
        right_channel *= norm_factor
        
    # Write 16-bit PCM WAV
    with wave.open(output_path, 'wb') as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(sample_rate)
        
        interleaved = np.empty((total_samples * 2,), dtype=np.int16)
        interleaved[0::2] = (np.clip(left_channel, -1.0, 1.0) * 32767).astype(np.int16)
        interleaved[1::2] = (np.clip(right_channel, -1.0, 1.0) * 32767).astype(np.int16)
        wf.writeframes(interleaved.tobytes())
        
    print(f"BGM generated successfully: {output_path}")

if __name__ == '__main__':
    create_ambient_bgm(r'd:\Video\assets\bgm_ambient.wav', duration=137.64)
