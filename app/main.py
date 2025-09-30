from fastapi import FastAPI
from app.core.config import settings
from app.db import models
from app.db.session import engine
from app.api import auth_router, users_router
from app.middleware import AuthMiddleware


# Create DB tables if not using migrations in dev. When using Alembic, you can omit this.

app = FastAPI(title=settings.PROJECT_NAME)


# Register middleware
app.add_middleware(AuthMiddleware)


# Include routers
app.include_router(auth_router)
app.include_router(users_router)


@app.get("/")
def root():
    return {"hello": "world"}