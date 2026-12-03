from pathlib import Path

from PyQt6.QtCore import QRegularExpression, Qt
from PyQt6.QtGui import (
    QIcon,
    QKeySequence,
    QPixmap,
    QRegularExpressionValidator,
    QShortcut,
)
from PyQt6.QtWidgets import (
    QAbstractItemView,
    QHeaderView,
    QMainWindow,
    QMessageBox,
    QTableWidgetItem,
)
from PyQt6.uic import loadUi

from modelo import ESTADOS_CIVILES

CARPETA = Path(__file__).parent


class VentanaRegistro(QMainWindow):
    def __init__(self):
        super().__init__()
        loadUi(str(CARPETA / "ventana_registro.ui"), self)

        ruta_logo = CARPETA / "logo.png"
        logo = QPixmap(str(ruta_logo))
        self.label_5.setPixmap(
            logo.scaledToHeight(
                56, Qt.TransformationMode.SmoothTransformation
            )
        )
        self.setWindowIcon(QIcon(str(ruta_logo)))

        self.txt_nombre.setPlaceholderText("Ej.: Maria Jose")
        self.txt_apellido.setPlaceholderText("Ej.: Perez Ordonez")
        self.txt_cedula.setPlaceholderText("10 digitos")
        self.txt_cedula.setValidator(
            QRegularExpressionValidator(QRegularExpression(r"\d{0,10}"))
        )
        self.txt_celular.setPlaceholderText("Ej.: 0991234567")
        self.txt_celular.setValidator(
            QRegularExpressionValidator(QRegularExpression(r"\d{0,10}"))
        )
        self.txt_direccion.setPlaceholderText(
            "Ej.: Av. Huayna Capac y Calle Larga, Cuenca"
        )
        self.cmb_estado_civil.addItem("Seleccione...")
        self.cmb_estado_civil.addItems(ESTADOS_CIVILES)
        self.pushButton_2.setDefault(True)
        self.pushButton_2.setToolTip("Guardar los datos (Enter)")
        self.pushButton.setToolTip("Borrar el formulario")
        self.btn_eliminar.setToolTip(
            "Eliminar la fila seleccionada (tecla Supr)"
        )
        self.btn_eliminar.setEnabled(False)

        for boton in (self.pushButton_2, self.pushButton, self.btn_eliminar):
            boton.setCursor(Qt.CursorShape.PointingHandCursor)

        self.tabla.horizontalHeader().setSectionResizeMode(
            QHeaderView.ResizeMode.ResizeToContents
        )
        self.tabla.horizontalHeader().setSectionResizeMode(
            4, QHeaderView.ResizeMode.Stretch
        )
        self.tabla.verticalHeader().setVisible(False)
        self.tabla.setAlternatingRowColors(True)
        self.tabla.setEditTriggers(
            QAbstractItemView.EditTrigger.NoEditTriggers
        )
        self.tabla.setSelectionBehavior(
            QAbstractItemView.SelectionBehavior.SelectRows
        )
        self.tabla.setSelectionMode(
            QAbstractItemView.SelectionMode.SingleSelection
        )
        self.tabla.itemSelectionChanged.connect(
            lambda: self.btn_eliminar.setEnabled(
                bool(self.tabla.selectedItems())
            )
        )
        self.atajo_suprimir = QShortcut(
            QKeySequence.StandardKey.Delete, self.tabla
        )

        self.setMinimumSize(700, 820)
        self.cajas = {
            "nombre": self.txt_nombre,
            "apellido": self.txt_apellido,
            "cedula": self.txt_cedula,
            "celular": self.txt_celular,
            "direccion": self.txt_direccion,
            "estado_civil": self.cmb_estado_civil,
            "genero": self.grupo_genero,
            "terminos": self.chk_terminos,
        }

    def datos_formulario(self):
        genero = ""
        if self.rb_masculino.isChecked():
            genero = "Masculino"
        elif self.rb_femenino.isChecked():
            genero = "Femenino"

        estado = (
            self.cmb_estado_civil.currentText()
            if self.cmb_estado_civil.currentIndex() > 0
            else ""
        )
        return {
            "nombre": self.txt_nombre.text(),
            "apellido": self.txt_apellido.text(),
            "cedula": self.txt_cedula.text(),
            "celular": self.txt_celular.text(),
            "direccion": self.txt_direccion.text(),
            "estado_civil": estado,
            "genero": genero,
            "acepta_terminos": self.chk_terminos.isChecked(),
        }

    def fila_seleccionada(self):
        return self.tabla.currentRow() if self.tabla.selectedItems() else -1

    def mostrar_estudiantes(self, estudiantes):
        self.tabla.setRowCount(0)
        for estudiante in estudiantes:
            fila = self.tabla.rowCount()
            self.tabla.insertRow(fila)
            for columna, valor in enumerate(estudiante.como_lista()):
                self.tabla.setItem(
                    fila, columna, QTableWidgetItem(valor)
                )
        self.tabla.scrollToBottom()

    def marcar_errores(self, campos):
        for nombre, caja in self.cajas.items():
            caja.setProperty("error", nombre in campos)
            caja.style().unpolish(caja)
            caja.style().polish(caja)

    def mostrar_estado(self, mensaje, total):
        self.statusbar.showMessage(f"{mensaje} | Total: {total} registros")

    def mostrar_aviso(self, titulo, mensaje):
        QMessageBox.warning(self, titulo, mensaje)

    def mostrar_mensaje(self, titulo, mensaje):
        QMessageBox.information(self, titulo, mensaje)

    def confirmar(self, mensaje):
        respuesta = QMessageBox.question(
            self,
            "Confirmar eliminacion",
            mensaje,
            QMessageBox.StandardButton.Yes
            | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No,
        )
        return respuesta == QMessageBox.StandardButton.Yes

    def limpiar(self):
        for caja in (
            self.txt_nombre,
            self.txt_apellido,
            self.txt_cedula,
            self.txt_celular,
            self.txt_direccion,
        ):
            caja.clear()

        self.cmb_estado_civil.setCurrentIndex(0)
        for boton in (self.rb_masculino, self.rb_femenino):
            boton.setAutoExclusive(False)
            boton.setChecked(False)
            boton.setAutoExclusive(True)
        self.chk_terminos.setChecked(False)
        self.marcar_errores([])
        self.txt_nombre.setFocus()