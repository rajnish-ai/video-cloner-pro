# scripts/extract_frames.py — FIXED (ab actually PySceneDetect use karta hai)
import os, json, subprocess

VIDEO = "work/input.mp4"
OUT = "work/frames"
os.makedirs(OUT, exist_ok=True)

try:
    from scenedetect import open_video, SceneManager
    from scenedetect import AdaptiveDetector
    video = open_video(VIDEO)
    sm = SceneManager()
    # Adaptive detector fast-cut reels ke liye better hai
    sm.add_detector(AdaptiveDetector(adaptive_threshold=3.0,
                                     min_scene_len=8))
    sm.detect_scenes(video, show_progress=False)
    scenes = sm.get_scene_list()
    manifest = []
    for i, (start, end) in enumerate(scenes, 1):
        manifest.append({
            "index": i,
            "start_sec": start.get_seconds(),
            "end_sec": end.get_seconds(),
            "mid_sec": (start.get_seconds()+end.get_seconds())/2
        })
    # Mid-frame extract karo ffmpeg se
    for m in manifest:
        ts = m["mid_sec"]
        out = f"{OUT}/frame_{m['index']:04d}.jpg"
        subprocess.run(["ffmpeg","-ss",str(ts),"-i",VIDEO,
                        "-frames:v","1","-q:v","2",out,"-y"],
                       capture_output=True)
    with open(f"{OUT}/MANIFEST.json","w") as f:
        json.dump(manifest, f, indent=2)
    print(f"PySceneDetect: {len(manifest)} scenes, frames extracted.")
except ImportError:
    print("Fallback: PySceneDetect missing, ffmpeg scene-detect use ho raha hai.")
    subprocess.run(["ffmpeg","-i",VIDEO,"-vf",
                    "select='gt(scene,0.25)',showinfo",
                    "-vsync","vfr",f"{OUT}/frame_%04d.jpg","-y"], check=True)
