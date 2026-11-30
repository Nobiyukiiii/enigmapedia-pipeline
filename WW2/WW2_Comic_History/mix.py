"""
mix.py — Audio mixer for WW2 Comic History Cartoon
Reads events.json, synthesises procedural SFX, mixes with VO + BGM,
outputs stereo mix.wav @ 48kHz, −14 LUFS.
"""
import sys, os, json, subprocess, inspect, time
import numpy as np
from scipy.signal import butter, sosfilt

SR = 48000
DUR = 70.61
PROJ = os.path.dirname(os.path.abspath(__file__))
_rng = np.random.default_rng(42)

# ─── DSP helpers ───
def t_(d): return np.arange(int(round(d * SR))) / SR
def env_exp(d, tau): return np.exp(-t_(d) / tau)
def bp(x, lo, hi, o=2): return sosfilt(butter(o, [lo, hi], 'band', fs=SR, output='sos'), x)
def lp(x, f, o=2): return sosfilt(butter(o, f, 'low', fs=SR, output='sos'), x)
def hp(x, f, o=2): return sosfilt(butter(o, f, 'high', fs=SR, output='sos'), x)
def noise(d): return _rng.standard_normal(int(round(d * SR)))
def norm(x, p=1.0):
    m = np.abs(x).max()
    return x * (p / m) if m > 0 else x

# ─── Procedural SFX ───
def sfx_snip(v=0.6):
    d = 0.12; tt = t_(d)
    blade = sum(a * np.sin(2*np.pi*f*tt) * env_exp(d, tau)
                for f, a, tau in [(3200,.7,.008),(5100,.5,.005),(7800,.3,.003)])
    crinkle = hp(noise(d), 2000) * env_exp(d, 0.015) * 0.4
    return norm(blade + crinkle) * v

def sfx_slap(v=0.7):
    d = 0.18; tt = t_(d)
    impact = hp(noise(d), 800) * env_exp(d, 0.006)
    body = np.sin(2*np.pi*220*tt) * env_exp(d, 0.02) * 0.5
    tail = lp(noise(d), 1200) * env_exp(d, 0.03) * 0.3
    return norm(impact + body + tail) * v

def sfx_rip(d=0.45, v=0.7):
    tt = t_(d)
    raw = hp(noise(d), 600) * 0.8
    crackle = np.abs(np.sin(2*np.pi*35*tt + noise(d)*0.3)) ** 3
    rip = raw * crackle * np.sin(np.pi * tt / d) ** 0.5
    return norm(rip) * v

def sfx_stamp(v=0.8):
    d = 0.25; tt = t_(d)
    thud = np.sin(2*np.pi*90*tt*(1-0.3*tt)) * env_exp(d, 0.06)
    impact = hp(noise(d), 1500) * env_exp(d, 0.004) * 0.6
    ink = lp(noise(d), 800) * env_exp(d, 0.03) * 0.3
    return norm(thud + impact + ink) * v

def sfx_whip(d=0.35, v=0.5):
    n = noise(d); tt = t_(d); out = np.zeros_like(n)
    for i in range(0, len(n), 480):
        hi = min(len(n), i + 480)
        f = 600 + 2600 * np.sin(np.pi * i / len(n))
        seg = bp(n[max(0,i-2000):hi], max(f*.7,20), min(f*1.3,SR/2-1))[-(hi-i):]
        out[i:hi] = seg
    return norm(out * np.sin(np.pi*tt/d)**2) * v

def sfx_slide(d=0.6, v=0.4):
    tt = t_(d)
    n = bp(noise(d), 300, 3000)
    return norm(n * np.sin(np.pi*tt/d)**1.5) * v

def sfx_thunk(v=0.9):
    d = 0.4; tt = t_(d)
    sub = np.sin(2*np.pi*55*tt*(1-0.4*tt)) * env_exp(d, 0.1)
    impact = hp(noise(d), 600) * env_exp(d, 0.005) * 0.5
    rumble = lp(noise(d), 200) * env_exp(d, 0.08) * 0.4
    return norm(sub + impact + rumble) * v

def sfx_pin(v=0.5):
    d = 0.6; tt = t_(d)
    ring = sum(a*np.sin(2*np.pi*f*tt)*env_exp(d, tau)
               for f,a,tau in [(2200,1,.25),(4400,.4,.15),(6600,.2,.08),(1100,.3,.3)])
    click = hp(noise(d), 3000) * env_exp(d, 0.003) * 0.5
    return norm(ring + click) * v

def sfx_pop(v=0.5):
    d = 0.15; tt = t_(d); f = 500 + 1800*tt/d
    return norm(np.sin(2*np.pi*np.cumsum(f)/SR) * env_exp(d, 0.04)) * v

def sfx_ticks(v=0.35):
    d = 0.08; tt = t_(d)
    return norm(hp(noise(d),2500)*env_exp(d,.004) + np.sin(2*np.pi*3500*tt)*env_exp(d,.006)*.4) * v

def sfx_drop(d=0.7, v=0.6):
    tt = t_(d)
    sub = np.sin(2*np.pi*80*tt*(1-0.2*tt)) * env_exp(d, 0.08) * 0.7
    hit = hp(noise(d), 400) * env_exp(d, 0.006) * 0.5
    return norm(sub + hit) * v

def sfx_pageout(d=0.8, v=0.4):
    tt = t_(d)
    flutter = bp(noise(d), 200, 2500) * np.sin(np.pi*tt/d)**1.2
    whoosh = bp(noise(d), 800, 4000) * env_exp(d, 0.15) * 0.4
    return norm(flutter + whoosh) * v

def sfx_titleslap(v=0.7):
    d = 0.35; tt = t_(d)
    impact = hp(noise(d), 600) * env_exp(d, 0.005) * 0.7
    body = np.sin(2*np.pi*150*tt) * env_exp(d, 0.04) * 0.6
    ring = np.sin(2*np.pi*1800*tt) * env_exp(d, 0.02) * 0.2
    return norm(impact + body + ring) * v

def sfx_hop(v=0.4):
    d = 0.12; tt = t_(d)
    return norm(np.sin(2*np.pi*300*tt*(1+0.5*tt)) * env_exp(d, 0.03)) * v

def sfx_grab(v=0.4):
    d = 0.1; tt = t_(d)
    return norm(hp(noise(d),1500)*env_exp(d,.008) + lp(noise(d),600)*env_exp(d,.015)*.4) * v

def sfx_handdown(d=2.0, v=0.5):
    tt = t_(d)
    creak = lp(noise(d), 300) * np.sin(np.pi*tt/d)**2
    sub = np.sin(2*np.pi*40*tt) * np.sin(np.pi*tt/d) * 0.4
    return norm(creak + sub) * v

def sfx_curl(d=0.7, v=0.4):
    tt = t_(d)
    return norm(bp(noise(d),1000,5000) * env_exp(d,.12) * np.sin(np.pi*tt/d)**.8) * v

def sfx_tilt(d=1.5, v=0.35):
    tt = t_(d)
    rumble = lp(noise(d), 200) * np.sin(np.pi*tt/d)**2
    creak = bp(noise(d), 400, 1200) * env_exp(d, 0.3) * 0.3
    return norm(rumble + creak) * v

def sfx_fly(d=0.35, v=0.4):
    return sfx_whip(d, v)

def sfx_press(v=0.5):
    return sfx_stamp(v * 0.6)

def sfx_slip(v=0.4):
    d = 0.15
    return norm(bp(noise(d), 400, 3000) * env_exp(d, 0.03)) * v

def sfx_tag(v=0.35):
    d = 0.2; tt = t_(d)
    pop = np.sin(2*np.pi*(800+1200*tt/d)*tt) * env_exp(d, 0.03) * 0.6
    paper = hp(noise(d), 1800) * env_exp(d, 0.012) * 0.4
    return norm(pop + paper) * v

SFX = {
    'snip': sfx_snip, 'slap': sfx_slap, 'rip': sfx_rip, 'stamp': sfx_stamp,
    'whip': sfx_whip, 'slide': sfx_slide, 'thunk': sfx_thunk, 'pin': sfx_pin,
    'pop': sfx_pop, 'ticks': sfx_ticks, 'drop': sfx_drop, 'pageout': sfx_pageout,
    'titleslap': sfx_titleslap, 'hop': sfx_hop, 'grab': sfx_grab,
    'handdown': sfx_handdown, 'curl': sfx_curl, 'tilt': sfx_tilt,
    'fly': sfx_fly, 'press': sfx_press, 'slip': sfx_slip, 'tag': sfx_tag,
}

GAINS = {
    'snip': 0.35, 'slap': 0.45, 'rip': 0.40, 'stamp': 0.50,
    'whip': 0.30, 'slide': 0.25, 'thunk': 0.65, 'pin': 0.40,
    'pop': 0.30, 'ticks': 0.20, 'drop': 0.40, 'pageout': 0.25,
    'titleslap': 0.55, 'hop': 0.25, 'grab': 0.25,
    'handdown': 0.35, 'curl': 0.25, 'tilt': 0.20,
    'fly': 0.25, 'press': 0.30, 'slip': 0.25, 'tag': 0.25,
}

def add(buf, x, at, gain=1.0, pan=0.0):
    s = int(at * SR)
    if s >= len(buf) or s + len(x) <= 0: return
    if s < 0: x = x[-s:]; s = 0
    e = min(len(buf), s + len(x))
    l = np.cos((pan+1)*np.pi/4); r = np.sin((pan+1)*np.pi/4)
    buf[s:e, 0] += x[:e-s] * gain * l * 1.414
    buf[s:e, 1] += x[:e-s] * gain * r * 1.414

def load_audio(path):
    cmd = ['ffmpeg','-v','error','-i',str(path),'-f','f32le','-acodec','pcm_f32le','-ar',str(SR),'-ac','2','pipe:1']
    proc = subprocess.run(cmd, capture_output=True)
    if proc.returncode != 0: raise RuntimeError(f'ffmpeg: {proc.stderr.decode()[:300]}')
    return np.frombuffer(proc.stdout, dtype=np.float32).reshape(-1, 2)

def main():
    t_start = time.time()
    out_dir = os.path.join(PROJ, 'out')
    N = int(DUR * SR)  # total samples for 70.61s
    mix = np.zeros((N, 2), dtype=np.float32)

    # ── 1. VO ──
    print('Loading VO...', flush=True)
    vo = load_audio(os.path.join(PROJ, 'input', 'vo.mp3'))
    vo_len = min(len(vo), N)
    mix[:vo_len] += vo[:vo_len]
    print(f'  VO placed: {vo_len/SR:.2f}s', flush=True)

    # ── 2. BGM — trim to DUR first, then shape ──
    print('Loading BGM...', flush=True)
    bgm_full = load_audio(r'd:\Video\assets\audio\music\Dramatic_Story_b50c3cc3.mp3')
    # Only keep what we need (DUR seconds)
    bgm = bgm_full[:N].copy() if len(bgm_full) >= N else np.pad(bgm_full, ((0, N - len(bgm_full)), (0, 0)))
    del bgm_full  # free memory

    # Section volume envelope (simple per-sample, no convolution on huge arrays)
    print('  Shaping BGM sections...', flush=True)
    bgm_env = np.empty(N, dtype=np.float32)
    sections = [(0, 25, 0.14), (25, 48, 0.20), (48, 51.5, 0.04), (51.5, 55.6, 0.10), (55.6, DUR, 0.18)]
    for s, e, vol in sections:
        si, ei = int(s * SR), min(int(e * SR), N)
        bgm_env[si:ei] = vol

    # Crossfade at section boundaries (200ms ramp)
    ramp = int(0.2 * SR)
    for _, boundary, _ in sections[1:]:
        b = int(boundary * SR)
        lo, hi = max(0, b - ramp), min(N, b + ramp)
        if hi > lo:
            w = np.linspace(0, 1, hi - lo)
            before_val = bgm_env[max(0, lo - 1)]
            after_val = bgm_env[min(N - 1, hi)]
            bgm_env[lo:hi] = before_val * (1 - w) + after_val * w

    # Fade in/out
    fi = int(1.5 * SR); fo = int(3.0 * SR)
    bgm_env[:fi] *= np.linspace(0, 1, fi)
    bgm_env[-fo:] *= np.linspace(1, 0, fo)

    # Duck under VO: use block-wise RMS (fast)
    print('  Computing VO ducking...', flush=True)
    vo_mono = np.mean(vo[:vo_len], axis=1)
    block = int(0.05 * SR)  # 50ms blocks
    n_blocks = vo_len // block
    duck = np.ones(N, dtype=np.float32)
    for i in range(n_blocks):
        rms = np.sqrt(np.mean(vo_mono[i*block:(i+1)*block] ** 2))
        if rms > 0.01:
            duck[i*block:(i+1)*block] = 0.40  # duck by ~8dB

    # Simple smoothing: apply 1D uniform filter on duck (small kernel)
    from scipy.ndimage import uniform_filter1d
    duck = uniform_filter1d(duck, size=int(0.15 * SR))

    # Apply
    bgm[:, 0] *= bgm_env * duck
    bgm[:, 1] *= bgm_env * duck
    mix += bgm
    del bgm, bgm_env, duck, vo_mono
    print(f'  BGM mixed: {time.time()-t_start:.1f}s elapsed', flush=True)

    # ── 3. SFX ──
    print('Loading events...', flush=True)
    with open(os.path.join(out_dir, 'events.json')) as f:
        events = json.load(f)['ev']

    print(f'Placing {len(events)} SFX...', flush=True)
    for ev in events:
        typ = ev['type']
        if typ not in SFX:
            print(f'  SKIP: {typ}'); continue
        fn = SFX[typ]
        kwargs = {}
        sig = inspect.signature(fn)
        if 'd' in sig.parameters and 'd' in ev:
            kwargs['d'] = ev['d']
        sample = fn(**kwargs)
        add(mix, sample, ev['t'], gain=GAINS.get(typ, 0.3), pan=ev.get('pan', 0))
    print(f'  SFX done: {time.time()-t_start:.1f}s', flush=True)

    # ── 4. Soft limiter ──
    for ch in range(2):
        pk = np.abs(mix[:, ch]).max()
        if pk > 0.92:
            mix[:, ch] *= 0.88 / pk

    # ── 5. Save raw, then loudnorm ──
    mix_raw = os.path.join(out_dir, 'mix_raw.wav')
    import soundfile as sf
    sf.write(mix_raw, mix, SR, subtype='FLOAT')
    del mix
    print(f'  Raw mix saved: {time.time()-t_start:.1f}s', flush=True)

    out_path = os.path.join(out_dir, 'mix.wav')

    # Two-pass loudnorm
    print('Loudnorm pass 1...', flush=True)
    r1 = subprocess.run([
        'ffmpeg','-v','error','-i', mix_raw,
        '-af','loudnorm=I=-14:TP=-1:LRA=7:print_format=json',
        '-f','null','-'
    ], capture_output=True, text=True)

    stderr = r1.stderr
    j0 = stderr.rfind('{'); j1 = stderr.rfind('}') + 1
    if j0 >= 0:
        stats = json.loads(stderr[j0:j1])
        print(f'  Measured: I={stats.get("input_i")} LUFS, TP={stats.get("input_tp")} dBTP', flush=True)
        af = (f'loudnorm=I=-14:TP=-1:LRA=7:'
              f'measured_I={stats["input_i"]}:measured_LRA={stats["input_lra"]}:'
              f'measured_TP={stats["input_tp"]}:measured_thresh={stats["input_thresh"]}:'
              f'offset={stats["target_offset"]}:linear=true:print_format=summary')
        print('Loudnorm pass 2...', flush=True)
        subprocess.run(['ffmpeg','-y','-v','error','-i',mix_raw,'-af',af,'-ar','48000',out_path], check=True)
    else:
        print('  WARN: single-pass loudnorm', flush=True)
        subprocess.run(['ffmpeg','-y','-v','error','-i',mix_raw,'-af','loudnorm=I=-14:TP=-1:LRA=7','-ar','48000',out_path], check=True)

    os.remove(mix_raw)
    print(f'\n✓ Mix complete: {out_path}  ({time.time()-t_start:.1f}s total)', flush=True)

    # Verify duration
    r = subprocess.run(['ffprobe','-v','error','-show_entries','format=duration',
                        '-of','default=noprint_wrappers=1:nokey=1',out_path],
                       capture_output=True, text=True)
    print(f'  Duration: {r.stdout.strip()}s', flush=True)

if __name__ == '__main__':
    main()
