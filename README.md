# Healthcare Backend — Django REST Framework + PostgreSQL + JWT

**Author:** Divyanshu Mishra  
**Stack:** Django 4.2 · Django REST Framework · PostgreSQL · JWT (SimpleJWT)

---

## Table of Contents

1. [Project Structure](#project-structure)
2. [Setup & Installation](#setup--installation)
3. [Environment Variables](#environment-variables)
4. [Running the Server](#running-the-server)
5. [API Endpoints Reference](#api-endpoints-reference)
6. [Testing with Postman — Step by Step](#testing-with-postman--step-by-step)
7. [Running Tests](#running-tests)

---

## Project Structure

```
healthcare/
├── manage.py
├── requirements.txt
├── .env                          ← your credentials go here
│
├── healthcare_backend/           ← Django project package
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
│
├── authentication/               ← Register & Login
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   ├── urls.py
│   ├── admin.py
│   └── tests.py
│
├── patients/                     ← Patient CRUD
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   ├── urls.py
│   ├── admin.py
│   ├── migrations/
│   └── tests.py
│
├── doctors/                      ← Doctor CRUD
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   ├── urls.py
│   ├── admin.py
│   ├── migrations/
│   └── tests.py
│
└── mappings/                     ← Patient-Doctor Mapping
    ├── models.py
    ├── serializers.py
    ├── views.py
    ├── urls.py
    ├── admin.py
    ├── migrations/
    └── tests.py
```

---

## Setup & Installation

### Step 1 — Open the project in VS Code

Extract the zip and open the folder in VS Code:
**File → Open Folder → select `healthcare`**

Open the terminal with **Ctrl + `**

---

### Step 2 — Check Python is installed

```bash
python --version
```

You need Python 3.10 or higher. Download from [python.org](https://python.org) if missing.

---

### Step 3 — Create a virtual environment

```bash
python -m venv venv
```

Activate it:

```bash
# Windows
venv\Scripts\activate

# Mac / Linux
source venv/bin/activate
```

You should see `(venv)` at the start of your terminal prompt.

---

### Step 4 — Select the interpreter in VS Code

Press **Ctrl + Shift + P** → type `Python: Select Interpreter` → choose the one showing `venv`.

---

### Step 5 — Install dependencies

```bash
pip install -r requirements.txt
```

This installs:
- Django
- djangorestframework
- djangorestframework-simplejwt
- psycopg2-binary
- python-dotenv

---

### Step 6 — Install and set up PostgreSQL

Download from [postgresql.org/download](https://www.postgresql.org/download/) if not already installed.

After installing, open **pgAdmin** or the **psql** terminal and create the database:

```sql
CREATE DATABASE healthcare_db;
```

---

## Environment Variables

Open the `.env` file in the project root and fill in your values:

```
SECRET_KEY=your-secret-key-here
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1

DB_NAME=healthcare_db
DB_USER=postgres
DB_PASSWORD=your_postgres_password
DB_HOST=localhost
DB_PORT=5432
```

> Never hardcode secrets. All sensitive values are read from `.env` via `python-dotenv`.

---

## Running the Server

### Step 1 — Apply migrations

```bash
python manage.py migrate
```

You should see a series of `OK` lines confirming all tables are created.

---

### Step 2 — (Optional) Create a superuser for the admin panel

```bash
python manage.py createsuperuser
```

Visit `http://127.0.0.1:8000/admin/` to access the Django admin panel.

---

### Step 3 — Start the development server

```bash
python manage.py runserver
```

Expected output:
```
Starting development server at http://127.0.0.1:8000/
Quit the server with CTRL-BREAK.
```

> The root URL `http://127.0.0.1:8000/` will show a 404 — this is normal. There is no homepage, only API endpoints.

---

### Step 4 — Reset data for a clean run (optional)

To wipe all data and start fresh:

```bash
python manage.py flush
```

Type `yes` when prompted.

---

## API Endpoints Reference

All endpoints except Register and Login require a JWT Bearer token in the Authorization header:
```
Authorization: Bearer <access_token>
```

### Authentication

| Method | Endpoint | Auth Required | Description |
|--------|----------|---------------|-------------|
| POST | `/api/auth/register/` | No | Register a new user |
| POST | `/api/auth/login/` | No | Login and receive JWT tokens |

### Patients

| Method | Endpoint | Auth Required | Description |
|--------|----------|---------------|-------------|
| POST | `/api/patients/` | Yes | Add a new patient |
| GET | `/api/patients/` | Yes | List all patients (created by logged-in user) |
| GET | `/api/patients/<id>/` | Yes | Get a specific patient |
| PUT | `/api/patients/<id>/` | Yes | Update a patient |
| DELETE | `/api/patients/<id>/` | Yes | Delete a patient |

### Doctors

| Method | Endpoint | Auth Required | Description |
|--------|----------|---------------|-------------|
| POST | `/api/doctors/` | Yes | Add a new doctor |
| GET | `/api/doctors/` | Yes | List all doctors |
| GET | `/api/doctors/<id>/` | Yes | Get a specific doctor |
| PUT | `/api/doctors/<id>/` | Yes | Update a doctor |
| DELETE | `/api/doctors/<id>/` | Yes | Delete a doctor |

### Patient-Doctor Mappings

| Method | Endpoint | Auth Required | Description |
|--------|----------|---------------|-------------|
| POST | `/api/mappings/` | Yes | Assign a doctor to a patient |
| GET | `/api/mappings/` | Yes | List all mappings |
| GET | `/api/mappings/<patient_id>/` | Yes | Get all doctors for a patient |
| DELETE | `/api/mappings/<id>/` | Yes | Remove a mapping |

---

## Testing with Postman — Step by Step

Download Postman from [postman.com/downloads](https://www.postman.com/downloads/)

Make sure your server is running (`python manage.py runserver`) before sending any request.

---

### Request 1 — Register User

| Field | Value |
|-------|-------|
| Method | POST |
| URL | `http://127.0.0.1:8000/api/auth/register/` |
| Body | raw → JSON |

```json
{
  "name": "Divyanshu Mishra",
  "email": "divyanshu@gmail.com",
  "password": "divyanshu123"
}
```

**Expected Response — 201 Created**
```json
{
  "message": "User registered successfully.",
  "email": "divyanshu@gmail.com",
  "name": "Divyanshu Mishra"
}
```

---

### Request 2 — Login

| Field | Value |
|-------|-------|
| Method | POST |
| URL | `http://127.0.0.1:8000/api/auth/login/` |
| Body | raw → JSON |

```json
{
  "email": "divyanshu@gmail.com",
  "password": "divyanshu123"
}
```

**Expected Response — 200 OK**
```json
{
  "access": "eyJhbGciOiJIUzI1NiIs...",
  "refresh": "eyJhbGciOiJIUzI1NiIs..."
}
```

> ⚠️ **Copy the `access` token.** Paste it into the Authorization tab of every request below.  
> In Postman: **Authorization tab → Type: Bearer Token → paste token**

---

### Request 3 — Add Patient 1

| Field | Value |
|-------|-------|
| Method | POST |
| URL | `http://127.0.0.1:8000/api/patients/` |
| Authorization | Bearer Token → paste access token |
| Body | raw → JSON |

```json
{
  "name": "Rahul Sharma",
  "age": 28,
  "gender": "Male",
  "contact": "9876543210",
  "address": "12 Gandhi Nagar, Lucknow",
  "medical_history": "Hypertension"
}
```

**Expected Response — 201 Created**

---

### Request 4 — Add Patient 2

| Field | Value |
|-------|-------|
| Method | POST |
| URL | `http://127.0.0.1:8000/api/patients/` |
| Authorization | Bearer Token → paste access token |
| Body | raw → JSON |

```json
{
  "name": "Priya Gupta",
  "age": 34,
  "gender": "Female",
  "contact": "9812345678",
  "address": "88 Nehru Road, Kanpur",
  "medical_history": "Diabetes Type 2"
}
```

**Expected Response — 201 Created**

---

### Request 5 — Get All Patients

| Field | Value |
|-------|-------|
| Method | GET |
| URL | `http://127.0.0.1:8000/api/patients/` |
| Authorization | Bearer Token → paste access token |

**Expected Response — 200 OK** — returns list of both patients

---

### Request 6 — Get Single Patient

| Field | Value |
|-------|-------|
| Method | GET |
| URL | `http://127.0.0.1:8000/api/patients/1/` |
| Authorization | Bearer Token → paste access token |

**Expected Response — 200 OK**

---

### Request 7 — Update Patient

| Field | Value |
|-------|-------|
| Method | PUT |
| URL | `http://127.0.0.1:8000/api/patients/1/` |
| Authorization | Bearer Token → paste access token |
| Body | raw → JSON |

```json
{
  "medical_history": "Hypertension, Cholesterol"
}
```

**Expected Response — 200 OK** — updated patient data

---

### Request 8 — Add Doctor 1

| Field | Value |
|-------|-------|
| Method | POST |
| URL | `http://127.0.0.1:8000/api/doctors/` |
| Authorization | Bearer Token → paste access token |
| Body | raw → JSON |

```json
{
  "name": "Dr. Anil Kapoor",
  "specialization": "Cardiology",
  "email": "anil.kapoor@hospital.com",
  "contact": "9001234567"
}
```

**Expected Response — 201 Created**

---

### Request 9 — Add Doctor 2

| Field | Value |
|-------|-------|
| Method | POST |
| URL | `http://127.0.0.1:8000/api/doctors/` |
| Authorization | Bearer Token → paste access token |
| Body | raw → JSON |

```json
{
  "name": "Dr. Sneha Verma",
  "specialization": "Endocrinology",
  "email": "sneha.verma@hospital.com",
  "contact": "9009876543"
}
```

**Expected Response — 201 Created**

---

### Request 10 — Get All Doctors

| Field | Value |
|-------|-------|
| Method | GET |
| URL | `http://127.0.0.1:8000/api/doctors/` |
| Authorization | Bearer Token → paste access token |

**Expected Response — 200 OK** — returns list of both doctors

---

### Request 11 — Get Single Doctor

| Field | Value |
|-------|-------|
| Method | GET |
| URL | `http://127.0.0.1:8000/api/doctors/1/` |
| Authorization | Bearer Token → paste access token |

**Expected Response — 200 OK**

---

### Request 12 — Update Doctor

| Field | Value |
|-------|-------|
| Method | PUT |
| URL | `http://127.0.0.1:8000/api/doctors/1/` |
| Authorization | Bearer Token → paste access token |
| Body | raw → JSON |

```json
{
  "contact": "9001111222"
}
```

**Expected Response — 200 OK** — updated doctor data

---

### Request 13 — Assign Doctor 1 to Patient 1

| Field | Value |
|-------|-------|
| Method | POST |
| URL | `http://127.0.0.1:8000/api/mappings/` |
| Authorization | Bearer Token → paste access token |
| Body | raw → JSON |

```json
{
  "patient": 1,
  "doctor": 1
}
```

**Expected Response — 201 Created**

---

### Request 14 — Assign Doctor 2 to Patient 1

| Field | Value |
|-------|-------|
| Method | POST |
| URL | `http://127.0.0.1:8000/api/mappings/` |
| Authorization | Bearer Token → paste access token |
| Body | raw → JSON |

```json
{
  "patient": 1,
  "doctor": 2
}
```

**Expected Response — 201 Created**

---

### Request 15 — Get All Mappings

| Field | Value |
|-------|-------|
| Method | GET |
| URL | `http://127.0.0.1:8000/api/mappings/` |
| Authorization | Bearer Token → paste access token |

**Expected Response — 200 OK** — returns both mappings

---

### Request 16 — Get All Doctors for Patient 1

| Field | Value |
|-------|-------|
| Method | GET |
| URL | `http://127.0.0.1:8000/api/mappings/1/` |
| Authorization | Bearer Token → paste access token |

**Expected Response — 200 OK** — returns both doctors assigned to Patient 1

---

### Request 17 — Delete a Mapping

| Field | Value |
|-------|-------|
| Method | DELETE |
| URL | `http://127.0.0.1:8000/api/mappings/2/` |
| Authorization | Bearer Token → paste access token |

**Expected Response — 204 No Content**

---

### Request 18 — Delete a Patient

| Field | Value |
|-------|-------|
| Method | DELETE |
| URL | `http://127.0.0.1:8000/api/patients/2/` |
| Authorization | Bearer Token → paste access token |

**Expected Response — 204 No Content**

---

### Request 19 — Delete a Doctor

| Field | Value |
|-------|-------|
| Method | DELETE |
| URL | `http://127.0.0.1:8000/api/doctors/2/` |
| Authorization | Bearer Token → paste access token |

**Expected Response — 204 No Content**

---

## Running Tests

Run the full automated test suite:

```bash
python manage.py test
```

Expected output:
```
Creating test database for alias 'default'...
...................
----------------------------------------------------------------------
Ran 19 tests in 0.843s

OK
```

---

## Common Errors & Fixes

| Error | Fix |
|-------|-----|
| `venv\Scripts\activate` not recognized | Run in PowerShell as administrator, or use `venv\Scripts\Activate.ps1` |
| `psycopg2` error on startup | Make sure PostgreSQL service is running |
| `FATAL: password authentication failed` | Check `DB_PASSWORD` in `.env` matches your PostgreSQL password |
| `401 Unauthorized` on API calls | Your access token expired — login again and copy the new one |
| `404` on root URL `/` | Normal — visit `/api/auth/register/` or `/admin/` instead |
| `400 Bad Request` on register | Email already exists — run `python manage.py flush` to reset |
