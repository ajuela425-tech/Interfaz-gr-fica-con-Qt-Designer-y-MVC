from modelo import Estudiante


class ControladorRegistro:
    def __init__(self, vista, registro):
        self.vista = vista
        self.registro = registro

        self.vista.pushButton_2.clicked.connect(self.guardar)
        self.vista.pushButton.clicked.connect(self.vista.limpiar)
        self.vista.btn_eliminar.clicked.connect(self.eliminar)
        self.vista.atajo_suprimir.activated.connect(self.eliminar)

        self.vista.mostrar_estudiantes(self.registro.estudiantes)
        self.vista.mostrar_estado("Listo para registrar", self.registro.total())

    def guardar(self):
        estudiante = Estudiante(**self.vista.datos_formulario())

        errores = estudiante.validar()
        self.vista.marcar_errores([campo for campo, _ in errores])
        if errores:
            self.vista.mostrar_estado(errores[0][1], self.registro.total())
            return

        try:
            self.registro.agregar(estudiante)
        except ValueError as error:
            self.vista.marcar_errores(["cedula"])
            self.vista.mostrar_aviso("Cedula repetida", str(error))
            return

        self.vista.mostrar_estudiantes(self.registro.estudiantes)
        self.vista.mostrar_mensaje(
            "Registro guardado",
            f"Se registro a {estudiante.nombre_completo()}.",
        )
        self.vista.limpiar()
        self.vista.mostrar_estado(
            f"Guardado: {estudiante.nombre_completo()}",
            self.registro.total(),
        )

    def eliminar(self):
        indice = self.vista.fila_seleccionada()
        if indice < 0:
            self.vista.mostrar_estado(
                "Seleccione una fila para eliminar",
                self.registro.total(),
            )
            return

        estudiante = self.registro.estudiantes[indice]
        mensaje = (
            f"Eliminar el registro de {estudiante.nombre_completo()} "
            f"(cedula {estudiante.cedula})?\n\n"
            "Esta accion no se puede deshacer."
        )
        if not self.vista.confirmar(mensaje):
            return

        self.registro.eliminar(indice)
        self.vista.mostrar_estudiantes(self.registro.estudiantes)
        self.vista.mostrar_estado(
            f"Eliminado: {estudiante.nombre_completo()}",
            self.registro.total(),
        )