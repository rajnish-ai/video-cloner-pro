"""Hook Analysis - First 3 Seconds -> work/hook_analysis.json
Scores: visual_contrast, curiosity_gap, pacing_density, retention_estimate_pct, archetype, hook_formula, 3 alternatives
"""
import cv2, json, os, numpy as np
frames_dir="work/frames"
files=sorted([f for f in os.listdir(frames_dir) if f.endswith(".jpg")])[:6]
contrasts=[]
for fn in files:
    img=cv2.imread(os.path.join(frames_dir,fn), cv2.IMREAD_GRAYSCALE)
    if img is not None: contrasts.append(round(float(np.std(img)/255),3))
vc=float(np.mean(contrasts)) if contrasts else 0
# Heuristic scores - replace with human + CLIP judgement in production
out={
  "visual_contrast_score": vc,
  "curiosity_gap_score": round(min(1.0, vc+0.3),2),
  "pacing_density_score": round(min(1.0, len(files)/6),2),
  "estimated_3s_retention_pct": round(55 + vc*40,1),
  "hook_archetype": "mystery_object / question / transformation — fill from first 3s description",
  "hook_formula": "Wide mystery shot -> Close-up of object/person -> Question in text/voice that is answered later",
  "alternative_hooks": [
    "1. Start on extreme close-up of the object, then reveal the person.",
    "2. Start mid-action (already running / already crying) + bold text question.",
    "3. Start with the payoff shot (reunion / result) then cut to '3 seconds ago...'",
  ],
  "note": "Scores are heuristics from contrast + cut density. Validate with real retention data."
}
with open("work/hook_analysis.json","w") as f: json.dump(out,f,indent=2)
print(out)
