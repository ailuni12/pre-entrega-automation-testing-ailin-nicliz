import requests

BASE_URL = "https://jsonplaceholder.typicode.com/posts"


def test_obtener_post():
    response = requests.get(f"{BASE_URL}/1", timeout=10)

    assert response.status_code == 200
    post = response.json()
    assert post["id"] == 1
    assert {"userId", "id", "title", "body"} <= post.keys()


def test_crear_post():
    payload = {
        "title": "Post de prueba",
        "body": "Contenido de prueba",
        "userId": 1,
    }

    response = requests.post(BASE_URL, json=payload, timeout=10)

    assert response.status_code == 201
    post_creado = response.json()
    assert post_creado["title"] == payload["title"]
    assert post_creado["body"] == payload["body"]
    assert post_creado["userId"] == payload["userId"]
    assert "id" in post_creado


def test_eliminar_post():
    response = requests.delete(f"{BASE_URL}/1", timeout=10)

    assert response.status_code == 200
    assert response.json() == {}

def test_obtener_post_inexistente():
    response = requests.get(f"{BASE_URL}/999999", timeout=10)

    assert response.status_code == 404