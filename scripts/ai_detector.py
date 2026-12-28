# scripts/ai_detector.py
import cv2, numpy as np, json, os

def frame_diff_variance(frames):
    """Temporal flicker: AI mein smooth, real mein natural jitter."""
    diffs = []
    for a, b in zip(frames, frames[1:]):
        diffs.append(np.mean(cv2.absdiff(a, b)))
    return float(np.var(diffs))

def fft_anomaly(frame):
    """AI upscaling mein high-freq suppression."""
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    f = np.fft.fft2(gray)
    fshift = np.fft.fftshift(f)
    mag = np.log(np.abs(fshift) + 1)
    # high-freq energy ratio
    h, w = mag.shape
    center = mag[h//4:3*h//4, w//4:3*w//4]
    return float(np.mean(mag) / (np.mean(center) + 1e-6))

def face_morph_score(frames):
    """Face landmark stability across frames."""
    try:
        import mediapipe as mp
    except ImportError:
        print("Fallback: mediapipe missing, face morph signal skip.")
        return None
    mp_face = mp.solutions.face_detection
    det = mp_face.FaceDetection(min_detection_confidence=0.5)
    boxes = []
    for fr in frames:
        res = det.process(cv2.cvtColor(fr, cv2.COLOR_BGR2RGB))
        if res.detections:
            b = res.detections[0].location_data.relative_bounding_box
            boxes.append([b.xmin, b.ymin, b.width, b.height])
    if len(boxes) < 2:
        return None
    return float(np.std(boxes, axis=0).mean())

# Load sampled frames
frames = []
for f in sorted(os.listdir("work/frames"))[:60]:
    if not f.endswith(".jpg"):
        continue
    img = cv2.imread(f"work/frames/{f}")
    if img is not None:
        frames.append(cv2.resize(img, (320, 320)))

scores = {
    "temporal_flicker": frame_diff_variance(frames),
    "fft_anomaly": float(np.mean([fft_anomaly(f) for f in frames[:10]])),
    "face_morph": face_morph_score(frames),
}

# Simple heuristic ensemble (calibrate on your own data)
signal = (
    (scores["temporal_flicker"] < 8) +
    (scores["fft_anomaly"] > 1.15) +
    (scores["face_morph"] is not None and scores["face_morph"] < 0.008)
)
confidence = min(0.95, signal / 3 + 0.1)
verdict = "likely_ai" if signal >= 2 else "likely_real"

print(json.dumps({
    "verdict": verdict,
    "confidence": round(confidence, 2),
    "signals": scores,
    "note": "Heuristic only. 15-20% error rate. Never accuse without proof."
}, indent=2))
