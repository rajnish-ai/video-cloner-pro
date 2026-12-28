"""Provenance Check -> work/provenance_report.json
Reads C2PA manifest if present, checks invisible watermark hints, detects metadata stripping.
'No credential' != 'authentic' - never claim authentic from absence.
Also writes AI-disclosure manifest for clone output.
Usage: python provenance_check.py work/input.mp4
"""
import sys, json, subprocess, os
path=sys.argv[1] if len(sys.argv)>1 else "work/input.mp4"
# Try exiftool / ffprobe metadata
meta=""
try:
    r=subprocess.run(["ffprobe","-v","error","-show_format","-of","json",path], capture_output=True, text=True); meta=r.stdout
except Exception as e: meta=str(e)
has_c2pa="c2pa" in meta.lower() or "jumbf" in meta.lower()
# SynthID / VideoSeal cannot be verified from metadata alone - report as unknown unless vendor tool says so
report={"file":path,"provenance_status":"unknown - no verified C2PA manifest found" if not has_c2pa else "c2pa manifest present - verify signature with C2PA tool","watermark_scheme":"unknown - SynthID/VideoSeal need vendor verification tool, not detectable from metadata alone","tamper_trace":"unknown - metadata stripping detected?" if "encoder" not in meta.lower() else "metadata present, stripping not proven","metadata_present": bool(meta),"warning":"'No credential' != 'authentic'. Do not claim authentic."}
with open("work/provenance_report.json","w") as f: json.dump(report,f,indent=2)
# AI-disclosure manifest for OUR clone output
disclosure={"ai_disclosure":True,"generated_with":"video-cloner-pro v3","note":"This clone is AI-assisted / rebuilt. Do not present as original footage.","c2pa_claim":"Add real C2PA manifest on export if your tool supports it."}
with open("work/ai_disclosure_manifest.json","w") as f: json.dump(disclosure,f,indent=2)
print(json.dumps(report,indent=2)); print("Wrote work/ai_disclosure_manifest.json - attach to clone output.")
