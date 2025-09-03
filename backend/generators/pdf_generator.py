import os
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

def _simple_pdf_from_text(text: str, out_path: str):
    c = canvas.Canvas(out_path, pagesize=A4)
    width, height = A4
    x = 50
    y = height - 50
    for line in text.splitlines():
        if y < 60:
            c.showPage()
            y = height - 50
        c.drawString(x, y, line[:110])
        y -= 14
    c.save()

def build_pdf_from_docx_or_text(docx_path: str, fallback_text: str, out_path: str):
    try:
        # Try converting docx -> pdf if MS Word available
        from docx2pdf import convert
        convert(docx_path, out_path)
    except Exception:
        # Fallback: write a simple text-only PDF
        _simple_pdf_from_text(fallback_text, out_path)
