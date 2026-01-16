from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from .models import Video


async def create_video(db: AsyncSession, data):
    video = Video(**data.dict())
    db.add(video)
    await db.commit()
    await db.refresh(video)
    return video

async def get_video(db: AsyncSession, video_id: int):
    result = await db.execute(select(Video).where(Video.id == video_id))
    return result.scalar_one_or_none()

async def get_videos(db: AsyncSession, filters):
    query = select(Video)

    if filters.get("status"):
        query = query.where(Video.status.in_(filters["status"]))
    if filters.get("camera_number"):
        query = query.where(Video.camera_number.in_(filters["camera_number"]))
    if filters.get("location"):
        query = query.where(Video.location.in_(filters["location"]))
    if filters.get("start_time_from"):
        query = query.where(Video.start_time >= filters["start_time_from"])
    if filters.get("start_time_to"):
        query = query.where(Video.start_time <= filters["start_time_to"])

    result = await db.execute(query)
    return result.scalars().all()
