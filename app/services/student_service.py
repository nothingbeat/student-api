from sqlalchemy.orm import Session
from fastapi import HTTPException
from app import crud, schemas

class StudentService:
    @staticmethod
    def create_student(db: Session, student: schemas.StudentCreate):
        return crud.create_student(db=db, student=student)

    @staticmethod
    def get_student(db: Session, student_id: int):
        db_student = crud.get_student(db, student_id=student_id)
        if db_student is None:
            raise HTTPException(status_code=404, detail="Student not found")
        return db_student

    @staticmethod
    def get_students(db: Session, skip: int = 0, limit: int = 100):
        return crud.get_students(db, skip=skip, limit=limit)

    @staticmethod
    def delete_student(db: Session, student_id: int):
        db_student = crud.delete_student(db, student_id=student_id)
        if db_student is None:
            raise HTTPException(status_code=404, detail="Student not found")
        return db_student

    @staticmethod
    def add_to_group(db: Session, student_id: int, group_id: int):
        db_student = crud.add_student_to_group(db, student_id=student_id, group_id=group_id)
        if db_student is None:
            raise HTTPException(status_code=404, detail="Student not found")
        return db_student

    @staticmethod
    def remove_from_group(db: Session, student_id: int):
        db_student = crud.remove_student_from_group(db, student_id=student_id)
        if db_student is None:
            raise HTTPException(status_code=404, detail="Student not found")
        return db_student

    @staticmethod
    def transfer_student(db: Session, student_id: int, from_group_id: int, to_group_id: int):
        db_student = crud.transfer_student(db, student_id=student_id, from_group_id=from_group_id, to_group_id=to_group_id)
        if db_student is None:
            raise HTTPException(status_code=404, detail="Student not found or not in specified group")
        return db_student