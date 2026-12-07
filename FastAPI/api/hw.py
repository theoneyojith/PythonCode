from fastapi import FastAPI
from pydantic import BaseModel

app= FastAPI()

# Define Student model
class Student(BaseModel):
    roll_no: int
    name: str
    std: int
    marks: float

# Temporary storage
students = []

# Create
@app.post("/Students/")
async def create_student(student: Student):
    students.append(student)
    return {"message": "Student added", "student": student}

# Read
@app.get("/Students/{roll_no}")
async def read_student(roll_no: int):
    for student in students:
        if student.roll_no == roll_no:
            return student
    return {"error": "Student not found"}

# Update
@app.put("/Students/{roll_no}")
async def update_student(roll_no: int, student: Student):
    for i in range(len(students)):
        if students[i].roll_no == roll_no:
            students[i] = student
            return {"message": "Student updated", "student": student}
    return {"error": "Student not found"}

# Delete
@app.delete("/Students/{roll_no}")
async def delete_student(roll_no: int):
    for i in range(len(students)):
        if students[i].roll_no == roll_no:
            deleted_student = students.pop(i)
            return {"message": "Student deleted", "student": deleted_student}
    return {"error": "Student not found"}