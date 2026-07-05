"""OCR Agent: extracts raw text from an uploaded report. Accepts plain .txt
here (stand-in for scanned image/PDF OCR — swap in pytesseract/Document AI
for real images at the point marked below)."""

def extract_text(file_path: str) -> str:
    # TODO (production): if file_path is an image/PDF, run OCR here instead
    # of a plain read, e.g. pytesseract.image_to_string(Image.open(file_path))
    with open(file_path, "r", encoding="utf-8") as f:
        text = f.read()
    print(f"[OCR Agent] extracted {len(text)} characters from {file_path}")
    return text
