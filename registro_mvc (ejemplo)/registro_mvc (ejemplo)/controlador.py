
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
            self.vista.mostrar_aviso("Cédula repetida", str(error))
            return

        self.vista.mostrar_estudiantes(self.registro.estudiantes)
        self.vista.mostrar_mensaje("Registro guardado", f"Se registró a {estudiante.nombre_completo()}.")
        self.vista.limpiar()
        self.vista.mostrar_estado(f"Guardado: {estudiante.nombre_completo()}", self.registro.total())

    def eliminar(self):
        indice = self.vista.fila_seleccionada()
        if indice < 0:
            self.vista.mostrar_estado("Seleccione una fila para eliminar", self.registro.total())
            return
        e = self.registro.estudiantes[indice]
        if not self.vista.confirmar(f"¿Eliminar el registro de {e.nombre_completo()} (cédula {e.cedula})?\n\n"
                                    "Esta acción no se puede deshacer."):
            return
        self.registro.eliminar(indice)                      
        self.vista.mostrar_estudiantes(self.registro.estudiantes)
        self.vista.mostrar_estado(f"Eliminado: {e.nombre_completo()}", self.registro.total())
