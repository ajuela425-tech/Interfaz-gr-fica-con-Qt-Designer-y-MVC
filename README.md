# Registro de Estudiantes y Cine Cuenca Plaza
 
**Integrantes:** Alexander Juela y Andersson Bermejo  
**Caso N.º 2:** Cine Cuenca Plaza

## Descripción

La actividad consiste en aplicar el patrón Modelo–Vista–Controlador (MVC) en dos proyectos de escritorio
El primero es el ejemplo guiado de Registro de Estudiantes
El segundo es Cine Cuenca Plaza, un sistema que permite registrar y buscar funciones, vender entradas, anular ventas y consultar reportes
Los datos del cine se guardan en `funciones.txt` y `entradas.txt`

## Cómo ejecutar los proyectos

Abre una terminal en la carpeta principal del repositorio para cada proyecto

### Registro de Estudiantes

```bash
pip install PyQt6
cd registro_mvc
python main.py
```

### Cine Cuenca Plaza

```bash
pip install PySide6
cd trabajo_grupal
python main_cine.py
```

Los datos del cine se guardan en `funciones.txt` y `entradas.txt`.

## Preguntas de la Parte 1

1. **¿Qué hace cada archivo?**
   `modelo.py` maneja datos y reglas
   `vista.py` muestra la interfaz y `controlador.py` conecta los botones con las operaciones
   `main.py` inicia el programa y el archivo
   `.ui` guarda el diseño de la ventana.

3. **¿Por qué el modelo no importa PyQt?**
   Porque las reglas y los datos funcionan por separado de la interfaz y asi podemos reutilizar el modelo en un programa de consola o en una ventana

5. **¿Para qué sirve `objectName`?**
   Es el nombre que usa el código para encontrar un componente creado en Qt Designer, si el nombre no coincide, el codigo no puede acceder a ese componente

7. **¿Qué devuelve `validar()` y cómo se usa?** Devuelve el resultado de revisar los datos y permite identificar los errores. El controlador usa ese resultado para indicar a la vista qué mensajes mostrar.

## Capturas del Registro de Estudiantes

### Prueba 1 — Guardar con el formulario vacio
Al presionar Guardar los campos obligatorios se marcaron en rojo y no se agregó ningún estudiante a la tablaa

![Formulario vacío con los campos marcados en rojo](capturas/registro_01.png)

### Prueba 2 — Celular inválido
Al ingresar 0812 y presionar Guardar, el sistema marcó el campo Celular y mostró que debe tener 10 dígitos y empezar con 09.

![Validación de celular con el valor 0812](capturas/registro_02.png)

### Prueba 3 — Guardar dos estudiantes
Se registraron dos estudiantes con cédulas distintas y ambos aparecieron en la tabla después de guardar.

![Dos estudiantes guardados en la tabla](capturas/registro_03.png)

### Prueba 4 — Cédula repetida
Al intentar guardar un estudiante con una cédula que ya estaba registrada, el sistema mostró el aviso «Cédula repetida» y no agregó otra fila a la tabla.

![Aviso al intentar guardar una cédula repetida](capturas/registro_04.png)

### Prueba 5 — Eliminar un estudiante y volver a abrir
Se eliminó uno de los estudiantes de prueba. Después de cerrar y volver a abrir el programa, el estudiante eliminado ya no aparecía en la tabla y el otro seguía registrado.

![Tabla de estudiantes después de eliminar un registro y reabrir el programa](capturas/registro_05.png)

## Capturas de Cine Cuenca Plaza

### Ventana con datos
En la sección Funciones se muestran las películas registradas, con su código, precio y cantidad de asientos disponibles

![Tabla de funciones de Cine Cuenca Plaza](capturas/cine_01_datos.png)

### Error de validación
Al intentar registrar una función sin el nombre de la película, el sistema mostró un mensaje de error y no guardó la función.

![Error al registrar una función sin nombre de película](capturas/cine_02_error.png)

### Venta de entradas
Se vendieron dos entradas para la función de Coco. El sistema mostró el número de entrada, el total de la venta y los asientos restantes.

![Confirmación de venta de dos entradas](capturas/cine_03_venta.png)

### Anulación de una entrada
Se anuló la venta de dos entradas para Coco. En la tabla de Entradas, el registro cambió de activa a anulada.

![Venta de dos entradas con estado anulado](capturas/cine_04_anulacion.png)

### Datos después de volver a abrir el programa
Despuees de cerrar y volver a abrir Cine Cuenca Plaza, la venta de dos entradas para Coco seguia en la tabla con el estado «anulada», esto comprueba que el programa conservo el cambio.

![Entrada anulada después de volver a abrir el programa](capturas/cine_05_persistencia.png)

## Aportes de los integrantes

## Aportes de los integrantes

| Integrante | Trabajo realizado |
|---|---|
| Andersson Bermejo | Trabajó en el Registro de Estudiantes, revisó las validaciones del formulario y preparó las capturas de las cinco pruebas. |
| Alexander Juela | Trabajó en Cine Cuenca Plaza, revisó el registro de funciones, la venta y la anulación de entradas, y preparó las capturas del cine. |

Los dos trabajamos desde la misma computadora y realizamos 8 commits durante el desarrollo
