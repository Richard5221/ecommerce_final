"""
pdf_tools.py - Funciones para conversión entre PDF y Word
"""
from pdf2docx import Converter
from docx2pdf import convert as docx2pdf_convert
import os

def pdf_a_word(ruta_pdf, ruta_docx):
    """
    Convierte un archivo PDF a Word (.docx)
    :param ruta_pdf: Ruta del PDF de entrada
    :param ruta_docx: Ruta del archivo Word de salida
    """
    cv = Converter(ruta_pdf)
    cv.convert(ruta_docx, start=0, end=None)
    cv.close()

def word_a_pdf(ruta_docx, ruta_pdf=None):
    """
    Convierte un archivo Word (.docx) a PDF
    :param ruta_docx: Ruta del archivo Word de entrada
    :param ruta_pdf: Ruta del PDF de salida (opcional)
    :return: Ruta del PDF generado
    """
    if not ruta_pdf:
        base, _ = os.path.splitext(ruta_docx)
        ruta_pdf = base + ".pdf"
    docx2pdf_convert(ruta_docx, ruta_pdf)
    return ruta_pdf
