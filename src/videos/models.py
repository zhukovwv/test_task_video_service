from sqlalchemy import String, Integer, DateTime, Interval
from sqlalchemy.orm import Mapped, mapped_column, DeclarativeBase
from sqlalchemy.sql import func


class Base(DeclarativeBase):
    pass


class Video(Base):
    __tablename__ = "videos"

    id: Mapped[int] = mapped_column(primary_key=True)
    video_path: Mapped[str] = mapped_column(String, nullable=False)
    start_time: Mapped[DateTime] = mapped_column(DateTime, nullable=False)
    duration: Mapped[Interval] = mapped_column(Interval, nullable=False)
    camera_number: Mapped[int] = mapped_column(Integer, nullable=False)
    location: Mapped[str] = mapped_column(String, nullable=False)
    status: Mapped[str] = mapped_column(String, default="new")
    created_at: Mapped[DateTime] = mapped_column(DateTime, server_default=func.now())
