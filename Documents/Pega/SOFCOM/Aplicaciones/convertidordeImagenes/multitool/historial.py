"""
historial.py - Manejo de historial de descargas y conversiones
"""
import json
import os
from datetime import datetime

ARCHIVO_HISTORIAL = "historial.json"

class Historial:
    def __init__(self, archivo=ARCHIVO_HISTORIAL):
        self.archivo = archivo
        self._cargar()

    def _cargar(self):
        if os.path.exists(self.archivo):
            with open(self.archivo, "r", encoding="utf-8") as f:
                self.datos = json.load(f)
        else:
            self.datos = []

    def agregar(self, tipo, descripcion, estado="completado"):
        entrada = {
            "fecha": datetime.now().isoformat(),
            "tipo": tipo,
            "descripcion": descripcion,
            "estado": estado
        }
        self.datos.append(entrada)
        self._guardar()

    def _guardar(self):
        with open(self.archivo, "w", encoding="utf-8") as f:
            json.dump(self.datos, f, ensure_ascii=False, indent=2)

    def obtener(self):
        return self.datos
