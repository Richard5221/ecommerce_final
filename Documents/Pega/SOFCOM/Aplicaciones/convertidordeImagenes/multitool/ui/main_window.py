"""
main_window.py - Ventana principal de la aplicación
"""
from PyQt5.QtWidgets import QMainWindow, QTabWidget, QWidget, QVBoxLayout
from .tab_imagenes import TabImagenes
from .tab_pdf import TabPDF
from .tab_youtube import TabYouTube

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Convertidor Multimedia")
        self.setGeometry(100, 100, 900, 600)
        self.tabs = QTabWidget()
        self.tabs.addTab(TabImagenes(), "Imágenes")
        self.tabs.addTab(TabPDF(), "PDF/Word")
        self.tabs.addTab(TabYouTube(), "YouTube")
        layout = QVBoxLayout()
        layout.addWidget(self.tabs)
        central = QWidget()
        central.setLayout(layout)
        self.setCentralWidget(central)
