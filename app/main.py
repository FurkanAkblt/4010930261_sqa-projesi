from fastapi import FastAPI
from .database import engine, Base
from .routers import users, categories, products, orders, reviews

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="SQA Term Project API",
    description="REST API for Software Quality Assurance course project",
    version="1.0.0",
    docs_url="/api-docs", # As requested in requirements
    openapi_url="/api/openapi.json"
)

app.include_router(users.router)
app.include_router(categories.router)
app.include_router(products.router)
app.include_router(orders.router)
app.include_router(reviews.router)

@app.get("/")
def read_root():
    return {"message": "Welcome to SQA Term Project API"}
