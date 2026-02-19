"""
Pruebas para historial.py
"""
import os
import pytest
from multitool.historial import Historial

def test_historial(tmp_path):
    archivo = tmp_path / "historial_test.json"
    h = Historial(str(archivo))
    h.agregar("prueba", "test", "ok")
    datos = h.obtener()
    assert len(datos) == 1
    assert datos[0]["tipo"] == "prueba"
    assert datos[0]["descripcion"] == "test"
    assert datos[0]["estado"] == "ok"
    assert os.path.exists(archivo)
