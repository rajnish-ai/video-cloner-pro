# scripts/download_video.py — LEGIT version
import subprocess, sys

url = sys.argv[1]
# Apne hi logged-in browser ka session use karo (your own account)
subprocess.run([
    "yt-dlp",
    "--cookies-from-browser", "chrome",   # ya "firefox"/"edge"
    "--write-info-json",
    "--write-subs", "--write-auto-subs",
    "-f", "bv*+ba/b",
    "-o", "work/input.%(ext)s",
    url
], check=True)
