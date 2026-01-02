# Phase 2: Web Application - Architecture

## System Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                         Frontend (React)                         │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────────────────┐ │
│  │   Pages     │  │ Components  │  │     State Management    │ │
│  │  - Login    │  │ - TodoList  │  │  - React Query (server) │ │
│  │  - Register │  │ - TodoItem  │  │  - Zustand (client)     │ │
│  │  - Dashboard│  │ - TodoForm  │  │                         │ │
│  │  - Todos    │  │ - Filters   │  │                         │ │
│  └─────────────┘  └─────────────┘  └─────────────────────────┘ │
└────────────────────────────┬────────────────────────────────────┘
                             │ HTTP/REST
                             ▼
┌─────────────────────────────────────────────────────────────────┐
│                      Backend (FastAPI)                           │
│  ┌─────────────────────────────────────────────────────────────┐│
│  │                    API Layer (Routers)                       ││
│  │  /api/auth/*    /api/todos/*    /api/categories/*   /api/*  ││
│  └──────────────────────────┬──────────────────────────────────┘│
│                             │                                    │
│  ┌──────────────────────────┴──────────────────────────────────┐│
│  │                    Service Layer                             ││
│  │  AuthService    TodoService    CategoryService    StatsServ  ││
│  └──────────────────────────┬──────────────────────────────────┘│
│                             │                                    │
│  ┌──────────────────────────┴──────────────────────────────────┐│
│  │                   Repository Layer                           ││
│  │  UserRepository  TodoRepository  CategoryRepository          ││
│  └──────────────────────────┬──────────────────────────────────┘│
└─────────────────────────────┼───────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│                      PostgreSQL Database                         │
│  ┌───────────┐  ┌───────────┐  ┌───────────┐  ┌───────────────┐│
│  │   users   │  │   todos   │  │ categories│  │todo_categories││
│  └───────────┘  └───────────┘  └───────────┘  └───────────────┘│
└─────────────────────────────────────────────────────────────────┘
```

## Directory Structure

### Backend

```
src/backend/
├── app/
│   ├── __init__.py
│   ├── main.py                 # FastAPI application
│   ├── config.py               # Configuration settings
│   ├── dependencies.py         # Dependency injection
│   ├── api/
│   │   ├── __init__.py
│   │   ├── router.py           # Main API router
│   │   └── v1/
│   │       ├── __init__.py
│   │       ├── auth.py         # Auth endpoints
│   │       ├── todos.py        # Todo endpoints
│   │       ├── categories.py   # Category endpoints
│   │       └── stats.py        # Statistics endpoints
│   ├── core/
│   │   ├── __init__.py
│   │   ├── security.py         # JWT, password hashing
│   │   └── exceptions.py       # Custom exceptions
│   ├── models/
│   │   ├── __init__.py
│   │   ├── user.py             # User SQLAlchemy model
│   │   ├── todo.py             # Todo SQLAlchemy model
│   │   └── category.py         # Category SQLAlchemy model
│   ├── schemas/
│   │   ├── __init__.py
│   │   ├── user.py             # User Pydantic schemas
│   │   ├── todo.py             # Todo Pydantic schemas
│   │   ├── category.py         # Category Pydantic schemas
│   │   └── token.py            # Token schemas
│   ├── services/
│   │   ├── __init__.py
│   │   ├── auth_service.py
│   │   ├── todo_service.py
│   │   └── category_service.py
│   ├── repositories/
│   │   ├── __init__.py
│   │   ├── base.py
│   │   ├── user_repository.py
│   │   ├── todo_repository.py
│   │   └── category_repository.py
│   └── db/
│       ├── __init__.py
│       ├── session.py          # Database session
│       └── migrations/         # Alembic migrations
├── tests/
│   ├── __init__.py
│   ├── conftest.py
│   ├── test_auth.py
│   ├── test_todos.py
│   └── test_categories.py
├── alembic.ini
├── requirements.txt
└── Dockerfile
```

### Frontend

```
src/frontend/
├── public/
│   └── index.html
├── src/
│   ├── main.tsx               # Entry point
│   ├── App.tsx                # Root component
│   ├── api/
│   │   ├── client.ts          # Axios instance
│   │   ├── auth.ts            # Auth API calls
│   │   ├── todos.ts           # Todo API calls
│   │   └── categories.ts      # Category API calls
│   ├── components/
│   │   ├── common/
│   │   │   ├── Button.tsx
│   │   │   ├── Input.tsx
│   │   │   ├── Modal.tsx
│   │   │   └── ...
│   │   ├── todo/
│   │   │   ├── TodoList.tsx
│   │   │   ├── TodoItem.tsx
│   │   │   ├── TodoForm.tsx
│   │   │   └── TodoFilters.tsx
│   │   ├── auth/
│   │   │   ├── LoginForm.tsx
│   │   │   └── RegisterForm.tsx
│   │   └── layout/
│   │       ├── Header.tsx
│   │       ├── Sidebar.tsx
│   │       └── Layout.tsx
│   ├── pages/
│   │   ├── LoginPage.tsx
│   │   ├── RegisterPage.tsx
│   │   ├── DashboardPage.tsx
│   │   └── TodosPage.tsx
│   ├── hooks/
│   │   ├── useAuth.ts
│   │   ├── useTodos.ts
│   │   └── useCategories.ts
│   ├── store/
│   │   ├── authStore.ts
│   │   └── uiStore.ts
│   ├── types/
│   │   ├── todo.ts
│   │   ├── user.ts
│   │   └── api.ts
│   └── utils/
│       ├── date.ts
│       └── validation.ts
├── package.json
├── tsconfig.json
├── vite.config.ts
├── tailwind.config.js
└── Dockerfile
```

## Docker Compose Setup

```yaml
# docker-compose.yml
version: '3.8'

services:
  backend:
    build: ./src/backend
    ports:
      - "8000:8000"
    environment:
      - DATABASE_URL=postgresql://user:pass@db:5432/todos
      - JWT_SECRET=secret
    depends_on:
      - db

  frontend:
    build: ./src/frontend
    ports:
      - "3000:3000"
    environment:
      - VITE_API_URL=http://localhost:8000

  db:
    image: postgres:15
    environment:
      - POSTGRES_USER=user
      - POSTGRES_PASSWORD=pass
      - POSTGRES_DB=todos
    volumes:
      - postgres_data:/var/lib/postgresql/data
    ports:
      - "5432:5432"

volumes:
  postgres_data:
```

## Authentication Flow

```
┌──────────┐          ┌──────────┐          ┌──────────┐
│  Client  │          │  Backend │          │    DB    │
└────┬─────┘          └────┬─────┘          └────┬─────┘
     │                     │                     │
     │  POST /auth/login   │                     │
     │  {email, password}  │                     │
     │────────────────────>│                     │
     │                     │   Verify user       │
     │                     │────────────────────>│
     │                     │<────────────────────│
     │                     │   Hash password     │
     │                     │   Generate JWT      │
     │  {access, refresh}  │                     │
     │<────────────────────│                     │
     │                     │                     │
     │  GET /api/todos     │                     │
     │  Auth: Bearer JWT   │                     │
     │────────────────────>│                     │
     │                     │   Validate JWT      │
     │                     │   Extract user_id   │
     │                     │────────────────────>│
     │     [todos]         │<────────────────────│
     │<────────────────────│                     │
```

## API Versioning

- All API routes prefixed with `/api/v1/`
- Allows for future breaking changes
- Version in URL, not header

## Error Handling

```python
# Standard error response
{
    "detail": "Human readable message",
    "code": "ERROR_CODE",
    "errors": [  # Optional, for validation errors
        {"field": "email", "message": "Invalid email format"}
    ]
}
```

## Middleware Stack

1. CORS middleware
2. Request ID middleware
3. Logging middleware
4. Authentication middleware
5. Rate limiting middleware
