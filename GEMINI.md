# Project Instructions & User Rules — Enigmapedia Video Pipeline

> Panduan lengkap produksi video animasi edukasi untuk channel **Enigmapedia**.
> Semua agen wajib membaca dan mematuhi file ini sebelum memulai produksi.

---

# 1. Skills yang Terpasang & Panduan Pemakaian

Proyek ini memiliki **4 specialized video generation skills** + **1 library visual**:

## 1.1 `stikman-cerita` — Animasi Narasi 2D Ekspresif

- **Lokasi:** `d:\Video\.agents\skills\stikman-cerita\`
- **Engine:** Python + Pillow + ffmpeg (tanpa instal besar, tanpa aset luar)
- **Format:** MP4 H.264+AAC 30fps, 16:9 (1920×1080) atau 9:16 (1080×1920)
- **Gaya Visual:** Tokoh stikman kepala besar bulat putih, mata oval hitam, pipi merona, mulut-D merah sinkron VO, badan kecil berseragam SMP, lengan-kaki garis tipis. Dunia komik pastel bergaris hitam dengan parallax multi-layer.
- **Kamera:** Sinematik virtual (push, pull, pan, tilt, tracking/ikut, whip-pan, punch-zoom, goyang, dutch angle, rack focus, terbang, parallax, ayun/orbit). Lihat `references/kamera.md` WAJIB sebelum menyusun adegan.
- **Audio:** Musik orisinal per suasana (ceria, santai, hangat, sedih, tegang, semangat, lucu, misteri, malam) + SFX aksi otomatis, ducking di bawah VO, −16 LUFS.
- **Subtitle:** Per kata, kata yang diucapkan menyala kuning, gaya komik (putih bergaris hitam) atau pil.
- **Referensi Wajib Dibaca:** `kamera.md`, `format-adegan.md`, `karakter-dan-aksi.md`, `dunia-dan-benda.md`, `cerita-dan-naskah.md`
- **Standar Kualitas:**
  - Hook di detik 0–2 (ada gerak dan visual menarik)
  - ≥ 4 jenis gerakan kamera berbeda
  - Minimal 1 reveal, 1 tracking, 1 punch/goyang
  - Tidak ada bidikan identik > 4 detik
  - Ekspresi wajah berubah mengikuti perasaan
  - Variasi: hindari 3 adegan beruntun ukuran bidikan/latar/pose sama
- **Cocok Untuk:** Storytelling edukasi, psikologi, cerita sehari-hari, drama, kisah inspiratif/moral, dongeng modern.

## 1.2 `stick-figure` — Explainer Vertikal Cepat

- **Lokasi:** `d:\Video\.agents\skills\stick-figure\`
- **Engine:** HTML5 Canvas + Node.js render (`web/shots.js`, `chars.js`, `env.js`)
- **Format:** 9:16 (1080×1920), 30 fps, 30–45 detik
- **Gaya Visual:** Dunia kartun cerah garis tebal (`#221c22`), stick people kepala putih besar dengan wajah ekspresif, caption Poppins Bold 1–2 kata lowercase di area ~70% bawah, whip transitions + motion blur, soft contact shadows.
- **Audio:** Kokoro TTS / ElevenLabs / rekaman suara, SFX sintetis (gain ~0.38 di bawah voice), musik petik santai ducked.
- **Script:** ~110–120 kata untuk 38–40 detik. Formula: "what if" hook → common belief → turn "But" → examples → mechanism → payoff.
- **Timing:** Semua sinkron word-level via `audio/words_new.json`. `make.sh` auto-warp shots ke take baru.
- **Cocok Untuk:** Video explainer singkat, fakta sains mengejutkan, format TikTok/Reels/Shorts cepat, "tahukah kamu?".

## 1.3 `cartoon-3d-short` — Kartun 2D dalam Dunia 3D

- **Lokasi:** `d:\Video\.agents\skills\cartoon-3d-short\`
- **Engine:** Three.js + Remotion, WebGL2 GPU rendering
- **Format:** Vertikal 1080×1920 @ 30fps, 55–70 detik, final export 2K: 1440×2560 (`--scale 1.3333`)
- **Gaya Visual (dari STYLE_BIBLE.md + referensi_visual):**
  - **Karakter:** 2D flat bean-head kartun (h/w ~0.93), stick limbs (~0.055 head width), plum ink outline (#241726), 14 ekspresi, tanpa blush/eye highlights, wajah brightness ~0.93, 3.5 head-heights tinggi, walk bob 3–7%, lean 1–7°, planted feet, blinks 0.5–2.3 detik.
  - **Dunia 3D:** Hand-painted textures (Canvas2D), saturated colors, **thin black ink outlines** pada geometri 3D (edges + creases), muted brick/cream/ochre/terracotta houses, warm grey/beige stone (saturation −35% dari "storybook").
  - **Pencahayaan:**
    - **Day:** az 75°/el 48°, sky top #3e7fd2→horizon #b8d0ec, fog 25→300m, cool tint hanya di shade, uSat 1.08.
    - **Golden hour:** az 6°/el 7° (backlit low sun), key toward #FFB36B ×1.5, violet-blue shade, sky #ffc47c→#8a6f8a, peach fog past 50m.
  - **Ink:** World lines ~3px near-black #030303 (5.1px near→3.3px far), karakter pada layer `NOINK` (outline plum sendiri).
  - **DOF:** ~1/3 screen time, cInf 10–16px at 1080, focus on eyes. Wide shots tetap tajam.
  - **Post pipeline:** ink → lens pre → lens main → bloom (thr 1.0, int .5) → NEUTRAL tone map → grade (MSAA 4).
  - **Kamera:** Hard cuts hampir tidak pernah (0–1 per video), 80% frames kamera diam/creeping push-in, gerakan ease-out burst, crossfade dissolve 6–8 frame, dutch tilts untuk drama.
  - **Efek:** Muzzle fire, glow/aura bursts, sparkles, splash sprites, speed lines, dust puffs, music notes, light shafts — semua 2D sprites composited ke scene 3D.
- **Audio:** Narasi satu nada mantap (~3.5–4.1 words/s, median 3.7), march/orkestral musik +3dB, SFX −6dB, voice unchanged. Loudness −14 LUFS, LRA ~2.4 LU.
- **Script Formula:** Hook paradox sentence 1 → Setting 1–2 lines → Escalation 3–6 beats → Mystery "Wait...?" → Pivot "You see," → Ironic payoff. Video ends on last word.
- **TANPA caption/subtitle kecuali user minta.**
- **Gotchas Penting:**
  - Disk: setiap Remotion bundle copy `public/` (~1.3 GB) ke temp. Render dengan `export TEMP='<big drive>/remotion-tmp'`.
  - Film grain OFF (reference tidak ada grain; 4× file size).
  - Pixel parameters scale dengan output height / 1920.
  - Flat holds ≥12 frame = terdeteksi freeze → setiap hold butuh creeping push-in.
- **Cocok Untuk:** Kisah sejarah, sains sebab-akibat fisik, peristiwa nyata unik, "how it works".

## 1.4 `lemo-opuscar` — Studio 99 Gaya Visual Sinematik

- **Lokasi Skill:** `d:\Video\.agents\skills\lemo-opuscar\`
- **Lokasi Library:** `d:\Video\skills_baru\lemo-opuscar-main\`
- **Engine:** Kode murni (Canvas2D / Three.js / WebGL2 shaders), headless Chrome capture frame-by-frame
- **Format:** 1920×1080 @ 24fps default (atau sesuai `STYLE.md`), ukuran lain via `--size WxH`
- **99 Gaya Visual dalam 15 Kategori:**
  1. **Edit & Documentary (8):** Caption News, 1920s Newsreel, Live Countdown Split-screen, City Symphony, Visual Investigation, Constructivist Montage, Sports Telestrator, Broadcast News Package
  2. **Painting & Illustration (5):** Crayon Picture Book, Watercolor Brush, Impasto Oil Painting, Urban Sketch, Colored-Pencil Science Illustration
  3. **Sketch & Board (7):** One-line Drawing, Whiteboard Explainer, Chalkboard, Sketchnote, Stick-figure Explainer, Tablet Sketch Explainer, Marker on Paper
  4. **Traditional Crafts (7):** Chinese Ink Wash, Shadow Puppetry, Ukiyo-e, Red Paper-cut, Paper-cut Lightbox, Stained Glass, Gilded Illumination
  5. **Print & Printmaking (8):** Risograph, Halftone Dossier, Woodcut, Copperplate Engraving, Silkscreen Travel Poster, Scratchboard Long Take, Pop Art, Vintage Engraving Collage
  6. **Graphic & Type (8):** Swiss Motion Graphics, 60s Spy Title Sequence, Art Deco, Pictogram Motion, Bauhaus Shapes, Scale Zoom Explainer, Text Flash Cuts ✦, Silhouette Rhythm
  7. **Line Diagrams (8):** Blueprint, Isometric Infographic, Exploded Teardown, Line-Art Cutaway, Color-Coded Mechanism, Instruction Manual Art, Pen Plotter, Assembly-Line Diagram
  8. **Cartoons (6):** 1930s Rubber Hose, 80s Cel Anime, Sci-Fi Sitcom Toon, Mid-century Cartoon, Comic History Cartoon ✦, Manga Panels ✦
  9. **Games (4):** 16-bit Pixel RPG, 2.5D Pixel Art, Microgame Frenzy, Rhythm Game Show
  10. **Film & Tape (5):** CRT ASCII Terminal, 1920s Silent Film, Liminal Found Footage, Scratch Film, Double Exposure
  11. **Screens & Interfaces (6):** Dark Tech Keynote, Mascot Screencast, Sci-fi Hologram HUD, Tabletop App Flythrough, Spreadsheet Film, 1-bit Dither
  12. **Light & Lines (5):** Circuit Board, Firefly Pointillism, Flow-field Wind Lines, Oscilloscope Math, Neon Tubes
  13. **3D & Miniature (8):** Brick Toy, Paper Pop-up Book, Tilt-Shift Miniature, Low-poly Isometric Island, Glass Product Render, Memphis Diorama, Isometric People Scene, Crayon World 3D
  14. **Instruments & Evidence (8):** Satellite Briefing, Engineering Briefing Board, LiDAR Survey, Under the Microscope, Archive Light Table, Security X-ray, Radar Sweep Documentary, Thermal Camera
  15. **Data & Maps (6):** Data Storytelling, Projection-Mapped Model, Data Physicalization, Transit Map, 3D Map Explainer, Blob Simulation
- **Gaya bertanda ✦** memerlukan image generator (Codex CLI / API luar).

### Standar Sutradara Lemo-Opuscar (`DIRECTOR.md`)

Film dinilai dalam urutan: **sound → rhythm → camera → directing** (performance, staging, emotional arc).

1. **Sound (Suara adalah Setengah Film):**
   - Setiap aksi terlihat WAJIB punya suara (landing, page turn, drip, click, cloth)
   - 3 layer: ambience (room, wind, rain) + foley (tied to action) + music
   - Duck music di bawah dialog/foley kunci
   - Minimal 2 keheningan nyata sebelum titik balik/puncak emosi
   - Minimal 2× sound as transition (J-cut: suara scene berikut masuk duluan, L-cut: suara scene lama berlanjut)
   - Score di instrumen sound palette gaya, BUKAN generic "piano and strings"

2. **Rhythm (Ritme — Music Grid Duluan):**
   - Tulis cue map SEBELUM animasi
   - Variasi pace: fast ↔ slow, 1 akselerasi/deselerasi jelas, 1 nafas (long take/pause)
   - Film satu kecepatan rata = GAGAL
   - Hold subtitle minimal 1.8 detik, tidak kurang dari spoken line + 0.6 detik
   - Setelah teks selesai animasi masuk: hold (huruf ÷ 15 + 1.5)s EN, (karakter ÷ 4.5 + 1.5)s CN
   - Hold title card minimal 4 detik

3. **Camera (Kamera — Setiap Shot Butuh Alasan):**
   - Minimal **4 gerakan kamera berbeda** + perubahan framing nyata
   - **1 signature shot** yang memorable (oner, scale reveal, transisi dari medium)
   - Desain transisi dari dalam medium (page turn, carved line growing, ink spreading)
   - Subjek mengisi minimal 1/3 tinggi frame di momen kunci

4. **Performance:**
   - **Anticipation → action → follow-through** pada setiap gerakan bermakna
   - Karakter berubah emosi, bukan hanya bergeser
   - Blend semua pose dengan keyframes + easing, jangan switch pose di dalam `if`
   - Held props duduk ANTARA telapak tangan
   - Cek ekspresi di ukuran final (alis worried vs angry = satu flip)

5. **Kegagalan yang Paling Sering:**
   - Subjek terlalu kecil / jauh / mepet tepi frame
   - Terlalu gelap untuk dibaca, atau warna di atas warna sama
   - Subtitle menutupi subjek
   - Gag/kegagalan terlalu cepat untuk dipahami
   - Blank frames di transisi
   - Efek timed (iris, zoom, follow cam) tidak track subjek setelah kamera bergerak

---

# 2. Referensi Visual Wajib — `d:\Video\referensi_visual\`

Folder ini berisi **6 video referensi** yang menunjukkan **target kualitas visual** channel:

| # | Video | Resolusi | Durasi | Deskripsi Visual |
|---|---|---|---|---|
| 1 | Gaji Kantor 💸 | 720×1280 | 169.7s | 2D bean-head chars in 3D office/street, DOF, phone inserts, speech bubbles, rain FX |
| 2 | Ya'juj Ma'juj | 720×1280 | 77.9s | Low-poly 3D epic, 2D bean chars, walls, armies, golden hour, dramatic |
| 3 | Gir Nggak Bisa Diputer | 360×640 | 123.5s | 3D mechanical gears wooden table, close-ups, galaxy zoom |
| 4 | Nasi Goreng Jam 2 Pagi | 720×1280 | 83.3s | Night street scene, 2D chars in 3D rainy environment, food close-ups, neon lighting |
| 5 | Ikan di Sawah | 720×1280 | 75.2s | 3D rice paddy cross-section, underwater view, farming, daylight |
| 6 | Pesawat Nyasar | 480×854 | 59.7s | 3D aviation scenes, sky environments, dramatic |

### Pola Visual yang Harus Ditiru:
- **2D flat cartoon characters** (outlined faces, flat colors) di dalam **dunia 3D toon** (hand-painted textures, saturated, black ink outlines)
- Karakter menerima cahaya dan bayangan scene (bukan emissive murni), cast ground shadows
- **Soft DOF** pada background, warm key light + blue/purple shadows
- Lum mean 0.43–0.54, saturation 0.38–0.65 (sangat saturated)
- Lighting berubah mengikuti story beats (noon → sunset → night-blue untuk explanation)
- **Setiap kalimat diilustrasikan secara literal** — props membawa jokes/fakta
- Kamera: 80% frames diam/creeping, gerakan ease-out burst, hampir tidak ada hard cut, transisi via continuous camera moves / whip pan / fly-through / crossfade dissolve
- Slow push-ins, kamera rendah, dutch tilts untuk drama/falls
- **Efek 2D flat** composited ke scene 3D (sparkles, splash, speed lines, dust puffs, light shafts)

**WAJIB:** Sebelum menyusun adegan video baru, **periksa folder referensi** (`d:\Video\referensi_visual\`) dan bandingkan rencana visual dengan gaya ini.

---

# 3. Aturan Komposisi, Pacing & Visualisasi (WAJIB)

## 3.1 Safe Area & Frame

- **Canvas:** 1080×1920 (9:16 vertikal) untuk TikTok/Reels/Shorts
- **Safe Area:** Margin 8–10% semua sisi:
  - Left ≥ 86px, Right ≤ 994px
  - Top ≥ 153px, Bottom ≤ 1766px
- **TikTok Safe Zone:**
  - Jangan taruh teks penting di area paling atas (username/header)
  - Hindari objek penting di sisi kanan (tombol interaksi TikTok)
  - Subtitle jangan terlalu bawah (caption & kontrol video)
- **Karakter & Objek:** JANGAN PERNAH memotong kepala, wajah, tangan, kaki, atau ilustrasi utama secara tidak sengaja
- **QC wajib per scene:**
  - [ ] Kepala & rambut tidak terpotong
  - [ ] Wajah terlihat utuh
  - [ ] Tangan & kaki tidak terpotong
  - [ ] Semua karakter masuk frame
  - [ ] Objek penting tidak keluar kanvas
  - [ ] Subtitle tidak menutupi bagian penting

## 3.2 Pacing & Waktu Baca

- **Jangan terlalu cepat berganti teks!**
- Jika ada teks/judul/diagram: jeda 1–3 detik, tahan stabil di layar agar penonton membaca nyaman
- Subtitle: hold minimal 1.8 detik, minimal spoken line + 0.6 detik
- Title card: hold minimal 4 detik
- Setelah teks selesai masuk: hold ≈ (huruf ÷ 15 + 1.5) detik
- Kegagalan/gag: beri waktu cukup untuk dipahami
- **Cepat boleh, tapi dengan kata lebih sedikit per layar** — bukan potong sebelum selesai dibaca

## 3.3 Sinkronisasi Subtitle Presisi (`words.json`)

- **SELALU** hasilkan word-level alignment (`input/words.json`) dari audio VO menggunakan speech-to-text/Whisper
- Format: `[{"w": "kata", "s": 1.2, "e": 1.5}, ...]` urut sesuai naskah
- Subtitle kata per kata **100% sinkron** dengan suara asli, bukan perkiraan panjang kata
- Metode terbukti: `faster-whisper` (Python 3.12) → pipe audio ffmpeg ke raw f32le → numpy array → `WhisperModel.transcribe()`
- Tanpa `words.json`, jujur ke user: sinkron kata ±0.2 detik

## 3.4 Kepadatan & Variasi Visual

- **Target minimal ~50+ chunk render / visual beat dinamis** per video
- Pecah adegan agar kaya dan bervariasi mengikuti setiap klausa narasi
- Pergantian objek, cutaway, insert, atau sudut kamera yang menarik
- **HINDARI 3 adegan beruntun** dengan bidikan/latar/pose sama
- Ganti ukuran, lokasi, atau tempo
- 12–18 perubahan kamera (gerak atau potong) per 60 detik

## 3.5 Zero Empty Space (Jangan Ada Ruang Kosong)

- Seluruh kanvas 1080×1920 WAJIB terisi penuh dengan elemen visual relevan:
  - **Atas:** Latar atas atmosferik / langit / kedalaman laut / environment
  - **Tengah:** Elemen narasi utama
  - **Bawah:** Dasar / terrain / foreground
- Hindari latar polos kosong hampa
- Tokoh kecil di tengah lantai kosong = terlihat lemah → dekatkan kamera atau isi figuran/benda
- Foreground props di ~1/3 shots untuk kedalaman

## 3.6 Visualisasikan Narasi Secara Nyata (JANGAN Monoton Karakter)

- **JANGAN menampilkan stickman/karakter di SETIAP adegan!**
- Jika narasi membahas **tempat, benda, makhluk, atau proses** (rumah, kota, lautan, gurita, anatomi, sel darah, jaringan saraf, mesin, planet):
  - Gunakan `"tokoh": []` (tanpa karakter)
  - Jadikan objek/fenomena tersebut **visual utama layar penuh**
- Karakter/stickman hanya dimunculkan saat adegan memang membutuhkan tokoh manusia (pembuka/penutup, manusia beraksi)
- **Setiap kalimat narasi diilustrasikan secara literal** — props dan visual membawa fakta/joke
- Untuk variasi sinematik, pertimbangkan gaya visual dari **lemo-opuscar** (99 gaya)

## 3.7 Kehalusan Gerak & Kamera

- Pergerakan kamera: **slow easing** (`io` / `smootherstep`) yang halus
- **TIDAK ADA** guncangan kasar / fast jerky shakes
- Setiap hold harus push-in creeping 0.15–0.35%/frame (flat hold ≥12 frame = freeze)
- Impact shakes: flip sign setiap frame, decay over 7 frames
- Rolls: 4–5°
- Cuts: on big jumps saja, sisanya glide 18–40 frames

---

# 4. Pipeline Produksi Universal

## 4.1 Alur Standar (Semua Skill)

```
1. Terima topik/VO dari user
2. Pilih gaya visual terbaik (§5)
3. Baca SKILL.md + referensi skill terpilih
4. Whisper word-alignment → words.json
5. Tulis treatment/rencana adegan (50+ visual beats)
6. Buat stills/QC → periksa komposisi
7. Render video bisu
8. Audio mix (VO + musik + SFX, ducking, loudnorm)
9. Mux final → verifikasi
10. Copy ke d:\Video\Output\
```

## 4.2 Render Commands yang Terbukti

### stikman-cerita (Python PIL)
```powershell
python scripts/render.py <proyek> --stills auto --draft   # QC dulu
python scripts/render.py <proyek>                          # render penuh
python scripts/audio.py <proyek>                           # audio + mux
```

### cartoon-3d-short (Three.js + Remotion)
```powershell
# Set temp drive dulu!
$env:TEMP="d:\remotion-tmp"; $env:TMP="d:\remotion-tmp"
npx remotion render src/index.ts <Comp> out/<name>/video.mp4 --codec h264 --crf 16 --scale 1.3333
# Mux: ffmpeg -i video.mp4 -i mix.wav -map 0:v:0 -map 1:a:0 final.mp4
```

### lemo-opuscar (Headless Chrome capture)
```powershell
$env:PLAYWRIGHT_CHROME="C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
cd "d:\Video\skills_baru\lemo-opuscar-main"
node core/render/video.mjs "<project>" --fps 30 --workers 3 --size 1080x1920 --out "<project>/out/video_bisu.mp4"
# Audio mix: Python script → mix.wav
sh core/render/mux.sh video_bisu.mp4 mix.wav final.mp4 30
```

### stick-figure (Node.js Canvas)
```bash
bash "$ENGINE/make.sh" <reel>  # voice + align + render + mix
```

## 4.3 Audio Mix Standards

| Parameter | Nilai |
|---|---|
| Loudness target | −14 LUFS (lemo-opuscar, cartoon-3d) / −16 LUFS (stikman-cerita) |
| VO | Unchanged / reference level |
| Musik | Ducked di bawah VO, −5 to −10 dB di bawah speech |
| SFX | Ducked, −6 dB dari VO |
| True peak limit | −1 dBTP |
| Sample rate | 48 kHz (mix.wav), 44.1 kHz (final AAC) |

## 4.4 Environment Setup (Windows)

```powershell
# Browser untuk Playwright/headless rendering
$env:PLAYWRIGHT_CHROME = "C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"

# Remotion temp (hindari ENOSPC di C:\)
$env:TEMP = "d:\remotion-tmp"
$env:TMP = "d:\remotion-tmp"

# Node.js v24.12.0, Python 3.12, ffmpeg — semua tersedia di PATH
# faster-whisper terinstall di Python 3.12
```

## 4.5 Pengambilan SFX & Musik Asli (Openverse API)

Untuk menghindari efek audio sintetis/kaku (sine wave/beeps), gunakan modul **Openverse**:
- **Script:** `d:\Video\tools\openverse_audio.py`
- **Cache:** `d:\Video\assets\audio\sfx\` & `d:\Video\assets\audio\music\`
- **Sumber:** Jamendo (musik studio / instrumen orisinal), Wikimedia Commons & Freesound (foley & SFX alami)
- **Cara Pakai di Python / Pipeline:**
  ```python
  from tools.openverse_audio import get_bgm, get_sfx

  # Ambil musik latar sesuai tema (otomatis download & cache):
  bgm_path = get_bgm("cinematic tension mystery")

  # Ambil SFX realistis:
  splash_sfx = get_sfx("water splash")
  whoosh_sfx = get_sfx("whoosh transition")
  ```

---

# 5. Pemilihan Gaya Visual (Otomatis & Anti-Monoton)

## 5.1 Proses Pemilihan

Setiap kali user meminta video baru:

1. **Analisis topik cerita** — tentukan kategori (sejarah, sains, edukasi, cerita sehari-hari, proses mekanik, alam, dll)
2. **Periksa `d:\Video\referensi_visual\`** — bandingkan rencana dengan target kualitas
3. **Periksa gaya `lemo-opuscar`** (`d:\Video\skills_baru\lemo-opuscar-main\styles\`) — apakah ada gaya yang lebih cocok
4. **Pilih skill + gaya** berdasarkan kecocokan:

## 5.2 Panduan Kecocokan

| Topik/Kebutuhan | Skill Utama | Gaya Lemo-Opuscar Alternatif |
|---|---|---|
| Cerita karakter sehari-hari, drama SMP | stikman-cerita | — |
| Kisah sejarah/sains, peristiwa nyata | cartoon-3d-short | Comic History Cartoon, Watercolor Brush |
| Proses mekanik/anatomi | lemo-opuscar | Exploded Teardown, Line-Art Cutaway, Color-Coded Mechanism |
| Fakta sains singkat "what-if" | stick-figure | Stick-figure Explainer |
| Geografi/peta/satelit | lemo-opuscar | Satellite Briefing, 3D Map Explainer, LiDAR Survey |
| Misteri/investigasi | lemo-opuscar | Visual Investigation, Halftone Dossier |
| Kuliner/makanan | cartoon-3d-short | — |
| Luar angkasa/astronomi | lemo-opuscar | Sci-fi Hologram HUD, Flow-field Wind Lines, Dark Tech Keynote |
| Sejarah kuno | lemo-opuscar | Ukiyo-e, Chinese Ink Wash, Gilded Illumination, Woodcut |
| Teknologi/gadget | lemo-opuscar | Exploded Teardown, Glass Product Render, Dark Tech Keynote |
| Biologi/mikroskopis | lemo-opuscar | Under the Microscope, Colored-Pencil Science |
| Data/statistik | lemo-opuscar | Data Storytelling, Isometric Infographic |
| Arsitektur/kota | lemo-opuscar | Tilt-Shift Miniature, Low-poly Isometric Island, City Symphony |
| Retro/nostalgia | lemo-opuscar | 1920s Silent Film, 1930s Rubber Hose, CRT ASCII Terminal |

## 5.3 Prinsip Anti-Monoton

- **Jangan** membuat 3 video berturut-turut dengan gaya/skill yang sama
- Variasikan antara skill & gaya lemo-opuscar
- Periksa `d:\Video\Output\` — lihat video terakhir yang dibuat, pilih gaya berbeda
- Jika user tidak menentukan gaya, **agen menentukan** yang paling cocok + menarik

---

# 6. Script & Narasi

## 6.1 Formula Script (Dari Referensi)

**Hook = paradox stated as fact, sentence 1, no setup.** (~10–16 kata)

```
1. HOOK: Fakta absurd/paradoks di kalimat pertama
2. SETTING: Tahun, tempat, kebanggaan (1–2 baris, present tense)
3. ESCALATION: 3–6 beats naik (others laugh/doubt/mock)
4. MYSTERY: "Tunggu...?" / pertanyaan (~1 per video)
5. PIVOT: "Ternyata," → mekanisme sebenarnya + analogi sehari-hari
6. PAYOFF: Ironi/twist di 1–2 kalimat terakhir
```

- Dua mode: story mode (orang ketiga, named everyman, present tense) DAN "Bayangkan kamu..."
- Kalimat ~13.5 kata median, bahasa lisan, kontraksi, tanpa jargon kecuali dijelaskan
- Kecepatan: 3.5–4.1 kata/detik (median 3.7)
- **Jangan mendeskripsikan di layar apa yang penonton sudah lihat**
- Video berakhir tepat di kata terakhir

## 6.2 Voice Over & Bahasa

- **Agen TIDAK generate VO** — hanya tulis naskah narasi
- User akan generate sendiri VO di **ElevenLabs** lalu kirim file audio-nya
- Naskah ditulis siap baca: kalimat lisan, tanpa tag markup, tanpa instruksi intonasi
- Setelah user kirim VO → Whisper word-alignment → lanjut produksi
- Semua konten dalam **Bahasa Indonesia**
- Narasi dan subtitle dalam Bahasa Indonesia
- Branding: **Enigmapedia** di akhir (opsional)

## 6.3 Analisis Hook, Potensi Viral & Sudut Pembahasan (WAJIB saat Menulis Naskah)

Setiap kali diminta membuat naskah atau ide topik baru, **lakukan analisis hook dan potensi viral** sebelum/bersamaan dengan naskah:

1. **Pola Hook 0–3 Detik (Pilih yang paling kuat):**
   - **Paradoks / Kontradiksi:** Fakta yang terdengar mustahil atau berlawanan dengan logika umum (*"Danau ini membunuh ribuan orang dalam semalam, tanpa satu tetes racun pun."*)
   - **Taruhan / Konsekuensi Ekstrem:** Skenario "Bagaimana jika..." atau dampak nyata yang langsung terasa (*"Bayangkan kalau semua orang di kantormu bisa lihat gajimu detik ini."*)
   - **Curiosity Gap / Misteri Terbuka:** Memicu pertanyaan mendesak di kepala penonton (*"Ada satu gir mekanik yang secara fisika nggak akan pernah bisa diputar manusia."*)
   - **Relatable / Kejadian Sehari-hari + Twist:** Hal biasa yang ternyata punya rahasia aneh (*"Kenapa petani sengaja membiarkan ikan berenang di sawah padinya?"*)

2. **Parameter Potensi Viral & Retensi:**
   - **Scroll-Stopper Visual:** Hook kalimat pertama HARUS berpasangan dengan visual/aksi bergerak di frame 1 (bukan judul statis).
   - **Re-hook Tiap 10–15 Detik:** Sisipkan pertanyaan pendek (*"Tunggu... kok bisa?"*, *"Tapi ada satu masalah..."*) atau eskalasi baru untuk menjaga *completion rate*.
   - **Mind-Blown / "Aha!" Moment:** Penjelasan mekanisme harus memakai analogi sehari-hari yang langsung *klik* dalam 1 kalimat.
   - **Engagement Trigger (Komentar & Share):** Akhiri dengan *ironic payoff*, fakta tak terduga, atau pertanyaan reflektif ringan yang memancing penonton berdiskusi di komentar / membagikan ke teman.

3. **Format Output Saat Diminta Naskah/Topik:**
   - **Analisis Topik & Potensi Viral:** 2–3 poin singkat kenapa topik ini menarik & pemicu emosinya (penasaran, takjub, relate).
   - **2–3 Opsi Hook Pembuka:** Variasi kalimat pertama (paradoks, misteri, atau skenario) beserta rekomendasi terbaiknya.
   - **Naskah Final Siap Baca (ElevenLabs-ready):** Teks bersih dalam Bahasa Indonesia lisan tanpa tag markup/instruksi, lengkap dengan estimasi durasi & target gaya visual yang cocok.

---

# 7. Peta & Globe (Dari DIRECTOR.md §13 — WAJIB)

Berlaku untuk **setiap frame** yang menampilkan peta, globe, atau citra satelit:

- **Tanpa border** kecuali film tentang border
- Gambar coastlines/terrain/imagery/streets, BUKAN national/provincial borders
- Prefer regional view daripada world map
- Keep disputed areas out of frame
- **Jika China dalam frame:** gambar semua (Taiwan, Hainan, South China Sea islands dengan dashed line, Diaoyu Islands). Taiwan & mainland = satu negara, warna & treatment sama.
- **Kata-kata sama:** Taiwan, Hong Kong, Macao BUKAN negara. List yang termasuk mereka = "countries and regions"
- **Periksa dan kredit** setiap map shot di-enlarge dan dicek sebelum delivery

---

# 8. Hak Cipta & Etika

- Referensi mengajarkan grammar saja — JANGAN copy karakter, desain, melodi, shot, logo
- Tidak ada karya/game/merek/event existing di film kecuali user owns them
- Tidak ada klaim fakta keliru
- Tidak ada tokoh/merek nyata sebagai karikatur
- Konten ramah semua umur kecuali naskah menuntut lain
- **Referensi video di `referensi_visual/` adalah studi pribadi** — jangan upload/publish/kirim
- Semua aset pihak ketiga dicatat di `CREDITS` dengan source & license
- Font: Google Fonts (OFL), self-hosted di project

---

# 9. Folder Output & Deliverables

- **Semua hasil akhir video MP4 wajib disalin ke:** `d:\Video\Output\`
- Nama file: `<Judul>_vN.mp4` (versi lama tidak ditimpa, revisi → `_v2`, `_v3`)
- Format: H.264 + AAC, 30 fps, 1080×1920 (atau 1440×2560 untuk cartoon-3d-short)
- **Format Pesan Akhir (Hemat Token/Kredit):**
  - Cukup berikan link file final di `d:\Video\Output\`
  - Format/durasi (contoh: 1080×1920 · 30fps · 60s)
  - 1–2 kalimat ringkasan inti video
  - Jangan menuliskan ulang rincian 50+ scene secara panjang lebar kecuali diminta oleh user.
- Deliverables per project:
  - `<nama>.mp4` — film final
  - `<nama>.srt` — subtitle (jika ada narasi)
  - `CREDITS` — aset pihak ketiga + source + license
  - Source code lengkap + `build.sh` yang bisa di-run ulang

---

# 10. Quality Control Checklist (Sebelum Delivery)

```
VISUAL:
[ ] Hook di detik 0–2 (ada gerak + visual menarik, bukan layar kosong)
[ ] ≥ 50 visual beats / chunks
[ ] Zero empty space — kanvas terisi penuh
[ ] Karakter/objek tidak terpotong
[ ] Safe area 8–10% terjaga
[ ] Subtitle tidak menutupi subjek
[ ] ≥ 4 jenis gerakan kamera berbeda
[ ] Tidak ada 3 adegan beruntun bidikan/latar sama
[ ] Visualisasi narasi nyata (bukan hanya karakter berdiri)

AUDIO:
[ ] Word-level sync via Whisper (words.json)
[ ] Loudness −14 LUFS (atau −16 untuk stikman-cerita)
[ ] Musik ducked di bawah VO
[ ] SFX di setiap aksi terlihat
[ ] Tidak ada blank/silent gaps

TEKNIS:
[ ] 1080×1920 / 30 fps / H.264+AAC
[ ] Durasi ≥ VO
[ ] Tidak ada black frames / NaN frames / frozen frames (>12f)
[ ] File disalin ke d:\Video\Output\
[ ] ffprobe verify: resolusi, durasi, codec
```

---

# 11. Panduan Cepat per Situasi

| User bilang... | Lakukan |
|---|---|
| "buatkan video dari VO ini" | Whisper align → pilih gaya terbaik → produksi lengkap |
| "buatkan naskah" / beri topik | Analisis hook & potensi viral → beri 2–3 opsi hook → tulis naskah siap ElevenLabs |
| "buat ulang" / "perbaiki" | Ubah hanya yang diminta, jangan dari nol |
| "gunakan [nama skill]" | Pakai skill yang diminta |
| "seperti referensi" / "seperti video di referensi_visual" | Pakai cartoon-3d-short style (2D chars in 3D world) |
| "ganti gaya" | Tawarkan 2–3 gaya lemo-opuscar yang cocok |
| Topik sejarah/sains | Default: cartoon-3d-short atau lemo-opuscar |
| Topik cerita sehari-hari | Default: stikman-cerita |
| Topik explainer singkat | Default: stick-figure |
| "lanjutkan" / "lanjut" | Lanjutkan dari step terakhir yang tertunda |

---

# 12. Catatan Teknis Penting

1. **PowerShell + Python:** Jangan pakai f-string Python inline di PowerShell (quoting issues). Tulis script ke file dulu.
2. **faster-whisper:** Pakai pipe ffmpeg → raw f32le → numpy, bukan `av.open()` langsung.
3. **Remotion disk:** Setiap bundle copy ~1.3GB. Set `TEMP`/`TMP` ke drive besar. Bersihkan `remotion-webpack-bundle-*` setelah project selesai.
4. **Playwright browser:** Set `PLAYWRIGHT_CHROME` ke Edge karena playwright chromium-headless-shell tidak terinstall.
5. **JS string paths Windows:** Gunakan forward slash `"d:/Video/"`, BUKAN backslash `"d:\Video\"` (`\r` = carriage return).
6. **Lemo-opuscar di skill mode:** Project folder = `<name>/` di folder user. Run tools dari `$LIB` root. Library files di pages = absolute URLs.
7. **3D render:** WebGL2 GPU via headless Chrome/Edge. `LEMO_ANGLE=swiftshader` untuk VM tanpa GPU.
8. **Stikman-cerita render timeout:** Jika `BELUM SELESAI nn%`, jalankan perintah yang sama lagi — potongan jadi dipakai ulang.
9. **RTK (Rust Token Killer):** Untuk menghemat token output terminal, awali perintah CLI yang didukung dengan `rtk` (mis. `rtk git status`, `rtk ls`, `rtk grep`, `rtk find`, `rtk diff`) saat menjalankan `run_command`.
