
import os
import logging
from pathlib import Path

from dotenv import load_dotenv
from google import genai
from google.genai import types

from app.models import Recipe, RecipeRequest


logger = logging.getLogger(__name__)

# Load environment variables from backend root
BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY is missing")

client = genai.Client(api_key=api_key)


def generate_recipe(request: RecipeRequest) -> Recipe:

    prompt = f"""
    You are a professional chef and recipe assistant.

    Generate one delicious and practical recipe using
    the following user preferences:

    Available ingredients: {", ".join(request.ingredients)}

    Cuisine: {request.cuisine}

    Dietary preference: {request.diet}

    Maximum cooking time: {request.cooking_time} minutes.

    IMPORTANT RULES:

    1. Respect the dietary preference strictly.
    2. Use the user's available ingredients as the main ingredients.
    3. You may include common pantry staples if necessary.
    4. Clearly distinguish user-provided ingredients from
       additional ingredients.
    5. Keep the cooking time within the requested limit.
    6. Provide realistic ingredient quantities.
    7. Instructions must be clear and sequential.
    8. Nutrition values must be reasonable estimates,
       not presented as laboratory-verified values.
    9. Do not invent ingredients that violate the diet.
    """

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt,
        config=types.GenerateContentConfig(
            response_mime_type="application/json",
            response_schema=Recipe
        )
    )

    recipe = response.parsed

    if recipe is None:
        recipe = Recipe.model_validate_json(response.text)

    return recipe
