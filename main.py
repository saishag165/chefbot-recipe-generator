"""
ChefBot — AI Recipe Generator (Offline-first)
Run: python main.py
This simple version supports an offline recipe engine using a local recipes.json database.
The "AI" mode is scaffolded but not implemented (placeholder).
"""

from recipe_engine import RecipeEngine
import json

def prompt_list(prompt_text):
    raw = input(prompt_text).strip()
    if not raw:
        return []
    # split by comma
    return [item.strip().lower() for item in raw.split(",") if item.strip()]

def main():
    print("Welcome to ChefBot — AI Recipe Generator (Offline)")
    engine = RecipeEngine("recipes.json")

    while True:
        print("\nEnter the ingredients you have (comma-separated), or press Enter to list all recipes:")
        ingredients = prompt_list("Ingredients: ")

        cuisine = input("Preferred cuisine (optional): ").strip().lower()
        difficulty = input("Difficulty (easy/medium/hard or leave blank): ").strip().lower()
        diet = input("Diet preference (vegetarian/vegan/none or leave blank): ").strip().lower()

        mode = input("Mode (offline/ai) [offline]: ").strip().lower() or "offline"

        if mode == "ai":
            print("\n[AI mode selected] — This demo does not call the real ChatGPT API.\n"
                  "In a full version you could enable AI generation here. For now we fall back to the offline engine.\n")
            recipe = engine.generate_recipe_offline(ingredients, cuisine, difficulty, diet)
        else:
            recipe = engine.generate_recipe_offline(ingredients, cuisine, difficulty, diet)

        if recipe is None:
            print("\nNo recipes found. Try different ingredients or remove filters.")
        else:
            print("\n🍽 Recipe:", recipe["name"])
            print("🕒 Time:", recipe.get("time", "unknown"))
            print("🥗 Diet:", recipe.get("diet", "none").title())
            print("\nIngredients:")
            for ing in recipe["ingredients"]:
                print("-", ing)
            print("\nSteps:")
            for i, step in enumerate(recipe["steps"], start=1):
                print(f"{i}. {step}")

        # After showing recipe, ask user what to do
        action = input("\nOptions: [g]enerate again, [s]ave recipe to favorites, [q]uit: ").strip().lower()
        if action == "q":
            print("Goodbye — happy cooking!")
            break
        elif action == "s":
            favorites_file = "favorites.json"
            try:
                with open(favorites_file, "r") as f:
                    favorites = json.load(f)
            except FileNotFoundError:
                favorites = []
            if recipe:
                favorites.append(recipe)
                with open(favorites_file, "w") as f:
                    json.dump(favorites, f, indent=2)
                print(f"Saved '{recipe['name']}' to {favorites_file}.")
            else:
                print("No recipe to save.")
        # else loop repeats (generate again)

if __name__ == "__main__":
    main()
