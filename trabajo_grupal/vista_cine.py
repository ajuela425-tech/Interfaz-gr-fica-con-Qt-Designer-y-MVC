from pathlib import Path
from typing import TypeVar

from PySide6.QtCore import QFile, QIODevice, Qt
from PySide6.QtGui import QPixmap
from PySide6.QtUiTools import QUiLoader
from PySide6.QtWidgets import (
    QAbstractItemView,
    QComboBox,
    QDialog,
    QDialogButtonBox,
    QDoubleSpinBox,
    QFormLayout,
    QHeaderView,
    QLabel,
    QLineEdit,
    QMainWindow,
    QMessageBox,
    QPushButton,
    QSpinBox,
    QStackedWidget,
    QTableWidget,
    QTableWidgetItem,
    QWidget,
)

WidgetType = TypeVar("WidgetType", bound=QWidget)


class VistaCine:
    def __init__(self):
        archivo_ui = QFile(str(Path(__file__).with_name("cuencacine.ui")))
        if not archivo_ui.open(QIODevice.OpenModeFlag.ReadOnly):
            raise OSError(archivo_ui.errorString())
        try:
            ventana = QUiLoader().load(archivo_ui)
        finally:
            archivo_ui.close()

        if not isinstance(ventana, QMainWindow):
            raise RuntimeError(
                "No se pudo cargar la ventana principal desde cuencacine.ui."
            )

        self.ventana = ventana
        self.ventana.setWindowTitle("Cine Cuenca Plaza")
        self._configurar_encabezado()
        self._aplicar_estilo()
        self.stacked_widget = self._buscar_widget(QStackedWidget, "stackedWidget")

        self.btn_nav_inicio = self._buscar_widget(QPushButton, "btnNavInicio")
        self.btn_nav_funciones = self._buscar_widget(QPushButton, "btnNavFunciones")
        self.btn_nav_ventas = self._buscar_widget(QPushButton, "btnNavVentas")
        self.btn_nav_entradas = self._buscar_widget(QPushButton, "btnNavEntradas")
        self.btn_nav_reportes = self._buscar_widget(QPushButton, "btnNavReportes")

        self.btn_registrar_funcion = self._buscar_widget(
            QPushButton, "btnRegistrarFuncion"
        )
        self.campo_buscar_pelicula = self._buscar_widget(
            QLineEdit, "campoBuscarPelicula"
        )
        self.btn_buscar_pelicula = self._buscar_widget(
            QPushButton, "btnBuscarPelicula"
        )
        self.tabla_funciones = self._buscar_widget(QTableWidget, "tablaFunciones")

        self.combo_funcion = self._buscar_widget(QComboBox, "comboFuncion")
        self.spin_cantidad = self._buscar_widget(QSpinBox, "spinCantidad")
        self.btn_vender = self._buscar_widget(QPushButton, "btnVender")

        self.tabla_entradas = self._buscar_widget(QTableWidget, "tablaEntradas")
        self.campo_numero_entrada = self._buscar_widget(
            QLineEdit, "campoNumeroEntrada"
        )
        self.btn_anular = self._buscar_widget(QPushButton, "btnAnular")

        self.tabla_reporte = self._buscar_widget(QTableWidget, "tablaReporte")
        self.lbl_entradas_activas = self._buscar_widget(
            QLabel, "lblEntradasActivas"
        )
        self.lbl_entradas_anuladas = self._buscar_widget(
            QLabel, "lblEntradasAnuladas"
        )
        self.lbl_recaudacion = self._buscar_widget(QLabel, "lblRecaudacion")
        self.lbl_funcion_mas_vendida = self._buscar_widget(
            QLabel, "lblFuncionMasVendida" 
        )
        self.lbl_valor_funciones = self._buscar_widget(QLabel, "lblValorFunciones")
        self.lbl_valor_entradas = self._buscar_widget(QLabel, "lblValorEntradas")
        self.lbl_valor_asientos = self._buscar_widget(QLabel, "lblValorAsientos")
        self.lbl_valor_recaudacion = self._buscar_widget(
            QLabel, "lblValorRecaudacion"
        )

        self._preparar_tabla(
            self.tabla_funciones, ("Código", "Película", "Precio", "Asientos")
        )
        self._preparar_tabla(
            self.tabla_entradas,
            ("Número", "Código función", "Cantidad", "Total", "Fecha", "Estado"),
        )
        self._preparar_tabla(
            self.tabla_reporte,
            (
                "Código",
                "Película",
                "Asientos libres",
                "Entradas activas",
                "Anuladas",
            ),
        )
        self.tabla_entradas.cellClicked.connect(self._seleccionar_entrada)
        self.stacked_widget.setCurrentIndex(0)

    def _configurar_encabezado(self) -> None:
        titulo = self._buscar_widget(QLabel, "label")
        titulo.setGeometry(90, 10, 690, 50)
        titulo.setAlignment(Qt.AlignmentFlag.AlignCenter)

        ruta_logo = Path(__file__).with_name(
            "Captura de pantalla 2026-12-03 072110.png"
        )
        pixmap = QPixmap(str(ruta_logo))
        if pixmap.isNull():
            raise OSError(f"No se pudo cargar el logo: {ruta_logo}")

        logo = QLabel(self.ventana.centralWidget())
        logo.setObjectName("lblLogo")
        logo.setGeometry(10, 292, 231, 284)
        logo.setAlignment(
            Qt.AlignmentFlag.AlignHCenter | Qt.AlignmentFlag.AlignTop
        )
        logo.setPixmap(
            pixmap.scaled(
                231,
                284,
                Qt.AspectRatioMode.KeepAspectRatio,
                Qt.TransformationMode.SmoothTransformation,
            )
        )

    def _aplicar_estilo(self) -> None:
        for etiqueta in self.ventana.findChildren(QLabel):
            etiqueta.setStyleSheet("")
        for boton in self.ventana.findChildren(QPushButton):
            boton.setStyleSheet("")

        self.ventana.setStyleSheet(
            """
            /* ===== Estilo general de la aplicacion ===== */
            QMainWindow { background: #F4F6FB; }
            QWidget { font-family: "Segoe UI", Arial; font-size: 10pt; color: #1F2433; }

            /* Titulos */
            QLabel#label,
            QLabel#label_2,
            QLabel#label_3,
            QLabel#label_4,
            QLabel#label_7,
            QLabel#label_9 {
                font-size: 18pt;
                font-weight: bold;
                color: #1E2A78;
            }
            QLabel#lbl_subtitulo { font-size: 10pt; color: #5A6178; }

            /* Cajas de texto */
            QLineEdit, QSpinBox, QDoubleSpinBox {
                background: #FFFFFF;
                border: 1px solid #C9CFDD;
                border-radius: 6px;
                padding: 2px 10px;
                selection-background-color: #3B4CB0;
            }
            QLineEdit:focus, QSpinBox:focus, QDoubleSpinBox:focus {
                border: 2px solid #3B4CB0;
            }
            QLineEdit[error="true"],
            QComboBox[error="true"] {
                border: 2px solid #C0392B;
                background: #FDF1F0;
            }

            /* Botones */
            QPushButton {
                min-width: 110px;
                padding: 2px 18px;
                border-radius: 6px;
                font-weight: 600;
                border: 1px solid #C9CFDD;
                background: #FFFFFF;
                color: #39405A;
            }
            QPushButton:hover { background: #EEF1F8; }
            QPushButton:pressed { background: #DDE2EE; }

            /* Botones principales */
            QPushButton#btnVender,
            QPushButton#btnRegistrarFuncion,
            QPushButton#pushButton_2 {
                background: #3B4CB0;
                color: #FFFFFF;
                border: none;
            }
            QPushButton#btnVender:hover,
            QPushButton#btnRegistrarFuncion:hover,
            QPushButton#pushButton_2:hover {
                background: #2F3E96;
            }
            QPushButton#btnVender:pressed,
            QPushButton#btnRegistrarFuncion:pressed,
            QPushButton#pushButton_2:pressed {
                background: #26327A;
            }

            /* Barra de estado */
            QStatusBar { background: #E9EDF6; color: #5A6178; }

            /* Tablas de registros */
            QLabel#lbl_tabla {
                font-size: 11pt;
                font-weight: bold;
                color: #1E2A78;
            }
            QTableWidget {
                background: #FFFFFF;
                border: 1px solid #DDE2EE;
                border-radius: 8px;
                gridline-color: #EEF1F8;
                alternate-background-color: #F7F9FD;
                selection-background-color: #DCE3FA;
                selection-color: #1F2433;
            }
            QHeaderView::section {
                background: #1E2A78;
                color: #FFFFFF;
                font-weight: 600;
                padding: 6px;
                border: none;
            }

            /* Boton de eliminar/anular */
            QPushButton#btnAnular,
            QPushButton#btn_eliminar {
                color: #B03A2E;
                border: 1px solid #E3B4AE;
                background: #FFFFFF;
            }
            QPushButton#btnAnular:hover,
            QPushButton#btn_eliminar:hover {
                background: #C0392B;
                color: #FFFFFF;
                border: none;
            }
            QPushButton#btnAnular:disabled,
            QPushButton#btn_eliminar:disabled {
                color: #B9BECB;
                border: 1px solid #E1E4EC;
                background: #F4F6FB;
            }

            /* Lista desplegable */
            QComboBox {
                background: #FFFFFF;
                border: 1px solid #C9CFDD;
                border-radius: 6px;
                padding: 2px 10px;
            }
            QComboBox:focus { border: 2px solid #3B4CB0; }
            QComboBox QAbstractItemView {
                background: #FFFFFF;
                selection-background-color: #DCE3FA;
                selection-color: #1F2433;
            }

            /* Navegacion lateral */
            QPushButton#btnNavInicio,
            QPushButton#btnNavFunciones,
            QPushButton#btnNavVentas,
            QPushButton#btnNavEntradas,
            QPushButton#btnNavReportes {
                text-align: left;
                padding-left: 18px;
            }
            """
        )

    def _buscar_widget(self, tipo: type[WidgetType], nombre: str) -> WidgetType:
        widget = self.ventana.findChild(tipo, nombre)
        if widget is None:
            raise RuntimeError(f"No se encontró el control '{nombre}' en cine.ui.")
        return widget

    @staticmethod
    def _preparar_tabla(tabla: QTableWidget, encabezados: tuple[str, ...]) -> None:
        tabla.setColumnCount(len(encabezados))
        tabla.setHorizontalHeaderLabels(encabezados)
        tabla.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        tabla.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
        tabla.setSelectionMode(QAbstractItemView.SelectionMode.SingleSelection)
        tabla.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)

    def mostrar(self) -> None:
        self.ventana.show()

    def mostrar_pagina(self, indice: int) -> None:
        self.stacked_widget.setCurrentIndex(indice)

    def mostrar_funciones(self, funciones) -> None:
        self.tabla_funciones.setRowCount(len(funciones))
        for fila, funcion in enumerate(funciones):
            valores = (
                str(funcion.codigo),
                funcion.pelicula,
                f"${funcion.precio:.2f}",
                str(funcion.asientos),
            )
            for columna, valor in enumerate(valores):
                self.tabla_funciones.setItem(
                    fila, columna, QTableWidgetItem(valor)
                )

    def cargar_combo_funciones(self, funciones) -> None:
        self.combo_funcion.clear()
        for funcion in funciones:
            texto = (
                f"{funcion.codigo} - {funcion.pelicula} | "
                f"${funcion.precio:.2f} | {funcion.asientos} asientos libres"
            )
            self.combo_funcion.addItem(texto, funcion.codigo)

    def codigo_funcion_seleccionado(self) -> int | None:
        codigo = self.combo_funcion.currentData()
        return codigo if isinstance(codigo, int) else None

    def mostrar_entradas(self, entradas) -> None:
        self.tabla_entradas.setRowCount(len(entradas))
        for fila, entrada in enumerate(entradas):
            valores = (
                str(entrada.numero),
                str(entrada.codigo_funcion),
                str(entrada.cantidad),
                f"${entrada.total:.2f}",
                entrada.fecha,
                entrada.estado,
            )
            for columna, valor in enumerate(valores):
                self.tabla_entradas.setItem(
                    fila, columna, QTableWidgetItem(valor)
                )

    def _seleccionar_entrada(self, fila: int, _columna: int) -> None:
        item = self.tabla_entradas.item(fila, 0)
        if item is not None:
            self.campo_numero_entrada.setText(item.text())

    def mostrar_reporte(self, reporte) -> None:
        filas = reporte["funciones"]
        self.tabla_reporte.setRowCount(len(filas))
        for fila, resumen in enumerate(filas):
            funcion = resumen["funcion"]
            valores = (
                str(funcion.codigo),
                funcion.pelicula,
                str(resumen["asientos_libres"]),
                str(resumen["entradas_activas"]),
                str(resumen["entradas_anuladas"]),
            )
            for columna, valor in enumerate(valores):
                self.tabla_reporte.setItem(
                    fila, columna, QTableWidgetItem(valor)
                )

        self.lbl_entradas_activas.setText(
            f"Entradas activas: {reporte['entradas_activas']}"
        )
        self.lbl_entradas_anuladas.setText(
            f"Entradas anuladas: {reporte['entradas_anuladas']}"
        )
        self.lbl_recaudacion.setText(f"Recaudación: ${reporte['recaudacion']:.2f}")
        self.lbl_valor_funciones.setText(str(len(filas)))
        self.lbl_valor_entradas.setText(str(reporte["entradas_activas"]))
        asientos_disponibles = sum(
            resumen["asientos_libres"] for resumen in filas
        )
        self.lbl_valor_asientos.setText(str(asientos_disponibles))
        self.lbl_valor_recaudacion.setText(f"${reporte['recaudacion']:.2f}")

        mas_vendida = reporte["funcion_mas_vendida"]
        if mas_vendida is None:
            texto_mas_vendida = "Función más vendida: sin ventas"
        else:
            funcion = mas_vendida["funcion"]
            texto_mas_vendida = (
                f"Función más vendida: {funcion.pelicula} "
                f"({mas_vendida['cantidad']} asientos)"
            )
        self.lbl_funcion_mas_vendida.setText(texto_mas_vendida)

    def pedir_datos_funcion(self) -> tuple[str, float, int] | None:
        dialogo = QDialog(self.ventana)
        dialogo.setWindowTitle("Registrar función")
        formulario = QFormLayout(dialogo)

        campo_pelicula = QLineEdit(dialogo)
        campo_pelicula.setObjectName("dialogCampoPelicula")
        spin_precio = QDoubleSpinBox(dialogo)
        spin_precio.setObjectName("dialogSpinPrecio")
        spin_precio.setRange(0.01, 1_000_000)
        spin_precio.setDecimals(2)
        spin_asientos = QSpinBox(dialogo)
        spin_asientos.setObjectName("dialogSpinAsientos")
        spin_asientos.setRange(1, 1_000_000)

        formulario.addRow("Película:", campo_pelicula)
        formulario.addRow("Precio:", spin_precio)
        formulario.addRow("Asientos:", spin_asientos)

        botones = QDialogButtonBox(
            QDialogButtonBox.StandardButton.Ok
            | QDialogButtonBox.StandardButton.Cancel,
            parent=dialogo,
        )
        botones.accepted.connect(dialogo.accept)
        botones.rejected.connect(dialogo.reject)
        formulario.addRow(botones)

        if dialogo.exec() != QDialog.DialogCode.Accepted:
            return None
        return campo_pelicula.text(), spin_precio.value(), spin_asientos.value()

    def mostrar_error(self, mensaje: str) -> None:
        QMessageBox.critical(self.ventana, "Error", mensaje)

    def mostrar_informacion(self, mensaje: str) -> None:
        QMessageBox.information(self.ventana, "Cine Cuenca Plaza", mensaje)

    def confirmar_anulacion(self) -> bool:
        respuesta = QMessageBox.question(
            self.ventana,
            "Confirmar anulación",
            "¿Está seguro de que desea anular esta entrada?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No,
        )
        return respuesta == QMessageBox.StandardButton.Yes
