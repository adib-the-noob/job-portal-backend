# Job Search Platform Backend

A modern job searching platform built with FastAPI, Beanie ODM, and MongoDB.

## Features
- 🚀 FastAPI with async support
- 📊 Beanie ODM for MongoDB
- 🔐 JWT authentication with OAuth2
- 🔒 Bcrypt password hashing
- 🔍 Advanced job search with filters
- 👥 User and job management
- 📝 Automatic API documentation with Swagger UI
- 🏗️ Clean architecture with models, schemas, and routers
- 🛡️ Protected routes with JWT middleware

## Tech Stack
- **Framework**: FastAPI
- **Database**: MongoDB with Beanie ODM
- **Authentication**: JWT tokens with OAuth2
- **Password Hashing**: Bcrypt
- **Package Manager**: uv

## Quick Start

### 1. Install dependencies
```bash
uv sync
```

### 2. Set up environment
```bash
cp .env.example .env
```

### 3. Run the server
```bash
uv run python main.py
```

The API will be available at `http://localhost:8000`

## API Documentation
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

## Project Structure
```
├── models/          # Database models (Beanie ODM)
├── schemas/         # Pydantic schemas for validation
├── router/          # API endpoints
├── main.py          # Application entry point
├── config.py        # Configuration settings
└── database.py      # Database connection
```

## Key Features

### Job Management
- Create, read, update, and delete job postings
- Search jobs by location, type, experience level
- Find jobs by required skills
- Soft delete functionality

### User Management
- User registration with password hashing
- JWT-based authentication with OAuth2
- Profile management
- Search candidates by skills and experience
- Support for both job seekers and employers
- Protected routes with JWT middleware

## JWT Authentication

### Getting Started
1. **Register a user**: `POST /users/register`
2. **Login**: `POST /auth/login` with form data (username=email, password)
3. **Get JWT token**: Response contains `access_token`
4. **Access protected routes**: Include `Authorization: Bearer YOUR_TOKEN` header

### Protected Endpoints
All endpoints that require authentication:
- `GET/PUT/DELETE /users/*` - User management
- `POST/PUT/DELETE /jobs/*` - Job management (except GET)
- `GET /auth/me` - Get current user profile

### Example Usage
```bash
# Login and get token
curl -X POST "http://localhost:8000/auth/login" \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "username=user@example.com&password=password"

# Use token for protected requests
curl -X GET "http://localhost:8000/auth/me" \
  -H "Authorization: Bearer YOUR_TOKEN_HERE"
```

For more examples, see `jwt_examples.py`

## Installation Guide
For detailed installation instructions, see [INSTALL.md](INSTALL.md)

## License
MIT License
