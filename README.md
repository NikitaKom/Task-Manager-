# Task Manager API

A RESTful Task Manager API built with **Python, FastAPI, PostgreSQL, and SQLAlchemy 2.0**.

This project is currently in its **early alpha stage**. It provides the core functionality for managing tasks through a REST API, with automatic interactive API documentation powered by Swagger UI.

The project is being developed incrementally, with plans to introduce additional features such as filtering, authentication, automated testing, and a browser-based interface.

## Features

### Currently implemented

- Create new tasks
- Retrieve all tasks
- Retrieve a task by its ID
- Update existing tasks
- Delete tasks
- PostgreSQL database integration
- SQLAlchemy 2.0 ORM
- Pydantic request and response validation
- Automatic API documentation with Swagger UI
- Basic error handling, including `404 Not Found` responses

### Task properties

Each task currently supports the following fields:

| Field | Type | Description |
|---|---|---|
| `id` | Integer | Unique task identifier |
| `title` | String | Task title (required, maximum 150 characters at database level) |
| `description` | String / Null | Optional task description |
| `status` | String | Task status |
| `priority` | String | Task priority |
| `created_at` | Datetime | Task creation timestamp |
| `updated_at` | Datetime | Last update timestamp |
| `due_date` | Datetime / Null | Optional task deadline |

**Available statuses:**
- `NEW`
- `IN_PROGRESS`
- `DONE`

**Available priorities:**
- `LOW`
- `MEDIUM`
- `HIGH`

## Tech Stack

- **Python 3.12**
- **FastAPI** — Web framework for building the REST API
- **PostgreSQL 17** — Relational database
- **SQLAlchemy 2.0** — ORM and database interaction
- **Psycopg 3** — PostgreSQL driver
- **Pydantic** — Data validation and serialization
- **Uvicorn** — ASGI server
- **python-dotenv** — Environment variable management

## Project Structure

```text
testproj/
│
├── app/
│   ├── db/
│   │   ├── base.py
│   │   ├── db.py
│   │   └── session.py
│   │
│   ├── models/
│   │   └── task.py
│   │
│   ├── repositories/
│   │   └── task.py
│   │
│   ├── schemas/
│   │   └── task.py
│   │
│   ├── routers/
│   │   └── tasks.py
│   │
│   └── main.py
│
├── .env
├── .gitignore
└── README.md
```

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/YOUR_REPOSITORY.git
cd YOUR_REPOSITORY
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it:

**Windows (Command Prompt):**
```cmd
.venv\Scripts\activate.bat
```

**Linux / macOS:**
```bash
source .venv/bin/activate
```

### 3. Install dependencies
