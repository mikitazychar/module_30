from sqlalchemy import Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column

from .database import Base


class Recipe(Base):
    """
    Модель рецепта.

    - id: уникальный идентификатор
    - title: название блюда
    - cook_time: время приготовления в минутах
    - ingredients: список ингредиентов (строкой)
    - description: текст рецепта
    - views: количество просмотров
    """

    __tablename__ = "recipes"

    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(255), nullable=False)
    cook_time: Mapped[int] = mapped_column(Integer, nullable=False)
    ingredients: Mapped[str] = mapped_column(Text, nullable=False)
    description: Mapped[str] = mapped_column(Text, nullable=False)
    views: Mapped[int] = mapped_column(Integer, default=0)
