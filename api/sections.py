from fastapi import APIRouter

router = APIRouter()


@router.get("/sections",)
async def read_sections():
    return {"sections": []}


@router.get("/sections")
async def read_section_content_blocks():
    return "Section created"


@router.get("/sections/id")
async def read_content_block():
    return {"section": "section details"}
