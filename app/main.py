from fastapi import FastAPI,HTTPException
from pydantic import BaseModel
app = FastAPI()
print("hello")


@app.get("/")
def home():
    return {"message": "Hello"}

# @app.get("/students/{id}")
# def greet(id : int):
#     return f"{id:}"


students =[
    {"id" : 1, "name" : "Raj", "age" : 23, "email" : "raj@gmail.com"},
    {"id" : 2, "name" : "pravin", "age" : 23, "email" : "pravin@gmail.com"},
]

@app.get("/students/{id}")
def student():
    return students

@app.get("/students/{id}")
def student(id : int):
    for std in students:
        if std["id"] == id:
            return std

    return {"message" : "Student Not Found"}

class School(BaseModel):
    id : int
    name : str
    age : int
    email : str
    
    
# POST - CREATE

@app.post("/students")
def student(student : School):
   

   students.append(student.model_dump)

   return {
        "message" : "Student registered successfully"
           
        }

@app.put("/update_student/{id}")
def update(id : int,updated_student : student):

    for index, student in enumerate(students):
        
        if student["id"] == id:


          students[index] = updated_student.model_dump()



          return {
            "message": "Student updated successfully",
            "student": updated_student.model_dump()
        }

    return HTTPException(status_code=404, detail="Student not found")


@app.delete("/delete_student/{id}")
def delete(id : int):
    for index,student in enumerate(students):

        if student["id"] == id:
            deleted = students.pop(index)

            return {
                "message" : "student Deleted successfully",
                "student" : deleted
            }
        