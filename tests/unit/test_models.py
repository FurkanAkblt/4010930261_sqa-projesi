import pytest
from pydantic import ValidationError
from app import schemas

# --- User Schema Tests ---

def test_user_create_valid():
    user = schemas.UserCreate(username="testuser", email="test@example.com", password="password123")
    assert user.username == "testuser"
    assert user.email == "test@example.com"
    assert user.password == "password123"

def test_user_create_invalid_email_type():
    with pytest.raises(ValidationError):
        schemas.UserCreate(username="testuser", email=123, password="password123")

def test_user_response_model():
    user = schemas.User(id=1, username="test", email="t@t.com", is_active=True)
    assert user.id == 1
    assert user.is_active is True

# --- Category Schema Tests ---

def test_category_create_valid():
    cat = schemas.CategoryCreate(name="Electronics")
    assert cat.name == "Electronics"

def test_category_create_missing_name():
    with pytest.raises(ValidationError):
        schemas.CategoryCreate()

def test_category_response_model():
    cat = schemas.Category(id=10, name="Books")
    assert cat.id == 10
    assert cat.name == "Books"

# --- Product Schema Tests ---

def test_product_create_valid():
    prod = schemas.ProductCreate(name="Phone", price=999.99, category_id=1)
    assert prod.price == 999.99

def test_product_create_invalid_price_type():
    with pytest.raises(ValidationError):
        schemas.ProductCreate(name="Phone", price="expensive", category_id=1)

def test_product_default_description_is_none():
    prod = schemas.ProductCreate(name="Phone", price=10.0, category_id=1)
    assert prod.description is None

# --- Order Schema Tests ---

def test_order_create_valid():
    order = schemas.OrderCreate(user_id=1, total_amount=50.0)
    assert order.status == "pending"

def test_order_create_custom_status():
    order = schemas.OrderCreate(user_id=1, total_amount=50.0, status="shipped")
    assert order.status == "shipped"

def test_order_missing_user_id():
    with pytest.raises(ValidationError):
        schemas.OrderCreate(total_amount=50.0)

# --- Review Schema Tests ---

def test_review_create_valid():
    review = schemas.ReviewCreate(user_id=1, product_id=2, rating=5)
    assert review.rating == 5

def test_review_create_invalid_rating_type():
    with pytest.raises(ValidationError):
        schemas.ReviewCreate(user_id=1, product_id=2, rating="five")

def test_review_optional_comment():
    review = schemas.ReviewCreate(user_id=1, product_id=2, rating=5, comment="Great!")
    assert review.comment == "Great!"

# --- Additional Logic Tests ---

def test_user_base_schema_validation():
    user = schemas.UserBase(username="u", email="e")
    assert user.username == "u"

def test_product_base_schema_validation():
     # Validating that required fields are indeed required
     with pytest.raises(ValidationError):
         schemas.ProductBase(name="Partial")
