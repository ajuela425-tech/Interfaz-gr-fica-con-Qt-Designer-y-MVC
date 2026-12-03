class ControladorCine:
    def __init__(self, modelo, vista):
        self.modelo = modelo
        self.vista = vista
        self._conectar_eventos()
        self._actualizar_datos()
        self.vista.mostrar_pagina(0)

    def _conectar_eventos(self):
        self.vista.btn_nav_inicio.clicked.connect(
            lambda _checked=False: self.vista.mostrar_pagina(0)
        )
        self.vista.btn_nav_funciones.clicked.connect(
            lambda: self._abrir_funciones()
        )
        self.vista.btn_nav_ventas.clicked.connect(
            lambda _checked=False: self.vista.mostrar_pagina(2)
        )
        self.vista.btn_nav_entradas.clicked.connect(lambda: self._abrir_entradas())
        self.vista.btn_nav_reportes.clicked.connect(lambda: self._abrir_reportes())
        self.vista.btn_registrar_funcion.clicked.connect(self.registrar_funcion)
        self.vista.btn_buscar_pelicula.clicked.connect(self.buscar_funciones)
        self.vista.campo_buscar_pelicula.returnPressed.connect(self.buscar_funciones)
        self.vista.btn_vender.clicked.connect(self.vender_entradas)
        self.vista.btn_anular.clicked.connect(self.anular_entrada)

    def _actualizar_datos(self):
        self.vista.mostrar_funciones(self.modelo.funciones)
        self.vista.cargar_combo_funciones(self.modelo.funciones)
        self.vista.mostrar_entradas(self.modelo.entradas)
        self.vista.mostrar_reporte(self.modelo.reporte())

    def _guardar_cambios(self):
        try:
            self.modelo.guardar()
        except OSError as error:
            self.vista.mostrar_error(f"No se pudieron guardar los datos: {error}")
            return False
        return True

    def _abrir_funciones(self):
        self.vista.campo_buscar_pelicula.clear()
        self.vista.mostrar_funciones(self.modelo.funciones)
        self.vista.mostrar_pagina(1)

    def buscar_funciones(self):
        termino = self.vista.campo_buscar_pelicula.text().strip()
        if not termino:
            self.vista.mostrar_funciones(self.modelo.funciones)
            return
        try:
            funciones = self.modelo.buscar_por_nombre(termino)
        except ValueError as error:
            self.vista.mostrar_error(str(error))
            return
        self.vista.mostrar_funciones(funciones)

    def registrar_funcion(self):
        datos = self.vista.pedir_datos_funcion()
        if datos is None:
            return
        try:
            funcion = self.modelo.registrar(*datos)
        except ValueError as error:
            self.vista.mostrar_error(str(error))
            return

        self._actualizar_datos()
        if self._guardar_cambios():
            self.vista.mostrar_informacion(
                f"Función registrada con el código {funcion.codigo}."
            )

    def vender_entradas(self):
        codigo = self.vista.codigo_funcion_seleccionado()
        if codigo is None:
            self.vista.mostrar_error("Seleccione una función antes de vender.")
            return
        try:
            entrada = self.modelo.vender(codigo, self.vista.spin_cantidad.value())
        except ValueError as error:
            self.vista.mostrar_error(str(error))
            return

        self._actualizar_datos()
        if self._guardar_cambios():
            funcion = self.modelo.buscar_por_codigo(entrada.codigo_funcion)
            self.vista.mostrar_informacion(
                f"Entrada N. {entrada.numero} registrada. "
                f"Total: ${entrada.total:.2f}. "
                f"Quedan {funcion.asientos} asientos."
            )

    def _abrir_entradas(self):
        self.vista.mostrar_entradas(self.modelo.entradas)
        self.vista.mostrar_pagina(3)

    def anular_entrada(self):
        if not self.vista.confirmar_anulacion():
            return

        numero = self.vista.campo_numero_entrada.text().strip()
        try:
            entrada = self.modelo.anular(numero)
        except ValueError as error:
            self.vista.mostrar_error(str(error))
            return

        self._actualizar_datos()
        self.vista.campo_numero_entrada.clear()
        if self._guardar_cambios():
            self.vista.mostrar_informacion(
                f"Se anuló la entrada N. {entrada.numero}; "
                f"se devolvieron {entrada.cantidad} asientos."
            )

    def _abrir_reportes(self):
        self.vista.mostrar_reporte(self.modelo.reporte())
        self.vista.mostrar_pagina(4)
