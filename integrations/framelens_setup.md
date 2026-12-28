# FrameLens Setup
- FrameLens = frame-by-frame compare: duration, cut alignment, palette distance, SSIM/CLIP similarity.
- Setup: pip install framelens (or use verify_render.py wrapper).
- Usage: framelens compare ref.mp4 draft.mp4 --threshold 85
- Output: drift report + least-similar moments. Feed back into prompts/cuts.
