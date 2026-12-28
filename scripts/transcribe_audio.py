import whisper, json
model=whisper.load_model("base")
result=model.transcribe("work/input.mp4", word_timestamps=True, language=None)
with open("work/transcript.json","w",encoding="utf-8") as f: json.dump(result,f,ensure_ascii=False,indent=2)
print(f"Language: {result['language']} | Segments: {len(result['segments'])}")
