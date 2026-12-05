from database import Base
from sqlalchemy import Column, Integer, VARCHAR, String,Float
class Student(Base):
    __tablename__="students"
    id=Column(Integer,primary_key=True,index=True)
    name=Column(String(50),nullable=False)
    age=Column(Integer,nullable=False)
    gender=Column(String(20),nullable=False)
    course=Column(String(15),nullable=False)
    marks=Column(Float,nullable=False)