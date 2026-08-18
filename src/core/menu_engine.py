"""Motor de menús basado en reglas nutricionales.

Implementa `MenuRecommender`: combina un platillo "starter" (sopa, pasta,
arroz, ensalada, entrada) con un "platillo fuerte" (main), puntuando cada
combinación según qué tan balanceada queda nutricionalmente y penalizando
la repetición del ingrediente principal entre ambos tiempos.
"""
from __future__ import annotations

from itertools import product

from src.core.nutrition import balance_score, explain
from src.ml.recommender_base import MenuRecommender
from src.models import Menu, Recipe

REPEATED_INGREDIENT_PENALTY = 0.3


class RuleBasedMenuEngine(MenuRecommender):
    def recommend(
        self,
        recipes: list[Recipe],
        n: int = 5,
        avoid_repeated_main_ingredient: bool = True,
    ) -> list[Menu]:
        starters = [r for r in recipes if r.is_starter]
        mains = [r for r in recipes if r.is_main]

        candidates: list[Menu] = []
        for starter, main in product(starters, mains):
            nutrition = starter.nutrition + main.nutrition
            score = balance_score(nutrition)

            same_ingredient = (
                starter.main_ingredient.strip().lower()
                == main.main_ingredient.strip().lower()
                and starter.main_ingredient.strip() != ""
            )
            if same_ingredient:
                if avoid_repeated_main_ingredient:
                    score -= REPEATED_INGREDIENT_PENALTY
                score = max(score, 0.0)

            explanation = explain(nutrition)
            if same_ingredient:
                explanation += " (Nota: repite ingrediente principal entre tiempos.)"

            candidates.append(Menu(starter=starter, main=main, score=score, explanation=explanation))

        candidates.sort(key=lambda m: m.score, reverse=True)
        return candidates[:n]
