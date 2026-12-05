from fastapi import FastAPI,Depends,HTTPException
from database import get_db, engine
from sqlalchemy.orm import Session
import model
from pydantic import BaseModel

app = FastAPI(title="STUDENT API")

class StudentCreate(BaseModel):
    id:int
    name:str
    age:int
    gender:str
    course:str
    marks:float

@app.post("/student")
def create_student(student:StudentCreate,db:Session=Depends(get_db)):
    new_student=model.Student(
        name=student.name,
        age=student.age,
        gender=student.gender,
        course=student.course,
        marks=student.marks
    )
    db.add(new_student)
    db.commit()
    db.refresh(new_student)
    return new_student

@app.get("/student")
def get_students(db:Session=Depends(get_db)):
    s=db.query(model.Student).all()
    return s

@app.get("/student/{student_id}")
def get_student(student_id:int,db:Session=Depends(get_db)):
    s=db.query(model.Student).filter(model.Student.id==student_id).first()
    if s is None:
        raise HTTPException(status_code=404,detail="Student not Found")

    return s

@app.delete("/student/{student_id}")
def delete_student(student_id:int,db:Session=Depends(get_db)):
    s=db.query(model.Student).filter(model.Student.id==student_id).first()
    if s is None:
        raise HTTPException(status_code=404,detail="Student not found")

    db.delete(s)
    db.commit()
    return{"Message":f"student with id {student_id} deleted Successfully"}
