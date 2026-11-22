from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from datetime import datetime

from database import get_db
from models import Record
from schemas import RecordCreate, RecordUpdate, RecordResponse

router = APIRouter(prefix="/api/records", tags=["records"])


@router.get("/", response_model=List[RecordResponse])
def get_records(
    skip: int = 0,
    limit: int = 20,
    category: Optional[str] = None,
    db: Session = Depends(get_db)
):
    query = db.query(Record)
    if category:
        query = query.filter(Record.category == category)
    records = query.order_by(Record.create_time.desc()).offset(skip).limit(limit).all()
    return records


@router.get("/{record_id}", response_model=RecordResponse)
def get_record(record_id: int, db: Session = Depends(get_db)):
    record = db.query(Record).filter(Record.id == record_id).first()
    if not record:
        raise HTTPException(status_code=404, detail="记录不存在")
    return record


@router.post("/", response_model=RecordResponse, status_code=201)
def create_record(record: RecordCreate, db: Session = Depends(get_db)):
    db_record = Record(
        title=record.title,
        category=record.category,
        description=record.description,
        cover_image=record.cover_image,
        location=record.location,
        weather=record.weather,
        latitude=record.latitude,
        longitude=record.longitude,
        create_time=record.create_time
    )
    db.add(db_record)
    db.commit()
    db.refresh(db_record)
    return db_record


@router.put("/{record_id}", response_model=RecordResponse)
def update_record(
    record_id: int,
    record: RecordUpdate,
    db: Session = Depends(get_db)
):
    db_record = db.query(Record).filter(Record.id == record_id).first()
    if not db_record:
        raise HTTPException(status_code=404, detail="记录不存在")
    
    update_data = record.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_record, key, value)
    
    db.commit()
    db.refresh(db_record)
    return db_record


@router.delete("/{record_id}", status_code=204)
def delete_record(record_id: int, db: Session = Depends(get_db)):
    db_record = db.query(Record).filter(Record.id == record_id).first()
    if not db_record:
        raise HTTPException(status_code=404, detail="记录不存在")
    
    db.delete(db_record)
    db.commit()
    return None


@router.post("/{record_id}/like", response_model=RecordResponse)
def like_record(record_id: int, db: Session = Depends(get_db)):
    db_record = db.query(Record).filter(Record.id == record_id).first()
    if not db_record:
        raise HTTPException(status_code=404, detail="记录不存在")
    
    db_record.likes += 1
    db.commit()
    db.refresh(db_record)
    return db_record


@router.get("/calendar/{year}/{month}", response_model=List[RecordResponse])
def get_records_by_month(
    year: int,
    month: int,
    db: Session = Depends(get_db)
):
    from datetime import datetime
    start_date = datetime(year, month, 1)
    if month == 12:
        end_date = datetime(year + 1, 1, 1)
    else:
        end_date = datetime(year, month + 1, 1)
    
    records = db.query(Record).filter(
        Record.create_time >= start_date,
        Record.create_time < end_date
    ).order_by(Record.create_time.desc()).all()
    
    return records
