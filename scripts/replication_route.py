"""Replication Route Plan -> work/replication_route.json
Usage: python replication_route.py --model kling --fps 30 --res 1080x1920
"""
import argparse, json
p=argparse.ArgumentParser(); p.add_argument("--model", default="kling", choices=["seedance","kling","veo","sora","runway"]); p.add_argument("--fps", type=int, default=30); p.add_argument("--res", default="1080x1920"); a=p.parse_args()
pitfalls={"seedance":["face drift on long shots","text warping","hands"],"kling":["over-smooth motion","prompt drift","face morph"],"veo":["slow render","no negative prompt in some versions","cost"],"sora":["physics over-imagination","long wait","style drift"],"runway":["stylized look","short clips","flicker"]}
route={"model":a.model,"resolution":a.res,"fps":a.fps,"segment_plan":"Merge 1-2 shots per generation, max 5s per gen unless model supports longer","first_frame_lock":"Verify first-frame image BEFORE video generation","composition_grid":"10% grid - subject at 30-70% x, 30-70% y, face in top third","preserve_list":["outfit","hair","music BPM","action phase","colour palette"],"model_pitfalls":pitfalls[a.model],"cut_points":[],"hard_numbers":{"resolution":a.res,"fps":a.fps,"exact_duration_s":"fill from reference"}}
with open("work/replication_route.json","w") as f: json.dump(route,f,indent=2)
print(json.dumps(route,indent=2))
