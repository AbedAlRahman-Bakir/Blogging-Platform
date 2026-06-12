# Blogging Platform API

A RESTful API for a personal blogging platform, built with **Flask**, **SQLAlchemy**, and **JWT** authentication. It supports full CRUD operations on blog posts, user registration/login, and wildcard search across posts.

This is a solution to the [Blogging Platform API](https://roadmap.sh/projects/blogging-platform-api) project from [roadmap.sh](https://roadmap.sh).

## Project Description

> Build a RESTful API for a personal blogging platform.

You are required to create a simple RESTful API with basic CRUD operations (Create, Read, Update, Delete) for a personal blogging platform.

### Goals

This project helps you:

- Understand what RESTful APIs are, including best practices and conventions
- Learn how to create a RESTful API
- Learn about common HTTP methods like `GET`, `POST`, `PUT`, `PATCH`, `DELETE`
- Learn about status codes and error handling in APIs
- Learn how to perform CRUD operations using an API
- Learn how to work with databases

### Requirements

The API allows users to perform the following operations:

- Create a new blog post
- Update an existing blog post
- Delete an existing blog post
- Get a single blog post
- Get all blog posts
- Filter blog posts by a search term (wildcard search on title, content, or category)

> Note: The base project does not require pagination, authentication, or authorization. This implementation goes a step further and adds **JWT-based authentication** and **per-user post ownership** on top of the core CRUD functionality.

## Tech Stack

- **Language:** Python
- **Framework:** Flask (application factory + Blueprints)
- **ORM:** Flask-SQLAlchemy
- **Auth:** Flask-JWT-Extended (access & refresh tokens stored in cookies)
- **Password hashing:** Flask-Bcrypt
- **Migrations:** Flask-Migrate (Alembic)
- **Server:** Waitress
- **Database:** SQLite (development); configurable for production via `DATABASE_PROD_URL`
- **Testing:** pytest, pytest-flask, pytest-cov

## Project Structure

```
Blogging-Platform/
├── app/
│   ├── __init__.py          # Application factory (create_app)
│   ├── extensions.py        # db, migrate, bcrypt, jwt setup
│   ├── Models/
│   │   ├── models.py        # User and Blog models
│   │   └── types.py         # Custom JSON-encoded column type for tags
│   ├── routes/
│   │   ├── auth.py          # Register, login, refresh, logout
│   │   ├── main.py          # Home, dashboard, login pages
│   │   └── posts.py         # Blog post CRUD + search
│   ├── utils/
│   │   ├── decoraters.py    # jwt_refresh_or_redirect decorator
│   │   └── functions.py     # Validation helpers
│   ├── static/              # CSS & JS
│   └── templates/           # Jinja2 templates
├── migrations/              # Alembic migrations
├── tests/                   # unit, integration, functional tests
├── config.py                # Environment-based configuration
├── run.py                   # Entry point (Waitress server)
└── requirements.txt
```

## Getting Started

### Prerequisites

- Python 3.10+

### Installation

```bash
# Clone the repository
git clone <repo-url>
cd Blogging-Platform

# Create and activate a virtual environment
python -m venv venv
# Windows
venv\Scripts\activate
# macOS / Linux
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### Environment Variables

Create a `.env` file in the project root:

```env
FLASK_ENV=development
APP_SECRET_KEY=your-secret-key
JWT_SECRET_KEY=your-jwt-secret-key
# Optional (production)
# DATABASE_PROD_URL=postgresql://user:pass@host/dbname
# DATABASE_TEST_URL=sqlite:///:memory:
```

### Database Setup

```bash
flask --app run db upgrade
```

### Running the App

```bash
python run.py
```

The server starts on `http://0.0.0.0:5000`.

## API Endpoints

### Authentication (`/auth`)

| Method | Endpoint         | Description                                  |
|--------|------------------|----------------------------------------------|
| POST   | `/auth/register` | Register a new user                          |
| POST   | `/auth/login`    | Log in and receive access/refresh cookies    |
| POST   | `/auth/refresh`  | Refresh the access token (refresh token req.)|
| GET    | `/auth/logout`   | Log out and clear cookies                    |

### Blog Posts (`/posts`)

| Method | Endpoint                      | Description                            |
|--------|-------------------------------|----------------------------------------|
| POST   | `/posts/create_post`          | Create a new blog post (auth required) |
| PUT    | `/posts/update_post/<id>`     | Update a blog post (owner only)        |
| DELETE | `/posts/delete_post/<id>`     | Delete a blog post (owner only)        |
| GET    | `/posts/view_post/<id>`       | View a single blog post                |
| GET    | `/posts/search?term=<term>`   | List all posts, optionally filtered    |

### Pages (`main`)

| Method | Endpoint     | Description                                |
|--------|--------------|--------------------------------------------|
| GET    | `/`          | Redirects to dashboard or login            |
| GET    | `/login`     | Login / register page                      |
| GET    | `/dashboard` | Logged-in user's posts (auth required)     |

## Example Requests

### Create a blog post

```http
POST /posts/create_post
Content-Type: application/json

{
  "title": "My First Blog Post",
  "content": "This is the content of my first blog post.",
  "category": "Technology",
  "tags": ["Tech", "Programming"]
}
```

**Response — `201 Created`**

```json
{
  "id": 1,
  "title": "My First Blog Post",
  "content": "This is the content of my first blog post.",
  "category": "Technology",
  "tags": ["Tech", "Programming"],
  "createdAt": "2021-09-01T12:00:00Z",
  "updatedAt": "2021-09-01T12:00:00Z"
}
```

Validation errors return `400 Bad Request` with an `errors` object.

### Update a blog post

```http
PUT /posts/update_post/1
Content-Type: application/json

{
  "title": "My Updated Blog Post",
  "content": "This is the updated content.",
  "category": "Technology",
  "tags": ["Tech", "Programming"]
}
```

Returns `200 OK` with the updated post, `400` on validation errors, `403` if not the owner, or `404` if not found.

### Delete a blog post

```http
DELETE /posts/delete_post/1
```

Returns `204 No Content` on success, `403` if not the owner, or `404` if not found.

### Search posts

```http
GET /posts/search?term=tech
```

Performs a case-insensitive wildcard search across the `title`, `content`, and `category` fields.

## Running Tests

```bash
pytest

# with coverage
pytest --cov=app
```

## License

This project was built for learning purposes as part of the [roadmap.sh](https://roadmap.sh/projects/blogging-platform-api) backend projects.
