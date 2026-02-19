"""
main.py - Punto de entrada de la aplicación
"""
import sys
import os
from PyQt5.QtWidgets import QApplication
sys.path.insert(0, os.path.abspath(os.path.dirname(__file__)))
from .ui.main_window import MainWindow

def main():
    app = QApplication(sys.argv)
    ventana = MainWindow()
    ventana.show()
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()
