from fastapi import APIRouter, Depends, HTTPException, Query
from typing import List, Optional
from datetime import datetime
from sqlalchemy.ext.asyncio import AsyncSession

from src.database import get_db
from . import crud, schemas

router = APIRouter(prefix="/videos", tags=["Videos"])

@router.post("", response_model=schemas.VideoOut)
async def create(video: schemas.VideoCreate, db: AsyncSession = Depends(get_db)):
    return await crud.create_video(db, video)

@router.get("", response_model=list[schemas.VideoOut])
async def list_videos(
    status: Optional[List[str]] = Query(None),
    camera_number: Optional[List[int]] = Query(None),
    location: Optional[List[str]] = Query(None),
    start_time_from: Optional[datetime] = None,
    start_time_to: Optional[datetime] = None,
    db: AsyncSession = Depends(get_db),
):
    return await crud.get_videos(db, locals())

@router.get("/{video_id}", response_model=schemas.VideoOut)
async def get(video_id: int, db: AsyncSession = Depends(get_db)):
    video = await crud.get_video(db, video_id)
    if not video:
        raise HTTPException(404, "Video not found")
    return video

@router.patch("/{video_id}/status", response_model=schemas.VideoOut)
async def update_status(video_id: int, data: schemas.VideoStatusUpdate, db: AsyncSession = Depends(get_db)):
    video = await crud.get_video(db, video_id)
    if not video:
        raise HTTPException(404, "Video not found")

    video.status = data.status
    await db.commit()
    await db.refresh(video)
    return video
