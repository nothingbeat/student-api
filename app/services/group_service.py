from sqlalchemy.orm import Session
from fastapi import HTTPException
from app import crud, schemas

class GroupService:
    @staticmethod
    def create_group(db: Session, group: schemas.GroupCreate):
        return crud.create_group(db=db, group=group)

    @staticmethod
    def get_group(db: Session, group_id: int):
        db_group = crud.get_group(db, group_id=group_id)
        if db_group is None:
            raise HTTPException(status_code=404, detail="Group not found")
        return db_group

    @staticmethod
    def get_groups(db: Session, skip: int = 0, limit: int = 100):
        return crud.get_groups(db, skip=skip, limit=limit)

    @staticmethod
    def delete_group(db: Session, group_id: int):
        db_group = crud.delete_group(db, group_id=group_id)
        if db_group is None:
            raise HTTPException(status_code=404, detail="Group not found")
        return db_group

    @staticmethod
    def get_group_students(db: Session, group_id: int):
        students = crud.get_students_by_group(db, group_id=group_id)
        return students