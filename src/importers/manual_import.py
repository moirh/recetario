"""CLI para agregar recetas propias a la base de datos a mano."""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent.parent))

from src.db import get_connection, init_db, insert_recipe
from src.models import ALL_CATEGORIES, NutritionInfo, Recipe


def _ask(prompt: str, default: str = "") -> str:
    value = input(f"{prompt}{f' [{default}]' if default else ''}: ").strip()
    return value or default


def _ask_float(prompt: str, default: float = 0.0) -> float:
    raw = input(f"{prompt} [{default}]: ").strip()
    if not raw:
        return default
    try:
        return float(raw)
    except ValueError:
        print("  valor inválido, se usa 0")
        return 0.0


def prompt_recipe() -> Recipe:
    print("\n--- Nueva receta ---")
    name = _ask("Nombre de la receta")
    while True:
        category = _ask(f"Categoría ({'/'.join(sorted(ALL_CATEGORIES))})")
        if category in ALL_CATEGORIES:
            break
        print("  categoría no válida, intenta de nuevo")

    main_ingredient = _ask("Ingrediente principal")
    ingredients_raw = _ask("Ingredientes (separados por coma)")
    ingredients = [i.strip() for i in ingredients_raw.split(",") if i.strip()]
    instructions = _ask("Instrucciones (opcional)")

    print("Macros aproximados por porción (deja en blanco para poner 0 y calcular después):")
    calories = _ask_float("  Calorías")
    protein_g = _ask_float("  Proteína (g)")
    carbs_g = _ask_float("  Carbohidratos (g)")
    fat_g = _ask_float("  Grasa (g)")
    fiber_g = _ask_float("  Fibra (g)")

    return Recipe(
        id=None,
        name=name,
        category=category,
        main_ingredient=main_ingredient,
        ingredients=ingredients,
        instructions=instructions,
        nutrition=NutritionInfo(
            calories=calories, protein_g=protein_g, carbs_g=carbs_g, fat_g=fat_g, fiber_g=fiber_g
        ),
        source="manual",
    )


def main() -> None:
    init_db()
    conn = get_connection()
    try:
        while True:
            recipe = prompt_recipe()
            recipe_id = insert_recipe(conn, recipe)
            print(f"Guardada con id {recipe_id}.")
            again = _ask("¿Agregar otra receta? (s/n)", "s")
            if again.lower().startswith("n"):
                break
    finally:
        conn.close()
    print("Listo.")


if __name__ == "__main__":
    main()
