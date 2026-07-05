# OCR Agent

**Role:** First stage. Turns an uploaded report (blood/MRI/prescription)
into raw text for downstream parsing.

**Input:** `file_path`
**Output:** raw text string

**Prototype scope:** accepts plain `.txt` files. The real OCR/HTR
integration point (scanned images/PDFs) is marked with a `TODO` in `ocr.py`
— swap in `pytesseract`, Google Document AI, or similar there.

**File:** `ocr.py`
