"""
Pruebas para image_tools.py
"""
import os
import pytest
from multitool import image_tools

def test_convertir_formato(tmp_path):
    # Crear imagen de prueba
    ruta_png = tmp_path / "test.png"
    ruta_jpg = tmp_path / "test.jpg"
    from PIL import Image
    img = Image.new("RGB", (100, 100), color="red")
    img.save(ruta_png)
    # Convertir a JPG
    image_tools.convertir_formato(str(ruta_png), str(ruta_jpg), "JPEG")
    assert os.path.exists(ruta_jpg)


def test_eliminar_fondo(tmp_path):
    # Crear imagen de prueba (fondo blanco)
    ruta_in = tmp_path / "test_bg.png"
    ruta_out = tmp_path / "test_bg_sin_fondo.png"
    from PIL import Image
    img = Image.new("RGB", (100, 100), color="white")
    img.save(ruta_in)
    # Quitar fondo
    resultado = image_tools.eliminar_fondo(str(ruta_in), str(ruta_out))
    assert os.path.exists(resultado)
