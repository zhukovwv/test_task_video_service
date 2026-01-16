from datetime import datetime, timedelta
from typing import Literal

from pydantic import BaseModel, Field


class VideoCreate(BaseModel):
    video_path: str = Field(..., min_length=1)
    start_time: datetime
    duration: timedelta
    camera_number: int = Field(..., gt=0)
    location: str = Field(..., min_length=1)

class VideoStatusUpdate(BaseModel):
    status: Literal["new", "transcoded", "recognized"]

class VideoOut(VideoCreate):
    id: int
    status: str
    created_at: datetime

    class Config:
        from_attributes = True
