# UVICORN --- Uvicorn is a lightweight, high-performance ASGI web server for Python


# from fastapi import FastAPI, Request

# app = FastAPI()

# @app.get("/")

# def home():
#     return {"message": "Hello, World!"}

# @app.get("/about")
# def about():
#     return {"message": "This is the about page."}


# inventory = {
    
#         "1": {"name": "Item 1", "price": 10.99},
#         "2": {"name": "Item 2", "price": 19.99},
#         "3": {"name": "Item 3", "price": 5.99},
#     }

# @app.get("/inventory/{item_id}")

# def get_item(item_id: str):
#     item = inventory.get(item_id)
#     if item:
#         return item
#     else:
#         return {"error": "Item not found"}, 404




from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List

app = FastAPI(
    title="Student REST API",
    description="Simple CRUD API using FastAPI",
    version="1.0"
)


# -----------------------------
# Student Model
# -----------------------------
class Student(BaseModel):
    id: int
    name: str
    age: int
    course: str


# Fake Database
students = []


# -----------------------------
# Home Route
# -----------------------------
@app.get("/")
def home():
    return {
        "message": "Welcome to Student REST API"
    }


# -----------------------------
# Get All Students
# -----------------------------
@app.get("/students", response_model=List[Student])
def get_students():
    return students


# -----------------------------
# Get Student By ID
# -----------------------------
@app.get("/students/{student_id}")
def get_student(student_id: int):

    for student in students:
        if student.id == student_id:
            return student

    raise HTTPException(
        status_code=404,
        detail="Student not found"
    )


# -----------------------------
# Create Student
# -----------------------------
@app.post("/students")
def create_student(student: Student):

    for s in students:
        if s.id == student.id:
            raise HTTPException(
                status_code=400,
                detail="Student ID already exists"
            )

    students.append(student)

    return {
        "message": "Student Added Successfully",
        "student": student
    }


# -----------------------------
# Update Student
# -----------------------------
@app.put("/students/{student_id}")
def update_student(student_id: int, updated_student: Student):

    for index, student in enumerate(students):

        if student.id == student_id:
            students[index] = updated_student

            return {
                "message": "Student Updated",
                "student": updated_student
            }

    raise HTTPException(
        status_code=404,
        detail="Student not found"
    )


# -----------------------------
# Delete Student
# -----------------------------
@app.delete("/students/{student_id}")
def delete_student(student_id: int):

    for student in students:

        if student.id == student_id:
            students.remove(student)

            return {
                "message": "Student Deleted Successfully"
            }

    raise HTTPException(
        status_code=404,
        detail="Student not found"
    )