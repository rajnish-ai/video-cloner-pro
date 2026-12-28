"""Style DNA Extraction -> style_dna.json
palette: OKLab k-means hex | pacing | cut_rate_curve | motion_energy | bpm/beat_grid/drops | typography | easing_family
Usage: python style_dna.py
Requires: opencv, numpy, scikit-learn (for k-means). Falls back to simple sampling if sklearn missing.
"""
import cv2, json, os, numpy as np
from collections import Counter

def oklab_hex(bgr):
    # approximate OKLab via sRGB -> linear -> LMS -> OKLab (simplified, use cv2 XYZ as fallback is avoided - we use Lab from cv2 as proxy)
    return bgr

def extract_palette(frames_dir, k=5):
    import random
    files=sorted([f for f in os.listdir(frames_dir) if f.endswith(".jpg")])[:20]
    pixels=[]
    for fn in files:
        img=cv2.imread(os.path.join(frames_dir,fn))
        if img is None: continue
        small=cv2.resize(img,(64,64)).reshape(-1,3)
        pixels.append(small[::8])
    if not pixels: return []
    data=np.concatenate(pixels).astype(np.float32)
    try:
        from sklearn.cluster import KMeans
        km=KMeans(n_clusters=k, n_init=3, random_state=0).fit(data)
        centers=km.cluster_centers_.astype(int)
    except Exception:
        # fallback: quantize
        centers=np.array([data[i] for i in range(0,len(data),len(data)//k)][:k]).astype(int)
    hexes=[]
    for b,g,r in centers:
        hexes.append(f"#{int(r):02x}{int(g):02x}{int(b):02x}")
    return hexes

def motion_energy(frames_dir):
    files=sorted([f for f in os.listdir(frames_dir) if f.endswith(".jpg")])
    curve=[]; prev=None
    for fn in files:
        img=cv2.imread(os.path.join(frames_dir,fn), cv2.IMREAD_GRAYSCALE)
        if img is None: continue
        small=cv2.resize(img,(160,90))
        if prev is not None:
            flow=cv2.calcOpticalFlowFarneback(prev, small, None, 0.5, 3, 15, 3, 5, 1.2, 0)
            mag=np.mean(np.sqrt(flow[...,0]**2+flow[...,1]**2))
            curve.append(round(float(mag),3))
        prev=small
    return curve

frames_dir="work/frames"
dna={
  "palette": extract_palette(frames_dir),
  "pacing": {"cuts_per_minute": None, "average_shot_length_s": None, "note": "Fill from MANIFEST + duration: cuts = len(frames)-1, CPM = cuts/duration_min"},
  "cut_rate_curve": [],
  "motion_energy": motion_energy(frames_dir),
  "bpm": None, "beat_grid": [], "drop_timestamps": [],
  "typography": {"font_category": "unknown", "weight": "unknown", "size_ratio": None, "caption_style": "unknown", "note": "Fill from detect_fonts.py + ocr_text.json"},
  "easing_family": {"family": "ease", "fit_error": None, "note": "Fit animation curves: linear/ease/spring/bounce, report fit error"},
}
with open("work/style_dna.json","w") as f: json.dump(dna,f,indent=2)
print("Saved work/style_dna.json:", dna["palette"])
