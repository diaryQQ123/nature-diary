from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime


class RecordBase(BaseModel):
    title: str
    category: str
    description: Optional[str] = None
    cover_image: Optional[str] = Field(default=None, alias="coverImage")
    location: Optional[str] = None
    weather: Optional[str] = None
    is_liked: Optional[bool] = None
    create_time: Optional[datetime] = Field(default=None, alias="createTime")
    update_time: Optional[datetime] = Field(default=None, alias="updateTime")

    class Config:
        populate_by_name = True  # 同时支持字段名和 alias


class RecordCreate(RecordBase):
    latitude: Optional[float] = None
    longitude: Optional[float] = None


class RecordUpdate(BaseModel):
    title: Optional[str] = None
    category: Optional[str] = None
    description: Optional[str] = None
    cover_image: Optional[str] = Field(default=None, alias="coverImage")
    location: Optional[str] = None
    weather: Optional[str] = None
    is_liked: Optional[bool] = Field(default=None, alias="isLiked")
    likes: Optional[int] = None

    class Config:
        populate_by_name = True  # 同时支持字段名和 alias


class RecordResponse(RecordBase):
    id: int
    likes: int
    latitude: Optional[float] = None
    longitude: Optional[float] = None
    create_time: datetime
    cover_image: Optional[str] = None

    class Config:
        from_attributes = True


class UserBase(BaseModel):
    openid: str
    nickname: Optional[str] = "自然爱好者"
    avatar_url: Optional[str] = None
    bio: Optional[str] = None


class UserCreate(UserBase):
    pass


class UserUpdate(UserBase):
    pass


class UserResponse(UserBase):
    id: int
    create_time: datetime

    class Config:
        from_attributes = True
