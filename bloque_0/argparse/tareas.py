#!/usr/bin/env python3
import argparse
import json
import sys
from pathlib import Path


ARCHIVO = Path.home() / ".tareas.json"


def cargar() -> dict:
    if not ARCHIVO.exists():
        return {"next_id": 1, "tareas": []}
    try:
        data = json.loads(ARCHIVO.read_text())
        # Compatibilidad con formato anterior (lista plana)
        if isinstance(data, list):
            return {"next_id": len(data) + 1, "tareas": data}
        return data
    except json.JSONDecodeError:
        print(f"Error: el archivo '{ARCHIVO}' está corrupto.", file=sys.stderr)
        sys.exit(1)


def guardar(data: dict) -> None:
    try:
        ARCHIVO.write_text(json.dumps(data, indent=2, ensure_ascii=False))
    except OSError as e:
        print(f"Error al guardar tareas: {e}", file=sys.stderr)
        sys.exit(1)


def parse_args():
    parser = argparse.ArgumentParser(description="Gestor de tareas")
    sub = parser.add_subparsers(dest="cmd")

    p_add = sub.add_parser("add", help="Agregar una tarea")
    p_add.add_argument("desc", help="Descripción de la tarea")
    p_add.add_argument("--priority", choices=["baja", "media", "alta"], help="Prioridad")

    p_list = sub.add_parser("list", help="Listar tareas")
    filtro = p_list.add_mutually_exclusive_group()
    filtro.add_argument("--pending", action="store_true", help="Solo tareas pendientes")
    filtro.add_argument("--done", action="store_true", help="Solo tareas completadas")

    p_done = sub.add_parser("done", help="Marcar tarea como completada")
    p_done.add_argument("id", type=int, help="ID de la tarea")

    p_rm = sub.add_parser("remove", help="Eliminar una tarea")
    p_rm.add_argument("id", type=int, help="ID de la tarea")

    return parser, parser.parse_args()


def cmd_add(data: dict, args) -> None:
    tarea = {
        "id": data["next_id"],
        "desc": args.desc,
        "done": False,
        "priority": args.priority,
    }
    data["tareas"].append(tarea)
    data["next_id"] += 1
    guardar(data)
    print(f"Tarea #{tarea['id']} agregada.")


def cmd_list(data: dict, args) -> None:
    tareas = data["tareas"]

    if not tareas:
        print("No hay tareas.")
        return

    for t in tareas:
        if args.pending and t["done"]:
            continue
        if args.done and not t["done"]:
            continue
        estado = "x" if t["done"] else " "
        prio = f" [{t['priority'].upper()}]" if t.get("priority") else ""
        print(f"#{t['id']} [{estado}] {t['desc']}{prio}")


def cmd_done(data: dict, args) -> None:
    for t in data["tareas"]:
        if t["id"] == args.id:
            if t["done"]:
                print(f"La tarea #{args.id} ya estaba completada.")
                return
            t["done"] = True
            guardar(data)
            print(f"Tarea #{args.id} completada.")
            return
    print(f"Error: no existe una tarea con ID #{args.id}.", file=sys.stderr)
    sys.exit(1)


def cmd_remove(data: dict, args) -> None:
    tareas_orig = data["tareas"]
    data["tareas"] = [t for t in tareas_orig if t["id"] != args.id]

    if len(data["tareas"]) == len(tareas_orig):
        print(f"Error: no existe una tarea con ID #{args.id}.", file=sys.stderr)
        sys.exit(1)

    guardar(data)
    print(f"Tarea #{args.id} eliminada.")


def main():
    parser, args = parse_args()

    if not args.cmd:
        parser.print_help()
        sys.exit(0)

    data = cargar()

    comandos = {
        "add": cmd_add,
        "list": cmd_list,
        "done": cmd_done,
        "remove": cmd_remove,
    }
    comandos[args.cmd](data, args)


if __name__ == "__main__":
    main()