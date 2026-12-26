
import logging

from fastapi import FastAPI, HTTPException

from app.models import RecipeRequest
from app.gemini_service import generate_recipe


logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(
    title="Cookify API",
    description="AI-powered personalized recipe generation API",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "Cookify API is running!"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy"
    }


@app.post("/generate-recipe")
def generate_recipe_endpoint(request: RecipeRequest):

    try:
        recipe = generate_recipe(request)

        return {
            "success": True,
            "recipe": recipe.model_dump()
        }

    except Exception:
        logger.exception("Recipe generation failed")

        raise HTTPException(
            status_code=502,
            detail="Unable to generate recipe. Please try again."
        )
