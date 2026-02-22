from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from .models import Recipe


async def get_recipes(session: AsyncSession):
    """
    Получить список рецептов,
    отсортированный по просмотрам и времени приготовления.
    """
    stmt = select(Recipe).order_by(Recipe.views.desc(), Recipe.cook_time.asc())
    result = await session.execute(stmt)
    return result.scalars().all()


async def get_recipe_by_id(session: AsyncSession, recipe_id: int):
    """
    Получить рецепт по ID и увеличить счётчик просмотров.
    """
    recipe = await session.get(Recipe, recipe_id)
    if recipe:
        recipe.views += 1
        await session.commit()
    return recipe


async def create_recipe(session: AsyncSession, recipe: Recipe):
    session.add(recipe)
    await session.commit()
    await session.refresh(recipe)
    return recipe
