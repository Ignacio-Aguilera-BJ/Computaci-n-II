#!/usr/bin/env python3
import argparse
import random
import secrets
import string
import sys


def parse_args():
    parser = argparse.ArgumentParser(description="Generador de contraseñas seguras")
    parser.add_argument(
        "-n", "--length",
        type=int,
        default=12,
        help="Longitud de la contraseña (mínimo 4, default: 12)",
    )
    parser.add_argument(
        "--no-symbols",
        action="store_true",
        help="Excluir símbolos",
    )
    parser.add_argument(
        "--no-numbers",
        action="store_true",
        help="Excluir números",
    )
    parser.add_argument(
        "--count",
        type=int,
        default=1,
        help="Cantidad de contraseñas a generar (default: 1)",
    )
    return parser.parse_args()


def build_pool(no_numbers: bool, no_symbols: bool) -> tuple[str, list[str]]:
    """Construye el pool de caracteres y los conjuntos obligatorios."""
    SIMBOLOS = "!@#$%&"

    pool = string.ascii_letters
    required_pools = [string.ascii_letters]  # letras siempre presentes

    if not no_numbers:
        pool += string.digits
        required_pools.append(string.digits)

    if not no_symbols:
        pool += SIMBOLOS
        required_pools.append(SIMBOLOS)

    return pool, required_pools


def generate_password(length: int, pool: str, required_pools: list[str]) -> str:
    """Genera una contraseña que garantiza al menos un carácter de cada tipo habilitado."""
    # Un carácter obligatorio de cada pool activo
    required_chars = [secrets.choice(p) for p in required_pools]

    # Resto de caracteres aleatorios del pool completo
    remaining = [secrets.choice(pool) for _ in range(length - len(required_chars))]

    # Mezclar para que los obligatorios no queden siempre al inicio
    combined = required_chars + remaining
    random.shuffle(combined)

    return "".join(combined)


def validate_args(args) -> None:
    min_length = 4  # necesitamos espacio para al menos un carácter de cada tipo

    if args.length < min_length:
        print(f"Error: la longitud mínima es {min_length}.", file=sys.stderr)
        sys.exit(1)

    if args.count < 1:
        print("Error: --count debe ser al menos 1.", file=sys.stderr)
        sys.exit(1)


def main():
    args = parse_args()
    validate_args(args)

    pool, required_pools = build_pool(args.no_numbers, args.no_symbols)

    if not pool:
        print("Error: no hay caracteres disponibles.", file=sys.stderr)
        sys.exit(1)

    for _ in range(args.count):
        print(generate_password(args.length, pool, required_pools))


if __name__ == "__main__":
    main()