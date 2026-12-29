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
- Docker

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

## Run with Docker

Requires [Docker Desktop](https://www.docker.com/products/docker-desktop/) (or Docker Engine with Compose).

1. Copy `.env.example` to `.env` and set your own `SECRET_KEY`.
2. Build and start the app. Migrations run automatically:

```bash
docker compose up --build -d
```

3. Create an admin user, then an API token for that user:

```bash
docker compose exec web python manage.py createsuperuser
docker compose exec web python manage.py drf_create_token <username>
```

The application will be available at `http://localhost:8000/admin/` and `http://localhost:8000/api/tickets/`.
Send the token in the `Authorization: Token <token>` header.

Useful commands:

```bash
docker compose logs -f web   # view logs
docker compose down          # stop (data is kept)
docker compose down -v       # stop and DELETE the database
```

The SQLite database is stored in the `tms_data` Docker volume, separate from the local `db.sqlite3`.

## API Testing

APIs can be tested using Postman.

Supported HTTP methods include:

- GET
- POST
- PUT / PATCH
- DELETE

## Development

This project was developed as a backend development project to practice Django, Django REST Framework, API development, authentication, database operations, and access control.

