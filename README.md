# Student Management REST API

## About the Project

This is a simple Student Management REST API developed using Python and FastAPI as part of my Week 4 learning task.

The main purpose of this project is to understand how REST APIs work and how to create different endpoints to manage student information. Users can view student records, search for a particular student, add new students, and delete existing records.

FastAPI also provides automatic API documentation, which makes testing the API easy.

## Technologies Used

- Python
- FastAPI
- Uvicorn
- Pydantic
- Swagger UI

## Features

This project includes five API endpoints:

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Displays a welcome message |
| GET | `/students` | Retrieves all student records |
| GET | `/students/{student_id}` | Retrieves a student by ID |
| POST | `/students` | Adds a new student |
| DELETE | `/students/{student_id}` | Deletes a student by ID |

## Project Structure

```text
Student_Management_API/
│
├── .venv/
│
└── main.py
```

## How to Run the Project

Follow these steps to run the project on your computer.

**Step 1: Clone or download the project**

Open the project folder in VS Code or PowerShell.

**Step 2: Create a virtual environment**

```bash
python -m venv .venv
```

**Step 3: Activate the virtual environment**

For Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

**Step 4: Install the required packages**

```bash
python -m pip install fastapi uvicorn
```

**Step 5: Start the server**

```bash
python -m uvicorn main:app --reload
```

The server will start at:

```text
http://127.0.0.1:8000
```

## API Documentation

FastAPI automatically generates interactive API documentation using Swagger UI.

Open the following URL in your browser:

```text
http://127.0.0.1:8000/docs
```

From this page, all five endpoints can be tested directly.

## Sample Student Data

The project starts with two sample student records:

- Rahul – Age: 21 – Course: Python
- Priya – Age: 22 – Course: Data Science

Example JSON for adding a new student:

```json
{
    "name": "Amit",
    "age": 23,
    "course": "Machine Learning"
}
```

## What I Learned

While working on this project, I learned:

- Basics of REST APIs.
- How GET, POST and DELETE methods work.
- How to create API endpoints using FastAPI.
- How to accept and validate JSON data using Pydantic.
- How to handle errors using HTTPException.
- How to run an API server using Uvicorn.
- How to test APIs using Swagger UI.

## Challenges Faced

Initially, I faced some difficulties setting up the Python environment and understanding how API endpoints work. I also learned how to pass JSON data, handle student IDs, and test different HTTP methods.

By working through these steps, I was able to understand the basic workflow of building and testing a REST API.

## Conclusion

This project helped me gain practical experience with FastAPI and REST API development. It was a good starting point for understanding backend development and how different applications communicate through APIs.

**Project Status:** Completed  
**Week:** 4 – Flask/FastAPI Basics
