# Historial de Cambios

## 18-02-2026 - Versión 1.0.0 (COMPLETADA)

### ✅ Estructura del Proyecto
- Iniciada estructura modular con Python 3.14.3
- Creadas carpetas: `multitool/`, `tests/`, `docs/`, `.github/`
- Configurado entorno virtual con `venv`

### ✅ Módulos Implementados
- **image_tools.py**: Conversión de formatos de imagen con Pillow
- **pdf_tools.py**: Conversión PDF ↔ Word con pdf2docx y docx2pdf
- **historial.py**: Persistencia JSON de operaciones realizadas
- **video_download.py**: Descarga de YouTube (módulo heredado)

### ✅ Interfaz Gráfica (PyQt5)
- **main_window.py**: Ventana principal con 3 pestañas
- **tab_imagenes.py**: Conversión de imágenes entre formatos
- **tab_pdf.py**: Conversión bidireccional PDF/Word
- **tab_youtube.py**: Descarga de YouTube con progreso y opciones de formato

### ✅ Caracteristicas de YouTube
- Integración con `yt-dlp` para descarga confiable
- Soporte de formatos: MP4, WebM, Audio MP3
- Barra de progreso en tiempo real
- Selección de carpeta de destino
- Conversión automática m4a → mp3 (usando ffmpeg si disponible)
- Manejo robusto de errores con mensajes en UI

### ✅ Testing & Validación
- Pruebas unitarias con pytest para módulos principales
- Pruebas de conversión de imágenes exitosas
- Pruebas de historial JSON
- Manejo de dependencias: rembg eliminado por incompatibilidad

### ✅ Dependencias Instaladas
- PyQt5 (>=5.15) - GUI moderna
- Pillow (>=10.0) - Procesamiento de imágenes
- yt-dlp (>=15.0) - Descarga de YouTube (reemplazó pytube)
- pdf2docx (>=0.5) - Conversión PDF → Word
- docx2pdf (>=0.1) - Conversión Word → PDF
- pytest (>=7.0) - Framework de testing
- flake8, mypy - Linting y type checking

### ✅ Mejoras de UI
- Layouts centrados con Qt.AlignCenter
- Espaciado y márgenes ajustados para mejor visualización
- Botones y campos con estilos personalizados
- Mostración de solo nombre de archivo (no ruta completa)
- Mensajes de error y éxito con QMessageBox

### ✅ Threading & Concurrencia
- Implementado QThread para descarga de YouTube
- Uso de pyqtSignal para comunicación entre hilos
- Prevención de congelamiento de UI durante operaciones largas
- Sincronización correcta de threads con `finished.emit()`

### ❌ Problemas Resolvidos
- HTTP 400 Bad Request en pytube → Resuelto con yt-dlp
- Errores de threading en moviepy → Manejados gracefully
- Codificación ANSI en progreso → Limpieza con regex
- Import global problemático de moviepy → Movido a nivel function

### 📝 Documentación
- README.md actualizado con instrucciones completas
- docs/estructura.md con descripción de carpetas
- copilot-instructions.md con checklist del proyecto
- CHANGELOG.md (este archivo) con historial detallado
