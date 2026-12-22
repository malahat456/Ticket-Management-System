# Ticket Management API

A RESTful Ticket Management API built with Django and Django REST Framework. The system allows employees to create and view their own tickets, while staff members can view all tickets and update ticket statuses.

## Features

- User authentication using Token Authentication.
- Employees can create tickets.
- Employees can view only their own tickets.
- Employees cannot access other employees' tickets.
- Staff members can view all tickets.
- Only staff members can update ticket statuses.
- Input validation for ticket creation and status updates.
- Automated API testing.

## Technologies Used

- Python
- Django
- Django REST Framework
- SQLite
- Token Authentication

## 1. Project Setup

Clone the repository:

```bash
git clone <your-repository-url>
```

Navigate to the project directory:

```bash
cd Ticket
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate the virtual environment (Windows):

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install django djangorestframework
```

If Token Authentication is used, also install:

```bash
pip install djangorestframework
```

Make sure `rest_framework` and `rest_framework.authtoken` are configured in `INSTALLED_APPS`.

## 2. Database Migrations

Create migrations:

```bash
python manage.py makemigrations
```

Apply migrations:

```bash
python manage.py migrate
```

## 3. Create Local Test Accounts

Run the Django shell:

```bash
python manage.py shell
```

Create three accounts:

```python
from django.contrib.auth.models import User

# Employee 1
employee1 = User.objects.create_user(
    username="employee1",
    password="test123"
)

# Employee 2
employee2 = User.objects.create_user(
    username="employee2",
    password="test123"
)

# Staff User
staff = User.objects.create_user(
    username="staff",
    password="test123",
    is_staff=True
)
```

Exit the shell:

```python
exit()
```

These accounts are for local development and testing only.

## 4. Run Development Server

Start the Django development server:

```bash
python manage.py runserver
```

The API will be available at:

```text
http://127.0.0.1:8000/
```

## 5. API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/tickets/` | List accessible tickets |
| POST | `/api/tickets/` | Create a ticket |
| GET | `/api/tickets/<id>/` | Retrieve a ticket |
| PATCH | `/api/tickets/<id>/status/` | Update ticket status (Staff only) |

### Ticket Creation Example

**POST** `/api/tickets/`

Request body:

```json
{
    "title": "Laptop issue",
    "description": "Laptop is not working."
}
```

New tickets are automatically assigned to the authenticated user with the default status `open`.

### Update Ticket Status

**PATCH** `/api/tickets/<id>/status/`

Request body:

```json
{
    "status": "in_progress"
}
```

Supported statuses depend on the choices configured in the Ticket model.

## 6. API Authentication

The API uses Token Authentication.

First, generate a token for each local account.

Open Django shell:

```bash
python manage.py shell
```

Generate tokens:

```python
from django.contrib.auth.models import User
from rest_framework.authtoken.models import Token

for username in ["employee1", "employee2", "staff"]:
    user = User.objects.get(username=username)
    token, created = Token.objects.get_or_create(user=user)
    print(username, token.key)
```

Copy the generated token for the account you want to use.

### Authenticate API Requests

In Postman:

1. Open the request.
2. Select the **Authorization** tab.
3. Select **API Key / Token Authentication** as appropriate, or use the Headers tab.
4. Add the following header:

```text
Key: Authorization
Value: Token YOUR_TOKEN_HERE
```

Replace `YOUR_TOKEN_HERE` with the generated token.

You can now send authenticated API requests.

### Example

```text
GET http://127.0.0.1:8000/api/tickets/
```

Header:

```text
Authorization: Token YOUR_TOKEN_HERE
```

**Important:** Use the employee1 token to test employee permissions, employee2 token to test another employee's access, and staff token to test staff permissions.

## 7. Run Automated Tests

Execute all test cases:

```bash
python manage.py test
```

The automated tests verify:

1. Unauthenticated users cannot access protected endpoints.
2. Employees can create tickets.
3. Invalid ticket data is rejected.
4. Employees can only see their own tickets.
5. Employees cannot access other employees' tickets.
6. Staff can view all tickets.
7. Employees cannot update ticket statuses.
8. Staff can successfully update ticket statuses.

Successful execution should display:

```text
Ran 8 tests

OK
```

## 8. Development Notes

- Do not use production credentials for local testing.
- Never commit secret keys or sensitive credentials.
- Run migrations whenever database models change.
- Use separate employee and staff accounts to verify access permissions.

