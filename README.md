# Inventory Management System

A RESTful API built with **FastAPI** and **SQLAlchemy** for managing inventory items efficiently. Designed with a clean, modular architecture separating concerns across routers, models, schemas, and services.

## Project Structure
```
Inventory_management/
├── app/
│   ├── database/
│   │   └── db.py           # DB connection & session setup
│   ├── models/
│   │   └── item_model.py   # SQLAlchemy ORM models
│   ├── routers/
│   │   └── item_router.py  # API route handlers
│   ├── schemas/
│   │   └── item_schema.py  # Pydantic request/response schemas
│   ├── services/
│   │   └── item_service.py # Business logic layer
│   └── __init__.py
├── main.py                 # App entry point
├── inventory.db            # SQLite database
└── requirements.txt        # Dependencies
```

## Features

- Full CRUD operations on inventory items
- SQLite database with SQLAlchemy ORM
- Clean separation of concerns (MVC-like structure)
- Auto-generated Swagger UI documentation via FastAPI
- Pydantic schema validation for request and response data

## Tech Stack

- Python 3.13
- FastAPI
- SQLAlchemy
- SQLite
- Pydantic

## Getting Started
```bash
pip install -r requirements.txt
uvicorn main:app --reload
```

Then open: `http://127.0.0.1:8000/docs`
