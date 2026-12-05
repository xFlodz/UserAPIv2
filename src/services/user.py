from sqlalchemy.ext.asyncio import AsyncSession

from src.core.exceptions import UserAlreadyExistsError
from src.utils.security import hash_password
from src.models.user import User
from src.repositories.user import UserRepository
from src.schemas.user import UserRegisterRequest, UserCreate


class UserService:
    def __init__(self, session: AsyncSession, repository: UserRepository):
        self.session = session
        self.repository = repository

    async def register(self, data: UserRegisterRequest) -> User:
        try:
            password_hash, password_salt = hash_password(data.password.get_secret_value())
            user_data = UserCreate(**data.model_dump(),
                                   password_hash=password_hash,
                                   password_salt=password_salt,
                                   is_approved=False)

            user = await self.repository.create(user_data)
            if user is None:
                raise UserAlreadyExistsError('Пользователь уже существует')
            await self.session.commit()

        except Exception:
            await self.session.rollback()
            raise

        return user





