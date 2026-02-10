from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, delete
from uuid import UUID

from app.models.user import UserModel

class UserRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def create_user(
        self, 
        user: UserModel
    ) -> UserModel:
        self.session.add(user)
        await self.session.flush()
        return user
        
    async def get_by_id(
        self, 
        user_id: UUID
    ) -> UserModel | None:
        stmt = select(UserModel).where(UserModel.id == user_id)
        result = await self.session.execute(stmt)
        return result.scalars().first()
    
    async def get_by_email(
        self, 
        email: str
    ) -> UserModel | None:
        stmt = select(UserModel).where(UserModel.email == email)
        result = await self.session.execute(stmt)
        return result.scalars().first()
        
    async def get_all(self) -> list[UserModel]:
        stmt = select(UserModel)
        result = await self.session.execute(stmt)
        return result.scalars().all()
        
    async def delete_by_id(
        self, 
        user_id: UUID
    ) -> bool:
        stmt = delete(UserModel).where(UserModel.id == user_id)
        result = await self.session.execute(stmt)
        return (result.rowcount or 0) > 0 # if rowcount > 0 then user was deleted (returns 1)
    
    async def update(
        self, 
        user: UserModel
    ) -> UserModel:
        self.session.add(user)
        await self.session.flush()
        return user
        