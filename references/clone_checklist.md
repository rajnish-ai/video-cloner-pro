# Clone Checklist — video-cloner-pro v2
## Pre-Flight
- [ ] Video downloaded + info.json + subs
- [ ] ffprobe metadata noted, MJPEG thumbnail skipped
## Visual / Audio / Style
- [ ] Scene-change frames + 3 before/after every cut
- [ ] Whisper word-level transcript + diarization
- [ ] Demucs 4 stems + per-stem LUFS + voice-to-music ratio
- [ ] Fonts + OCR + palette (OKLab) + VFX + camera
- [ ] BPM + beat grid + beat-sync verification (sync_error median/p95/max, off-beat >2 frames)
- [ ] Style DNA json created
- [ ] Hook analysis first 3s + 3 alternatives
- [ ] Source authenticity: is_ai_generated + confidence + likely_models
## Deliverable
- [ ] teardown.md + style_dna.json + prompt pack per model dialect
- [ ] Verification loop: similarity >=85%
- [ ] Variant matrix: only changing parts regenerated
