"""
tab_imagenes.py - Pestaña para conversión de imágenes
MEJORADO: Tabla de historial, emojis, mejor UI
"""
from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton, 
                             QFileDialog, QComboBox, QMessageBox, QTableWidget, 
                             QTableWidgetItem, QHeaderView)
from PyQt5.QtCore import Qt
import os
from multitool import image_tools

class TabImagenes(QWidget):
    def __init__(self):
        super().__init__()
        layout = QVBoxLayout()
        layout.setSpacing(15)
        layout.setContentsMargins(20, 20, 20, 20)
        
        # Título
        titulo = QLabel("🖼️ Convertir Imágenes")
        titulo.setStyleSheet("font-size: 18px; font-weight: bold;")
        layout.addWidget(titulo)
        
        # Sección de selección
        layout.addWidget(QLabel("Imagen seleccionada:"))
        
        cargar_layout = QHBoxLayout()
        btn_cargar = QPushButton("📂 Cargar imagen")
        btn_cargar.setStyleSheet("padding: 8px 16px; font-size: 13px;")
        btn_cargar.clicked.connect(self._cargar_imagen)
        cargar_layout.addWidget(btn_cargar)
        
        self.label_archivo = QLabel("Ninguna seleccionada")
        self.label_archivo.setStyleSheet("color: #666; padding: 8px;")
        cargar_layout.addWidget(self.label_archivo)
        layout.addLayout(cargar_layout)
        
        # Sección de conversión
        layout.addWidget(QLabel("Convertir a:"))
        
        formato_layout = QHBoxLayout()
        self.combo = QComboBox()
        self.combo.addItems(["PNG", "JPEG", "WEBP", "BMP", "TIFF"])
        formato_layout.addWidget(self.combo)
        
        btn_convertir = QPushButton("✨ CONVERTIR")
        btn_convertir.setStyleSheet("padding: 8px 16px; font-size: 13px; font-weight: bold;")
        btn_convertir.clicked.connect(self._convertir)
        formato_layout.addWidget(btn_convertir)
        layout.addLayout(formato_layout)
        
        # Status
        self.label_status = QLabel("Listo")
        self.label_status.setStyleSheet("color: #0066cc; font-size: 12px;")
        layout.addWidget(self.label_status)
        
        # Tabla de conversiones
        layout.addWidget(QLabel("📋 Historial de conversiones:"))
        self.tabla = QTableWidget()
        self.tabla.setColumnCount(4)
        self.tabla.setHorizontalHeaderLabels(["Archivo Original", "Formato", "Estado", "Archivo Salida"])
        self.tabla.horizontalHeader().setSectionResizeMode(0, QHeaderView.Stretch)
        self.tabla.horizontalHeader().setSectionResizeMode(3, QHeaderView.Stretch)
        self.tabla.setMaximumHeight(200)
        layout.addWidget(self.tabla)
        
        layout.addStretch()
        self.setLayout(layout)
        self.ruta_imagen = None

    def _cargar_imagen(self):
        """Cargar imagen (SIN duplicación)"""
        ruta, _ = QFileDialog.getOpenFileName(
            self, "Seleccionar imagen", "", 
            "Imágenes (*.png *.jpg *.jpeg *.webp *.bmp *.tiff)"
        )
        if ruta:
            self.ruta_imagen = ruta
            self.label_archivo.setText(f"✓ {os.path.basename(ruta)}")
            self.label_status.setText("Listo para convertir")
        else:
            self.label_archivo.setText("Ninguna seleccionada")

    def _convertir(self):
        """Convertir imagen - MÁS REPORTE """
        if not self.ruta_imagen:
            QMessageBox.warning(self, "Error", "Primero selecciona una imagen")
            return
        
        formato = self.combo.currentText()
        base, ext = os.path.splitext(self.ruta_imagen)
        salida = base + "_convertida." + formato.lower()
        
        # Agregar fila a tabla
        row = self.tabla.rowCount()
        self.tabla.insertRow(row)
        self.tabla.setItem(row, 0, QTableWidgetItem(os.path.basename(self.ruta_imagen)))
        self.tabla.setItem(row, 1, QTableWidgetItem(formato))
        self.tabla.setItem(row, 2, QTableWidgetItem("⏳ Convirtiendo..."))
        self.tabla.setItem(row, 3, QTableWidgetItem(""))
        
        self.label_status.setText("Convirtiendo...")
        
        try:
            # Lógica original SIN CAMBIOS
            image_tools.convertir_formato(self.ruta_imagen, salida, formato)
            
            # Éxito
            self.tabla.setItem(row, 2, QTableWidgetItem("✅ Completado"))
            self.tabla.setItem(row, 3, QTableWidgetItem(os.path.basename(salida)))
            self.label_status.setText(f"✅ Convertido a {formato}")
            
            QMessageBox.information(self, "Éxito", f"Imagen guardada en:\n{salida}")
        except Exception as e:
            # Error
            self.tabla.setItem(row, 2, QTableWidgetItem("❌ Error"))
            self.label_status.setText("❌ Error en conversión")
            QMessageBox.critical(self, "Error", str(e))
