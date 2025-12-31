from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.session import get_async_session
from app.schemas.user import UserCreate, UserResponse
from app.storage.users import (
    create_user,
    get_user_by_email,
)

router = APIRouter()


@router.post(
    "/register",
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED,
)
async def register_user(
    user: UserCreate,
    session: AsyncSession = Depends(get_async_session),
):
    # Проверяем, существует ли пользователь
    existing_user = await get_user_by_email(session, user.email)
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="User already exists",
        )

    # Генерируем inbox email
    username = user.email.split("@")[0]
    inbox_email = f"{username}@shoppingmail.app"

    # Создаём пользователя
    new_user = await create_user(
        session=session,
        email=user.email,
        inbox_email=inbox_email,
    )

    # ✅ ВАЖНО: правильный способ для Pydantic v2
    return UserResponse.model_validate(new_user)


@router.get(
    "/users/{email}",
    response_model=UserResponse,
)
async def get_user(
    email: str,
    session: AsyncSession = Depends(get_async_session),
):
    user = await get_user_by_email(session, email)

    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found",
        )

    return UserResponse.model_validate(user)
