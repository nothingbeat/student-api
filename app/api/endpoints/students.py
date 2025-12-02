from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from app.database import get_db
from app import schemas
from app.services.student_service import StudentService

router = APIRouter()

@router.post("/", response_model=schemas.Student)
def create_student(student: schemas.StudentCreate, db: Session = Depends(get_db)):
    return StudentService.create_student(db=db, student=student)

@router.get("/{student_id}", response_model=schemas.Student)
def read_student(student_id: int, db: Session = Depends(get_db)):
    return StudentService.get_student(db=db, student_id=student_id)

@router.get("/", response_model=List[schemas.Student])
def read_students(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return StudentService.get_students(db=db, skip=skip, limit=limit)

@router.delete("/{student_id}", response_model=schemas.Student)
def delete_student(student_id: int, db: Session = Depends(get_db)):
    return StudentService.delete_student(db=db, student_id=student_id)

@router.post("/{student_id}/group/{group_id}", response_model=schemas.Student)
def add_student_to_group(student_id: int, group_id: int, db: Session = Depends(get_db)):
    return StudentService.add_to_group(db=db, student_id=student_id, group_id=group_id)

@router.delete("/{student_id}/group", response_model=schemas.Student)
def remove_student_from_group(student_id: int, db: Session = Depends(get_db)):
    return StudentService.remove_from_group(db=db, student_id=student_id)

@router.put("/{student_id}/transfer", response_model=schemas.Student)
def transfer_student(student_id: int, transfer: schemas.StudentTransfer, db: Session = Depends(get_db)):
    return StudentService.transfer_student(
        db=db, 
        student_id=student_id, 
        from_group_id=transfer.from_group_id, 
        to_group_id=transfer.to_group_id
    )