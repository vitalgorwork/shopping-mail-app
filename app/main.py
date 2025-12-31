from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.api.routes import router
from app.db.session import Base, engine


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Создаём таблицы при старте приложения
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield
    # Здесь позже можно будет добавить shutdown-логику (если понадобится)


app = FastAPI(
    title="Shopping Mail App",
    version="0.1.0",
    lifespan=lifespan,
)

# Подключаем роуты
app.include_router(router)


@app.get("/")
def health_check():
    return {"status": "ok"}
