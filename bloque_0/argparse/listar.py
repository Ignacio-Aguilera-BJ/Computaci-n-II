import argparse
import sys
from pathlib import Path
 
 
def parse_args():
    parser = argparse.ArgumentParser(description="Listar archivos de un directorio")
    parser.add_argument(
        "directorio",
        nargs="?",
        default=".",
        help="Directorio a listar (default: actual)",
    )
    parser.add_argument(
        "-a", "--all",
        action="store_true",
        help="Mostrar archivos ocultos",
    )
    parser.add_argument(
        "--extension",
        help="Filtrar por extensión (ej: .py o py)",
    )
    return parser.parse_args()
 
 
def main():
    args = parse_args()
 
    # Normalizar extensión: aceptar "py" y ".py"
    extension = None
    if args.extension:
        extension = args.extension if args.extension.startswith(".") else f".{args.extension}"
 
    path = Path(args.directorio)
 
    if not path.exists():
        print(f"Error: '{args.directorio}' no existe", file=sys.stderr)
        sys.exit(1)
 
    if not path.is_dir():
        print(f"Error: '{args.directorio}' no es un directorio", file=sys.stderr)
        sys.exit(1)
 
    try:
        entradas = sorted(path.iterdir())
    except PermissionError:
        print(f"Error: no tenés permisos para leer '{args.directorio}'", file=sys.stderr)
        sys.exit(1)
 
    for item in entradas:
        nombre = item.name
 
        # Ocultos
        if not args.all and nombre.startswith("."):
            continue
 
        # Extensión
        if extension and not nombre.endswith(extension):
            continue
 
        # Marcar carpetas
        if item.is_dir():
            nombre += "/"
 
        print(nombre)
 
 
if __name__ == "__main__":
    main()