# scripts/render_draft.py
import subprocess, json, os

AST = "work/edit.edit.json"      # editast ka output
CLIPS = "work/clips"              # user ke apne source clips
OUT = "work/render_draft.mp4"

os.makedirs(CLIPS, exist_ok=True)

# Option A: editast render (agar installed)
try:
    subprocess.run(["editast", "render", AST,
                    "--media", CLIPS, "--out", OUT], check=True)
    print(f"Rendered via editast → {OUT}")
except FileNotFoundError:
    print("Fallback: editast missing, ffmpeg concat use ho raha hai.")
    # Option B: ffmpeg concat fallback
    with open(AST) as f:
        ast = json.load(f)
    concat_list = "work/concat.txt"
    with open(concat_list, "w") as f:
        for shot in ast["shots"]:
            clip = f"{CLIPS}/{shot['shot_id']}.mp4"
            if os.path.exists(clip):
                f.write(f"file '{clip}'\n")
    subprocess.run([
        "ffmpeg","-f","concat","-safe","0","-i",concat_list,
        "-c","copy",OUT,"-y"
    ], check=True)
    print(f"Rendered via ffmpeg concat → {OUT}")
