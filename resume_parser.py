from pathlib import Path
import fitz

def extract_pdf_text(pdf_path):
    path = Path(pdf_path)
    if not path.exists() or path.suffix.lower() != ".pdf":
        raise ValueError("Please provide an existing PDF resume file.")
    if path.stat().st_size > 8 * 1024 * 1024:
        raise ValueError("PDF is too large (maximum 8 MB).")
    try:
        with fitz.open(path) as doc:
            if len(doc) > 15:
                raise ValueError("Resume PDF must not exceed 15 pages.")
            text = "\n".join(page.get_text() for page in doc)
    except Exception as exc:
        raise ValueError(f"Could not read PDF: {exc}") from exc
    if not text.strip():
        raise ValueError("No selectable text found. This version does not include OCR for scanned PDFs.")
    return text
