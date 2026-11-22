from sqlalchemy import Boolean, Column, Integer, String, Text, DateTime, Float
from sqlalchemy.sql import func
from database import Base


class Record(Base):
    __tablename__ = "records"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(200), nullable=False)
    category = Column(String(50), nullable=False)
    description = Column(Text, nullable=True)
    cover_image = Column(String(500), nullable=True)
    location = Column(String(200), nullable=True)
    weather = Column(String(50), nullable=True)
    latitude = Column(Float, nullable=True)
    longitude = Column(Float, nullable=True)
    likes = Column(Integer, default=0)
    create_time = Column(DateTime, server_default=func.now())
    update_time = Column(DateTime, onupdate=func.now())
    is_liked = Column(Boolean, default=False)


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    openid = Column(String(100), unique=True, index=True)
    nickname = Column(String(100), default="自然爱好者")
    avatar_url = Column(String(500), nullable=True)
    bio = Column(String(200), nullable=True)
    create_time = Column(DateTime, server_default=func.now())
