"""
image_tools.py - Funciones para conversión y edición de imágenes
"""

from PIL import Image
import os

def convertir_formato(ruta_entrada, ruta_salida, formato_destino):
    """
    Convierte una imagen a otro formato.
    :param ruta_entrada: Ruta de la imagen original
    :param ruta_salida: Ruta donde se guardará la imagen convertida
    :param formato_destino: Formato de salida ("PNG", "JPEG", "WEBP", etc.)
    """
    with Image.open(ruta_entrada) as img:
        img.save(ruta_salida, formato_destino.upper())


    # Función eliminada: quitar fondo requiere onnxruntime/rembg
    # Si se desea implementar en el futuro, revisar dependencias y compatibilidad
