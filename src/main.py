from contextlib import asynccontextmanager

from fastapi import FastAPI

from src.database import engine
from src.settings import settings
from src.videos.models import Base
from src.videos.router import router as videos_router


@asynccontextmanager
async def lifespan(src: FastAPI):
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield
    await engine.dispose()


app = FastAPI(
    title=settings.APP_NAME,
    lifespan=lifespan,
)

app.include_router(videos_router)
