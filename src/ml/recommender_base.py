"""Interfaz común que debe cumplir cualquier "motor" de recomendación de menús.

Hoy la implementa `src/core/menu_engine.py` (basado en reglas nutricionales).
Cuando el proyecto acumule suficientes datos (recetas + `menu_feedback`),
se podrá crear un `MLMenuRecommender` que implemente esta misma interfaz
-por ejemplo empezando con similitud/collaborative filtering y, más
adelante, un modelo entrenado a la medida- sin tener que tocar la GUI ni
el resto de la app: solo se cambia qué implementación se instancia.
"""
from __future__ import annotations

from abc import ABC, abstractmethod

from src.models import Menu, Recipe


class MenuRecommender(ABC):
    @abstractmethod
    def recommend(
        self,
        recipes: list[Recipe],
        n: int = 5,
        avoid_repeated_main_ingredient: bool = True,
    ) -> list[Menu]:
        """Regresa hasta `n` combinaciones (starter + main) ordenadas de mejor a peor."""
        raise NotImplementedError
