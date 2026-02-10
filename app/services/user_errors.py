from __future__ import annotations
from typing import Any
from uuid import UUID
from fastapi import status

class AppError(Exception):
    code = "APP_ERROR"

    def __init__(self, message: str, details: dict[str, Any] | None = None):
        super().__init__(message)
        self.details = details or {}


class BadRequestError(AppError):
    status_code = status.HTTP_400_BAD_REQUEST
    code = "BAD_REQUEST"


class UnauthorizedError(AppError):
    status_code = status.HTTP_401_UNAUTHORIZED
    code = "UNAUTHORIZED"


class ForbiddenError(AppError):
    status_code = status.HTTP_403_FORBIDDEN
    code = "FORBIDDEN"


class NotFoundError(AppError):
    status_code = status.HTTP_404_NOT_FOUND
    code = "NOT_FOUND"


class ConflictError(AppError):
    status_code = status.HTTP_409_CONFLICT
    code = "CONFLICT"


class InternalServerError(AppError):
    status_code = status.HTTP_500_INTERNAL_SERVER_ERROR
    code = "INTERNAL_SERVER_ERROR"


class ServiceUnavailableError(AppError):
    status_code = status.HTTP_503_SERVICE_UNAVAILABLE
    code = "SERVICE_UNAVAILABLE"


class UserNotFound(NotFoundError):
    code = "USER_NOT_FOUND"

    def __init__(self, user_id: UUID):
        super().__init__("User not found", {"user_id": str(user_id)})


class UserByEmailNotFound(NotFoundError):
    code = "USER_BY_EMAIL_NOT_FOUND"

    def __init__(self, email: str):
        super().__init__("User not found", {"email": email})


class EmailAlreadyExists(ConflictError):
    code = "EMAIL_ALREADY_EXISTS"

    def __init__(self, email: str):
        super().__init__("This email already exists", {"email": email})


class EmailAlreadyHasBeenTaken(ConflictError):
    code = "EMAIL_ALREADY_HAS_BEEN_TAKEN"

    def __init__(self, email: str):
        super().__init__("This email has already been taken", {"email": email})