import sys

if len(sys.argv) < 2:
    print("Uso: saludo.py <nombre completo>")
    sys.exit(1)

nombre_completo = " ".join(sys.argv[1:])

print(f"Hola, {nombre_completo}!")