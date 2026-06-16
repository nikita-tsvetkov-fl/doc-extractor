# Doc Extractor — текст из любого документа одной командой

Извлекает текст из **PDF, DOCX, XLSX и изображений** одной командой. Для PDF берёт текстовый слой, а если его нет (скан) — автоматически переходит на **OCR** постранично. Картинки распознаёт через Tesseract (rus+eng).

> Extract text from any document (PDF / DOCX / XLSX / image) in one command. PDF text layer with automatic per-page OCR fallback for scans; images via Tesseract (Russian + English).

## Зачем

Заказчики присылают ТЗ, прайсы, счета и отчёты в разных форматах и сканах. Этот скрипт вытаскивает из них чистый текст программно — без ручного открытия каждого файла. Основа для парсинга документов, наполнения таблиц/БД, конвейеров обработки.

## Что поддерживает

| Формат | Как обрабатывается |
|--------|--------------------|
| `.pdf` | текстовый слой (`pdfplumber`), при пустом слое — OCR постранично (`pdftoppm` + Tesseract) |
| `.docx` | абзацы + таблицы (`python-docx`) |
| `.xlsx` | все листы, значения формул (`openpyxl`) |
| `.png/.jpg/.jpeg` | OCR (Tesseract, `rus+eng`) |

Другие офисные форматы (`.doc/.pptx/.odt`) — сначала конвертировать в PDF:
`libreoffice --headless --convert-to pdf FILE`.

## Установка

```bash
pip install -r requirements.txt
# системные зависимости для OCR/PDF:
#   apt install tesseract-ocr tesseract-ocr-rus poppler-utils
```

## Использование

```bash
python doc_extractor.py path/to/file.pdf
python doc_extractor.py invoice_scan.png      # распознает текст со скана
python doc_extractor.py price.xlsx > price.txt
```

## Пример вывода

Реальный прогон по тестовым файлам — см. [`sample_output.txt`](sample_output.txt). Фрагмент (OCR со скана `sample_scan.png`):

```
Invoice #2026-118
Total: 1540 USDT
Due: 2026-06-20
```

В репозитории лежат и сами входные сэмплы (`sample_input.docx`, `sample_input.xlsx`, `sample_scan.png`) — можно прогнать самому.

## Лицензия

MIT
