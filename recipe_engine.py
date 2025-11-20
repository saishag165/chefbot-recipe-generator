import json
import random

class RecipeEngine:
    def __init__(self, recipes_path="recipes.json"):
        with open(recipes_path, "r") as f:
            self.recipes = json.load(f)

    def score_recipe(self, recipe, available_ingredients):
        # Count how many recipe ingredients appear in available_ingredients
        if not available_ingredients:
            return 0
        recipe_ings = [ing.lower() for ing in recipe["ingredients"]]
        avail = [a.lower() for a in available_ingredients]
        matches = sum(1 for r in recipe_ings if any(r in a or a in r for a in avail))
        # score = fraction of ingredients matched
        return matches / max(len(recipe_ings), 1)

    def filter_recipes(self, cuisine=None, difficulty=None, diet=None):
        results = self.recipes
        if cuisine:
            results = [r for r in results if r.get("cuisine","").lower() == cuisine.lower()]
        if difficulty:
            results = [r for r in results if r.get("difficulty","").lower() == difficulty.lower()]
        if diet and diet.lower() != "none":
            results = [r for r in results if r.get("diet","").lower() == diet.lower()]
        return results

    def generate_recipe_offline(self, available_ingredients, cuisine=None, difficulty=None, diet=None):
        candidates = self.filter_recipes(cuisine, difficulty, diet)
        if not candidates:
            return None
        # If no ingredients provided, show a random candidate
        if not available_ingredients:
            return random.choice(candidates)
        # Score candidates by ingredient overlap
        scored = [(self.score_recipe(r, available_ingredients), r) for r in candidates]
        # pick highest score, tie-breaker random among top
        scored.sort(key=lambda x: x[0], reverse=True)
        top_score = scored[0][0]
        if top_score == 0:
            # no matching ingredients, but return a small suggestion (best candidate)
            return scored[0][1]
        top_candidates = [r for score, r in scored if score == top_score]
        return random.choice(top_candidates)
