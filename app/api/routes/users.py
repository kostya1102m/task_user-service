from uuid import UUID
from fastapi import APIRouter, Depends
from starlette import status

from app.schemas.user import UserCreate, UserUpdate, UserResponse, UserAuthResponse
from app.services.user_service import UserService
from app.api.dependencies import get_user_service
from pydantic import ValidationError

router = APIRouter(prefix="/users", tags=["Users"])


@router.post("", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
async def create_user(
    payload: UserCreate, 
    service: UserService = Depends(get_user_service)
):
    return await service.create_user(payload)

@router.get("", response_model=list[UserResponse], status_code=status.HTTP_200_OK)
async def get_users(
    service: UserService = Depends(get_user_service)
):
    return await service.get_all_users()

@router.get("/{user_id}", response_model=UserResponse, status_code=status.HTTP_200_OK)
async def get_user(
    user_id: UUID, 
    service: UserService = Depends(get_user_service)
):
    return await service.get_user(user_id)


@router.get("/by-email/", response_model=UserAuthResponse, status_code=status.HTTP_200_OK)
async def get_user_by_email(
    email: str, 
    service: UserService = Depends(get_user_service)
):
    user = await service.get_user_by_email(email)
    return UserAuthResponse(id=user.id, is_active=user.is_active)


@router.patch("/{user_id}", response_model=UserResponse, status_code=status.HTTP_200_OK)
async def update_user(
    user_id: UUID, 
    payload: UserUpdate, 
    service: UserService = Depends(get_user_service)
):
    return await service.update_user(user_id, payload)


@router.delete("/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_user(
    user_id: UUID, 
    service: UserService = Depends(get_user_service)
):
    return await service.delete_user(user_id)