from typing import List, Optional
from pydantic import BaseModel
from fastapi import APIRouter, Path, Query

router = APIRouter()

users = []


class User(BaseModel):
    email: str
    is_active: bool
    bio: Optional[str] = None


@router.get("/users", response_model=List[User])
async def get_users():
    return users


@router.post("/users")
async def cerate_user(user: User):
    users.append(user)
    return "User created"


@router.get("/users/{user_id}")
async def get_user(user_id: int):
    return {"user": users[user_id],}
