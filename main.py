from fastapi import FastAPI
from pydantic import BaseModel
from typing import List

app = FastAPI()


class Course(BaseModel):
    id: int
    title: str
    description: str
    is_completed: bool
    
courses_db: List[Course] = [] 

@app.get("/")
def get_home():
    return {"message": "Welcome to the Course Management API"}

@app.post("/courses/edit/{id}")
def add_course(course: Course):
    course.append({courses_db})
    return course


@app.put("/courses/edit/{id}")
def update_course(id: int, course: Course):
    for idx, existing_course in enumerate(courses_db):
        if existing_course.id == id:
            courses_db[idx] = course
            return course
    return {"error": "Course not found"}


@app.delete("/courses/edit/{id}")
def delete_course(id: int):
    for idx, existing_course in enumerate(courses_db):
        if existing_course.id == id:
            del courses_db[idx]
            return {"message": "Course deleted"}
    return {"error": "Course not found"}
