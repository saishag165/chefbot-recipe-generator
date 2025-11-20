# ChefBot — AI Recipe Generator (Offline-first)

ChefBot is a recipe generator that helps you create recipes from the ingredients you already have.
This version uses a local recipe database (`recipes.json`). An AI mode is scaffolded for future integration.
Run with:
```
python main.py
```

Features:
- Ingredient parsing
- Cuisine/difficulty/diet filters
- Offline recipe selection based on ingredient overlap
- Save favorite recipes to `favorites.json`

Files:
- `main.py` — user interface
- `recipe_engine.py` — offline recipe engine
- `recipes.json` — sample recipes database
