import sys

from PySide6.QtWidgets import QApplication, QMessageBox

from controlador_cine import ControladorCine
from modelo_cine import Cine
from vista_cine import VistaCine


def main():
    aplicacion = QApplication(sys.argv)
    modelo = Cine()
    try:
        modelo.cargar()
    except (OSError, ValueError) as error:
        QMessageBox.critical(
            None,
            "Error al cargar los datos",
            f"No se pudieron cargar los datos: {error}",
        )
        return 1

    try:
        vista = VistaCine()
    except (OSError, RuntimeError) as error:
        QMessageBox.critical(
            None, "Error al cargar la interfaz", f"No se pudo abrir cine.ui: {error}"
        )
        return 1

    _controlador = ControladorCine(modelo, vista)
    vista.mostrar()
    codigo_salida = aplicacion.exec()

    try:
        modelo.guardar()
    except OSError as error:
        QMessageBox.critical(
            None, "Error al guardar", f"No se pudieron guardar los datos: {error}"
        )
        return 1

    return codigo_salida


if __name__ == "__main__":
    sys.exit(main())
