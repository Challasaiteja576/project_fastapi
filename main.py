from fastapi import FastAPI,status
from pydantic import BaseModel
from fastapi.exceptions import HTTPException

students=[
   
  {
    "id": 1,
    "name": "Sai",
    "age": 22,
    "gender": "Female",
    "course": "CSE",
    "marks": 92
  },
  {
    "id": 2,
    "name": "Priya",
    "age": 21,
    "gender": "Female",
    "course": "ECE",
    "marks": 88
  },
  {
    "id": 3,
    "name": "Rahul",
    "age": 22,
    "gender": "Male",
    "course": "CSE",
    "marks": 85
  },
  {
    "id": 4,
    "name": "Kiran",
    "age": 23,
    "gender": "Male",
    "course": "IT",
    "marks": 90
  },
  {
    "id": 5,
    "name": "Anjali",
    "age": 21,
    "gender": "Female",
    "course": "EEE",
    "marks": 78
  },
  {
    "id": 6,
    "name": "Arjun",
    "age": 22,
    "gender": "Male",
    "course": "CSE",
    "marks": 95
  },
  {
    "id": 7,
    "name": "Sneha",
    "age": 20,
    "gender": "Female",
    "course": "IT",
    "marks": 89
  },
  {
    "id": 8,
    "name": "Varun",
    "age": 23,
    "gender": "Male",
    "course": "ECE",
    "marks": 76
  },
  {
    "id": 9,
    "name": "Divya",
    "age": 21,
    "gender": "Female",
    "course": "CSE",
    "marks": 94
  },
  {
    "id": 10,
    "name": "Naveen",
    "age": 22,
    "gender": "Male",
    "course": "MECH",
    "marks": 82
  }
]


app=FastAPI()
@app.get("/students")
def get_all_students():
    return students

#READ
@app.get("/students/{student_id}")
def get_students(student_id:int):
    for student in students:
        if student['id']==student_id:
            return student
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="student not found") 
   
#CREATE
class Students(BaseModel):
    id:int
    name:str
    age:int
    gender:str
    course:str
    marks:float
@app.post("/student")
def add_student(s1:Students):
    new_s1=s1.model_dump()
    students.append(new_s1)
    return {"Message":"Student added Successfully"}



#UPDATE

class UpdateStudent(BaseModel):
        name:str
        age:int
        gender:str
        course:str
        marks:float   

@app.put("/student/{student_id}")
def update_student(student_id:int,updatestudent:UpdateStudent):
    for student in students:
         if student['id']==student_id:
              student['name']=updatestudent.name
              student['age']=updatestudent.age
              student['gender']=updatestudent.gender
              student['course']=updatestudent.course
              student['marks']=updatestudent.marks
              return student
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="student not found") 


#DELETE

@app.delete("/student/{student_id}")
def deletestudent(student_id:int):
     for student in students:
          if student['id']==student_id:
               students.remove(student)
               return {"Message":f"Student with id {student_id} is successfully deleted"}
     raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="student not found")          

     