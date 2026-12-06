# DocuMind V2.0

Ismatullayev Kamronbek uchun sun’iy intellekt yordamida tayyorlangan o‘quv loyihasi.

## Loyiha haqida

TXT, Markdown va PDF hujjatlaridan so‘zlar, kalit so‘zlar va izlangan satrlarni topish.

## Ishga tushirish

Python 3.10+.

```bash
pip install pypdf
python documind_v2.py document.pdf --find Python --output report.json
```

## Foydalanish
Skanerlangan PDF hujjatlar uchun alohida OCR kerak.

## Fayllar tuzilishi
document_reader.py — o‘qish; document_analysis.py — tahlil; document_search.py — qidiruv; document_report.py — hisobot; documind_v2.py — terminal dasturi.

## Sinov
```bash
python -m unittest discover -v
```

Avvalgi versiya fayllari saqlangan.
