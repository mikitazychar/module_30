from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_create_and_get_recipe_sync():
    response = client.post(
        "/recipes",
        json={
            "title": "Тестовый омлет",
            "cook_time": 10,
            "ingredients": ["Яйца", "Молоко", "Соль"],
            "description": "Быстрый завтрак",
        },
    )
    assert response.status_code == 201
    data = response.json()
    recipe_id = data["id"]
    assert data["title"] == "Тестовый омлет"

    response = client.get(f"/recipes/{recipe_id}")
    assert response.status_code == 200
    data = response.json()
    assert data["views"] == 1
    assert data["title"] == "Тестовый омлет"

    response = client.get(f"/recipes/{recipe_id}")
    data = response.json()
    assert data["views"] == 2
