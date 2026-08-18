"""Crea la base de datos y la puebla: primero con el seed offline, y si hay
internet, además con recetas de TheMealDB.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from src.db import bulk_insert_recipes, get_connection, init_db
from src.importers.seed_data import SEED_RECIPES


def main() -> None:
    init_db()
    conn = get_connection()
    try:
        count = bulk_insert_recipes(conn, SEED_RECIPES)
        print(f"Base de datos creada. {count} recetas base cargadas (seed offline).")
    finally:
        conn.close()

    try:
        from src.importers.themealdb_importer import main as themealdb_main

        themealdb_main()
    except Exception as exc:  # sin internet, o la API no respondió
        print(f"(Se omitió la importación de TheMealDB: {exc})")

    print("\nListo. Corre 'python -m src.gui.app' para abrir la aplicación.")


if __name__ == "__main__":
    main()
