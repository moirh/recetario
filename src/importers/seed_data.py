"""Dataset inicial curado a mano (funciona sin conexión a internet).

Los valores nutricionales son aproximados por porción, pensados como punto
de partida razonable — no sustituyen una tabla de composición de alimentos
real, algo que queda como mejora de Fase 2 (ver README).
"""
from __future__ import annotations

from src.models import NutritionInfo, Recipe

SEED_RECIPES: list[Recipe] = [
    # ---------------- STARTERS (primer tiempo) ----------------
    Recipe(
        id=None, name="Sopa de fideo", category="sopa", main_ingredient="pasta",
        ingredients=["fideo", "jitomate", "cebolla", "ajo", "caldo de pollo"],
        instructions="Freír el fideo, licuar jitomate con cebolla y ajo, agregar caldo y cocinar.",
        nutrition=NutritionInfo(calories=180, protein_g=5, carbs_g=32, fat_g=4, fiber_g=2),
        source="seed",
    ),
    Recipe(
        id=None, name="Crema de calabaza", category="sopa", main_ingredient="calabaza",
        ingredients=["calabaza", "cebolla", "crema", "caldo de verduras"],
        instructions="Cocer la calabaza con cebolla y caldo, licuar y agregar un toque de crema.",
        nutrition=NutritionInfo(calories=160, protein_g=3, carbs_g=20, fat_g=8, fiber_g=4),
        source="seed",
    ),
    Recipe(
        id=None, name="Sopa de lentejas", category="sopa", main_ingredient="lenteja",
        ingredients=["lenteja", "zanahoria", "papa", "cebolla", "ajo"],
        instructions="Cocer las lentejas con verduras picadas hasta que estén suaves.",
        nutrition=NutritionInfo(calories=220, protein_g=14, carbs_g=35, fat_g=2, fiber_g=10),
        source="seed",
    ),
    Recipe(
        id=None, name="Consomé de pollo", category="sopa", main_ingredient="pollo",
        ingredients=["pollo", "zanahoria", "papa", "cebolla", "cilantro"],
        instructions="Cocer el pollo con verduras en agua hasta formar un caldo claro.",
        nutrition=NutritionInfo(calories=150, protein_g=15, carbs_g=10, fat_g=5, fiber_g=2),
        source="seed",
    ),
    Recipe(
        id=None, name="Espagueti al ajillo", category="pasta", main_ingredient="pasta",
        ingredients=["espagueti", "ajo", "aceite de oliva", "chile de árbol", "perejil"],
        instructions="Cocer la pasta, saltear el ajo en aceite y mezclar.",
        nutrition=NutritionInfo(calories=320, protein_g=8, carbs_g=55, fat_g=10, fiber_g=3),
        source="seed",
    ),
    Recipe(
        id=None, name="Pasta con verduras salteadas", category="pasta", main_ingredient="pasta",
        ingredients=["pasta", "calabacita", "pimiento", "zanahoria", "aceite de oliva"],
        instructions="Saltear las verduras y mezclar con la pasta cocida.",
        nutrition=NutritionInfo(calories=300, protein_g=9, carbs_g=52, fat_g=8, fiber_g=5),
        source="seed",
    ),
    Recipe(
        id=None, name="Arroz blanco", category="arroz", main_ingredient="arroz",
        ingredients=["arroz", "cebolla", "ajo", "caldo de verduras"],
        instructions="Sofreír el arroz con cebolla y ajo, agregar caldo y cocinar tapado.",
        nutrition=NutritionInfo(calories=210, protein_g=4, carbs_g=45, fat_g=2, fiber_g=1),
        source="seed",
    ),
    Recipe(
        id=None, name="Arroz rojo", category="arroz", main_ingredient="arroz",
        ingredients=["arroz", "jitomate", "cebolla", "ajo", "zanahoria", "chícharo"],
        instructions="Sofreír el arroz, agregar salsa de jitomate licuada y verduras, cocinar tapado.",
        nutrition=NutritionInfo(calories=230, protein_g=5, carbs_g=47, fat_g=3, fiber_g=2),
        source="seed",
    ),
    Recipe(
        id=None, name="Arroz integral con verduras", category="arroz", main_ingredient="arroz",
        ingredients=["arroz integral", "chícharo", "zanahoria", "elote"],
        instructions="Cocer el arroz integral y mezclar con verduras al vapor.",
        nutrition=NutritionInfo(calories=215, protein_g=5, carbs_g=44, fat_g=2, fiber_g=5),
        source="seed",
    ),
    Recipe(
        id=None, name="Ensalada César", category="ensalada", main_ingredient="lechuga",
        ingredients=["lechuga romana", "queso parmesano", "crutones", "aderezo césar"],
        instructions="Mezclar la lechuga con aderezo, queso y crutones.",
        nutrition=NutritionInfo(calories=180, protein_g=6, carbs_g=12, fat_g=12, fiber_g=3),
        source="seed",
    ),
    Recipe(
        id=None, name="Ensalada de nopales", category="ensalada", main_ingredient="nopal",
        ingredients=["nopal", "jitomate", "cebolla", "cilantro", "queso panela"],
        instructions="Mezclar nopales cocidos con jitomate, cebolla, cilantro y queso.",
        nutrition=NutritionInfo(calories=120, protein_g=7, carbs_g=10, fat_g=6, fiber_g=5),
        source="seed",
    ),
    Recipe(
        id=None, name="Ensalada de espinaca con fresas", category="ensalada", main_ingredient="espinaca",
        ingredients=["espinaca", "fresa", "nuez", "queso de cabra", "vinagreta"],
        instructions="Mezclar la espinaca con fresas, nuez, queso y vinagreta.",
        nutrition=NutritionInfo(calories=170, protein_g=5, carbs_g=14, fat_g=11, fiber_g=4),
        source="seed",
    ),
    # ---------------- MAINS (platillo fuerte) ----------------
    Recipe(
        id=None, name="Pechuga de pollo a la plancha", category="platillo_fuerte", main_ingredient="pollo",
        ingredients=["pechuga de pollo", "limón", "ajo", "especias"],
        instructions="Sazonar la pechuga y cocinar a la plancha hasta dorar.",
        nutrition=NutritionInfo(calories=250, protein_g=40, carbs_g=1, fat_g=8, fiber_g=0),
        source="seed",
    ),
    Recipe(
        id=None, name="Pollo a la naranja", category="platillo_fuerte", main_ingredient="pollo",
        ingredients=["pollo", "naranja", "salsa de soya", "jengibre"],
        instructions="Cocinar el pollo y bañar con la salsa de naranja reducida.",
        nutrition=NutritionInfo(calories=320, protein_g=32, carbs_g=20, fat_g=12, fiber_g=1),
        source="seed",
    ),
    Recipe(
        id=None, name="Filete de pescado al vapor", category="platillo_fuerte", main_ingredient="pescado",
        ingredients=["filete de pescado", "limón", "hierbas", "verduras"],
        instructions="Cocer el pescado al vapor con hierbas y limón.",
        nutrition=NutritionInfo(calories=210, protein_g=35, carbs_g=3, fat_g=6, fiber_g=1),
        source="seed",
    ),
    Recipe(
        id=None, name="Salmón al horno", category="platillo_fuerte", main_ingredient="salmón",
        ingredients=["salmón", "aceite de oliva", "limón", "eneldo"],
        instructions="Hornear el salmón sazonado hasta que esté cocido.",
        nutrition=NutritionInfo(calories=300, protein_g=34, carbs_g=1, fat_g=17, fiber_g=0),
        source="seed",
    ),
    Recipe(
        id=None, name="Bistec a la mexicana", category="platillo_fuerte", main_ingredient="res",
        ingredients=["bistec de res", "jitomate", "cebolla", "chile serrano"],
        instructions="Sellar el bistec y cocinar con jitomate, cebolla y chile picados.",
        nutrition=NutritionInfo(calories=340, protein_g=38, carbs_g=6, fat_g=17, fiber_g=1),
        source="seed",
    ),
    Recipe(
        id=None, name="Milanesa de res al horno", category="platillo_fuerte", main_ingredient="res",
        ingredients=["milanesa de res", "pan molido", "huevo", "limón"],
        instructions="Empanizar la milanesa y hornear hasta dorar.",
        nutrition=NutritionInfo(calories=360, protein_g=35, carbs_g=18, fat_g=16, fiber_g=1),
        source="seed",
    ),
    Recipe(
        id=None, name="Lomo de cerdo en salsa verde", category="platillo_fuerte", main_ingredient="cerdo",
        ingredients=["lomo de cerdo", "tomate verde", "chile serrano", "cilantro"],
        instructions="Cocinar el lomo en salsa verde hasta que esté suave.",
        nutrition=NutritionInfo(calories=330, protein_g=33, carbs_g=8, fat_g=18, fiber_g=2),
        source="seed",
    ),
    Recipe(
        id=None, name="Chuletas de cerdo a la plancha", category="platillo_fuerte", main_ingredient="cerdo",
        ingredients=["chuleta de cerdo", "ajo", "especias"],
        instructions="Sazonar y cocinar las chuletas a la plancha.",
        nutrition=NutritionInfo(calories=310, protein_g=32, carbs_g=1, fat_g=19, fiber_g=0),
        source="seed",
    ),
    Recipe(
        id=None, name="Tofu salteado con verduras", category="platillo_fuerte", main_ingredient="tofu",
        ingredients=["tofu", "brócoli", "zanahoria", "salsa de soya", "jengibre"],
        instructions="Saltear el tofu en cubos con verduras y salsa de soya.",
        nutrition=NutritionInfo(calories=260, protein_g=18, carbs_g=18, fat_g=13, fiber_g=5),
        source="seed",
    ),
    Recipe(
        id=None, name="Lentejas guisadas con verduras", category="platillo_fuerte", main_ingredient="lenteja",
        ingredients=["lenteja", "zanahoria", "papa", "plátano macho", "jitomate"],
        instructions="Guisar las lentejas cocidas con verduras y jitomate.",
        nutrition=NutritionInfo(calories=280, protein_g=17, carbs_g=45, fat_g=3, fiber_g=12),
        source="seed",
    ),
    Recipe(
        id=None, name="Frijoles con huevo", category="platillo_fuerte", main_ingredient="frijol",
        ingredients=["frijol", "huevo", "cebolla", "chile"],
        instructions="Freír los frijoles refritos y servir con huevo estrellado o revuelto.",
        nutrition=NutritionInfo(calories=290, protein_g=16, carbs_g=30, fat_g=12, fiber_g=9),
        source="seed",
    ),
    Recipe(
        id=None, name="Camarones al mojo de ajo", category="platillo_fuerte", main_ingredient="camarón",
        ingredients=["camarón", "ajo", "mantequilla", "limón"],
        instructions="Saltear los camarones con ajo picado y un poco de mantequilla.",
        nutrition=NutritionInfo(calories=240, protein_g=30, carbs_g=3, fat_g=11, fiber_g=0),
        source="seed",
    ),
]
