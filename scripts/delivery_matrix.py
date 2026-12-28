"""Delivery Matrix -> work/delivery.json
Master: 9:16 1080x1920 MP4 H.264+AAC 30/60fps. Safe zones, captions burned-in, loop seam, no platform watermark.
"""
import json
out={"master":{"aspect":"9:16","resolution":"1080x1920","container":"MP4","video":"H.264","audio":"AAC","fps":[30,60]},
"platform_ceilings":{"reels_shorts_max_min":3,"tiktok_max_min":10},
"retention_sweet_spot_s":[15,30],
"safe_zones_px":{"bottom":[250,320],"right":[140,180],"top":[120,160],"left":[50,80]},
"captions":"burned-in, not sidecar","loop_seam":"last frame match-cuts to first","platform_watermark":"do NOT bake in","hook_frame":"most arresting still (thumbnail-in-motion)",
"ffmpeg_example":"ffmpeg -i draft.mp4 -vf scale=1080:1920,fps=30 -c:v libx264 -pix_fmt yuv420p -c:a aac master_9x16.mp4"}
with open("work/delivery.json","w") as f: json.dump(out,f,indent=2)
print(json.dumps(out,indent=2))
