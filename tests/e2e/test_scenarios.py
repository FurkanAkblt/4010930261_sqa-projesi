from fastapi.testclient import TestClient

def test_scenario_1_complete_purchase_flow(client: TestClient):
    """Register -> Create Category -> Create Product -> Create Order"""
    # 1. Register User
    u_resp = client.post("/api/users/", json={"username": "shopper", "email": "shop@e.com", "password": "123"})
    assert u_resp.status_code == 201
    user_id = u_resp.json()["id"]

    # 2. Create Category
    c_resp = client.post("/api/categories/", json={"name": "Gaming"})
    assert c_resp.status_code == 201
    
    # 3. Create Product
    p_resp = client.post("/api/products/", json={"name": "Console", "price": 500, "category_id": 1})
    assert p_resp.status_code == 201

    # 4. Create Order
    o_resp = client.post("/api/orders/", json={"user_id": user_id, "total_amount": 500})
    assert o_resp.status_code == 201
    assert o_resp.json()["status"] == "pending"

def test_scenario_2_review_flow(client: TestClient):
    """Register -> Product exists -> User Reviews Product -> Verify Review"""
    # Setup
    client.post("/api/categories/", json={"name": "Books"})
    client.post("/api/products/", json={"name": "Book1", "price": 10, "category_id": 1})
    
    # 1. Register
    u_resp = client.post("/api/users/", json={"username": "critic", "email": "critic@e.com", "password": "123"})
    user_id = u_resp.json()["id"]

    # 2. Review
    r_resp = client.post("/api/reviews/", json={"user_id": user_id, "product_id": 1, "rating": 5, "comment": "Masterpiece"})
    assert r_resp.status_code == 201

    # 3. List reviews
    l_resp = client.get("/api/reviews/")
    assert len(l_resp.json()) == 1
    assert l_resp.json()[0]["comment"] == "Masterpiece"

def test_scenario_3_product_management_flow(client: TestClient):
    """Create Category -> Add Products -> Update Product -> Delete Product"""
    # 1. Category
    client.post("/api/categories/", json={"name": "Furniture"})
    
    # 2. Add Products
    p1 = client.post("/api/products/", json={"name": "Chair", "price": 50, "category_id": 1}).json()
    p2 = client.post("/api/products/", json={"name": "Table", "price": 100, "category_id": 1}).json()

    # 3. Update Product
    u_resp = client.put(f"/api/products/{p1['id']}", json={"name": "Comfy Chair", "price": 60, "category_id": 1})
    assert u_resp.json()["name"] == "Comfy Chair"

    # 4. Delete Product
    d_resp = client.delete(f"/api/products/{p2['id']}")
    assert d_resp.status_code == 204
    
    # 5. Verify list
    list_resp = client.get("/api/products/")
    names = [p["name"] for p in list_resp.json()]
    assert "Comfy Chair" in names
    assert "Table" not in names

def test_scenario_4_user_lifecycle(client: TestClient):
    """Register -> Update Profile -> Check Profile -> Delete Account"""
    # 1. Register
    u = client.post("/api/users/", json={"username": "life", "email": "life@e.com", "password": "123"}).json()
    uid = u["id"]

    # 2. Update
    up_resp = client.put(f"/api/users/{uid}", json={"username": "life_updated", "email": "life@e.com", "password": "123"})
    assert up_resp.json()["username"] == "life_updated"

    # 3. Delete
    client.delete(f"/api/users/{uid}")
    
    # 4. Verify 404
    assert client.get(f"/api/users/{uid}").status_code == 404

def test_scenario_5_order_cancellation_flow(client: TestClient):
    """User makes order -> Checks it -> Deletes it (cancellation)"""
    # 1. Register
    u = client.post("/api/users/", json={"username": "buyer2", "email": "b2@e.com", "password": "123"}).json()
    uid = u["id"]
    
    # 2. Create Order
    client.post("/api/orders/", json={"user_id": uid, "total_amount": 100})
    
    # Check order exists
    assert len(client.get("/api/orders/").json()) == 1
    
    # Delete (Cancel)
    client.delete("/api/orders/1")
    
    # Check empty
    assert len(client.get("/api/orders/").json()) == 0
