# Student Management API with JWT Authentication

## 1. About the Project

This project is an improved version of my Week 4 Student Management REST API. In Week 4, I created a basic API using Python and FastAPI to manage student records.

In Week 5, I added an authentication system using JWT (JSON Web Token) to make the API more secure.

The main purpose of this project is to understand how user authentication works in backend development and how to protect API endpoints from unauthorized access.

Now, users can register an account, log in with their username and password, receive an access token, and use that token to access protected endpoints.

## 2. Project Objectives

The main objectives of this project are:

- To understand the basics of authentication.
- To implement user signup and login functionality.
- To learn how JWT tokens work.
- To store passwords in hashed form instead of plain text.
- To generate and verify access tokens.
- To protect API endpoints from unauthorized users.
- To test authentication functionality using Swagger UI.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| FastAPI | Building REST API endpoints |
| Uvicorn | Running the API server |
| PyJWT | Generating and verifying JWT tokens |
| Pydantic | Validating user and student data |
| pwdlib | Secure password hashing |
| Swagger UI | Testing API endpoints |

## 4. What is JWT Authentication?

JWT stands for JSON Web Token.

It is a way to verify that a user is logged in and has permission to access certain parts of an application.

For example, when a user logs in with the correct username and password, the API generates a JWT access token.

The user sends this token when requesting protected information. The API checks whether the token is valid before allowing access.

### How JWT Authentication Works

1. A new user creates an account using the signup endpoint.
2. The password is converted into a secure hash.
3. The user logs in using their username and password.
4. The API verifies the login details.
5. If the details are correct, the API generates a JWT access token.
6. The user sends the token to access protected endpoints.
7. The API verifies the token and allows access if it is valid.

## 5. Features of the Project

### 1. User Signup

Users can create a new account by providing a username and password.

The password is stored in hashed form for better security.

### 2. User Login

Registered users can log in using their username and password.

If the credentials are correct, the API returns a JWT access token.

### 3. JWT Token Generation

After successful login, the API generates an access token.

This token is used to identify the logged-in user when accessing protected endpoints.

### 4. Protected Endpoints

Some API endpoints can only be accessed by authenticated users.

If someone tries to access them without a valid token, the API returns a 401 Unauthorized error.

### 5. User Profile

The logged-in user can check their username through the `/users/me` endpoint.

### 6. Student Management

After authentication, users can:

- View all student records.
- Search for a student using their ID.
- Add a new student.
- Delete an existing student.

## 6. API Endpoints

The project contains the following endpoints:

| HTTP Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Displays a welcome message |
| POST | `/signup` | Registers a new user |
| POST | `/login` | Logs in and generates a JWT token |
| GET | `/users/me` | Displays the current user's profile |
| GET | `/students` | Retrieves all students (protected) |
| GET | `/students/{student_id}` | Retrieves a student by ID (protected) |
| POST | `/students` | Adds a new student (protected) |
| DELETE | `/students/{student_id}` | Deletes a student (protected) |

## 7. Project Structure

```text
Student_Management_API/
│
├── .venv/
│
├── main.py
│
└── main_week4_backup.py
```

- `.venv`: Contains the Python virtual environment.
- `main.py`: Contains the main application, authentication logic, and API endpoints.
- `main_week4_backup.py`: Backup of the original Week 4 project.

## 8. Installation and Setup

Follow these steps to run the project on your computer.

### Step 1: Open the project folder

Open PowerShell and navigate to the project directory.

```powershell
cd Student_Management_API
```

### Step 2: Create a virtual environment

```powershell
python -m venv .venv
```

### Step 3: Activate the virtual environment

For Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### Step 4: Install the required packages

```powershell
python -m pip install fastapi uvicorn PyJWT "pwdlib[argon2]" python-multipart
```

### Step 5: Run the application

```powershell
python -m uvicorn main:app --reload
```

The API server will start at:

`http://127.0.0.1:8000`

## 9. How to Test the Project

FastAPI provides automatic interactive documentation using Swagger UI.

Open this URL in your browser:

`http://127.0.0.1:8000/docs`

Follow these steps:

**Step 1: Register a new user**

Open POST `/signup` and enter:

```json
{
    "username": "student1",
    "password": "student123"
}
```

Execute the request. You should receive a successful registration message.

**Step 2: Login**

Open POST `/login`.

Enter the username and password in the form.

After successful login, the API generates an access token.

**Step 3: Authorize**

Click the Authorize button in Swagger UI and complete the login form. Swagger will use the returned access token for protected requests.

**Step 4: Test protected endpoints**

Try these endpoints:

- GET `/users/me`
- GET `/students`
- GET `/students/{student_id}`
- POST `/students`
- DELETE `/students/{student_id}`

**Step 5: Test unauthorized access**

Try accessing GET `/students` without authorization.

The API should return:

`401 Unauthorized`

This confirms that the endpoint requires authentication.

## 10. Sample Student Data

The project initially contains two student records:

| ID | Name | Age | Course |
|---|---|---|---|
| 1 | Rahul | 21 | Python |
| 2 | Priya | 22 | Data Science |

Example JSON for adding a new student:

```json
{
    "name": "Amit",
    "age": 23,
    "course": "Machine Learning"
}
```

## 11. Challenges Faced During the Project

While developing this project, I faced a few challenges:

1. Understanding how JWT authentication works.
2. Installing and configuring the required Python packages.
3. Learning how to hash passwords securely.
4. Generating and verifying JWT access tokens.
5. Connecting authentication with protected API endpoints.
6. Handling 401 Unauthorized errors during testing.
7. Using Swagger UI to authorize and test protected endpoints.

By solving these issues, I gained a better understanding of authentication and backend API development.

## 12. What I Learned

After completing this project, I learned:

- How user registration and login work.
- How to implement JWT authentication using FastAPI.
- How to hash passwords before storing them.
- How to generate and verify JWT tokens.
- How to protect API endpoints.
- How to handle unauthorized requests.
- How to test authentication using Swagger UI.

## 13. Future Improvements

In the future, I would like to improve this project by adding:

- PostgreSQL database integration.
- Permanent storage for users and student records.
- Refresh token functionality.
- User logout and token revocation.
- Role-based authentication for admin and normal users.
- Better error handling and validation.

## 14. Conclusion

This project helped me understand how authentication works in real-world backend applications.

I started with a simple Student Management API and improved it by adding user registration, login functionality, JWT token generation, password hashing, and protected endpoints.

It was a useful learning experience that improved my understanding of Python, FastAPI, REST APIs, and backend security.

**Project Name:** Student Management API with JWT Authentication

**Task:** Week 5 – Authentication

**Status:** Completed
