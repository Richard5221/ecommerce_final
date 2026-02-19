"""Test de funcionalidad del tab_youtube"""
from PyQt5.QtWidgets import QApplication
from multitool.ui.tab_youtube import TabYouTube
import sys

print("Iniciando pruebas funcionales...")

# Crear aplicación
app = QApplication.instance() or QApplication(sys.argv)

# Crear tab
try:
    tab = TabYouTube()
    print("✅ TabYouTube instanciado correctamente")
except Exception as e:
    print(f"❌ Error al instanciar: {e}")
    sys.exit(1)

# Verificar elementos de UI
try:
    assert hasattr(tab, 'input_url'), "Falta input_url"
    assert hasattr(tab, 'combo_formato'), "Falta combo_formato"
    assert hasattr(tab, 'btn_destino'), "Falta btn_destino"
    assert hasattr(tab, 'btn_descargar'), "Falta btn_descargar"
    assert hasattr(tab, 'tabla'), "Falta tabla"
    assert hasattr(tab, 'progress'), "Falta progress"
    print("✅ Todos los elementos de UI presentes")
except AssertionError as e:
    print(f"❌ {e}")
    sys.exit(1)

# Verificar signals
try:
    assert hasattr(tab, 'descarga_completada'), "Falta signal descarga_completada"
    assert hasattr(tab, 'progreso_actualizado'), "Falta signal progreso_actualizado"
    print("✅ Todos los signals presentes")
except AssertionError as e:
    print(f"❌ {e}")
    sys.exit(1)

# Verificar métodos
try:
    methods = ['_seleccionar_destino', '_descargar', '_finalizar', '_mostrar_resultado']
    for method in methods:
        assert hasattr(tab, method), f"Falta método {method}"
    print("✅ Todos los métodos presentes")
except AssertionError as e:
    print(f"❌ {e}")
    sys.exit(1)

# Verificar que Worker existe
try:
    worker_class = tab.YouTubeWorker
    print("✅ YouTubeWorker existe")
except Exception as e:
    print(f"❌ Error con YouTubeWorker: {e}")
    sys.exit(1)

print("\n" + "="*60)
print("✅ TODAS LAS PRUEBAS PASARON CORRECTAMENTE")
print("="*60)
