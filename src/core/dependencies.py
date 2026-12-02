from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from src.core.database import get_session
from src.repositories.user import UserRepository
from src.services.user import UserService


def get_user_repository(session: AsyncSession = Depends(get_session)) -> UserRepository:
    return UserRepository(session)

def get_user_service(session: AsyncSession = Depends(get_session), repository: UserRepository = Depends(get_user_repository)) -> UserService:
    return UserService(session, repository)

