# DocuMind v2.0
AI-assisted Python learning project for Ismatullayev Kamronbek.
Offline TXT, Markdown and PDF text analytics, keyword frequencies, line search and JSON export. Scanned PDFs require separate OCR.

## Run
Python 3.10+. Install pypdf for PDF support.
```bash
pip install pypdf
python documind_v2.py document.pdf --find Python --output report.json
python -m unittest discover -v
```

## Modules
document_reader.py reads files; document_analysis.py computes statistics;
document_search.py searches lines; document_report.py exports JSON;
documind_v2.py provides the CLI; test_documind_v2.py checks logic.
Original code remains available.
