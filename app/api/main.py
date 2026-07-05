from fastapi import APIRouter

from app.api.routes import example_get, example_post

api_router = APIRouter()
api_router.include_router(example_get.router)
api_router.include_router(example_post.router)
