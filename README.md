# Recetario AI

App de escritorio en Python que junta recetas de cocina y arma **menús de dos
tiempos** (primer tiempo: sopa / pasta / arroz / ensalada — y platillo
fuerte) buscando el mejor equilibrio nutricional entre ambos. El proyecto
está pensado para crecer con el tiempo: empieza con un motor de
recomendación **basado en reglas nutricionales**, y su arquitectura ya deja
un lugar preparado para, más adelante, entrenar un **modelo de Machine
Learning** con los datos (recetas, combinaciones, feedback) que se vayan
acumulando.

## Roadmap del proyecto

1. **Fase 1 — Fundación (actual)**
   - Base de datos local (SQLite) de recetas con info nutricional aproximada.
   - Importador desde la API pública [TheMealDB](https://www.themealdb.com/api.php).
   - Carga manual de recetas propias vía CLI.
   - Motor de menús por reglas (balance de proteína / carbohidrato / grasa /
     fibra, evitar repetir ingrediente principal, variar categorías).
   - GUI de escritorio (CustomTkinter) para navegar recetas y generar menús.
2. **Fase 2 — Más datos y variedad**
   - Sumar más fuentes (scraping de sitios de recetas en español, más carga
     manual, otras APIs).
   - Registrar feedback del usuario sobre los menús generados (le gustó /
     no le gustó, lo cocinó, etc.) — esto es el dataset de entrenamiento
     futuro.
   - Enriquecer info nutricional (usar una tabla de composición de
     alimentos para calcular macros desde ingredientes, no solo
     aproximaciones).
3. **Fase 3 — Machine Learning**
   - Con datos + feedback acumulados, entrenar un modelo de recomendación
     (empezando simple: similitud/collaborative filtering; luego, si el
     volumen de datos lo justifica, un modelo más sofisticado).
   - El módulo `src/ml/` ya tiene la interfaz (`MenuRecommender`) que el
     motor de reglas implementa hoy — el modelo de ML deberá implementar la
     misma interfaz para poder sustituir o complementar las reglas sin
     romper el resto de la app.
4. **Fase 4 — Otras plataformas**
   - Una vez validada la lógica en escritorio, explorar web y/o móvil.

## Estructura del proyecto

```
recetario_ai/
  data/                     # base de datos SQLite (se genera al correr el proyecto)
  src/
    db.py                   # conexión y esquema de la base de datos
    models.py               # dataclasses: Recipe, Ingredient, NutritionInfo, Menu
    core/
      nutrition.py          # heurísticas de clasificación nutricional
      menu_engine.py        # motor de menús basado en reglas (implementa MenuRecommender)
    importers/
      themealdb_importer.py # importa recetas desde TheMealDB
      manual_import.py      # CLI para agregar recetas a mano
      seed_data.py          # dataset inicial curado a mano (offline, sin internet)
    ml/
      recommender_base.py   # interfaz MenuRecommender que el motor de reglas y el futuro ML deben cumplir
    gui/
      app.py                # aplicación de escritorio (CustomTkinter)
  scripts/
    setup_db.py             # crea la base de datos y la puebla (seed + TheMealDB si hay internet)
  tests/
    test_menu_engine.py
  requirements.txt
  README.md
```

## Cómo correrlo

```bash
python -m venv venv
source venv/bin/activate        # en Windows: venv\Scripts\activate
pip install -r requirements.txt

# Crear y poblar la base de datos
python scripts/setup_db.py

# Abrir la app de escritorio
python -m src.gui.app
```

`scripts/setup_db.py` primero carga un set de recetas curadas a mano
(offline) y, si detecta conexión a internet, además importa recetas desde
TheMealDB automáticamente. Si quieres forzar solo el importador de
TheMealDB: `python -m src.importers.themealdb_importer`.

## Agregar tus propias recetas

```bash
python -m src.importers.manual_import
```

Te va a preguntar nombre, categoría (sopa/pasta/arroz/ensalada/platillo
fuerte), ingredientes principales y macros aproximados (o los puedes dejar
en blanco y calcularlos después).

## Cómo decide los menús el motor de reglas

Para cada receta se guarda una categoría (`starter` o `main`) y macros
aproximados (proteína, carbohidratos, grasa, fibra, calorías). El motor:

1. Elige un platillo de tipo `starter` (sopa, pasta, arroz, ensalada) y uno
   `main` (platillo fuerte).
2. Calcula el total combinado de macros del menú.
3. Puntúa la combinación según qué tan cerca está de un rango objetivo de
   balance (por ejemplo, no que ambos tiempos sean altos en carbohidrato sin
   proteína suficiente, o dos platillos muy pesados en grasa).
4. Evita repetir el mismo ingrediente principal en ambos tiempos (p.ej.
   sopa de pollo + pollo a la plancha) para dar variedad, salvo que el
   usuario lo permita explícitamente.
5. Devuelve las mejores N combinaciones ordenadas por puntaje.

Este mismo contrato (`MenuRecommender.recommend(...)`) es el que un modelo
de ML deberá cumplir en el futuro, así que cuando llegue ese momento se
puede intercambiar sin tocar la GUI ni el resto de la app.
