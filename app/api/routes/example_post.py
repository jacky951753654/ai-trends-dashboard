from typing import List

from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter()


class ExampleRequest(BaseModel):
    data: List[str]


@router.post("/ex2")
async def example2(req: ExampleRequest):
    return {"router": "example-2", "data": req.data}
