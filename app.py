import os
from pathlib import Path
from functools import lru_cache
import gradio as gr
from transformers import pipeline
from deep_translator import GoogleTranslator
import pytesseract
from PIL import ImageOps

@lru_cache(maxsize=1)
def classifier():
    return pipeline("sentiment-analysis", model="distilbert/distilbert-base-uncased-finetuned-sst-2-english")

def extract_text(image):
    command = os.getenv("TESSERACT_CMD")
    if not command and os.name == "nt":
        candidate = Path(r"C:\Program Files\Tesseract-OCR\tesseract.exe")
        if candidate.is_file():
            command = str(candidate)
    if command:
        pytesseract.pytesseract.tesseract_cmd = command
    try:
        languages = set(pytesseract.get_languages(config=""))
    except Exception as exc:
        raise gr.Error("OCR unavailable: install Tesseract and set TESSERACT_CMD if needed.") from exc
    missing = {"fas", "eng"} - languages
    if missing:
        raise gr.Error("Missing Tesseract language packs: " + ", ".join(sorted(missing)))
    image = ImageOps.autocontrast(ImageOps.grayscale(ImageOps.exif_transpose(image)))
    if image.width < 1000 and image.width > 0:
        image = image.resize((1000, round(image.height * 1000 / image.width)))
    try:
        return pytesseract.image_to_string(image, lang="fas+eng", config="--psm 6", timeout=60).strip()
    except Exception as exc:
        raise gr.Error(f"OCR failed ({type(exc).__name__}). Check terminal and image.") from exc

def analyze(text, image):
    # Explicit text takes priority over screenshots.
    text = (text or "").strip()
    if not text and image is not None:
        text = extract_text(image)
    if not text:
        raise gr.Error("No review text found. Clear the text field and upload a readable screenshot, or type a review.")
    if len(text) > 4500:
        raise gr.Error("Please submit one review under 4500 characters.")
    try:
        english = GoogleTranslator(source="auto", target="en").translate(text)
        if not english or not english.strip():
            raise ValueError("Empty translation")
    except Exception as exc:
        raise gr.Error(f"Translation failed ({type(exc).__name__}). Check network access to the translation service.") from exc
    try:
        result = classifier()(english, truncation=True)[0]
    except Exception as exc:
        raise gr.Error(f"Sentiment model failed ({type(exc).__name__}). Check Hugging Face access, dependencies and terminal.") from exc
    return text, english, result["label"], float(result["score"])

if __name__ == "__main__":
    gr.Interface(fn=analyze, inputs=[gr.Textbox(label="Review (leave empty for OCR)"), gr.Image(type="pil", label="Optional screenshot")], outputs=[gr.Textbox(label="Extracted text"), gr.Textbox(label="English translation"), gr.Textbox(label="Sentiment"), gr.Number(label="Model score (0–1)")]).launch()
