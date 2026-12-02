from sqlalchemy.dialects.postgresql import insert
from sqlalchemy.ext.asyncio import AsyncSession

from src.schemas.user import UserCreate
from src.models.user import User


class UserRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def create(self,
                     data: UserCreate) -> User | None:

        stmt = insert(User).values(
            **data.model_dump()
        ).on_conflict_do_nothing().returning(User)

        result = await self.session.execute(stmt)

        return result.scalar_one_or_none()

