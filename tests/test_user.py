from fastapi.testclient import TestClient
from main import app
from src.api.v1.users import users_db

client = TestClient(app)

# Копия для тестов
test_users = [
    {"id": 1, "name": "Alice", "email": "alice@mail.com"},
    {"id": 2, "name": "Bob", "email": "bob@mail.com"},
]

def setup_function():
    """Перед каждым тестом восстанавливаем исходные данные"""
    users_db.clear()
    users_db.extend([
        {"id": 1, "name": "Alice", "email": "alice@mail.com"},
        {"id": 2, "name": "Bob", "email": "bob@mail.com"},
    ])

def test_get_existed_user():
    """Получение существующего пользователя"""
    response = client.get("/api/v1/user", params={"email": "alice@mail.com"})
    assert response.status_code == 200
    assert response.json() == {"id": 1, "name": "Alice", "email": "alice@mail.com"}

def test_get_unexisted_user():
    """Получение несуществующего пользователя"""
    response = client.get("/api/v1/user", params={"email": "no@mail.com"})
    assert response.status_code == 404
    assert response.json() == {"detail": "User not found"}

def test_create_user_with_valid_email():
    """Создание пользователя с уникальной почтой"""
    response = client.post(
        "/api/v1/user",
        json={"name": "Test", "email": "test@mail.com"}
    )
    assert response.status_code == 201
    assert isinstance(response.json(), int)

def test_create_user_with_invalid_email():
    """Создание пользователя с почтой, которую использует другой пользователь"""
    response = client.post(
        "/api/v1/user",
        json={"name": "Test", "email": users_db[0]["email"]}
    )
    assert response.status_code == 409

def test_delete_user():
    """Удаление пользователя"""
    # Сначала создаём пользователя
    client.post(
        "/api/v1/user",
        json={"name": "ToDelete", "email": "todelete@mail.com"}
    )
    # Потом удаляем
    response = client.delete("/api/v1/user", params={"email": "todelete@mail.com"})
    assert response.status_code == 204
