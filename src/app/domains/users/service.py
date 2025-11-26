from typing import Optional
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.security import get_password_hash, verify_password
from app.domains.users.models import User
from app.domains.users.repository import UserRepository
from app.domains.users.schemas import UserCreate, UserUpdate

class UserService:
    def __init__(self, session: AsyncSession):
        self.repository = UserRepository(session)

    async def get(self, id: int) -> Optional[User]:
        return await self.repository.get(id)

    async def get_by_email(self, email: str) -> Optional[User]:
        return await self.repository.get_by_email(email)

    async def create(self, obj_in: UserCreate) -> User:
        hashed_password = get_password_hash(obj_in.password)
        return await self.repository.create(obj_in, hashed_password)

    async def authenticate(self, email: str, password: str) -> Optional[User]:
        user = await self.get_by_email(email)
        if not user:
            return None
        if not verify_password(password, user.hashed_password):
            return None
        return user
