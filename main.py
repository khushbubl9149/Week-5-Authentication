
from datetime import datetime, timedelta, timezone

import jwt
from jwt.exceptions import InvalidTokenError
from fastapi import FastAPI, HTTPException, Depends, status
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from pydantic import BaseModel, Field
from pwdlib import PasswordHash

app = FastAPI(
    title="Student Management API",
    description="Student API with JWT Authentication",
    version="2.0.0"
)

# JWT Configuration
SECRET_KEY = "change-this-to-a-long-random-secret-key"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

password_hash = PasswordHash.recommended()
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")


# User database (temporary)
users_db = {}

# Student database (temporary)
students = {
    1: {"name": "Rahul", "age": 21, "course": "Python"},
    2: {"name": "Priya", "age": 22, "course": "Data Science"}
}


# Signup data model
class UserCreate(BaseModel):
    username: str = Field(min_length=3)
    password: str = Field(min_length=8)


# Student data model
class Student(BaseModel):
    name: str
    age: int
    course: str


# Create JWT token
def create_access_token(data: dict):
    to_encode = data.copy()

    expire = datetime.now(timezone.utc) + timedelta(
        minutes=ACCESS_TOKEN_EXPIRE_MINUTES
    )

    to_encode.update({"exp": expire})

    return jwt.encode(
        to_encode,
        SECRET_KEY,
        algorithm=ALGORITHM
    )


# Get logged-in user
def get_current_user(token: str = Depends(oauth2_scheme)):
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Invalid or expired token",
        headers={"WWW-Authenticate": "Bearer"},
    )

    try:
        payload = jwt.decode(
            token,
            SECRET_KEY,
            algorithms=[ALGORITHM]
        )

        username = payload.get("sub")

        if username is None:
            raise credentials_exception

    except InvalidTokenError:
        raise credentials_exception

    user = users_db.get(username)

    if user is None:
        raise credentials_exception

    return user


# 1. Welcome endpoint
@app.get("/")
def home():
    return {"message": "Welcome to Student Management API"}


# 2. Signup endpoint
@app.post("/signup")
def signup(user: UserCreate):
    if user.username in users_db:
        raise HTTPException(
            status_code=400,
            detail="Username already exists"
        )

    hashed_password = password_hash.hash(user.password)

    users_db[user.username] = {
        "username": user.username,
        "hashed_password": hashed_password
    }

    return {"message": "User registered successfully"}


# 3. Login endpoint
@app.post("/login")
def login(form_data: OAuth2PasswordRequestForm = Depends()):

    user = users_db.get(form_data.username)

    if not user or not password_hash.verify(
        form_data.password,
        user["hashed_password"]
    ):
        raise HTTPException(
            status_code=401,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"}
        )

    access_token = create_access_token(
        data={"sub": form_data.username}
    )

    return {
        "access_token": access_token,
        "token_type": "bearer"
    }


# 4. Protected user profile endpoint
@app.get("/users/me")
def get_profile(current_user: dict = Depends(get_current_user)):
    return {"username": current_user["username"]}


# 5. Protected: Get all students
@app.get("/students")
def get_students(current_user: dict = Depends(get_current_user)):
    return students


# 6. Protected: Get student by ID
@app.get("/students/{student_id}")
def get_student(
    student_id: int,
    current_user: dict = Depends(get_current_user)
):
    if student_id not in students:
        raise HTTPException(status_code=404, detail="Student not found")

    return students[student_id]


# 7. Protected: Add student
@app.post("/students")
def add_student(
    student: Student,
    current_user: dict = Depends(get_current_user)
):
    new_id = max(students.keys(), default=0) + 1
    students[new_id] = student.model_dump()

    return {
        "message": "Student added successfully",
        "student_id": new_id,
        "student": students[new_id]
    }


# 8. Protected: Delete student
@app.delete("/students/{student_id}")
def delete_student(
    student_id: int,
    current_user: dict = Depends(get_current_user)
):
    if student_id not in students:
        raise HTTPException(status_code=404, detail="Student not found")

    deleted_student = students.pop(student_id)

    return {
        "message": "Student deleted successfully",
        "student": deleted_student
    }
