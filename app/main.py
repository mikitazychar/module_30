from fastapi import Depends, FastAPI, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from . import crud, dependencies, models, schemas
from .database import Base, engine

app = FastAPI(
    title="Cookbook API",
    description="""
    API сервиса кулинарной книги.

    Возможности:
    - Получение списка рецептов
    - Просмотр детального рецепта
    - Создание нового рецепта
    """,
    version="1.0.0",
)


@app.on_event("startup")
async def startup():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)


@app.get(
    "/recipes",
    response_model=list[schemas.RecipeListItem],
    summary="Список всех рецептов",
)
async def get_recipes(
    session: AsyncSession = Depends(dependencies.get_session),
):
    """
    Возвращает список рецептов.

    Сортировка:
    1. По количеству просмотров (по убыванию)
    2. По времени приготовления (по возрастанию)
    """
    return await crud.get_recipes(session)


@app.get(
    "/recipes/{recipe_id}",
    response_model=schemas.RecipeDetail,
    summary="Детальный рецепт",
)
async def get_recipe(
    recipe_id: int,
    session: AsyncSession = Depends(dependencies.get_session),
):
    """
    Возвращает детальную информацию о рецепте.

    Каждый запрос увеличивает счётчик просмотров.
    """
    recipe = await crud.get_recipe_by_id(session, recipe_id)
    if not recipe:
        raise HTTPException(status_code=404, detail="Рецепт не найден")

    return {
        **recipe.__dict__,
        "ingredients": recipe.ingredients.split(", "),
    }


@app.post(
    "/recipes",
    response_model=schemas.RecipeDetail,
    status_code=201,
    summary="Создание рецепта",
)
async def create_recipe(
    recipe: schemas.RecipeCreate,
    session: AsyncSession = Depends(dependencies.get_session),
):
    """
    Создаёт новый рецепт.
    """
    db_recipe = models.Recipe(
        title=recipe.title,
        cook_time=recipe.cook_time,
        ingredients=", ".join(recipe.ingredients),
        description=recipe.description,
    )
    result = await crud.create_recipe(session, db_recipe)

    return {
        **result.__dict__,
        "ingredients": recipe.ingredients,
    }
