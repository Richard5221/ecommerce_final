"""
tab_pdf.py - Pestaña para conversión PDF ↔ Word
MEJORADO: Tabla de historial, emojis, mejor UI
"""
from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton, 
                             QFileDialog, QMessageBox, QTableWidget, QTableWidgetItem, 
                             QHeaderView, QGroupBox)
from PyQt5.QtCore import Qt
import os
from multitool import pdf_tools

class TabPDF(QWidget):
    def __init__(self):
        super().__init__()
        layout = QVBoxLayout()
        layout.setSpacing(15)
        layout.setContentsMargins(20, 20, 20, 20)
        
        # Título
        titulo = QLabel("📄 Convertir PDF ↔ Word")
        titulo.setStyleSheet("font-size: 18px; font-weight: bold;")
        layout.addWidget(titulo)
        
        # Grupo PDF → Word
        group1 = QGroupBox("📕 PDF → Word")
        group1_layout = QHBoxLayout()
        btn_pdf2word = QPushButton("📕➜📗 Convertir PDF a Word")
        btn_pdf2word.setStyleSheet("padding: 10px; font-weight: bold;")
        btn_pdf2word.clicked.connect(self._pdf_a_word)
        group1_layout.addWidget(btn_pdf2word)
        
        self.label_pdf_status = QLabel("...")
        group1_layout.addWidget(self.label_pdf_status)
        group1.setLayout(group1_layout)
        layout.addWidget(group1)
        
        # Grupo Word → PDF
        group2 = QGroupBox("📗 Word → PDF")
        group2_layout = QHBoxLayout()
        btn_word2pdf = QPushButton("📗➜📕 Convertir Word a PDF")
        btn_word2pdf.setStyleSheet("padding: 10px; font-weight: bold;")
        btn_word2pdf.clicked.connect(self._word_a_pdf)
        group2_layout.addWidget(btn_word2pdf)
        
        self.label_word_status = QLabel("...")
        group2_layout.addWidget(self.label_word_status)
        group2.setLayout(group2_layout)
        layout.addWidget(group2)
        
        # Status general
        self.label_status = QLabel("Listo")
        self.label_status.setStyleSheet("color: #0066cc; font-size: 12px;")
        layout.addWidget(self.label_status)
        
        # Tabla de conversiones
        layout.addWidget(QLabel("📋 Historial de conversiones:"))
        self.tabla = QTableWidget()
        self.tabla.setColumnCount(4)
        self.tabla.setHorizontalHeaderLabels(["Archivo Original", "Conversión", "Estado", "Archivo Destino"])
        self.tabla.horizontalHeader().setSectionResizeMode(0, QHeaderView.Stretch)
        self.tabla.horizontalHeader().setSectionResizeMode(3, QHeaderView.Stretch)
        self.tabla.setMaximumHeight(200)
        layout.addWidget(self.tabla)
        
        layout.addStretch()
        self.setLayout(layout)

    def _agregar_fila_tabla(self, archivo_original, tipo_conversion):
        """Agregar fila a tabla"""
        row = self.tabla.rowCount()
        self.tabla.insertRow(row)
        self.tabla.setItem(row, 0, QTableWidgetItem(os.path.basename(archivo_original)))
        self.tabla.setItem(row, 1, QTableWidgetItem(tipo_conversion))
        self.tabla.setItem(row, 2, QTableWidgetItem("⏳ Convirtiendo..."))
        self.tabla.setItem(row, 3, QTableWidgetItem(""))
        return row

    def _pdf_a_word(self):
        """PDF → Word - Lógica ORIGINAL SIN CAMBIOS"""
        ruta_pdf, _ = QFileDialog.getOpenFileName(self, "Seleccionar PDF", "", "PDF (*.pdf)")
        if not ruta_pdf:
            return
        
        base, _ = os.path.splitext(ruta_pdf)
        ruta_docx = base + ".docx"
        
        # Agregar a tabla
        row = self._agregar_fila_tabla(ruta_pdf, "PDF → Word")
        self.label_status.setText("Convirtiendo PDF a Word...")
        
        try:
            # Lógica original EXACTA
            pdf_tools.pdf_a_word(ruta_pdf, ruta_docx)
            
            # Éxito
            self.tabla.setItem(row, 2, QTableWidgetItem("✅ Completado"))
            self.tabla.setItem(row, 3, QTableWidgetItem(os.path.basename(ruta_docx)))
            self.label_status.setText("✅ PDF convertido a Word")
            self.label_pdf_status.setText("✅ Listo")
            
            QMessageBox.information(self, "Éxito", f"Archivo Word guardado en:\n{ruta_docx}")
        except Exception as e:
            # Error
            self.tabla.setItem(row, 2, QTableWidgetItem("❌ Error"))
            self.label_status.setText("❌ Error en conversión")
            self.label_pdf_status.setText("❌ Error")
            QMessageBox.critical(self, "Error", str(e))

    def _word_a_pdf(self):
        """Word → PDF - Lógica ORIGINAL SIN CAMBIOS"""
        ruta_docx, _ = QFileDialog.getOpenFileName(self, "Seleccionar Word", "", "Word (*.docx)")
        if not ruta_docx:
            return
        
        base, _ = os.path.splitext(ruta_docx)
        ruta_pdf = base + ".pdf"
        
        # Agregar a tabla
        row = self._agregar_fila_tabla(ruta_docx, "Word → PDF")
        self.label_status.setText("Convirtiendo Word a PDF...")
        
        try:
            # Lógica original EXACTA
            pdf_tools.word_a_pdf(ruta_docx, ruta_pdf)
            
            # Éxito
            self.tabla.setItem(row, 2, QTableWidgetItem("✅ Completado"))
            self.tabla.setItem(row, 3, QTableWidgetItem(os.path.basename(ruta_pdf)))
            self.label_status.setText("✅ Word convertido a PDF")
            self.label_word_status.setText("✅ Listo")
            
            QMessageBox.information(self, "Éxito", f"Archivo PDF guardado en:\n{ruta_pdf}")
        except Exception as e:
            # Error
            self.tabla.setItem(row, 2, QTableWidgetItem("❌ Error"))
            self.label_status.setText("❌ Error en conversión")
            self.label_word_status.setText("❌ Error")
            QMessageBox.critical(self, "Error", str(e))
