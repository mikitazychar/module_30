from typing import List

from pydantic import BaseModel, Field


# тут прописаны igonre для mypy
class RecipeBase(BaseModel):
    title: str = Field(..., example="Борщ")  # type: ignore
    cook_time: int = Field(..., example=90)  # type: ignore
    ingredients: List[str] = Field(...,
                                   example=["Свёкла", "Капуста",
                                            "Мясо"])  # type: ignore
    description: str = Field(...,
                             example="Пошаговый рецепт борща.")  # type: ignore


class RecipeCreate(RecipeBase):
    pass


class RecipeListItem(BaseModel):
    id: int
    title: str
    cook_time: int
    views: int

    class Config:
        from_attributes = True


class RecipeDetail(RecipeBase):
    id: int
    views: int

    class Config:
        from_attributes = True
