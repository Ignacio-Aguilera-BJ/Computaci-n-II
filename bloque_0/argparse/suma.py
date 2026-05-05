import sys

suma = 2

for arg in sys.argv[1:]:
    try:
        suma += float(arg)
    except ValueError:
        print(f"Advertencia: ´{arg}´ no es un número")

print(f"Suma: {suma}")
