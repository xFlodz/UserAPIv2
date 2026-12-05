from fastapi import APIRouter

from src.api.users import router as user_router
from src.api.auth import router as auth_router

router = APIRouter()

router.include_router(user_router, tags=['users'], prefix='/api/users')
router.include_router(auth_router, tags=['auth'], prefix='/api/auth')


__all__ = ['router']




