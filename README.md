# Texas Class SMS

A small Django REST Framework student management project for practicing CRUD
APIs. It exposes a `Student` resource (first name, last name, phone number,
email, date joined) through a simple REST API.

## Project Layout

```
texas-class-sms/
├── core/           # Django project (settings, root URLs, WSGI/ASGI)
├── students/       # Student app (models, serializers, views, URLs)
├── manage.py
└── requirements.txt
```

## Requirements

- Python 3.10+
- pip

## Setup

1. Clone the repository and move into it:

   ```bash
   git clone https://github.com/aviralale/texas-class-sms
   cd texas-class-sms
   ```

2. Create and activate a virtual environment:

   ```bash
   python -m venv venv

   # Windows
   venv\Scripts\activate

   # macOS / Linux
   source venv/bin/activate
   ```

3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Apply database migrations:

   ```bash
   python manage.py migrate
   ```

5. (Optional) Create an admin user to access the Django admin site:

   ```bash
   python manage.py createsuperuser
   ```

6. Run the development server:

   ```bash
   python manage.py runserver
   ```

   The API is now available at `http://127.0.0.1:8000/api/`, and the
   Django admin at `http://127.0.0.1:8000/admin/`.

## API Endpoints

| Method | Endpoint                | Description                |
|--------|--------------------------|----------------------------|
| GET    | `/api/students/`         | List all students          |
| POST   | `/api/students/`         | Create a new student       |
| GET    | `/api/students/<id>/`    | Retrieve a single student  |
| PUT    | `/api/students/<id>/`    | Update a student (full)    |
| PATCH  | `/api/students/<id>/`    | Update a student (partial) |
| DELETE | `/api/students/<id>/`    | Delete a student           |

### Student fields

| Field          | Type     | Notes                     |
|----------------|----------|----------------------------|
| `first_name`   | string   | required                  |
| `last_name`    | string   | required                  |
| `phone_number` | string   | required                  |
| `email`        | string   | required, unique          |
| `date_joined`  | datetime | set automatically         |

### Example: create a student through curl , or use POSTMAN

```bash
curl -X POST http://127.0.0.1:8000/api/students/ \
  -H "Content-Type: application/json" \
  -d '{"first_name": "Jane", "last_name": "Doe", "phone_number": "1234567890", "email": "jane@example.com"}'
```


## Running Tests

```bash
python manage.py test
```

## Notes

- This project uses SQLite for local development; the database file
  (`db.sqlite3`) is ignored by git, so run `migrate` after cloning.
