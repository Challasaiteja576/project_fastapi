# Student Management System API

A RESTful Student Management API built using **Python, FastAPI, and Pydantic**. This project performs CRUD (Create, Read, Update, Delete) operations to manage student records.

## 🚀 Features

- **Create Student:** Add new student records.
- **Get All Students:** Retrieve all student details.
- **Get Student by ID:** Fetch individual student information using their ID.
- **Update Student:** Update existing student details using PUT.
- **Delete Student:** Remove student records using their ID.
- **Data Validation:** Validate incoming data using Pydantic models.
- **HTTP Exceptions:** Handle errors such as student not found and duplicate student IDs.

## 🛠️ Technologies Used

- Python
- FastAPI
- Pydantic
- Uvicorn
- Git & GitHub

## 📁 Project Structure

```text
project_api/
│
├── main.py
├── requirements.txt
├── README.md
├── .gitignore
└── LICENSE
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone <your-repository-url>
```

### 2. Navigate to the project directory

```bash
cd project_api
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

For Windows:

```bash
venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the application

```bash
uvicorn main:app --reload
```

## 📖 API Documentation

Once the application is running, access the interactive Swagger documentation:

```text
http://127.0.0.1:8000/docs
```

## 🔗 API Endpoints

| HTTP Method | Endpoint | Description |
|---|---|---|
| GET | `/students` | Retrieve all students |
| GET | `/students/{student_id}` | Retrieve student by ID |
| POST | `/student` | Add a new student |
| PUT | `/student/{student_id}` | Update student details |
| DELETE | `/student/{student_id}` | Delete a student |

## 🧠 Concepts Practiced

- REST API development
- FastAPI routing and endpoints
- Path parameters
- Pydantic BaseModel
- Request body validation
- HTTP status codes
- HTTPException handling
- CRUD operations
- Python lists and dictionaries

## 📌 Future Improvements

- Integrate SQLite or MySQL database.
- Implement PATCH for partial updates.
- Add search and filtering functionality.
- Implement student data persistence.

## 👩‍💻 Author

**Challa Sai Teja**

Computer Science Engineering | Python Developer

