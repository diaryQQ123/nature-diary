from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from datetime import datetime

from database import get_db
from models import User
from schemas import UserResponse, UserCreate, UserUpdate

router = APIRouter(prefix="/api/users", tags=["users"])


@router.get("/", response_model=List[UserResponse])
def get_users(
    skip: int = 0,
    limit: int = 20,
    category: Optional[str] = None,
    db: Session = Depends(get_db)
):
    query = db.query(User)
    if category:
        query = query.filter(User.category == category)
    Users = query.order_by(User.create_time.desc()).offset(skip).limit(limit).all()
    return Users


@router.get("/{User_id}", response_model=UserResponse)
def get_User(User_id: int, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == User_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="记录不存在")
    return user


@router.post("/", response_model=UserResponse, status_code=201)
def create_User(user_data: UserCreate, db: Session = Depends(get_db)):
    db_User = User(
        openid=user_data.openid,
        nickname=user_data.nickname,
        avatar_url=user_data.avatar_url,
        bio=user_data.bio,
    )
    db.add(db_User)
    db.commit()
    db.refresh(db_User)
    return db_User


@router.put("/{User_id}", response_model=UserResponse)
def update_User(
    User_id: int,
    user_data: UserUpdate,
    db: Session = Depends(get_db)
):
    db_User = db.query(User).filter(User.id == User_id).first()
    if not db_User:
        raise HTTPException(status_code=404, detail="记录不存在")
    
    update_data = user_data.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_User, key, value)
    
    db.commit()
    db.refresh(db_User)
    return db_User
