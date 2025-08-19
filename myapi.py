from fastapi import FastAPI
from typing import Optional      #to make a data requirement optional and not necessary (line 25)
from pydantic import BaseModel 


app = FastAPI()

students = {
    1: {
        "name": "vaibhav",
        "age": 15,
        "year": "final year"
    }
}

class Student(BaseModel):
    name: str
    age: int
    year: str

class UpdateStudent(BaseModel):
    name: Optional[str] = None
    age: Optional[int] = None
    year: Optional[str] = None

@app.get("/")
def index():
    return {"name" : "first data"}

# GET method-1
@app.get("/get-student/{student_id}")
def get_student(student_id: int, name: str):
    return students[student_id]

# GET method-2
@app.get("/get-by-name")
def get_student(student_id: int, name: str):                                #if the data is not necessarily required: (name: Optional[str] =None)
    for student_id in students:
        if students[student_id]["name"] == name:
            return students[student_id]
    return {"data not found"}

# POST method
@app.post("/create-student/{student_id}")
def create_student(student_id: int, student: Student):
    if student_id in students:
        return {"student id already exists!!"}
    else:
        students[student_id] = student
        return students[student_id]
    
# PUT method
@app.put("/update-student/{student_id}")
def update_student(student_id: int, student: UpdateStudent):
    if student_id not in students:
        return("student does not exist")
    else:
        if student.name != None:
            students[student_id]["name"] = student.name
        
        if student.age != None:
            students[student_id]["age"] = student.age
        
        if student.year != None:
            students[student_id]["year"] = student.year
        
        return students[student_id]
    
# DELETE method
@app.delete("/delete-student/{student_id}")
def delete_student(student_id: int):
    if student_id not in students:
        return {"data not exist to be deleted!!"}
    else:
        del students[student_id]
        return {"data successfully deleted!!"}
