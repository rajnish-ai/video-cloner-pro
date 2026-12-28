"""BPM, beat grid, LUFS approx, silence, onset/SFX candidates"""
import json, subprocess, os, numpy as np
try: import librosa
except ImportError: print("pip install librosa soundfile numpy"); raise SystemExit(1)
os.makedirs("work", exist_ok=True)
subprocess.run(["ffmpeg","-y","-i","work/input.mp4","-map","0:a:0","-ar","22050","-ac","1","work/audio.wav"], check=True)
y,sr=librosa.load("work/audio.wav", sr=22050, mono=True)
duration=librosa.get_duration(y=y, sr=sr)
tempo,beats=librosa.beat.beat_track(y=y, sr=sr)
beat_times=librosa.frames_to_time(beats, sr=sr).tolist()
rms=librosa.feature.rms(y=y)[0]
intervals=librosa.effects.split(y, top_db=35)
silence=[]; prev=0.0
for s,e in intervals:
    ss,ee=s/sr,e/sr
    if ss-prev>0.3: silence.append({"start":round(prev,2),"end":round(ss,2)})
    prev=ee
onset_env=librosa.onset.onset_strength(y=y, sr=sr)
onsets=librosa.onset.onset_detect(onset_envelope=onset_env, sr=sr)
out={"duration_seconds":round(float(duration),2),"bpm":round(float(np.asarray(tempo).flat[0]),1),"beat_times":[round(float(x),2) for x in beat_times[:200]],"rms_mean":round(float(np.mean(rms)),4),"silence_intervals":silence,"onset_times_sfx_candidates":[round(float(x),2) for x in librosa.frames_to_time(onsets, sr=sr).tolist()]}
with open("work/audio_features.json","w") as f: json.dump(out,f,indent=2)
print(f"BPM: {out['bpm']} | Duration: {out['duration_seconds']}s | Silence: {len(silence)}")
