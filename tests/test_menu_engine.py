import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from src.core.menu_engine import RuleBasedMenuEngine
from src.importers.seed_data import SEED_RECIPES


def test_recommend_returns_menus_with_starter_and_main():
    engine = RuleBasedMenuEngine()
    menus = engine.recommend(SEED_RECIPES, n=5)
    assert len(menus) == 5
    for menu in menus:
        assert menu.starter.is_starter
        assert menu.main.is_main
        assert 0.0 <= menu.score <= 1.0


def test_recommend_sorted_best_first():
    engine = RuleBasedMenuEngine()
    menus = engine.recommend(SEED_RECIPES, n=10)
    scores = [m.score for m in menus]
    assert scores == sorted(scores, reverse=True)


def test_avoid_repeated_main_ingredient_penalizes_score():
    engine = RuleBasedMenuEngine()
    menus_with_penalty = engine.recommend(SEED_RECIPES, n=1000, avoid_repeated_main_ingredient=True)
    menus_without_penalty = engine.recommend(SEED_RECIPES, n=1000, avoid_repeated_main_ingredient=False)

    def score_for(pair_name, menus):
        for m in menus:
            if m.starter.name == "Sopa de lentejas" and m.main.name == "Lentejas guisadas con verduras":
                return m.score
        return None

    with_penalty = score_for("lenteja", menus_with_penalty)
    without_penalty = score_for("lenteja", menus_without_penalty)
    assert with_penalty is not None and without_penalty is not None
    assert with_penalty <= without_penalty


if __name__ == "__main__":
    test_recommend_returns_menus_with_starter_and_main()
    test_recommend_sorted_best_first()
    test_avoid_repeated_main_ingredient_penalizes_score()
    print("Todos los tests pasaron.")
