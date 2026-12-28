# Video Cloner Pro v5 — AI Video Reverse-Engineering Skill

**By [Rajnish Kumar](https://github.com/rajnish-ai) — AI Builder from India 🇮🇳**

Video Cloner Pro reverse-engineers any reference video frame-by-frame and
audio-by-audio, and produces a complete cloning blueprint: shot-by-shot
timeline, style bible, AI prompt pack (Veo / Kling / Sora / Runway /
Seedance), hook analysis, thumbnail analysis, and a draft render route.

## What is Video Cloner Pro?

Video Cloner Pro is an AI skill that breaks down a reference video —
YouTube, Instagram Reels, TikTok, Facebook, or a local file — into
measurable parts: every cut, every caption, font and colour, music BPM
and beat grid, sound effects, camera moves, and the first-3-seconds
hook. From that evidence it builds a blueprint you can use to recreate
the same style with your own footage, your own voice, and your own brand.

## Features

- **Frame-by-frame decomposition** — real PySceneDetect scene detection
  with an honest ffmpeg fallback that prints a warning
- **Word-by-word transcript** — Whisper with word timestamps
- **Hook analysis** — first 3 seconds scored 0–100 with rewrite suggestions
- **Thumbnail / cover-frame analysis** — best still, scroll-stop score,
  3 alternative crops
- **Multilingual font detection** — RapidOCR first (Devanagari + Latin),
  Tesseract `hin+eng` fallback; closest-match fonts with confidence
- **Style DNA** — palette, pacing, motion energy, typography as a
  reusable template
- **Beat-sync verification** — cut-to-beat error in frames
- **AI vs real detection** — multi-signal ensemble (temporal flicker,
  FFT anomaly, face morph) reported as *likely_ai / likely_real with
  confidence*, never as proof; 15–20% error assumed
- **Draft render layer** — editast, Remotion, or ffmpeg concat;
  output is always called a *draft*, never final
- **Voice clone with consent guardrail** — F5-TTS / OpenVoice +
  Wav2Lip lip-sync; without a consent record it stops
- **Pre-flight dependency check** — `check_deps.py` loudly reports what
  is required, what is optional, and the install command
- **Honesty rule** — comments claim only what the code actually does;
  every fallback prints a warning; similarity is reported as an
  estimate with a breakdown, never "85% match"

## How to use

```bash
python scripts/check_deps.py          # pre-flight check first
python scripts/download_video.py "<URL>"   # your own logged-in session
python scripts/extract_frames.py
python scripts/transcribe_audio.py
python scripts/ai_detector.py
python scripts/render_draft.py
python scripts/verify_render.py work/input.mp4 work/render_draft.mp4
```

Login bypass is never used: downloads use your own browser session
(`--cookies-from-browser`) or official APIs.

## FAQ

**Can Video Cloner Pro clone any video exactly?**
No tool can promise that. It measures the reference and gives you a
blueprint plus a similarity estimate with a breakdown (palette, pacing,
motion, captions) so you can see how close your draft is.

**Can it tell if a video is AI-generated?**
It gives a heuristic verdict — likely_ai or likely_real — with a
confidence score and per-signal breakdown. It is an estimate with a
15–20% error rate, never proof, and never an accusation against a creator.

**Does voice cloning need permission?**
Yes. Without a consent record the voice-clone script stops. Only clone
voices you have permission to use, such as your own.

**Which platforms are supported?**
YouTube, Instagram Reels, TikTok, Facebook, Vimeo, and local video
files (mp4, mov, mkv, webm), downloaded through your own account session.

## Author

Built by **Rajnish Kumar** ([@rajnish-ai](https://github.com/rajnish-ai)),
AI Builder — apps, websites, bots, MCP servers and video tools built with AI.
