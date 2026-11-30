import os
import json
import urllib.request
import urllib.parse
import subprocess
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
AUDIO_CACHE_DIR = BASE_DIR / "assets" / "audio"
SFX_DIR = AUDIO_CACHE_DIR / "sfx"
MUSIC_DIR = AUDIO_CACHE_DIR / "music"

SFX_DIR.mkdir(parents=True, exist_ok=True)
MUSIC_DIR.mkdir(parents=True, exist_ok=True)

USER_AGENT = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"

def search_openverse_audio(query: str, limit: int = 5, license_type: str = "commercial", source: str = None):
    """
    Cari audio (SFX / Musik bebas royalti) lewat Openverse API (Jamendo, Wikimedia Commons, dll.)
    """
    params = {
        "q": query,
        "page_size": limit,
    }
    if license_type:
        params["license_type"] = license_type
    if source:
        params["source"] = source

    url = f"https://api.openverse.org/v1/audio/?{urllib.parse.urlencode(params)}"
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})

    try:
        with urllib.request.urlopen(req, timeout=12) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            return data.get("results", [])
    except Exception as e:
        print(f"[Openverse] Error querying '{query}': {e}")
        return []

def download_audio_item(item: dict, target_dir: Path) -> Path:
    """
    Download file audio dan konversi jika perlu (misal ogg -> mp3/wav via ffmpeg).
    """
    url = item.get("url")
    if not url:
        return None

    title = "".join(c for c in item.get("title", "audio") if c.isalnum() or c in (" ", "_", "-")).strip()
    title = title.replace(" ", "_")[:35]
    item_id = item.get("id") or "asset"
    ext = ".mp3"
    if ".wav" in url.lower():
        ext = ".wav"
    elif ".ogg" in url.lower():
        ext = ".ogg"

    raw_filename = f"{title}_{item_id[:8]}{ext}"
    raw_path = target_dir / raw_filename

    final_wav_path = target_dir / f"{title}_{item_id[:8]}.wav"
    if final_wav_path.exists():
        return final_wav_path
    if raw_path.exists() and ext in (".mp3", ".wav"):
        return raw_path

    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT, "Referer": "https://openverse.org/"})
    try:
        with urllib.request.urlopen(req, timeout=30) as resp, open(raw_path, "wb") as f:
            f.write(resp.read())
        print(f"[Openverse] Downloaded: {raw_filename}")

        # Jika format .ogg atau ingin standar 48kHz WAV untuk video mixing:
        if ext == ".ogg":
            subprocess.run(["ffmpeg", "-y", "-i", str(raw_path), "-ar", "48000", str(final_wav_path)],
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            if final_wav_path.exists():
                try:
                    raw_path.unlink()
                except Exception:
                    pass
                return final_wav_path

        return raw_path
    except Exception as e:
        print(f"[Openverse] Gagal download dari {url}: {e}")
        return None

def get_bgm(mood_keyword: str = "ambient documentary", limit: int = 5) -> Path:
    """
    Ambil musik latar sesuai suasana (Jamendo memiliki 600k+ lagu instrumen studio).
    Contoh: 'acoustic gentle', 'tension mystery cinematic', 'playful upbeat', 'dark history'
    """
    results = search_openverse_audio(mood_keyword, limit=limit, source="jamendo")
    if not results:
        results = search_openverse_audio(mood_keyword, limit=limit)

    for item in results:
        path = download_audio_item(item, MUSIC_DIR)
        if path and path.exists():
            return path
    return None

def get_sfx(sound_keyword: str, limit: int = 5) -> Path:
    """
    Ambil SFX realistis (Wikimedia / Jamendo).
    Contoh: 'water splash', 'wooden door creak', 'explosion boom', 'clock ticking', 'bell chime'
    """
    # Coba Wikimedia dulu untuk efek suara alami/foley
    results = search_openverse_audio(sound_keyword, limit=limit, source="wikimedia_audio")
    if not results:
        results = search_openverse_audio(sound_keyword, limit=limit)

    for item in results:
        path = download_audio_item(item, SFX_DIR)
        if path and path.exists():
            return path
    return None

if __name__ == "__main__":
    import sys
    action = sys.argv[1] if len(sys.argv) > 1 else "bgm"
    query = " ".join(sys.argv[2:]) if len(sys.argv) > 2 else "mystery tension"

    if action == "bgm":
        res = get_bgm(query)
        print("BGM File:", res)
    elif action == "sfx":
        res = get_sfx(query)
        print("SFX File:", res)
    else:
        print("Usage: python openverse_audio.py [bgm|sfx] <query>")
