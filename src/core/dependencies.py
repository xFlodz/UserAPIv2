from fastapi import Depends, status, HTTPException
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.ext.asyncio import AsyncSession

from src.models.user import User
from src.services.auth import AuthService
from src.core.database import get_session
from src.repositories.user import UserRepository
from src.services.user import UserService

bearer_scheme = HTTPBearer(
    bearerFormat='JWT',
    auto_error=False
)

def get_user_repository(session: AsyncSession = Depends(get_session)) -> UserRepository:
    return UserRepository(session)

def get_user_service(session: AsyncSession = Depends(get_session), repository: UserRepository = Depends(get_user_repository)) -> UserService:
    return UserService(session, repository)

def get_auth_service(repository: UserRepository = Depends(get_user_repository)) -> AuthService:
    return AuthService(repository)

def get_current_user(service: AuthService = Depends(get_auth_service), credentials: HTTPAuthorizationCredentials = Depends(bearer_scheme)) -> User:

    if not credentials:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED)

    return service.get_current_user(credentials.credentials)