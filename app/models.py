
from pydantic import BaseModel, Field


# Request Models

class RecipeRequest(BaseModel):
    ingredients: list[str] = Field(min_length=1)
    cuisine: str = Field(min_length=1, max_length=50)
    diet: str = Field(min_length=1, max_length=50)
    cooking_time: int = Field(default=30, gt=0, le=300)


# Response Models

class RecipeIngredient(BaseModel):
    name: str
    quantity: str
    from_user_input: bool


class NutritionEstimate(BaseModel):
    calories_per_serving: int
    protein_g: float
    carbohydrates_g: float
    fat_g: float


class Recipe(BaseModel):
    name: str
    description: str
    prep_time_minutes: int
    cooking_time_minutes: int
    difficulty: str
    servings: int
    ingredients: list[RecipeIngredient]
    instructions: list[str]
    nutrition: NutritionEstimate
