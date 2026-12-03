import csv
from pathlib import Path

ESTADOS_CIVILES = [
    "Soltero/a",
    "Casado/a",
    "Divorciado/a",
    "Viudo/a",
    "Union de hecho",
]


class Estudiante:
    def __init__(
        self,
        nombre,
        apellido,
        cedula,
        celular="",
        direccion="",
        estado_civil="",
        genero="",
        acepta_terminos=True,
    ):
        self.nombre = nombre.strip()
        self.apellido = apellido.strip()
        self.cedula = cedula.strip()
        self.celular = celular.strip()
        self.direccion = direccion.strip()
        self.estado_civil = estado_civil
        self.genero = genero
        self.acepta_terminos = acepta_terminos

    def validar(self):
        errores = []
        if self.nombre == "":
            errores.append(("nombre", "Ingrese los nombres"))
        if self.apellido == "":
            errores.append(("apellido", "Ingrese los apellidos"))
        if self.cedula == "":
            errores.append(("cedula", "Ingrese la cedula"))
        elif len(self.cedula) != 10 or not self.cedula.isdigit():
            errores.append(("cedula", "La cedula debe tener 10 digitos"))
        if self.celular == "":
            errores.append(("celular", "Ingrese el celular"))
        elif len(self.celular) != 10 or not self.celular.startswith("09"):
            errores.append(
                ("celular", "El celular debe tener 10 digitos y empezar con 09")
            )
        if self.direccion == "":
            errores.append(("direccion", "Ingrese la direccion"))
        if self.estado_civil not in ESTADOS_CIVILES:
            errores.append(("estado_civil", "Seleccione el estado civil"))
        if self.genero == "":
            errores.append(("genero", "Seleccione el genero"))
        if not self.acepta_terminos:
            errores.append(("terminos", "Debe aceptar los terminos y condiciones"))
        return errores

    def nombre_completo(self):
        return f"{self.nombre} {self.apellido}"

    def como_lista(self):
        return [
            self.nombre,
            self.apellido,
            self.cedula,
            self.celular,
            self.direccion,
            self.estado_civil,
            self.genero,
        ]


class RegistroEstudiantes:
    def __init__(self, archivo):
        self.archivo = Path(archivo)
        self.estudiantes = []
        self.cargar()

    def cargar(self):
        if self.archivo.exists():
            with open(self.archivo, newline="", encoding="utf-8") as archivo:
                for fila in csv.reader(archivo):
                    if len(fila) >= 3:
                        fila = (fila + [""] * 7)[:7]
                        self.estudiantes.append(Estudiante(*fila))

    def guardar_archivo(self):
        with open(self.archivo, "w", newline="", encoding="utf-8") as archivo:
            escritor = csv.writer(archivo)
            for estudiante in self.estudiantes:
                escritor.writerow(estudiante.como_lista())

    def existe(self, cedula):
        return any(estudiante.cedula == cedula for estudiante in self.estudiantes)

    def agregar(self, estudiante):
        if self.existe(estudiante.cedula):
            raise ValueError(
                f"Ya existe un registro con la cedula {estudiante.cedula}."
            )
        self.estudiantes.append(estudiante)
        self.guardar_archivo()

    def eliminar(self, indice):
        eliminado = self.estudiantes.pop(indice)
        self.guardar_archivo()
        return eliminado

    def total(self):
        return len(self.estudiantes)