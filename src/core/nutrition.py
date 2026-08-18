"""Heurísticas simples para evaluar el balance nutricional de un menú.

Estos objetivos son aproximados (no reemplazan consejo de un nutriólogo),
pensados como punto de partida razonable para una comida de dos tiempos.
"""
from __future__ import annotations

from src.models import NutritionInfo

# Rango objetivo aproximado para una comida principal balanceada (dos tiempos juntos).
TARGET_RANGES = {
    "calories": (500, 900),
    "protein_g": (25, 50),
    "carbs_g": (50, 110),
    "fat_g": (15, 35),
    "fiber_g": (6, 20),
}


def _range_score(value: float, low: float, high: float) -> float:
    """1.0 si cae dentro del rango; decae mientras más lejos esté."""
    if low <= value <= high:
        return 1.0
    span = max(high - low, 1e-6)
    if value < low:
        distance = low - value
    else:
        distance = value - high
    return max(0.0, 1.0 - distance / span)


def balance_score(nutrition: NutritionInfo) -> float:
    """Puntaje de 0 a 1 que indica qué tan balanceada está una combinación."""
    scores = [
        _range_score(nutrition.calories, *TARGET_RANGES["calories"]),
        _range_score(nutrition.protein_g, *TARGET_RANGES["protein_g"]),
        _range_score(nutrition.carbs_g, *TARGET_RANGES["carbs_g"]),
        _range_score(nutrition.fat_g, *TARGET_RANGES["fat_g"]),
        _range_score(nutrition.fiber_g, *TARGET_RANGES["fiber_g"]),
    ]
    return sum(scores) / len(scores)


def explain(nutrition: NutritionInfo) -> str:
    parts = []
    for key, (low, high) in TARGET_RANGES.items():
        value = getattr(nutrition, key)
        label = {
            "calories": "calorías",
            "protein_g": "proteína",
            "carbs_g": "carbohidratos",
            "fat_g": "grasa",
            "fiber_g": "fibra",
        }[key]
        if value < low:
            parts.append(f"{label} un poco baja ({value:.0f})")
        elif value > high:
            parts.append(f"{label} un poco alta ({value:.0f})")
    if not parts:
        return "Menú bien balanceado en calorías, proteína, carbohidratos, grasa y fibra."
    return "Balanceado, aunque: " + "; ".join(parts) + "."
