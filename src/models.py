"""Dataclasses que representan las entidades principales del proyecto."""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Optional


# Categorías válidas para el "tipo" de una receta.
STARTER_CATEGORIES = {"sopa", "pasta", "arroz", "ensalada", "entrada"}
MAIN_CATEGORIES = {"platillo_fuerte"}
ALL_CATEGORIES = STARTER_CATEGORIES | MAIN_CATEGORIES


@dataclass
class NutritionInfo:
    """Macronutrientes aproximados de una receta (por porción)."""

    calories: float = 0.0
    protein_g: float = 0.0
    carbs_g: float = 0.0
    fat_g: float = 0.0
    fiber_g: float = 0.0

    def __add__(self, other: "NutritionInfo") -> "NutritionInfo":
        return NutritionInfo(
            calories=self.calories + other.calories,
            protein_g=self.protein_g + other.protein_g,
            carbs_g=self.carbs_g + other.carbs_g,
            fat_g=self.fat_g + other.fat_g,
            fiber_g=self.fiber_g + other.fiber_g,
        )


@dataclass
class Recipe:
    id: Optional[int]
    name: str
    category: str  # una de ALL_CATEGORIES
    main_ingredient: str  # ingrediente principal, usado para evitar repeticiones en un menú
    ingredients: list[str] = field(default_factory=list)
    instructions: str = ""
    nutrition: NutritionInfo = field(default_factory=NutritionInfo)
    source: str = "manual"  # "manual", "themealdb", "seed"
    tags: list[str] = field(default_factory=list)

    @property
    def is_starter(self) -> bool:
        return self.category in STARTER_CATEGORIES

    @property
    def is_main(self) -> bool:
        return self.category in MAIN_CATEGORIES


@dataclass
class Menu:
    starter: Recipe
    main: Recipe
    score: float = 0.0
    explanation: str = ""

    @property
    def nutrition(self) -> NutritionInfo:
        return self.starter.nutrition + self.main.nutrition
