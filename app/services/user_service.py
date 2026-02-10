from uuid import UUID
import logging
import structlog
from app.models.user import UserModel
from app.schemas.user import UserCreate, UserUpdate
from app.repositories.user_repository import UserRepository
from sqlalchemy.exc import IntegrityError
from app.services.user_errors import (
    UserNotFound,
    UserByEmailNotFound,
    EmailAlreadyExists,
    EmailAlreadyHasBeenTaken
)


logger = structlog.getLogger()

class UserService:
    def __init__(
        self, 
        repository: UserRepository
    ):
        self.repository = repository

    async def create_user(
        self, 
        data: UserCreate
    ) -> UserModel:
        user = UserModel(email=data.email, full_name=data.full_name)
        try:
            created = await self.repository.create_user(user)

            await self.repository.session.commit()

        except IntegrityError as e:
            await self.repository.session.rollback()
            raise EmailAlreadyExists(data.email) from e
        
        except Exception as e:
            await self.repository.session.rollback()
            raise e
        
        logger.info(
            "user.created", 
            user_id=str(user.id), 
            email=user.email
        )
        return created

    async def get_user(
        self, 
        user_id: UUID
    ) -> UserModel:
        user = await self.repository.get_by_id(user_id)

        if user is None:
            raise UserNotFound(user_id)
        
        return user

    async def get_user_by_email(
        self, 
        email: str
    ) -> UserModel:
        user = await self.repository.get_by_email(email)
        
        if user is None:
            raise UserByEmailNotFound(email)
        
        return user
    
    async def get_all_users(self) -> list[UserModel]:
        return await self.repository.get_all()


    async def update_user(
        self, 
        user_id: UUID, 
        data: UserUpdate
    ) -> UserModel:
        user = await self.get_user(user_id)

        patch = data.model_dump(exclude_unset=True)
        for k, v in patch.items():
            setattr(user, k, v)

        try:
            updated_user = await self.repository.update(user)
            await self.repository.session.commit()
            
        except IntegrityError as e:
            await self.repository.session.rollback()
            if "email" in str(e):
                 raise EmailAlreadyHasBeenTaken(data.email) from e
            raise e
            
        except Exception:
            await self.repository.session.rollback()
            raise
        
        logger.info(
            "user.updated",
            user_id=str(user.id),
            fields=list(patch.keys())
        )
        return updated_user
        

    async def delete_user(
        self, 
        user_id: UUID
    ) -> None:
        try:
            deleted = await self.repository.delete_by_id(user_id)
        
            if not deleted:
                raise UserNotFound(user_id)
            
        except Exception:
            await self.repository.session.rollback()
            raise
        
        logger.info("user.deleted", user_id=str(user_id))

        