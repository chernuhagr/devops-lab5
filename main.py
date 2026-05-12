from fastapi import FastAPI
from src.api.v1 import users

app = FastAPI(title="User API", version="1.0.0")
app.include_router(users.router, prefix="/api/v1")
