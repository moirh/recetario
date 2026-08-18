"""App de escritorio: navega recetas y genera menús de dos tiempos balanceados."""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent.parent))

import tkinter as tk
from tkinter import messagebox

try:
    import customtkinter as ctk
except ImportError:  # pragma: no cover
    ctk = None

from src.core.menu_engine import RuleBasedMenuEngine
from src.db import get_all_recipes, get_connection, init_db, record_feedback
from src.models import ALL_CATEGORIES, Menu, Recipe

APP_TITLE = "Recetario AI"


class RecetarioApp:
    def __init__(self):
        if ctk is None:
            raise RuntimeError(
                "Falta customtkinter. Instala dependencias con: pip install -r requirements.txt"
            )
        ctk.set_appearance_mode("system")
        ctk.set_default_color_theme("blue")

        self.conn = get_connection()
        init_db(self.conn)
        self.engine = RuleBasedMenuEngine()
        self.current_menus: list[Menu] = []

        self.root = ctk.CTk()
        self.root.title(APP_TITLE)
        self.root.geometry("900x650")

        self.tabs = ctk.CTkTabview(self.root)
        self.tabs.pack(fill="both", expand=True, padx=12, pady=12)
        self.tab_menu = self.tabs.add("Generar menú")
        self.tab_recipes = self.tabs.add("Recetas")

        self._build_menu_tab()
        self._build_recipes_tab()
        self._refresh_recipes_list()

    # ---------------- Tab: Generar menú ----------------
    def _build_menu_tab(self):
        top = ctk.CTkFrame(self.tab_menu)
        top.pack(fill="x", padx=8, pady=8)

        generate_btn = ctk.CTkButton(top, text="Generar menús sugeridos", command=self._on_generate)
        generate_btn.pack(side="left", padx=4)

        self.avoid_repeat_var = tk.BooleanVar(value=True)
        avoid_repeat_chk = ctk.CTkCheckBox(
            top, text="Evitar repetir ingrediente principal", variable=self.avoid_repeat_var
        )
        avoid_repeat_chk.pack(side="left", padx=12)

        self.results_frame = ctk.CTkScrollableFrame(self.tab_menu)
        self.results_frame.pack(fill="both", expand=True, padx=8, pady=8)

    def _on_generate(self):
        recipes = get_all_recipes(self.conn)
        if not any(r.is_starter for r in recipes) or not any(r.is_main for r in recipes):
            messagebox.showwarning(
                APP_TITLE,
                "Necesitas al menos una receta de primer tiempo y una de platillo fuerte. "
                "Corre scripts/setup_db.py o agrega recetas manualmente.",
            )
            return

        self.current_menus = self.engine.recommend(
            recipes, n=5, avoid_repeated_main_ingredient=self.avoid_repeat_var.get()
        )
        self._render_menus()

    def _render_menus(self):
        for widget in self.results_frame.winfo_children():
            widget.destroy()

        if not self.current_menus:
            ctk.CTkLabel(self.results_frame, text="No se encontraron combinaciones.").pack(pady=8)
            return

        for menu in self.current_menus:
            card = ctk.CTkFrame(self.results_frame, corner_radius=10)
            card.pack(fill="x", padx=6, pady=6)

            title = f"{menu.starter.name}  +  {menu.main.name}"
            ctk.CTkLabel(card, text=title, font=ctk.CTkFont(size=16, weight="bold")).pack(
                anchor="w", padx=10, pady=(8, 0)
            )

            n = menu.nutrition
            macros = (
                f"Calorías: {n.calories:.0f} kcal   |   Proteína: {n.protein_g:.0f} g   |   "
                f"Carbohidratos: {n.carbs_g:.0f} g   |   Grasa: {n.fat_g:.0f} g   |   Fibra: {n.fiber_g:.0f} g"
            )
            ctk.CTkLabel(card, text=macros).pack(anchor="w", padx=10)

            score_text = f"Puntaje de balance: {menu.score:.2f} / 1.00"
            ctk.CTkLabel(card, text=score_text).pack(anchor="w", padx=10)

            ctk.CTkLabel(card, text=menu.explanation, wraplength=800, justify="left").pack(
                anchor="w", padx=10, pady=(0, 4)
            )

            btns = ctk.CTkFrame(card, fg_color="transparent")
            btns.pack(anchor="w", padx=10, pady=(0, 8))
            ctk.CTkButton(
                btns, text="👍 Me gustó", width=100,
                command=lambda m=menu: self._on_feedback(m, liked=True),
            ).pack(side="left", padx=4)
            ctk.CTkButton(
                btns, text="👎 No me gustó", width=110,
                command=lambda m=menu: self._on_feedback(m, liked=False),
            ).pack(side="left", padx=4)

    def _on_feedback(self, menu: Menu, liked: bool):
        record_feedback(self.conn, menu.starter.id, menu.main.id, liked=liked)
        messagebox.showinfo(APP_TITLE, "¡Gracias! Este feedback se guarda para mejorar futuras recomendaciones.")

    # ---------------- Tab: Recetas ----------------
    def _build_recipes_tab(self):
        top = ctk.CTkFrame(self.tab_recipes)
        top.pack(fill="x", padx=8, pady=8)

        ctk.CTkLabel(top, text="Filtrar por categoría:").pack(side="left", padx=4)
        self.category_var = tk.StringVar(value="todas")
        options = ["todas"] + sorted(ALL_CATEGORIES)
        category_menu = ctk.CTkOptionMenu(
            top, values=options, variable=self.category_var, command=lambda _: self._refresh_recipes_list()
        )
        category_menu.pack(side="left", padx=4)

        refresh_btn = ctk.CTkButton(top, text="Actualizar", command=self._refresh_recipes_list)
        refresh_btn.pack(side="left", padx=4)

        self.recipes_frame = ctk.CTkScrollableFrame(self.tab_recipes)
        self.recipes_frame.pack(fill="both", expand=True, padx=8, pady=8)

    def _refresh_recipes_list(self):
        for widget in self.recipes_frame.winfo_children():
            widget.destroy()

        recipes = get_all_recipes(self.conn)
        category = self.category_var.get()
        if category != "todas":
            recipes = [r for r in recipes if r.category == category]

        if not recipes:
            ctk.CTkLabel(
                self.recipes_frame,
                text="No hay recetas todavía. Corre scripts/setup_db.py o agrega recetas manualmente.",
            ).pack(pady=8)
            return

        for r in recipes:
            row = ctk.CTkFrame(self.recipes_frame, corner_radius=8)
            row.pack(fill="x", padx=4, pady=3)
            label = f"{r.name}  ·  [{r.category}]  ·  ingrediente principal: {r.main_ingredient}"
            ctk.CTkLabel(row, text=label, anchor="w").pack(fill="x", padx=8, pady=6)

    def run(self):
        self.root.mainloop()
        self.conn.close()


def main():
    app = RecetarioApp()
    app.run()


if __name__ == "__main__":
    main()
