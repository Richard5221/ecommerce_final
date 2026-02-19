"""
Pruebas para video_download.py
"""
import pytest
from multitool.video_download import DescargadorYouTube

def test_descargador_youtube():
    # Prueba de inicialización (sin descargar)
    url = "https://www.youtube.com/watch?v=dQw4w9WgXcQ"
    destino = "."
    descargador = DescargadorYouTube(url, destino)
    assert descargador.url == url
    assert descargador.destino == destino
    assert descargador.formato == "mp4"
    # No se ejecuta la descarga real en test automático
