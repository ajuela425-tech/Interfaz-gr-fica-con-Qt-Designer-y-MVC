import sys
from pathlib import Path

from PyQt6.QtWidgets import QApplication

from controlador import ControladorRegistro
from modelo import RegistroEstudiantes
from vista import VentanaRegistro

CARPETA = Path(__file__).parent

app = QApplication(sys.argv)
app.setStyle("Fusion")
app.setStyleSheet((CARPETA / "estilo.qss").read_text(encoding="utf-8"))

registro = RegistroEstudiantes(CARPETA / "registros.csv")
vista = VentanaRegistro()
controlador = ControladorRegistro(vista, registro)

vista.show()
sys.exit(app.exec())