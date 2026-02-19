"""
tab_youtube.py - Pestaña para descarga de videos de YouTube
VERSIÓN LIMPIA Y CORREGIDA:
- Eliminadas duplicaciones de métodos
- Agregado 'noplaylist': True para descargar UN SOLO video
- Mejorada conversión m4a → mp3
- Tabla visible de descargas
"""
from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton, 
                             QLineEdit, QFileDialog, QProgressBar, QMessageBox, 
                             QComboBox, QTableWidget, QTableWidgetItem, QHeaderView)
from PyQt5.QtCore import Qt, pyqtSignal, QThread, QObject, QTimer
import yt_dlp
import subprocess
import os
import re


class TabYouTube(QWidget):
    class YouTubeWorker(QObject):
        """Worker para descargas en thread separado"""
        progreso = pyqtSignal(int)
        resultado = pyqtSignal(str)
        finished = pyqtSignal()

        def __init__(self, url, destino, formato):
            super().__init__()
            self.url = url
            self.destino = destino
            self.formato = formato

        def run(self):
            """Descarga UN ÚNICO video (nunca playlists)"""
            try:
                # Verificar carpeta
                if not os.path.isdir(self.destino):
                    self.resultado.emit(f"❌ Carpeta inválida: {self.destino}")
                    return
                
                # Archivos antes de descargar
                archivos_antes = set(os.listdir(self.destino))
                
                # Opciones de yt-dlp
                ydl_opts = {
                    'format': self._get_format(),
                    'outtmpl': os.path.join(self.destino, '%(title)s.%(ext)s'),
                    'quiet': False,
                    'no_warnings': True,
                    'progress_hooks': [self._progress_hook],
                    'noplaylist': True,  # ⚠️ CRÍTICO: Solo descarga UN video, NO playlists
                }
                
                # Descargar
                with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                    ydl.extract_info(self.url, download=True)
                
                # Archivos después de descargar
                archivos_despues = set(os.listdir(self.destino))
                archivos_nuevos = list(archivos_despues - archivos_antes)
                
                if not archivos_nuevos:
                    self.resultado.emit("❌ No se descargó ningún archivo")
                    return
                
                # Si es mp3, convertir m4a a mp3
                if self.formato == "audio mp3":
                    m4a_files = [f for f in archivos_nuevos if f.endswith('.m4a')]
                    
                    if m4a_files:
                        mp3_convertidos = []
                        for m4a in m4a_files:
                            ruta_m4a = os.path.join(self.destino, m4a)
                            mp3 = self._convertir_m4a_a_mp3(ruta_m4a)
                            if os.path.exists(mp3):
                                mp3_convertidos.append(os.path.basename(mp3))
                        
                        if mp3_convertidos:
                            self.resultado.emit(f"✅ Convertido a MP3: {', '.join(mp3_convertidos)}")
                        else:
                            self.resultado.emit(f"⚠️ Error en conversión de {len(m4a_files)} archivo(s)")
                    else:
                        self.resultado.emit(f"✅ Descargado: {', '.join(archivos_nuevos)}")
                else:
                    self.resultado.emit(f"✅ Descargado: {', '.join(archivos_nuevos)}")
                    
            except Exception as e:
                self.resultado.emit(f"❌ Error: {str(e)}")
            finally:
                self.finished.emit()

        def _convertir_m4a_a_mp3(self, archivo_m4a):
            """Convierte m4a → mp3 con ffmpeg"""
            if not os.path.exists(archivo_m4a):
                return archivo_m4a
            
            base, _ = os.path.splitext(archivo_m4a)
            archivo_mp3 = base + ".mp3"
            
            try:
                # Buscar ffmpeg
                ffmpeg_exe = r'C:\ffmpeg\ffmpeg-5.1.2-essentials_build\bin\ffmpeg.exe'
                if not os.path.exists(ffmpeg_exe):
                    ffmpeg_exe = 'ffmpeg'  # Intentar desde PATH
                
                # Comando ffmpeg
                cmd = [
                    ffmpeg_exe,
                    '-i', archivo_m4a,
                    '-q:a', '0',
                    '-map', 'a',
                    archivo_mp3,
                    '-y'
                ]
                
                # Ejecutar con timeout
                result = subprocess.run(cmd, capture_output=True, text=True, timeout=600)
                
                # Verificar éxito
                if result.returncode == 0 and os.path.exists(archivo_mp3):
                    try:
                        os.remove(archivo_m4a)
                    except:
                        pass
                    return archivo_mp3
                else:
                    return archivo_m4a
                    
            except Exception:
                return archivo_m4a

        def _get_format(self):
            """Obtener formato según selección"""
            if self.formato == "audio mp3":
                return 'bestaudio[ext=m4a]/bestaudio'
            elif self.formato == "webm":
                return 'best[ext=webm]/best'
            else:  # mp4
                return 'best[ext=mp4]/best'

        def _progress_hook(self, d):
            """Actualizar barra de progreso"""
            if d['status'] == 'downloading':
                try:
                    percent_str = d.get('_percent_str', '0%').strip()
                    clean = re.sub(r'\x1b\[[0-9;]*m', '', percent_str)
                    porcentaje = int(float(clean.replace('%', '').strip()))
                    self.progreso.emit(min(porcentaje, 100))
                except:
                    pass

    # Signals
    descarga_completada = pyqtSignal(str)
    progreso_actualizado = pyqtSignal(int)
    descarga_iniciada = pyqtSignal(str)

    def __init__(self):
        super().__init__()
        self.destino = os.path.expanduser("~/Downloads")
        self.thread = None
        self.worker = None
        self._crear_ui()
        
    def _crear_ui(self):
        """Crear interfaz"""
        layout = QVBoxLayout()
        layout.setSpacing(15)
        layout.setContentsMargins(20, 20, 20, 20)
        
        # Título
        titulo = QLabel("📥 Descargar de YouTube")
        titulo.setStyleSheet("font-size: 18px; font-weight: bold;")
        layout.addWidget(titulo)
        
        # URL
        layout.addWidget(QLabel("URL del video:"))
        self.input_url = QLineEdit()
        self.input_url.setPlaceholderText("Pega aquí: https://www.youtube.com/watch?v=...")
        layout.addWidget(self.input_url)
        
        # Formato
        layout.addWidget(QLabel("Formato:"))
        self.combo_formato = QComboBox()
        self.combo_formato.addItems(["mp4 (video)", "webm (video)", "audio mp3"])
        layout.addWidget(self.combo_formato)
        
        # Carpeta
        destino_layout = QHBoxLayout()
        self.btn_destino = QPushButton(f"📁 Destino: {self.destino}")
        self.btn_destino.clicked.connect(self._seleccionar_destino)
        destino_layout.addWidget(self.btn_destino)
        layout.addLayout(destino_layout)
        
        # Progreso
        self.progress = QProgressBar()
        self.progress.setVisible(False)
        layout.addWidget(self.progress)
        
        # Botón
        self.btn_descargar = QPushButton("⬇️ DESCARGAR")
        self.btn_descargar.setStyleSheet("padding: 10px; font-size: 14px; font-weight: bold;")
        self.btn_descargar.clicked.connect(self._descargar)
        layout.addWidget(self.btn_descargar)
        
        # Tabla
        layout.addWidget(QLabel("📋 Historial:"))
        self.tabla = QTableWidget()
        self.tabla.setColumnCount(3)
        self.tabla.setHorizontalHeaderLabels(["Archivo", "Estado", "Formato"])
        self.tabla.horizontalHeader().setSectionResizeMode(0, QHeaderView.Stretch)
        self.tabla.setMaximumHeight(150)
        layout.addWidget(self.tabla)
        
        # Status
        self.label_status = QLabel("Listo")
        layout.addWidget(self.label_status)
        
        layout.addStretch()
        self.setLayout(layout)
        
        # Conectar
        self.descarga_completada.connect(self._mostrar_resultado)
        self.progreso_actualizado.connect(self._actualizar_progreso)
        self.descarga_iniciada.connect(self._agregar_fila_tabla)

    def _agregar_fila_tabla(self, nombre):
        """Agregar fila a tabla"""
        row = self.tabla.rowCount()
        self.tabla.insertRow(row)
        self.tabla.setItem(row, 0, QTableWidgetItem(nombre[:50]))
        self.tabla.setItem(row, 1, QTableWidgetItem("⏳ Descargando..."))
        self.tabla.setItem(row, 2, QTableWidgetItem(self.combo_formato.currentText()))

    def _actualizar_progreso(self, valor):
        """Actualizar progreso"""
        self.progress.setValue(valor)

    def _seleccionar_destino(self):
        """Seleccionar carpeta"""
        carpeta = QFileDialog.getExistingDirectory(self, "Seleccionar carpeta")
        if carpeta:
            self.destino = carpeta
            self.btn_destino.setText(f"📁 Destino: {carpeta[:50]}")

    def _descargar(self):
        """Descargar (UN SOLO VIDEO)"""
        url = self.input_url.text().strip()
        
        if not url:
            QMessageBox.warning(self, "Error", "Ingresa una URL")
            return
        
        if not any(x in url for x in ['youtube.com', 'youtu.be']):
            QMessageBox.warning(self, "Error", "URL de YouTube inválida")
            return
        
        if not os.path.isdir(self.destino):
            QMessageBox.warning(self, "Error", "Carpeta inválida")
            return
        
        # Iniciar
        self.label_status.setText("Descargando...")
        self.progress.setVisible(True)
        self.progress.setValue(0)
        self.btn_descargar.setEnabled(False)
        self.input_url.setEnabled(False)
        
        self.descarga_iniciada.emit(url[:50])
        
        # Thread
        self.thread = QThread()
        self.worker = self.YouTubeWorker(url, self.destino, self.combo_formato.currentText())
        self.worker.moveToThread(self.thread)
        
        self.worker.progreso.connect(self.progreso_actualizado.emit)
        self.worker.resultado.connect(self.descarga_completada.emit)
        self.worker.finished.connect(self._finalizar)
        
        self.thread.started.connect(self.worker.run)
        self.thread.start()

    def _mostrar_resultado(self, mensaje):
        """Mostrar resultado"""
        if mensaje.startswith("✅"):
            self.label_status.setText(mensaje)
            if self.tabla.rowCount() > 0:
                self.tabla.setItem(self.tabla.rowCount() - 1, 1, QTableWidgetItem("✅ Completado"))
        else:
            self.label_status.setText(mensaje)
            if self.tabla.rowCount() > 0:
                self.tabla.setItem(self.tabla.rowCount() - 1, 1, QTableWidgetItem("❌ Error"))

    def _finalizar(self):
        """Finalizar descarga"""
        if self.thread:
            self.thread.quit()
            self.thread.wait()
        
        self.btn_descargar.setEnabled(True)
        self.input_url.setEnabled(True)
        self.input_url.clear()
        self.progress.setVisible(False)
