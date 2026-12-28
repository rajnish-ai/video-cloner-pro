"""Voice & Lip-Sync Clone - CONSENT REQUIRED
Usage: python voice_lipsync.py --consent-file consent.txt --audio source.wav --text "hello" --lang hi
If --consent-file missing or empty -> STOP. Do NOT clone.
Steps: F5-TTS/OpenVoice (consent voice only) -> translation -> Wav2Lip/MuseTalk lip-sync -> time-fit atempo 0.8-1.25 -> pad/trim -> manifest.
"""
import argparse, sys, json, os
p=argparse.ArgumentParser(); p.add_argument("--consent-file", default=""); p.add_argument("--audio", default=""); p.add_argument("--text", default=""); p.add_argument("--lang", default="hi"); a=p.parse_args()
if not a.consent_file or not os.path.exists(a.consent_file) or os.path.getsize(a.consent_file)==0:
    print("STOP: Consent record not found. Bina consent voice clone mat karo. Provide --consent-file with speaker's clear consent.")
    sys.exit(1)
print(f"Consent verified from {a.consent_file}. Proceed ONLY for this consented speaker.")
print("Next (manual / in your TTS pipeline): 1) F5-TTS/OpenVoice clone + emotion  2) Translate  3) Wav2Lip/MuseTalk lip-sync  4) atempo 0.8-1.25 + pad/trim")
manifest={"model_revision":"fill","license":"fill","checksum":"fill","consent_file":a.consent_file,"lang":a.lang,"note":"Attach this manifest to every variant."}
with open("work/voice_manifest.json","w") as f: json.dump(manifest,f,indent=2)
print("Wrote work/voice_manifest.json")
