# scripts/detect_fonts.py — multilingual version
import json, os

try:
    from rapidocr_onnxruntime import RapidOCR
    ocr = RapidOCR()
    engine = "rapidocr"
except ImportError:
    print("Fallback: RapidOCR missing, Tesseract (hin+eng) use ho raha hai.")
    engine = "tesseract"

results = []
for frame_file in sorted(os.listdir("work/frames")):
    if not frame_file.endswith(".jpg"):
        continue
    path = f"work/frames/{frame_file}"
    if engine == "rapidocr":
        res, _ = ocr(path)
        for box, text, conf in (res or []):
            results.append({"frame": frame_file, "text": text,
                            "confidence": float(conf), "box": box})
    else:
        import cv2, pytesseract
        img = cv2.imread(path)
        data = pytesseract.image_to_data(
            img, lang="hin+eng", output_type=pytesseract.Output.DICT)
        for i, t in enumerate(data["text"]):
            if t.strip():
                results.append({"frame": frame_file, "text": t.strip(),
                                "confidence": data["conf"][i]})

with open("work/ocr_text.json","w",encoding="utf-8") as f:
    json.dump(results, f, ensure_ascii=False, indent=2)
print(f"OCR engine: {engine} | elements: {len(results)}")
