from sqlalchemy.orm import Session
from app import models

# Student CRUD operations
def get_student(db: Session, student_id: int):
    return db.query(models.Student).filter(models.Student.id == student_id).first()

def get_students(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Student).offset(skip).limit(limit).all()

def create_student(db: Session, student):
    db_student = models.Student(name=student.name)
    db.add(db_student)
    db.commit()
    db.refresh(db_student)
    return db_student

def delete_student(db: Session, student_id: int):
    db_student = db.query(models.Student).filter(models.Student.id == student_id).first()
    if db_student:
        db.delete(db_student)
        db.commit()
    return db_student

# Group CRUD operations
def get_group(db: Session, group_id: int):
    return db.query(models.Group).filter(models.Group.id == group_id).first()

def get_groups(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Group).offset(skip).limit(limit).all()

def create_group(db: Session, group):
    db_group = models.Group(name=group.name)
    db.add(db_group)
    db.commit()
    db.refresh(db_group)
    return db_group

def delete_group(db: Session, group_id: int):
    db_group = db.query(models.Group).filter(models.Group.id == group_id).first()
    if db_group:
        db.delete(db_group)
        db.commit()
    return db_group

def add_student_to_group(db: Session, student_id: int, group_id: int):
    student = get_student(db, student_id)
    if student:
        student.group_id = group_id
        db.commit()
        db.refresh(student)
    return student

def remove_student_from_group(db: Session, student_id: int):
    student = get_student(db, student_id)
    if student:
        student.group_id = None
        db.commit()
        db.refresh(student)
    return student

def get_students_by_group(db: Session, group_id: int):
    return db.query(models.Student).filter(models.Student.group_id == group_id).all()

def transfer_student(db: Session, student_id: int, from_group_id: int, to_group_id: int):
    student = get_student(db, student_id)
    if student and student.group_id == from_group_id:
        student.group_id = to_group_id
        db.commit()
        db.refresh(student)
    return student