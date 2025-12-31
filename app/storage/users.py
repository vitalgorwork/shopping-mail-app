from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.models import User


async def get_user_by_email(
    session: AsyncSession,
    email: str,
) -> User | None:
    result = await session.execute(select(User).where(User.email == email))
    return result.scalar_one_or_none()


async def create_user(
    session: AsyncSession,
    email: str,
    inbox_email: str,
) -> User:
    user = User(
        email=email,
        inbox_email=inbox_email,
    )

    session.add(user)
    try:
        await session.commit()
    except Exception:
        await session.rollback()
        raise

    await session.refresh(user)
    return user
