# 🎯 MultiTool - Convertidor Multimedia

Una aplicación de escritorio moderna en Python con PyQt5 para convertir imágenes, PDF/Word y descargar videos de YouTube. Interfaz gráfica intuitiva con tablas de historial y status en tiempo real.

![Estado](https://img.shields.io/badge/Estado-Producción-brightgreen)
![Python](https://img.shields.io/badge/Python-3.14.3-blue)
![License](https://img.shields.io/badge/License-MIT-green)

---

## ✨ Características

### 📥 **Descarga de YouTube**
- Descarga videos en MP4, WebM o audio MP3
- Conversión automática m4a → mp3 para TODOS los archivos
- Tabla de historial de descargas
- Barra de progreso en tiempo real
- `noplaylist` para descargar solo 1 video (no playlists completas)

### 🖼️ **Conversión de Imágenes**
- Soporta PNG, JPEG, WEBP, BMP, TIFF
- Tabla de historial visible
- Conversión rápida y confiable
- Status messages en tiempo real

### 📄 **Conversión PDF ↔ Word**
- PDF → Word (DOCX)
- Word (DOCX) → PDF
- Interfaz clara y organizada
- Historial de conversiones

---

## 🚀 Instalación Rápida

### **Opción 1: Automática (Recomendado)**

```bash
# Clonar
git clone https://github.com/TU_USUARIO/convertidordeImagenes.git
cd convertidordeImagenes

# Crear virtual env
python -m venv venv

# Activar (Windows)
.\venv\Scripts\Activate.ps1

# Instalar
pip install -r requirements.txt

# Ejecutar
python -m multitool.main
```

### **Opción 2: Paso a Paso en Windows PowerShell**

```powershell
# 1. Clonar
git clone https://github.com/TU_USUARIO/convertidordeImagenes.git
cd convertidordeImagenes

# 2. Crear entorno virtual
python -m venv venv
.\venv\Scripts\Activate.ps1

# 3. Instalar dependencias
pip install -r requirements.txt

# 4. Ejecutar
python -m multitool.main
```

### **Opción 3: Paso a Paso en Windows CMD**

```cmd
# 1. Clonar
git clone https://github.com/TU_USUARIO/convertidordeImagenes.git
cd convertidordeImagenes

# 2. Crear entorno virtual
python -m venv venv
venv\Scripts\activate.bat

# 3. Instalar
pip install -r requirements.txt

# 4. Ejecutar
python -m multitool.main
```

---

## 📦 Requisitos

- **Python 3.10+** (Probado con 3.14.3)
- **ffmpeg** - Para conversión m4a → mp3 (opcional pero recomendado)

### Instalar ffmpeg

**Windows (Chocolatey):**
```bash
choco install ffmpeg
```

**Windows (Manual):**
Descargar de: https://github.com/BtbN/FFmpeg-Builds/releases

**Linux:**
```bash
sudo apt-get install ffmpeg
```

**Mac:**
```bash
brew install ffmpeg
```

---

## 💻 Uso

### Ejecutar la Aplicación
```bash
python -m multitool.main
```

### 📥 **Tab YouTube**
1. Pega la URL del video
2. Elige formato: MP4, WebM o MP3
3. Selecciona carpeta de destino
4. Presiona "⬇️ DESCARGAR"
5. Ve el progreso en la tabla

### 🖼️ **Tab Imágenes**
1. Presiona "📂 Cargar imagen"
2. Selecciona el archivo
3. Elige formato de salida
4. Presiona "✨ CONVERTIR"
5. Ve resultado en la tabla

### 📄 **Tab PDF**
1. Presiona "📕➜📗 Convertir PDF a Word" o viceversa
2. Selecciona el archivo
3. Espera a que se complete
4. Ve el resultado en la tabla

---

## 📁 Estructura

```
convertidordeImagenes/
├── multitool/
│   ├── __init__.py
│   ├── main.py
│   ├── image_tools.py
│   ├── pdf_tools.py
│   ├── historial.py
│   └── ui/
│       ├── tab_youtube.py
│       ├── tab_imagenes.py
│       └── tab_pdf.py
├── tests/
├── requirements.txt
├── .gitignore
├── README.md
└── CHANGELOG.md
```

---

## 📊 Interfaz Gráfica

Cada tab incluye:
- ✅ Emojis descriptivos
- ✅ Tabla de historial
- ✅ Status en tiempo real
- ✅ Validación de entrada

---

## 🧪 Testing

```bash
# Ejecutar tests
pytest tests/

# Con covertura
pytest --cov=multitool tests/
```

---

## 📝 Dependencias

Ver `requirements.txt` para lista completa.

Principales:
- PyQt5 >= 5.15
- Pillow >= 10.0
- pdf2docx >= 0.5
- docx2pdf >= 0.1
- yt-dlp >= 15.0

---

## 📝 Licencia

MIT License - Ver LICENSE para detalles

---

## 📚 Documentación Adicional

- [CHANGELOG.md](CHANGELOG.md) - Histórico de cambios
```

## Estructura del proyecto
- `multitool/` - Código fuente principal
- `multitool/ui/` - Interfaces gráficas
- `tests/` - Pruebas automáticas
- `docs/` - Documentación adicional

## Licencia
MIT
