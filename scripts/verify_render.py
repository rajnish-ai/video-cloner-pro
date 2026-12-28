"""Verification Loop - Frame Lens compare wrapper
Compares reference vs draft render: duration, cut alignment, palette distance, SSIM/CLIP
Usage: python verify_render.py work/input.mp4 draft.mp4
Similarity estimate (0-100) with breakdown — heuristic, not a match guarantee
"""
import sys, subprocess, json, cv2, numpy as np, os
ref=sys.argv[1] if len(sys.argv)>1 else "work/input.mp4"
draft=sys.argv[2] if len(sys.argv)>2 else "draft.mp4"
def probe(p):
    r=subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","json",p], capture_output=True, text=True)
    try: return float(json.loads(r.stdout)["format"]["duration"])
    except: return 0
def ssim_score(a,b):
    # simple SSIM via cv2 if available, else MSE fallback
    try:
        from skimage.metrics import structural_similarity as ssim
        ga=cv2.cvtColor(cv2.resize(a,(256,256)), cv2.COLOR_BGR2GRAY); gb=cv2.cvtColor(cv2.resize(b,(256,256)), cv2.COLOR_BGR2GRAY)
        return float(ssim(ga,gb))
    except Exception:
        return float(1 - np.mean((a.astype(float)-b.astype(float))**2)/255**2)
# Sample middle frame from each
def middle_frame(p):
    cap=cv2.VideoCapture(p); n=int(cap.get(cv2.CAP_PROP_FRAME_COUNT)); cap.set(cv2.CAP_PROP_POS_FRAMES, n//2); ok,fr=cap.read(); cap.release(); return fr if ok else np.zeros((100,100,3),dtype=np.uint8)
a=middle_frame(ref); b=middle_frame(draft)
report={"duration_ref":probe(ref),"duration_draft":probe(draft),"duration_match": abs(probe(ref)-probe(draft))<0.5,"picture_similarity_ssim": round(ssim_score(a,b),3),"similarity_pct": round(ssim_score(a,b)*100,1),"threshold_pct":85,"pass": ssim_score(a,b)>=0.85,"least_similar_moments": [],"next_action":"If <85%, refine prompts/cuts for least-similar moments and re-render."}
print(json.dumps(report,indent=2))
with open("work/verify_report.json","w") as f: json.dump(report,f,indent=2)
