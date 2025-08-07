from recipes_db import get_relevant_recipes
from granite_client import get_granite_response
import os
from dotenv import load_dotenv

load_dotenv()

def generate_recipe_from_ingredients(ingredients, diet=None):
    retrieved = get_relevant_recipes(ingredients)
    
    context = "\n".join([
        f"{r['name']}: {r['ingredients']} → {r['instructions']}" for r in retrieved
    ])

    prompt = f"""
    You are a smart cooking assistant. Use ONLY the following ingredients: {ingredients}.
    {f"User is {diet}." if diet else ""}

    Reference recipes:
    {context}

    Create a NEW step-by-step recipe using only the listed ingredients.
    Include:
    1. Recipe name
    2. Estimated cooking time
    3. Clear step-by-step instructions
    4. One substitution suggestion (e.g., if an ingredient is missing)
    5. One practical cooking tip

    Keep the response under 150 words.
    """

    response = get_granite_response(prompt)
    return response

# === TEST ===
if __name__ == "__main__":
    print("🍳 Recipe Preparation Agent (IBM Granite + RAG)")
    print("Enter ingredients you have (e.g., eggs, tomatoes, bread):")
    user_input = input().strip()
    
    print("Dietary preference (vegan, gluten-free, none):")
    diet = input().strip()
    diet = diet if diet.lower() != "none" else None

    print("\n🔍 Retrieving relevant recipes...\n")
    result = generate_recipe_from_ingredients(user_input, diet)
    
    print("✅ YOUR CUSTOM RECIPE:\n")
    print(result)