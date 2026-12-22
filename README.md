# Ticket Management System (TMS)

A RESTful Ticket Management System built with Django and Django REST Framework.

## Overview

The Ticket Management System allows users to create and manage support tickets through REST APIs. It provides authentication, ticket management, and role-based access to ticket operations.

## Features

- User authentication using token-based authentication.
- Create new support tickets.
- Retrieve ticket information.
- Users can access their own tickets.
- Staff users can manage ticket statuses.
- Update ticket status.
- Ticket validation and error handling.
- RESTful API endpoints.

## Technologies Used

- Python
- Django
- Django REST Framework
- SQLite3
- REST APIs
- Git & GitHub

## Project Structure

```text
TMS/
│
├── TMS/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── Ticket/
│   ├── migrations/
│   ├── admin.py
│   ├── models.py
│   ├── serializers.py
│   ├── tests.py
│   ├── urls.py
│   └── views.py
│
├── manage.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/malahat456/Ticket-Management-System.git
```

### 2. Navigate to the project directory

```bash
cd Ticket-Management-System
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate virtual environment

Windows:

```bash
venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Apply migrations

```bash
python manage.py migrate
```

### 7. Run the development server

```bash
python manage.py runserver
```

The application will be available at:

`http://127.0.0.1:8000/`

## API Testing

APIs can be tested using Postman.

Supported HTTP methods include:

- GET
- POST
- PUT / PATCH
- DELETE

## Development

This project was developed as a backend development project to practice Django, Django REST Framework, API development, authentication, database operations, and access control.

