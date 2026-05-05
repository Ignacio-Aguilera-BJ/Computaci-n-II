# Argumentos de línea de comandos - Bloque 0

Este repositorio contiene los ejercicios del bloque 0 de Computación II.

## Scripts incluidos

* `saludo.py`: Saluda usando argumentos de línea de comandos (sys.argv)
* `suma.py`: Suma números pasados como argumentos
* `temperatura.py`: Conversor Celsius/Fahrenheit usando argparse
* `listar.py`: Lista archivos de un directorio
* `genpass.py`: Generador de contraseñas
* `buscar.py`: Mini grep (OBLIGATORIO)
* `tareas.py`: Gestor de tareas con subcomandos

---

## Uso general

Todos los scripts se ejecutan desde la terminal:

```bash
python archivo.py --help
```

Ejemplo:

```bash
python temperatura.py 100 --to fahrenheit
python genpass.py -n 8 --count 3
python buscar.py error archivo.txt
```

---

## Requisitos

* Python 3

---

## Notas

* Todos los scripts manejan errores de forma amigable
* Se utiliza argparse para el manejo de argumentos
* `buscar.py` soporta múltiples archivos y stdin
