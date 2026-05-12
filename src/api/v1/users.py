from fastapi import APIRouter, HTTPException, status
from pydantic import BaseModel, EmailStr

router = APIRouter(tags=["users"])

class UserCreate(BaseModel):
    name: str
    email: str

class UserResponse(BaseModel):
    id: int
    name: str
    email: str

# Временное хранилище
users_db = [
    {"id": 1, "name": "Alice", "email": "alice@mail.com"},
    {"id": 2, "name": "Bob", "email": "bob@mail.com"},
]

@router.get("/users")
async def get_users():
    return users_db

@router.get("/user", response_model=UserResponse)
async def get_user(email: str):
    for user in users_db:
        if user["email"] == email:
            return user
    raise HTTPException(status_code=404, detail="User not found")

@router.post("/user", status_code=201)
async def create_user(user: UserCreate):
    for u in users_db:
        if u["email"] == user.email:
            raise HTTPException(status_code=409, detail="User already exists")
    new_id = max(u["id"] for u in users_db) + 1
    new_user = {"id": new_id, "name": user.name, "email": user.email}
    users_db.append(new_user)
    return new_id

@router.delete("/user", status_code=204)
async def delete_user(email: str):
    for i, user in enumerate(users_db):
        if user["email"] == email:
            del users_db[i]
            return
    raise HTTPException(status_code=404, detail="User not found")
