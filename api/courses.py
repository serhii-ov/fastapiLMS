from fastapi import APIRouter
from typing import List, Optional
from pydantic import BaseModel

router = APIRouter()

@router.get("/courses",)
async def read_courses():
    return {"courses": []}


@router.post("/users")
async def cerate_course_api():
    return "Course created"


@router.get("/courses/{id}")
async def read_course():
    return {"course": "course details"}


@router.patch("/courses/{id}")
async def update_course():
    return {"course": "course details"}

@router.delete("/courses/{id}")
async def delete_course():
    return {"course": "course details"}
