
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(
    title="Student Management API",
    description="A beginner REST API project using FastAPI",
    version="1.0.0"
)

# Student data model
class Student(BaseModel):
    name: str
    age: int
    course: str


# Temporary student database
students = {
    1: {"name": "Rahul", "age": 21, "course": "Python"},
    2: {"name": "Priya", "age": 22, "course": "Data Science"}
}


# 1. Welcome endpoint
@app.get("/")
def home():
    return {"message": "Welcome to Student Management API"}


# 2. Get all students
@app.get("/students")
def get_students():
    return students


# 3. Get student by ID
@app.get("/students/{student_id}")
def get_student(student_id: int):
    if student_id not in students:
        raise HTTPException(status_code=404, detail="Student not found")

    return students[student_id]


# 4. Add a new student
@app.post("/students")
def add_student(student: Student):
    new_id = max(students.keys(), default=0) + 1
    students[new_id] = student.model_dump()

    return {
        "message": "Student added successfully",
        "student_id": new_id,
        "student": students[new_id]
    }


# 5. Delete a student
@app.delete("/students/{student_id}")
def delete_student(student_id: int):
    if student_id not in students:
        raise HTTPException(status_code=404, detail="Student not found")

    deleted_student = students.pop(student_id)

    return {
        "message": "Student deleted successfully",
        "student": deleted_student
    }
