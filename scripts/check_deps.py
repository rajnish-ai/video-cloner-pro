# scripts/check_deps.py
import shutil, importlib.util

REQUIRED = {"ffmpeg":"ffmpeg","yt-dlp":"yt_dlp","whisper":"whisper"}
OPTIONAL = {
    "demucs":"demucs",
    "pytesseract":"pytesseract",
    "librosa":"librosa",
    "scenedetect":"scenedetect",
    "rapidocr":"rapidocr_onnxruntime",
    "cv2":"cv2",
}

print("=== REQUIRED ===")
for name, mod in REQUIRED.items():
    ok = shutil.which(name) or importlib.util.find_spec(mod)
    print(f"[{'OK' if ok else 'MISSING'}] {name}")

print("=== OPTIONAL ===")
for name, mod in OPTIONAL.items():
    ok = importlib.util.find_spec(mod)
    print(f"[{'OK' if ok else 'MISSING'}] {name} — skip if absent")
