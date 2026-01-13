from fastapi.testclient import TestClient

def test_create_user(client: TestClient):
    response = client.post("/api/users/", json={"username": "newuser", "email": "new@example.com", "password": "secure"})
    assert response.status_code == 201
    data = response.json()
    assert data["email"] == "new@example.com"
    assert "id" in data

def test_read_users(client: TestClient):
    client.post("/api/users/", json={"username": "u1", "email": "u1@e.com", "password": "p"})
    response = client.get("/api/users/")
    assert response.status_code == 200
    assert len(response.json()) >= 1

def test_create_user_duplicate_email(client: TestClient):
    payload = {"username": "dup", "email": "dup@example.com", "password": "p"}
    client.post("/api/users/", json=payload)
    response = client.post("/api/users/", json=payload)
    assert response.status_code == 400

def test_create_category(client: TestClient):
    response = client.post("/api/categories/", json={"name": "Toys"})
    assert response.status_code == 201
    assert response.json()["name"] == "Toys"

def test_create_product_success(client: TestClient):
    # Setup category
    client.post("/api/categories/", json={"name": "Tech"})
    # Create product
    response = client.post("/api/products/", json={"name": "Laptop", "price": 1000.0, "category_id": 1})
    assert response.status_code == 201
    assert response.json()["name"] == "Laptop"

def test_create_product_invalid_category(client: TestClient):
    response = client.post("/api/products/", json={"name": "Ghost", "price": 10.0, "category_id": 999})
    assert response.status_code == 400

def test_create_order_success(client: TestClient):
    # Setup user
    client.post("/api/users/", json={"username": "buyer", "email": "buyer@e.com", "password": "p"})
    # Create order
    response = client.post("/api/orders/", json={"user_id": 1, "total_amount": 55.5})
    assert response.status_code == 201
    assert response.json()["status"] == "pending"

def test_create_order_invalid_user(client: TestClient):
    response = client.post("/api/orders/", json={"user_id": 999, "total_amount": 55.5})
    assert response.status_code == 400

def test_create_review_success(client: TestClient):
    # Setup user and category and product
    client.post("/api/users/", json={"username": "reviewer", "email": "r@e.com", "password": "p"})
    client.post("/api/categories/", json={"name": "Books"})
    client.post("/api/products/", json={"name": "Novel", "price": 20.0, "category_id": 1})
    
    response = client.post("/api/reviews/", json={"user_id": 1, "product_id": 1, "rating": 5, "comment": "Good"})
    assert response.status_code == 201
    assert response.json()["rating"] == 5

def test_get_nonexistent_user(client: TestClient):
    response = client.get("/api/users/999")
    assert response.status_code == 404

def test_delete_user(client: TestClient):
    client.post("/api/users/", json={"username": "del", "email": "del@e.com", "password": "p"})
    response = client.delete("/api/users/1")
    assert response.status_code == 204
    assert client.get("/api/users/1").status_code == 404
