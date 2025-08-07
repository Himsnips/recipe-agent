import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

RECIPES = [
    {
        "name": "Tomato Egg Scramble",
        "ingredients": "eggs, tomatoes, oil, salt, pepper",
        "instructions": "1. Chop tomatoes. 2. Beat eggs. 3. Fry tomatoes, add eggs, scramble. 4. Season."
    },
    {
        "name": "Grilled Cheese Sandwich",
        "ingredients": "bread, cheese, butter",
        "instructions": "1. Butter bread. 2. Add cheese. 3. Grill until golden."
    },
    {
        "name": "Garlic Rice",
        "ingredients": "rice, garlic, oil, salt",
        "instructions": "1. Cook rice. 2. Sauté minced garlic in oil. 3. Mix with rice."
    },
    {
        "name": "Vegetable Stir Fry",
        "ingredients": "carrot, onion, soy sauce, oil",
        "instructions": "1. Slice veggies. 2. Stir fry in oil. 3. Add soy sauce."
    }
]

def get_relevant_recipes(user_ingredients, top_k=2):
    user_ingredients = user_ingredients.lower()
    scores = []
    for recipe in RECIPES:
        recipe_ing = recipe["ingredients"]
        common = len(set(user_ingredients.split()) & set(recipe_ing.split(",")))
        total = len(set(recipe_ing.split(",")))
        score = common / total if total > 0 else 0
        scores.append((recipe, score))
    
    scores.sort(key=lambda x: x[1], reverse=True)
    return [rec for rec, _ in scores[:top_k]]