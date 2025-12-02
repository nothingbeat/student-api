from pydantic import BaseModel
from typing import List, Optional

class StudentBase(BaseModel):
    name: str

class StudentCreate(StudentBase):
    pass

class Student(StudentBase):
    id: int
    group_id: Optional[int] = None

    class Config:
        from_attributes = True

class GroupBase(BaseModel):
    name: str

class GroupCreate(GroupBase):
    pass

class Group(GroupBase):
    id: int
    students: List[Student] = []

    class Config:
        from_attributes = True

class StudentTransfer(BaseModel):
    from_group_id: int
    to_group_id: int