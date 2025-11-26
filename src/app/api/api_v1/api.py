from fastapi import APIRouter
from app.domains.users import router as users
from app.domains.items import router as items
api_router = APIRouter()
api_router.include_router(users.router, prefix="/users", tags=["users"])
api_router.include_router(items.router, prefix="/items", tags=["items"])
