# scripts/voice_clone.py
import subprocess, os, json

SOURCE = "work/input.mp4"          # reference se 10s+ speaker sample
TARGET_TEXT = "work/dialogue.txt"  # jo bolna hai
CONSENT = "work/consent.json"      # {"consent": true, "person": "..."}
OUT = "work/voice_clone.wav"

if not os.path.exists(CONSENT) or not json.load(open(CONSENT)).get("consent"):
    raise SystemExit("STOP: consent.json missing ya consent false. Voice clone nahi hoga.")

# Step 1: speaker sample nikalo
subprocess.run([
    "ffmpeg","-i",SOURCE,"-vn","-ac","1","-ar","24000",
    "work/speaker_sample.wav","-y"
], check=True)

# Step 2: F5-TTS zero-shot clone (ya OpenVoice fallback)
try:
    subprocess.run([
        "f5-tts_infer-cli",
        "--model","F5TTS_v1_Base",
        "--ref_audio","work/speaker_sample.wav",
        "--gen_text", open(TARGET_TEXT).read().strip(),
        "--out", OUT
    ], check=True)
    print(f"Voice cloned via F5-TTS → {OUT}")
except FileNotFoundError:
    print("Fallback: F5-TTS missing. OpenVoice lagao (pip install openvoice).")

# Step 3: lip-sync
subprocess.run([
    "python","-m","wav2lip",
    "--checkpoint_path","checkpoints/wav2lip_gan.pth",
    "--face",SOURCE,
    "--audio",OUT,
    "--outfile","work/lipsynced.mp4"
], check=True)
print("Lip-synced video → work/lipsynced.mp4")
