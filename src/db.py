"""Conexión y esquema de la base de datos SQLite del proyecto."""
from __future__ import annotations

import json
import sqlite3
from pathlib import Path
from typing import Iterable, Optional

from src.models import NutritionInfo, Recipe

DB_PATH = Path(__file__).resolve().parent.parent / "data" / "recetario.db"

SCHEMA = """
CREATE TABLE IF NOT EXISTS recipes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    category TEXT NOT NULL,
    main_ingredient TEXT NOT NULL,
    ingredients_json TEXT NOT NULL DEFAULT '[]',
    instructions TEXT NOT NULL DEFAULT '',
    calories REAL NOT NULL DEFAULT 0,
    protein_g REAL NOT NULL DEFAULT 0,
    carbs_g REAL NOT NULL DEFAULT 0,
    fat_g REAL NOT NULL DEFAULT 0,
    fiber_g REAL NOT NULL DEFAULT 0,
    source TEXT NOT NULL DEFAULT 'manual',
    tags_json TEXT NOT NULL DEFAULT '[]',
    UNIQUE(name, source)
);

CREATE TABLE IF NOT EXISTS menu_feedback (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    starter_id INTEGER NOT NULL REFERENCES recipes(id),
    main_id INTEGER NOT NULL REFERENCES recipes(id),
    liked INTEGER,              -- 1 = le gustó, 0 = no le gustó, NULL = sin feedback
    cooked INTEGER DEFAULT 0,   -- 1 = lo cocinó de verdad
    created_at TEXT DEFAULT CURRENT_TIMESTAMP
);
"""


def get_connection(db_path: Path = DB_PATH) -> sqlite3.Connection:
    db_path.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    return conn


def init_db(conn: Optional[sqlite3.Connection] = None) -> None:
    own_conn = conn is None
    conn = conn or get_connection()
    conn.executescript(SCHEMA)
    conn.commit()
    if own_conn:
        conn.close()


def _row_to_recipe(row: sqlite3.Row) -> Recipe:
    return Recipe(
        id=row["id"],
        name=row["name"],
        category=row["category"],
        main_ingredient=row["main_ingredient"],
        ingredients=json.loads(row["ingredients_json"]),
        instructions=row["instructions"],
        nutrition=NutritionInfo(
            calories=row["calories"],
            protein_g=row["protein_g"],
            carbs_g=row["carbs_g"],
            fat_g=row["fat_g"],
            fiber_g=row["fiber_g"],
        ),
        source=row["source"],
        tags=json.loads(row["tags_json"]),
    )


def insert_recipe(conn: sqlite3.Connection, recipe: Recipe) -> int:
    """Inserta una receta. Si ya existe (mismo name+source) la ignora y regresa su id."""
    cur = conn.execute(
        """
        INSERT INTO recipes (
            name, category, main_ingredient, ingredients_json, instructions,
            calories, protein_g, carbs_g, fat_g, fiber_g, source, tags_json
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ON CONFLICT(name, source) DO NOTHING
        """,
        (
            recipe.name,
            recipe.category,
            recipe.main_ingredient,
            json.dumps(recipe.ingredients, ensure_ascii=False),
            recipe.instructions,
            recipe.nutrition.calories,
            recipe.nutrition.protein_g,
            recipe.nutrition.carbs_g,
            recipe.nutrition.fat_g,
            recipe.nutrition.fiber_g,
            recipe.source,
            json.dumps(recipe.tags, ensure_ascii=False),
        ),
    )
    conn.commit()
    if cur.lastrowid:
        row = conn.execute(
            "SELECT id FROM recipes WHERE name = ? AND source = ?",
            (recipe.name, recipe.source),
        ).fetchone()
        return row["id"]
    row = conn.execute(
        "SELECT id FROM recipes WHERE name = ? AND source = ?",
        (recipe.name, recipe.source),
    ).fetchone()
    return row["id"]


def bulk_insert_recipes(conn: sqlite3.Connection, recipes: Iterable[Recipe]) -> int:
    count = 0
    for r in recipes:
        insert_recipe(conn, r)
        count += 1
    return count


def get_all_recipes(conn: sqlite3.Connection) -> list[Recipe]:
    rows = conn.execute("SELECT * FROM recipes ORDER BY name").fetchall()
    return [_row_to_recipe(r) for r in rows]


def get_recipes_by_category(conn: sqlite3.Connection, category: str) -> list[Recipe]:
    rows = conn.execute(
        "SELECT * FROM recipes WHERE category = ? ORDER BY name", (category,)
    ).fetchall()
    return [_row_to_recipe(r) for r in rows]


def record_feedback(
    conn: sqlite3.Connection,
    starter_id: int,
    main_id: int,
    liked: Optional[bool],
    cooked: bool = False,
) -> None:
    conn.execute(
        "INSERT INTO menu_feedback (starter_id, main_id, liked, cooked) VALUES (?, ?, ?, ?)",
        (starter_id, main_id, None if liked is None else int(liked), int(cooked)),
    )
    conn.commit()
