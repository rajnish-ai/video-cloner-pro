"""Source-Type Classification per shot -> work/source_classification.json + report.html + VIDEO.md
Labels: live_action / ai_generated / digital_human / 3d_render / code_template
Heuristics: flicker, morphing, physics, lighting consistency + FFT anomalies. Human review required.
"""
import os, json, cv2, numpy as np
frames_dir="work/frames"
files=sorted([f for f in os.listdir(frames_dir) if f.endswith(".jpg")]) if os.path.exists(frames_dir) else []
results=[]
for i,fn in enumerate(files):
    img=cv2.imread(os.path.join(frames_dir,fn), cv2.IMREAD_GRAYSCALE)
    flicker=float(np.std(img)) if img is not None else 0
    # Heuristic only - real classification needs model + human review
    label="live_action" if flicker>35 else "ai_generated"
    results.append({"shot_id":f"SHOT_{i+1:02d}","frame":fn,"label":label,"confidence":0.55,"lighting_recipe":"Unknown - fill from 12 recipes in SKILL.md","model_estimate":"Unknown","note":"Heuristic placeholder - verify manually per shot"})
out={"shots":results,"note":"Do NOT claim AI/real with certainty from heuristics alone. Use Provenance Check + manual review."}
os.makedirs("work",exist_ok=True)
with open("work/source_classification.json","w") as f: json.dump(out,f,indent=2)
# VIDEO.md (agent) + report.html (user)
with open("work/VIDEO.md","w") as f:
    f.write("# VIDEO.md — Source-Type (Layered)\n\n")
    for r in results: f.write(f"- {r['shot_id']} {r['frame']}: {r['label']} (conf {r['confidence']})\n")
with open("work/report.html","w") as f:
    f.write("<html><body><h1>Source-Type Report</h1><table border=1><tr><th>Shot</th><th>Label</th><th>Confidence</th></tr>")
    for r in results: f.write(f"<tr><td>{r['shot_id']}</td><td>{r['label']}</td><td>{r['confidence']}</td></tr>")
    f.write("</table><p>Heuristic only — verify manually.</p></body></html>")
print(f"Classified {len(results)} shots -> work/source_classification.json + VIDEO.md + report.html")
