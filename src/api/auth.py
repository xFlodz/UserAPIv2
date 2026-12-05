from fastapi import APIRouter, Depends, status, HTTPException

from src.core.exceptions import InvalidDataError, InvalidRefreshTokenError
from src.schemas.auth import TokensResponse, UserLoginRequest, RefreshTokenRequest, AccessTokenResponse
from src.core.dependencies import get_current_user, get_auth_service
from src.services.auth import AuthService

router = APIRouter()

@router.post('/login', response_model=TokensResponse)
async def login(data: UserLoginRequest, service: AuthService = Depends(get_auth_service)) -> TokensResponse:
    try:
        return await service.login(data)

    except InvalidDataError as e:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail=str(e))

@router.post('/refresh', response_model=AccessTokenResponse)
async def login(data: RefreshTokenRequest, service: AuthService = Depends(get_auth_service)) -> AccessTokenResponse:
    try:
        return await service.refresh(data)

    except InvalidRefreshTokenError as e:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail=str(e))