# Student REST API using FastAPI

A simple RESTful API built with **FastAPI** that demonstrates CRUD (Create, Read, Update, Delete) operations for managing student records.

---

## 📌 Features

- Create a new student
- Retrieve all students
- Retrieve a student by ID
- Update student details
- Delete a student
- Automatic Swagger UI documentation
- Automatic request validation using Pydantic

---

## 📂 Project Structure

```
fastapi-rest-api/
│
├── main.py
├── requirements.txt
└── README.md
```

---

## 🚀 Technologies Used

- Python 3.11+
- FastAPI
- Uvicorn
- Pydantic

---

## 📦 Installation

### Clone the repository

```bash
git clone https://github.com/yourusername/fastapi-rest-api.git
```

Navigate to the project directory.

```bash
cd fastapi-rest-api
```

---

## Install Dependencies

```bash
pip install fastapi uvicorn
```

or

```bash
pip install -r requirements.txt
```

---

## ▶️ Run the Application

Start the FastAPI server using:

```bash
python3 -m uvicorn main:app --reload
```

If everything is successful, you will see:

```
INFO: Uvicorn running on http://127.0.0.1:8000
```

---

## 📖 API Documentation

FastAPI automatically generates interactive API documentation.

### Swagger UI

```
http://127.0.0.1:8000/docs
```

### ReDoc

```
http://127.0.0.1:8000/redoc
```

---

## 📌 API Endpoints

### Home

| Method | Endpoint | Description |
|---------|----------|-------------|
| GET | `/` | Welcome message |

---

### Students

| Method | Endpoint | Description |
|---------|----------|-------------|
| GET | `/students` | Retrieve all students |
| GET | `/students/{id}` | Retrieve a student by ID |
| POST | `/students` | Add a new student |
| PUT | `/students/{id}` | Update an existing student |
| DELETE | `/students/{id}` | Delete a student |

---

## Example Request

### Create Student

**POST** `/students`

Request Body

```json
{
    "id": 1,
    "name": "John",
    "age": 22,
    "course": "Computer Science"
}
```

Response

```json
{
    "message": "Student Added Successfully",
    "student": {
        "id": 1,
        "name": "John",
        "age": 22,
        "course": "Computer Science"
    }
}
```

---

## Example Response

### Get All Students

```json
[
    {
        "id": 1,
        "name": "John",
        "age": 22,
        "course": "Computer Science"
    }
]
```

---

## Error Handling

The API returns appropriate HTTP status codes.

| Status Code | Description |
|-------------|-------------|
| 200 | Success |
| 201 | Resource Created |
| 400 | Bad Request |
| 404 | Resource Not Found |
| 422 | Validation Error |
| 500 | Internal Server Error |

---

## Future Improvements

- Connect with SQLite/PostgreSQL
- SQLAlchemy ORM
- User Authentication (JWT)
- Password Hashing
- Pagination
- Search & Filtering
- Docker Support
- Unit Testing
- Logging
- Deployment on Render or AWS

---

## Learning Objectives

This project demonstrates:

- REST API Development
- FastAPI Framework
- CRUD Operations
- Request Validation
- Response Models
- HTTP Status Codes
- Exception Handling
- Interactive API Documentation

---

## Requirements

```
fastapi
uvicorn
```

or

```
fastapi>=0.115
uvicorn>=0.30
```

---

## Author

**Shahrukh Shahid**

Python Developer | FastAPI Learner

---

## License

This project is licensed under the MIT License.

```
MIT License

Copyright (c) 2025

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction.
```

---

## Happy Coding! 🚀

If you found this project helpful, consider giving it a ⭐ on GitHub.
