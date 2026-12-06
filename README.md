# Student Management API using FastAPI

A RESTful API built using **Python, FastAPI, MySQL, and SQLAlchemy** to manage student records and implement user authentication using JWT. The project is containerized using Docker for easier setup and deployment.

## 🚀 Technologies Used

- Python 3.14
- FastAPI
- MySQL
- SQLAlchemy
- Pydantic
- PyMySQL
- JWT Authentication
- Docker
- Docker Compose
- Uvicorn
- Git & GitHub

## 📁 Project Structure

```text
project_fastapi/
│
├── auth/
│   ├── main.py
│   ├── model.py
│   ├── database.py
│   ├── key.py
│   └── utils.py
│
├── main.py
├── model.py
├── database.py
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
├── .dockerignore
└── README.md
```

## ✨ Features

### Student Management API
- Create student records.
- Retrieve all student records.
- Retrieve individual student details.
- Update student information.
- Delete student records.

### Authentication API
- User registration.
- User login.
- Password hashing.
- JWT token generation.
- Token-based authentication.

### Docker Integration
- Containerized FastAPI application.
- MySQL running in a Docker container.
- Docker Compose for managing application and database services.
- Persistent MySQL storage using Docker volumes.

## 🐳 Docker Setup

### Prerequisites

- Python
- Docker Desktop
- Git

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd project_fastapi
```

### 2. Build and Start Containers

```bash
docker compose up --build -d
```

### 3. Check Running Containers

```bash
docker compose ps
```

### 4. View Application Logs

```bash
docker compose logs -f
```

### 5. Stop Containers

```bash
docker compose down
```

## 🌐 API Documentation

Once the application is running, access the Swagger documentation:

```text
http://localhost:8000/docs
```

## 🗄️ Database Configuration

The project uses MySQL for storing student and authentication information.

Docker MySQL configuration:

- Database: student_api
- Container port: 3306
- Host port: 3366

## 📚 Learning Outcomes

- Developed REST APIs using FastAPI.
- Implemented CRUD operations.
- Integrated MySQL using SQLAlchemy.
- Implemented JWT-based authentication.
- Learned password hashing and validation.
- Containerized applications using Docker.
- Managed multiple services using Docker Compose.

## 👩‍💻 Author

**Sai Teja**

