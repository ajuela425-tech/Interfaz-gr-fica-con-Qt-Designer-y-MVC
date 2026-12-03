import csv
import math
from datetime import datetime
from pathlib import Path


class Funcion:
    def __init__(self, codigo, pelicula, precio, asientos):
        self.codigo = codigo
        self.pelicula = pelicula
        self.precio = precio
        self.asientos = asientos

    def __str__(self):
        return (
            f"{self.codigo:<10}{self.pelicula:<28}"
            f"${self.precio:<12.2f}{self.asientos:<10}"
        )


class Entrada:
    def __init__(self, numero, codigo_funcion, cantidad, total, fecha, estado="activa"):
        self.numero = numero
        self.codigo_funcion = codigo_funcion
        self.cantidad = cantidad
        self.total = total
        self.fecha = fecha
        self.estado = estado

    def __str__(self):
        return (
            f"{self.numero:<10}{self.codigo_funcion:<16}{self.cantidad:<12}"
            f"${self.total:<12.2f}{self.fecha:<22}{self.estado}"
        )


class Cine:
    def __init__(self, directorio=None):
        self.funciones = []
        self.entradas = []
        self.directorio = Path(directorio) if directorio else Path(__file__).resolve().parent
        self.archivo_funciones = self.directorio / "funciones.txt"
        self.archivo_entradas = self.directorio / "entradas.txt"

    def cargar(self):
        self.funciones = []
        self.entradas = []

        if self.archivo_funciones.exists():
            with self.archivo_funciones.open("r", newline="", encoding="utf-8") as archivo:
                for fila in csv.DictReader(archivo):
                    try:
                        funcion = Funcion(
                            int(fila["codigo"]),
                            fila["pelicula"].strip(),
                            float(fila["precio"]),
                            int(fila["asientos"]),
                        )
                    except (KeyError, TypeError, ValueError) as error:
                        raise ValueError("el archivo funciones.txt tiene datos invalidos.") from error
                    if (
                        funcion.codigo <= 0
                        or not funcion.pelicula
                        or not math.isfinite(funcion.precio)
                        or funcion.precio <= 0
                        or funcion.asientos < 0
                    ):
                        raise ValueError("el archivo funciones.txt tiene datos invalidos.")
                    self.funciones.append(funcion)
        else:
            self.funciones = [
                Funcion(1, "Coco", 4.50, 80),
                Funcion(2, "Intensamente 2", 4.50, 60),
                Funcion(3, "Moana 2", 5.00, 40),
            ]

        if self.archivo_entradas.exists():
            with self.archivo_entradas.open("r", newline="", encoding="utf-8") as archivo:
                for fila in csv.DictReader(archivo):
                    try:
                        entrada = Entrada(
                            int(fila["numero"]),
                            int(fila["codigo_funcion"]),
                            int(fila["cantidad"]),
                            float(fila["total"]),
                            fila["fecha"],
                            fila["estado"],
                        )
                    except (KeyError, TypeError, ValueError) as error:
                        raise ValueError("el archivo entradas.txt tiene datos invalidos.") from error
                    if (
                        entrada.numero <= 0
                        or entrada.cantidad <= 0
                        or not math.isfinite(entrada.total)
                        or entrada.total <= 0
                        or entrada.estado not in ("activa", "anulada")
                    ):
                        raise ValueError("el archivo entradas.txt tiene datos invalidos.")
                    if not any(
                        funcion.codigo == entrada.codigo_funcion for funcion in self.funciones
                    ):
                        raise ValueError("una entrada guardada usa un codigo de funcion inexistente.")
                    self.entradas.append(entrada)

    def guardar(self):
        self.directorio.mkdir(parents=True, exist_ok=True)
        with self.archivo_funciones.open("w", newline="", encoding="utf-8") as archivo:
            escritor = csv.writer(archivo)
            escritor.writerow(("codigo", "pelicula", "precio", "asientos"))
            for funcion in self.funciones:
                escritor.writerow(
                    (funcion.codigo, funcion.pelicula, funcion.precio, funcion.asientos)
                )

        with self.archivo_entradas.open("w", newline="", encoding="utf-8") as archivo:
            escritor = csv.writer(archivo)
            escritor.writerow(
                ("numero", "codigo_funcion", "cantidad", "total", "fecha", "estado")
            )
            for entrada in self.entradas:
                escritor.writerow(
                    (
                        entrada.numero,
                        entrada.codigo_funcion,
                        entrada.cantidad,
                        entrada.total,
                        entrada.fecha,
                        entrada.estado,
                    )
                )

    @staticmethod
    def _convertir_entero(valor, mensaje):
        try:
            numero = int(valor)
        except (TypeError, ValueError, OverflowError):
            raise ValueError(mensaje) from None
        if not isinstance(valor, str) and valor != numero:
            raise ValueError(mensaje)
        return numero

    def registrar(self, pelicula, precio, asientos):
        pelicula = pelicula.strip()
        if not pelicula:
            raise ValueError("el nombre de la pelicula es obligatorio.")
        if "," in pelicula:
            raise ValueError("el nombre de la pelicula no puede contener comas.")

        try:
            precio = float(precio)
        except (TypeError, ValueError):
            raise ValueError("el precio debe ser mayor que 0.") from None
        if not math.isfinite(precio) or precio <= 0:
            raise ValueError("el precio debe ser mayor que 0.")

        asientos = self._convertir_entero(
            asientos, "los asientos deben ser un entero mayor que 0."
        )
        if asientos <= 0:
            raise ValueError("los asientos deben ser mayor que 0.")

        codigo = max((funcion.codigo for funcion in self.funciones), default=0) + 1
        funcion = Funcion(codigo, pelicula, precio, asientos)
        self.funciones.append(funcion)
        return funcion

    def buscar_por_codigo(self, codigo):
        codigo = self._convertir_entero(codigo, "no existe ese codigo.")

        for funcion in self.funciones:
            if funcion.codigo == codigo:
                return funcion
        raise ValueError("no existe ese codigo.")

    def buscar(self, numero):
        numero = self._convertir_entero(
            numero, "el numero de entrada debe ser un entero."
        )

        for entrada in self.entradas:
            if entrada.numero == numero:
                return entrada
        raise ValueError("no existe esa entrada.")

    def buscar_por_nombre(self, pelicula):
        termino = pelicula.strip().casefold()
        if not termino:
            raise ValueError("ingrese el nombre de una pelicula.")
        resultados = [
            funcion
            for funcion in self.funciones
            if termino in funcion.pelicula.casefold()
        ]
        if not resultados:
            raise ValueError("no se encontraron funciones para esa pelicula.")
        return resultados

    def vender(self, codigo, cantidad):
        funcion = self.buscar_por_codigo(codigo)
        cantidad = self._convertir_entero(
            cantidad, "la cantidad debe ser un entero mayor que 0."
        )
        if cantidad <= 0:
            raise ValueError("la cantidad debe ser mayor que 0.")
        if cantidad > 8:
            raise ValueError("maximo 8 asientos por entrada.")
        if cantidad > funcion.asientos:
            raise ValueError("no hay suficientes asientos disponibles.")

        numero = max((entrada.numero for entrada in self.entradas), default=0) + 1
        entrada = Entrada(
            numero,
            funcion.codigo,
            cantidad,
            round(funcion.precio * cantidad, 2),
            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        )
        funcion.asientos -= cantidad
        self.entradas.append(entrada)
        return entrada

    def anular(self, numero):
        entrada = self.buscar(numero)
        if entrada.estado != "activa":
            raise ValueError("la entrada ya esta anulada.")

        funcion = self.buscar_por_codigo(entrada.codigo_funcion)
        entrada.estado = "anulada"
        funcion.asientos += entrada.cantidad
        return entrada

    def reporte(self):
        funciones = []
        entradas_activas = 0
        entradas_anuladas = 0
        recaudacion = 0.0
        vendidos_por_funcion = {}

        for funcion in self.funciones:
            entradas_funcion = [
                entrada
                for entrada in self.entradas
                if entrada.codigo_funcion == funcion.codigo
            ]
            activas = [
                entrada for entrada in entradas_funcion if entrada.estado == "activa"
            ]
            anuladas = [
                entrada for entrada in entradas_funcion if entrada.estado == "anulada"
            ]
            cantidad_activa = sum(entrada.cantidad for entrada in activas)
            vendidos_por_funcion[funcion.codigo] = cantidad_activa
            entradas_activas += len(activas)
            entradas_anuladas += len(anuladas)
            recaudacion += sum(entrada.total for entrada in activas)
            funciones.append(
                {
                    "funcion": funcion,
                    "asientos_libres": funcion.asientos,
                    "entradas_activas": len(activas),
                    "entradas_anuladas": len(anuladas),
                }
            )

        mas_vendida = None
        if any(vendidos_por_funcion.values()):
            codigo = max(vendidos_por_funcion, key=vendidos_por_funcion.get)
            mas_vendida = {
                "funcion": self.buscar_por_codigo(codigo),
                "cantidad": vendidos_por_funcion[codigo],
            }

        return {
            "funciones": funciones,
            "entradas_activas": entradas_activas,
            "entradas_anuladas": entradas_anuladas,
            "recaudacion": round(recaudacion, 2),
            "funcion_mas_vendida": mas_vendida,
        }
