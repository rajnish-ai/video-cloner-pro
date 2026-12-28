"""Motion Graphics Rebuild + Proof -> work/motion_spec.json + contact sheets
Max 5 rounds. Pass criteria: timing, easing, order, layout.
"""
import json, os
spec={"elements":[{"element":"caption_pop","property":"scale+opacity","keyframes":[{"t":0,"scale":0.8,"opacity":0},{"t":0.15,"scale":1.05,"opacity":1},{"t":0.25,"scale":1.0,"opacity":1}],"easing":"ease-out","duration_s":0.25},
{"element":"sunflower_float","property":"y+rotation","keyframes":[{"t":0,"y":0},{"t":1,"y":-20}],"easing":"ease-in-out","duration_s":1.0}],
"rounds_max":5,"pass_criteria":["timing","easing","order","layout"],"note":"Build in Lottie/Remotion, export side-by-side contact sheets at matching timestamps, compare. If Lottie JSON available, read it as spec."}
os.makedirs("work",exist_ok=True)
with open("work/motion_spec.json","w") as f: json.dump(spec,f,indent=2)
print("Saved work/motion_spec.json - rebuild in Lottie/Remotion, max 5 rounds, then failure report if not passing.")
