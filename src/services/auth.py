from src.models.user import User
from src.core.jwt import create_access_token, create_refresh_token, decode_token
from src.schemas.auth import RefreshTokenRequest, AccessTokenResponse, AccessTokenRequest, UserLoginRequest, TokensResponse
from src.repositories.user import UserRepository
from src.core.exceptions import InvalidDataError, InvalidRefreshTokenError, InvalidAccessTokenError
from src.utils.security import verify_password


class AuthService:
    def __init__(self, repository: UserRepository):
        self.repository = repository

    async def login(self, data: UserLoginRequest) -> TokensResponse:

        user = await self.repository.get_by_email(data.email)
        if not user:
            raise InvalidDataError('Неверный логин или пароль')

        is_valid = verify_password(data.password.get_secret_value(), user.password_hash, user.password_salt)
        if not is_valid:
            raise InvalidDataError('Неверный логин или пароль')

        access_token = create_access_token(user.id)
        refresh_token = create_refresh_token(user.id)

        return TokensResponse(access_token=access_token, refresh_token=refresh_token)

    async def refresh(self, data: RefreshTokenRequest) -> AccessTokenResponse:
        payload = decode_token(data.refresh_token.get_secret_value())
        user_id = int(payload['sub'])

        user = await self.repository.get_by_id(user_id)
        if not user:
            raise InvalidRefreshTokenError('Неверный Refresh токен')

        access_token = create_access_token(user.id)

        return AccessTokenResponse(access_token=access_token)

    async def get_current_user(self, data: AccessTokenRequest) -> User:
        payload = decode_token(data.access_token)
        user_id = payload['user_id']

        user = await self.repository.get_by_id(user_id)
        if not user:
            raise InvalidAccessTokenError('Неверный Access токен')

        return user



