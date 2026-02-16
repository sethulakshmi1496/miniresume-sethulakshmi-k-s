# Mini Resume Collector

A professional resume collection application built with **Django and Django REST Framework**. It allows candidates to submit their resumes via a structured API and provides a user-friendly web interface.

---


### ✅ Framework Choice
**Implementation:** **Django 4.x with Django REST Framework**



### ✅ Python Version
**Python 3.13.1** (Compatible with Python 3.10+)

### ✅ Health Check Endpoint
**Endpoint:** `GET /health`  
**Response Code:** `200 OK` (REST standard)  
**Response:**
```json
{
  "status": "healthy",
  "service": "Mini Resume Collector"
}
```

### ✅ Installation & Running Steps
See detailed instructions in the sections below.

### ✅ Example API Request/Response
See "API Usage" section below for complete examples.

---

## Features
- **Django Framework**: Robust, secure, and scalable web framework.
- **Django REST Framework (DRF)**: Powerful toolkit for building Web APIs.
- **Data Validation**: Comprehensive validation using DRF Serializers.
- **In-Memory Storage**: Resume data stored in Python list (volatile, clears on restart).
- **Professional UI**: Clean and responsive interface for resume submission.
- **Health Check**: Standardized REST health check endpoint.
- **File Upload Support**: PDF/DOC/DOCX resume file uploads.

## Architecture & Storage Strategy
This application is designed to meet the requirement: **"Store data in memory (no database required)"**.

1.  **Resume Data (In-Memory)**:
    - Candidate details are stored in a global Python list (`RESUME_STORAGE`) in `api/views.py`.
    - Files are stored as base64-encoded strings in memory.
    - **Note**: This data is volatile. Restarting the server will clear all submitted resumes.

2.  **User Authentication (SQLite)**:
    - Django's built-in authentication requires a database for user sessions.
    - We use SQLite (`db.sqlite3`) **only** for authentication, **NOT** for resume storage.

## Technology Stack
- **Python**: 3.13.1 (Compatible with 3.10+)
- **Framework**: Django 4.x
- **API**: Django REST Framework
- **Frontend**: HTML5, Vanilla CSS, JavaScript

## Installation

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/sethulakshmi1496/miniresume-sethulakshmi-k-s.git
    cd miniresume-sethulakshmi-k-s
    ```

2.  **Create a virtual environment (optional but recommended):**
    ```bash
    python3 -m venv venv
    source venv/bin/activate  # On Windows: venv\Scripts\activate
    ```

3.  **Install dependencies:**
    ```bash
    pip3 install -r requirements.txt
    ```

4.  **Apply Migrations (Initial Setup):**
    Although we use in-memory storage for resumes, Django requires initial migrations for session/auth apps.
    ```bash
    python3 manage.py migrate
    ```

## Running the Application

1.  **Start the server:**
    You can use the custom `main.py` script:
    ```bash
    python3 main.py
    ```
    Or the standard Django command:
    ```bash
    python3 manage.py runserver
    ```

2.  **Access the application:**
    - Open your browser and navigate to `http://localhost:8000` to see the submission form.
    - Health check: `http://localhost:8000/health`

## API Usage

### Health Check
**Endpoint:** `GET /health`

**Response:**
```json
{
  "status": "healthy",
  "service": "Mini Resume Collector"
}
```

### Submit Resume
**Endpoint:** `POST /api/resumes`

**Example 1:**
**Request Body:**
```json
{
  "full_name": "Sethulakshmi K S",
  "email": "sethulakshmi1496@gmail.com",
  "phone": "+91 9876543210",
  "highest_education": "Master of Computer Applications",
  "technical_skills": "Python, Django, REST APIs",
  "summary": "Experienced Full Stack Developer focused on building robust backend systems."
}
```

**Response (201 Created):**
```json
{
  "id": "550e8400-e29b-41d4-a716-446655440000",
  "full_name": "Sethulakshmi K S",
  "email": "sethulakshmi1496@gmail.com",
  "phone": "+91 9876543210",
  "highest_education": "Master of Computer Applications",
  "technical_skills": "Python, Django, REST APIs",
  "summary": "Experienced Full Stack Developer focused on building robust backend systems.",
  "resume_file_data": "File uploaded successfully"
}
```

**Example 2:**
**Request Body:**
```json
{
  "full_name": "Bibin",
  "email": "bibin2003@gmail.com",
  "phone": "+91 9876543211",
  "highest_education": "Bachelor of Technology",
  "technical_skills": "Python, FastAPI, React",
  "summary": "Software Engineer specialized in modern web applications."
}
```

**Response (201 Created):**
```json
{
  "id": "6ba7b810-9dad-11d1-80b4-00c04fd430c8",
  "full_name": "Bibin",
  "email": "bibin2003@gmail.com",
  "phone": "+91 9876543211",
  "highest_education": "Bachelor of Technology",
  "technical_skills": "Python, FastAPI, React",
  "summary": "Software Engineer specialized in modern web applications.",
  "resume_file_data": "File uploaded successfully"
}
```

### List All Resumes
**Endpoint:** `GET /api/resumes`

### Get Resume by Email
**Endpoint:** `GET /api/resumes/{email}`

## Project Structure
```
miniresume-sethulakshmi-k-s/
├── main.py              # Application entry point (wrapper)
├── manage.py            # Django management script
├── requirements.txt     # Python dependencies
├── miniresume/          # Project configuration
│   ├── settings.py
│   ├── urls.py
│   └── ...
├── api/                 # Resume application logic
│   ├── views.py         # API Views and In-Memory Storage
│   ├── serializers.py   # Data Validation
│   └── urls.py          # API Routing
├── templates/           # HTML templates
│   └── index.html       # Resume submission form
└── static/              # Static assets (CSS, JS)
    ├── style.css
    └── script.js
```
