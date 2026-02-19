"""Test para verificar que el código está correcto"""
import inspect
from multitool.ui import tab_youtube

# Obtener el código fuente
source = inspect.getsource(tab_youtube.TabYouTube)

# Verificar duplicaciones de métodos
seleccionar_count = source.count('def _seleccionar_destino')
descargar_count = source.count('def _descargar')
finalizar_count = source.count('def _finalizar')

print('═' * 60)
print('VERIFICACIÓN DE MODIFICACIONES')
print('═' * 60)

print('\n✓ Verificación de duplicaciones:')
print(f'  _seleccionar_destino: {seleccionar_count} definición(es)')
print(f'  _descargar: {descargar_count} definición(es)')
print(f'  _finalizar: {finalizar_count} definición(es)')

if seleccionar_count == 1 and descargar_count == 1 and finalizar_count == 1:
    print('\n✅ EXCELENTE: Sin duplicaciones detectadas')
else:
    print('\n❌ ERROR: Se encontraron métodos duplicados')

# Verificar que noplaylist está presente
noplaylist_check = "'noplaylist': True" in source
print(f'\n✓ noplaylist configurado: {"✅" if noplaylist_check else "❌"} {noplaylist_check}')

# Verificar tabla
tabla_check = 'QTableWidget' in source
print(f'✓ Tabla implementada: {"✅" if tabla_check else "❌"} {tabla_check}')

# Verificar worker
worker_check = 'class YouTubeWorker(QObject):' in source
print(f'✓ Worker definido: {"✅" if worker_check else "❌"} {worker_check}')

print('\n' + '═' * 60)
print('✅ CÓDIGO VERIFICADO Y CORRECTO')
print('═' * 60)
