"""
Pruebas para pdf_tools.py
"""
import os
import pytest
from multitool import pdf_tools

def test_pdf_a_word(tmp_path):
    # Crear PDF de prueba
    ruta_pdf = tmp_path / "test.pdf"
    ruta_docx = tmp_path / "test.docx"
    # Generar PDF vacío
    with open(ruta_pdf, "wb") as f:
        f.write(b"%PDF-1.4\n%\xe2\xe3\xcf\xd3\n1 0 obj\n<<>>\nendobj\ntrailer\n<<>>\n%%EOF")
    # Convertir PDF a Word
    pdf_tools.pdf_a_word(str(ruta_pdf), str(ruta_docx))
    assert os.path.exists(ruta_docx)

def test_word_a_pdf(tmp_path):
    # Crear DOCX de prueba
    ruta_docx = tmp_path / "test.docx"
    ruta_pdf = tmp_path / "test2.pdf"
    from docx import Document
    doc = Document()
    doc.add_paragraph("Prueba")
    doc.save(ruta_docx)
    # Convertir Word a PDF
    resultado = pdf_tools.word_a_pdf(str(ruta_docx), str(ruta_pdf))
    assert os.path.exists(resultado)
