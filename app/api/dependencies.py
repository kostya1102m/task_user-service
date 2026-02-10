from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.session import get_session
from app.repositories.user_repository import UserRepository
from app.services.user_service import UserService


def get_user_service(
    session: AsyncSession = Depends(get_session)
    ) -> UserService:
    repo = UserRepository(session)
    return UserService(repo)