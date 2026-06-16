#!/usr/bin/env python3
"""Достать текст из любого документа — pdf / docx / xlsx / картинка — одной командой.

Извлекает текст программно, без ручного открытия файлов. Для PDF берёт текстовый
слой, а если его нет (скан) — автоматически переходит на OCR постранично.

Запуск: python doc_extractor.py FILE
Поддержка: .pdf (текстовый слой + OCR-фоллбэк), .docx, .xlsx, .png/.jpg (OCR rus+eng).
Другие офисные форматы (.doc/.pptx/.odt) сначала конвертировать в pdf:
    libreoffice --headless --convert-to pdf FILE

Extract text from any document (pdf/docx/xlsx/image) in one command — text layer
with automatic OCR fallback for scans.
"""
import sys, os, subprocess


def from_pdf(path):
    import pdfplumber
    out = []
    with pdfplumber.open(path) as pdf:
        for pg in pdf.pages:
            t = pg.extract_text() or ""
            out.append(t)
    text = "\n".join(out).strip()
    if len(text) > 30:
        return text
    # пустой текстовый слой → скан → OCR постранично
    return ocr_pdf(path)


def ocr_pdf(path):
    import tempfile, glob
    import pytesseract
    from PIL import Image
    with tempfile.TemporaryDirectory() as d:
        subprocess.run(["pdftoppm", "-r", "200", "-png", path, f"{d}/p"], check=True)
        chunks = []
        for img in sorted(glob.glob(f"{d}/p*.png")):
            chunks.append(pytesseract.image_to_string(Image.open(img), lang="rus+eng"))
        return "\n".join(chunks).strip()


def from_docx(path):
    import docx
    doc = docx.Document(path)
    parts = [p.text for p in doc.paragraphs]
    for tbl in doc.tables:
        for row in tbl.rows:
            parts.append("\t".join(c.text for c in row.cells))
    return "\n".join(parts).strip()


def from_xlsx(path):
    import openpyxl
    wb = openpyxl.load_workbook(path, read_only=True, data_only=True)
    out = []
    for ws in wb.worksheets:
        out.append(f"# Лист: {ws.title}")
        for row in ws.iter_rows(values_only=True):
            out.append("\t".join("" if c is None else str(c) for c in row))
    return "\n".join(out).strip()


def from_image(path):
    import pytesseract
    from PIL import Image
    return pytesseract.image_to_string(Image.open(path), lang="rus+eng").strip()


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)
    path = sys.argv[1]
    ext = os.path.splitext(path)[1].lower()
    handlers = {".pdf": from_pdf, ".docx": from_docx, ".xlsx": from_xlsx,
                ".png": from_image, ".jpg": from_image, ".jpeg": from_image}
    fn = handlers.get(ext)
    if not fn:
        print(f"формат {ext} напрямую не умею — конвертни в pdf через libreoffice", file=sys.stderr)
        sys.exit(2)
    print(fn(path))


if __name__ == "__main__":
    main()
