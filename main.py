from typing import Optional, List
from fastapi import FastAPI, Path,Query
from pydantic import BaseModel

from api import users
from api import courses
from api import sections

app = FastAPI(
    title="Fastapi demo backend",
    description="LMS for managing students and courses",
    version="0.116.1",
    contact={
        "name": "Serhii Ovsiuk",
        "email": "sovsiuk@gmail.com",
    },
    license_info={
        "name": "Apache 2.0",
    },
)

app.include_router(users.router, prefix="/users", tags=["users"])
app.include_router(courses.router, prefix="/courses", tags=["courses"])
app.include_router(sections.router, prefix="/sections", tags=["sections"])


# users = []


# class User(BaseModel):
#     email: str
#     is_active: bool
#     bio: Optional[str] = None


# @router.get("/users", response_model=List[User])
# async def get_users():
#     return users


# @router.post("/users")
# async def cerate_user(user: User, email:str):
#     user = User(email=email, is_active=False)
#     users.append(user)
#     return user


# @router.get("/users/{user_id}")
# async def get_user(
#     user_id: int = Path(..., description="User's id", gt=2),
#     q: str = Query(None, max_length=5, description="User's status"),
#     ):
#     return {"user": users[user_id], "query": q,}