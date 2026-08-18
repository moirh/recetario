"""Importa recetas desde TheMealDB (https://www.themealdb.com/api.php).

TheMealDB tiene un endpoint gratuito de prueba (api key "1") que no
requiere registro. No trae información nutricional, así que aquí se
estima de forma muy aproximada según la categoría del platillo -esto es
justo el tipo de dato que se debe ir mejorando en la Fase 2 del proyecto
(ver README), por ejemplo cruzando ingredientes contra una tabla de
composición de alimentos real-.

Este script necesita conexión a internet para funcionar. Si no hay
conexión, falla de forma controlada y no rompe el resto del proyecto
(`scripts/setup_db.py` lo intenta pero sigue adelante sin él si falla).
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent.parent))

import requests

from src.db import bulk_insert_recipes, get_connection, init_db
from src.models import NutritionInfo, Recipe

BASE_URL = "https://www.themealdb.com/api/json/v1/1"

# Mapeo aproximado de categorías de TheMealDB a nuestras categorías.
CATEGORY_MAP = {
    "Starter": "entrada",
    "Side": "arroz",
    "Vegetarian": "platillo_fuerte",
    "Vegan": "platillo_fuerte",
    "Pasta": "pasta",
    "Soup": "sopa",
    "Salad": "ensalada",
    "Rice": "arroz",
}

DEFAULT_CATEGORY = "platillo_fuerte"

# Macros muy aproximados por categoría, usados solo como estimación inicial.
CATEGORY_NUTRITION_ESTIMATE = {
    "sopa": NutritionInfo(calories=180, protein_g=8, carbs_g=25, fat_g=5, fiber_g=3),
    "pasta": NutritionInfo(calories=320, protein_g=9, carbs_g=55, fat_g=9, fiber_g=3),
    "arroz": NutritionInfo(calories=220, protein_g=5, carbs_g=45, fat_g=3, fiber_g=2),
    "ensalada": NutritionInfo(calories=160, protein_g=6, carbs_g=12, fat_g=9, fiber_g=4),
    "entrada": NutritionInfo(calories=150, protein_g=6, carbs_g=15, fat_g=7, fiber_g=2),
    "platillo_fuerte": NutritionInfo(calories=300, protein_g=28, carbs_g=15, fat_g=14, fiber_g=2),
}


def _fetch_json(url: str) -> dict:
    resp = requests.get(url, timeout=10)
    resp.raise_for_status()
    return resp.json()


def fetch_categories() -> list[str]:
    data = _fetch_json(f"{BASE_URL}/list.php?c=list")
    return [c["strCategory"] for c in data.get("meals", []) or []]


def fetch_meals_by_category(category: str) -> list[dict]:
    data = _fetch_json(f"{BASE_URL}/filter.php?c={category}")
    return data.get("meals", []) or []


def fetch_meal_detail(meal_id: str) -> dict | None:
    data = _fetch_json(f"{BASE_URL}/lookup.php?i={meal_id}")
    meals = data.get("meals") or []
    return meals[0] if meals else None


def _extract_ingredients(meal: dict) -> list[str]:
    ingredients = []
    for i in range(1, 21):
        ing = meal.get(f"strIngredient{i}")
        if ing and ing.strip():
            ingredients.append(ing.strip())
    return ingredients


def meal_to_recipe(meal: dict) -> Recipe:
    themealdb_category = meal.get("strCategory", "")
    category = CATEGORY_MAP.get(themealdb_category, DEFAULT_CATEGORY)
    ingredients = _extract_ingredients(meal)
    main_ingredient = ingredients[0] if ingredients else "desconocido"
    nutrition = CATEGORY_NUTRITION_ESTIMATE.get(category, NutritionInfo())

    return Recipe(
        id=None,
        name=meal.get("strMeal", "Receta sin nombre"),
        category=category,
        main_ingredient=main_ingredient,
        ingredients=ingredients,
        instructions=meal.get("strInstructions", "") or "",
        nutrition=nutrition,
        source="themealdb",
        tags=[themealdb_category] if themealdb_category else [],
    )


def import_all(max_categories: int | None = None, max_meals_per_category: int = 15) -> list[Recipe]:
    """Descarga recetas de varias categorías de TheMealDB y las regresa como lista de Recipe."""
    categories = fetch_categories()
    if max_categories:
        categories = categories[:max_categories]

    recipes: list[Recipe] = []
    for category in categories:
        meals = fetch_meals_by_category(category)[:max_meals_per_category]
        for meal_summary in meals:
            detail = fetch_meal_detail(meal_summary["idMeal"])
            if detail:
                recipes.append(meal_to_recipe(detail))
    return recipes


def main() -> None:
    init_db()
    conn = get_connection()
    try:
        print("Descargando recetas de TheMealDB... (requiere internet)")
        recipes = import_all(max_categories=5, max_meals_per_category=10)
        count = bulk_insert_recipes(conn, recipes)
        print(f"Listo: {count} recetas procesadas desde TheMealDB.")
    finally:
        conn.close()


if __name__ == "__main__":
    main()
