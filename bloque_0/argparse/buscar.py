#!/usr/bin/env python3
import argparse
import sys


def parse_args():
    parser = argparse.ArgumentParser(description="Buscar texto en archivos")
    parser.add_argument("patron", help="Texto o patrón a buscar")
    parser.add_argument("archivos", nargs="*", help="Archivos donde buscar")
    parser.add_argument("-i", "--ignore-case", action="store_true", help="Ignorar mayúsculas/minúsculas")
    parser.add_argument("-v", "--invert", action="store_true", help="Mostrar líneas que NO coincidan")
    parser.add_argument("-c", "--count", action="store_true", help="Mostrar solo el conteo de coincidencias")
    return parser.parse_args()


def make_matcher(patron: str, ignore_case: bool, invert: bool):
    """Devuelve una función que evalúa si una línea coincide con el patrón."""
    if ignore_case:
        patron = patron.lower()

    def match(linea: str) -> bool:
        texto = linea.lower() if ignore_case else linea
        resultado = patron in texto
        return not resultado if invert else resultado

    return match


def procesar(f, matcher, nombre: str | None = None, show_count: bool = False) -> int:
    count = 0
    for i, linea in enumerate(f, 1):
        if matcher(linea):
            count += 1
            if not show_count:
                if nombre:
                    print(f"{nombre}:{i}: {linea.strip()}")
                else:
                    print(linea.strip())

    if show_count and nombre:
        print(f"{nombre}: {count}")

    return count


def main():
    args = parse_args()
    matcher = make_matcher(args.patron, args.ignore_case, args.invert)
    total = 0

    if args.archivos:
        for archivo in args.archivos:
            try:
                with open(archivo, errors="replace") as f:
                    total += procesar(f, matcher, nombre=archivo, show_count=args.count)
            except OSError as e:
                print(f"Error al abrir '{archivo}': {e}", file=sys.stderr)
    else:
        if not sys.stdin.isatty():
            total += procesar(sys.stdin, matcher, show_count=args.count)
        else:
            print("Error: no se proporcionaron archivos ni entrada estándar.", file=sys.stderr)
            sys.exit(1)

    if args.count:
        if len(args.archivos) > 1:
            print(f"Total: {total}")


if __name__ == "__main__":
    main()