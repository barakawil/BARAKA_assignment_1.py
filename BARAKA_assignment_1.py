#filename: BARAKA_assignment_1.py
#Description: Recipe Creator and Manager Program

class Recipe:
    def __init__(self, name, category,ingredients, instructions):
        self.name = "muffins Cake"
        self.category = "Dessert"
        self.ingredients = ["flour","salt","milk","cooking oil", "sugar", "eggs"]
        self.instructions ="Mix all and bake."

    def __str__(self):
        return f"{self.name} ({self. category}) - Ingredients: {', '.join(self.ingredients)}"

class RecipeManager:
    def __init__(self):
        self.recipes = []
    def add_recipe_(self, recipe):
        """Add a new recipe."""
        self.recipes.append(recipe)
    
    def get_by_category(self, category):
        """Return the recipe that match the given category."""
        return[r for r in self.recipes if r.category.lower() in [i.lower() for i in r.ingredients]]

    def  get_by_ingredient(self, ingredient):
        """Return recipe that include a specific ingredient."""
        return [r for r in self.recipes if ingredient.lower() in [i.lower() for i in r.ingredients]]
    def list_all(self):
        """list all recipes"""
        return self.recipes
#exmaple usage
if __name__ == "__main__":
    #create some recipes
    cake = Recipe(
        "muffins cake",
        "Dessert",
        ["flour","salt","cooking oil", "milk","sugar", "eggs"],
        "Mix all and bake for 30 mins at 180c.",
    )

    chicken_soup = Recipe(
        "chicken Soup",
        "soup",
        ["chicken","cooking oil", "tomatoes","carrots", "onion", "garlic","greenpaper", "water"],
        "Boil all ingredients for 1 hour."
    )

# Create a manager and add recipes
manager = RecipeManager()
manager.add_recipe_(cake)
manager.add_recipe_(chicken_soup)

#Display results
print("All Recipes:")
for r in manager.list_all():
    print(r)
print("\nDesserts:")
for r in manager.get_by_category("dessert"):
    print(r)
print("\nRecipes with chicken:")
for r in manager.get_by_ingredient("chicken"):
    print(r)
    
