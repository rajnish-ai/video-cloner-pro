"""Demucs 4-stem separation: vocals / drums / bass / other
Usage: python separate_stems.py  # needs: pip install demucs ; demucs work/input.mp4 -o work/stems
"""
import subprocess, os, sys
inp=sys.argv[1] if len(sys.argv)>1 else "work/input.mp4"
subprocess.run(["demucs", inp, "-o", "work/stems", "--mp3", "--mp3-bitrate","192"], check=True)
print("Stems saved to work/stems/ — vocals.mp3, drums.mp3, bass.mp3, other.mp3")
print("Next: vocals -> transcribe_audio, other -> CLAP SFX tagging, music (drums+bass+other) -> BPM/genre")
