import os
import sys
import glob
import math
import subprocess
import numpy as np
from PIL import Image

FFMPEG_PATH = r"C:\Users\arinu\AppData\Local\Microsoft\WinGet\Links\ffmpeg.exe"
BASE_DIR = r"d:\Video"
SCENES_DIR = os.path.join(BASE_DIR, "assets", "scenes")
OUTPUT_DIR = os.path.join(BASE_DIR, "Output")
VOICEOVER_PATH = os.path.join(BASE_DIR, "assets", "voiceover.mp3")
BGM_PATH = os.path.join(BASE_DIR, "assets", "bgm_ambient.wav")
SUBTITLES_PATH = os.path.join(BASE_DIR, "assets", "subtitles.ass")

WIDTH = 1080
HEIGHT = 1920
FPS = 30

SHOTS = [
    {"index": 1, "duration": 7.20, "type": "zoom_in", "zoom_range": (1.0, 1.15)},
    {"index": 2, "duration": 7.20, "type": "pan_down", "zoom": 1.12},
    {"index": 3, "duration": 10.00, "type": "zoom_in", "zoom_range": (1.0, 1.14)},
    {"index": 4, "duration": 9.90, "type": "pan_down", "zoom": 1.18},
    {"index": 5, "duration": 6.70, "type": "zoom_in", "zoom_range": (1.0, 1.16)},
    {"index": 6, "duration": 7.10, "type": "zoom_in", "zoom_range": (1.0, 1.12)},
    {"index": 7, "duration": 8.00, "type": "zoom_in", "zoom_range": (1.02, 1.14)},
    {"index": 8, "duration": 6.00, "type": "pan_up", "zoom": 1.15},
    {"index": 9, "duration": 6.90, "type": "zoom_in", "zoom_range": (1.0, 1.15)},
    {"index": 10, "duration": 6.10, "type": "pan_right", "zoom": 1.15},
    {"index": 11, "duration": 7.50, "type": "pan_left", "zoom": 1.15},
    {"index": 12, "duration": 9.40, "type": "zoom_in", "zoom_range": (1.0, 1.15)},
    {"index": 13, "duration": 7.30, "type": "zoom_in", "zoom_range": (1.0, 1.14)},
    {"index": 14, "duration": 8.80, "type": "pan_down", "zoom": 1.16},
    {"index": 15, "duration": 9.20, "type": "zoom_in", "zoom_range": (1.0, 1.15)},
    {"index": 16, "duration": 7.70, "type": "zoom_out", "zoom_range": (1.15, 1.02)},
    {"index": 17, "duration": 12.64, "type": "zoom_in", "zoom_range": (1.0, 1.18)},
]

def load_and_prepare_image(img_path):
    img = Image.open(img_path).convert('RGB')
    target_ratio = WIDTH / HEIGHT # 9:16 = 0.5625
    cur_w, cur_h = img.size
    cur_ratio = cur_w / cur_h
    
    if abs(cur_ratio - target_ratio) > 0.01:
        if cur_ratio > target_ratio: # wider than 9:16
            new_w = int(cur_h * target_ratio)
            left = (cur_w - new_w) // 2
            img = img.crop((left, 0, left + new_w, cur_h))
        else: # taller than 9:16
            new_h = int(cur_w / target_ratio)
            top = (cur_h - new_h) // 2
            img = img.crop((0, top, cur_w, top + new_h))
            
    # Resize with high quality Lanczos to a buffer resolution 1.25x for ultra crisp crop/zoom
    buffer_w = int(WIDTH * 1.25)
    buffer_h = int(HEIGHT * 1.25)
    return img.resize((buffer_w, buffer_h), Image.Resampling.LANCZOS)

def render_shot_clip(shot, img, output_clip_path):
    total_frames = int(round(shot["duration"] * FPS))
    buf_w, buf_h = img.size
    
    ffmpeg_cmd = [
        FFMPEG_PATH, "-y",
        "-f", "rawvideo",
        "-vcodec", "rawvideo",
        "-s", f"{WIDTH}x{HEIGHT}",
        "-pix_fmt", "rgb24",
        "-r", str(FPS),
        "-i", "-",
        "-c:v", "libx264",
        "-preset", "veryfast",
        "-crf", "18",
        "-pix_fmt", "yuv420p",
        output_clip_path
    ]
    
    proc = subprocess.Popen(ffmpeg_cmd, stdin=subprocess.PIPE, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    shot_type = shot.get("type", "zoom_in")
    
    for f in range(total_frames):
        progress = f / max(total_frames - 1, 1)
        # smooth ease-in-out
        t = 0.5 * (1.0 - math.cos(progress * math.pi))
        
        if shot_type == "zoom_in":
            z_start, z_end = shot["zoom_range"]
            cur_z = z_start + (z_end - z_start) * t
            crop_w = int(buf_w / cur_z)
            crop_h = int(buf_h / cur_z)
            left = (buf_w - crop_w) // 2
            top = (buf_h - crop_h) // 2
        elif shot_type == "zoom_out":
            z_start, z_end = shot["zoom_range"]
            cur_z = z_start + (z_end - z_start) * t
            crop_w = int(buf_w / cur_z)
            crop_h = int(buf_h / cur_z)
            left = (buf_w - crop_w) // 2
            top = (buf_h - crop_h) // 2
        elif shot_type == "pan_down":
            z = shot.get("zoom", 1.15)
            crop_w = int(buf_w / z)
            crop_h = int(buf_h / z)
            left = (buf_w - crop_w) // 2
            max_top = buf_h - crop_h
            top = int(max_top * (0.05 + 0.90 * t))
        elif shot_type == "pan_up":
            z = shot.get("zoom", 1.15)
            crop_w = int(buf_w / z)
            crop_h = int(buf_h / z)
            left = (buf_w - crop_w) // 2
            max_top = buf_h - crop_h
            top = int(max_top * (0.95 - 0.90 * t))
        elif shot_type == "pan_right":
            z = shot.get("zoom", 1.15)
            crop_w = int(buf_w / z)
            crop_h = int(buf_h / z)
            max_left = buf_w - crop_w
            left = int(max_left * (0.05 + 0.90 * t))
            top = (buf_h - crop_h) // 2
        elif shot_type == "pan_left":
            z = shot.get("zoom", 1.15)
            crop_w = int(buf_w / z)
            crop_h = int(buf_h / z)
            max_left = buf_w - crop_w
            left = int(max_left * (0.95 - 0.90 * t))
            top = (buf_h - crop_h) // 2
        else:
            crop_w, crop_h = WIDTH, HEIGHT
            left = (buf_w - crop_w) // 2
            top = (buf_h - crop_h) // 2
            
        frame_img = img.crop((left, top, left + crop_w, top + crop_h)).resize((WIDTH, HEIGHT), Image.Resampling.BILINEAR)
        proc.stdin.write(frame_img.tobytes())
        
    proc.stdin.close()
    proc.wait()

def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    temp_dir = os.path.join(BASE_DIR, "assets", "temp_clips")
    os.makedirs(temp_dir, exist_ok=True)
    
    clip_files = []
    print("Rendering scene clips...")
    for shot in SHOTS:
        idx = shot["index"]
        img_name = f"scene_{idx:02d}.png"
        img_path = os.path.join(SCENES_DIR, img_name)
        if not os.path.exists(img_path):
            print(f"Error: {img_path} not found!")
            return
            
        clip_path = os.path.join(temp_dir, f"clip_{idx:02d}.mp4")
        print(f"Generating clip {idx:02d} ({shot['duration']}s, {shot['type']})...", flush=True)
        buf_img = load_and_prepare_image(img_path)
        render_shot_clip(shot, buf_img, clip_path)
        clip_files.append(clip_path)
        
    # Concat clips
    concat_list_path = os.path.join(temp_dir, "concat_list.txt")
    with open(concat_list_path, "w", encoding="utf-8") as f:
        for clip in clip_files:
            f.write(f"file '{clip}'\n")
            
    concat_video_path = os.path.join(temp_dir, "concat_raw.mp4")
    print("Concatenating clips...")
    subprocess.run([
        FFMPEG_PATH, "-y",
        "-f", "concat",
        "-safe", "0",
        "-i", concat_list_path,
        "-c", "copy",
        concat_video_path
    ], check=True)
    
    # Final compose: merge visual, voiceover, BGM, and burned-in subtitles
    final_output_path = os.path.join(OUTPUT_DIR, "Mengapa_Kita_Merasa_Tertinggal.mp4")
    print("Rendering final video with audio & subtitles...")
    
    # Subtitle path format for FFmpeg filter on Windows
    sub_filter_path = SUBTITLES_PATH.replace("\\", "/").replace(":", "\\:")
    
    # Audio mix: Voiceover at 1.0 (loud and clear), BGM at 0.15 (warm, subtle backdrop)
    audio_filter = "[1:a]volume=1.0[v_voice];[2:a]volume=0.15[v_bgm];[v_voice][v_bgm]amix=inputs=2:duration=first:dropout_transition=2[aout]"
    video_filter = f"subtitles='{sub_filter_path}'"
    
    final_cmd = [
        FFMPEG_PATH, "-y",
        "-i", concat_video_path,
        "-i", VOICEOVER_PATH,
        "-i", BGM_PATH,
        "-filter_complex", audio_filter,
        "-vf", video_filter,
        "-map", "0:v",
        "-map", "[aout]",
        "-c:v", "libx264",
        "-preset", "medium",
        "-crf", "19",
        "-c:a", "aac",
        "-b:a", "192k",
        "-shortest",
        final_output_path
    ]
    
    subprocess.run(final_cmd, check=True)
    print(f"Final storytelling video created successfully at: {final_output_path}")

if __name__ == "__main__":
    main()
