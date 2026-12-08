import requests

BASE_URL = "https://petstore.swagger.io/v2"
HEADERS = {"accept": "application/json", "Content-Type": "application/json"}


def test_post_create_pet():
    payload = {
        "id": 12345,
        "name": "Rex",
        "status": "available"
    }
    response = requests.post(f"{BASE_URL}/pet", json=payload, headers=HEADERS)
    print(response.status_code)
    print(response.json())
    assert response.status_code == 200, f"status code: expected - 200, actual - {response.status_code}"
    data = response.json()
    assert data["id"] == 12345
    assert data["name"] == "Rex"
    assert data["status"] == "available"


def test_get_pet_by_id():
    pet_id = 12345
    response = requests.get(f"{BASE_URL}/pet/{pet_id}", headers=HEADERS)
    print(response.status_code)
    print(response.json())
    assert response.status_code == 200, f"status code: expected - 200, actual - {response.status_code}"
    data = response.json()
    assert data["id"] == pet_id
    assert isinstance(data["id"], int)


def test_put_update_pet():
    payload = {
        "id": 12345,
        "name": "Rex Updated",
        "status": "sold"
    }
    response = requests.put(f"{BASE_URL}/pet", json=payload, headers=HEADERS)
    print(response.status_code)
    print(response.json())
    assert response.status_code == 200, f"status code: expected - 200, actual - {response.status_code}"
    data = response.json()
    assert data["name"] == "Rex Updated"
    assert data["status"] == "sold"


def test_delete_pet():
    pet_id = 12345
    response = requests.delete(f"{BASE_URL}/pet/{pet_id}", headers=HEADERS)
    print(response.status_code)
    print(response.text)
    assert response.status_code == 200, f"status code: expected - 200, actual - {response.status_code}"
