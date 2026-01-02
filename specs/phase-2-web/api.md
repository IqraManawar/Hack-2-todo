# Phase 2: Web Application - API Specification

## Base URL

```
http://localhost:8000/api/v1
```

## Authentication

All endpoints except `/auth/*` require JWT authentication.

```
Authorization: Bearer <access_token>
```

---

## Auth Endpoints

### POST /auth/register

Register a new user.

**Request:**
```json
{
  "email": "user@example.com",
  "password": "SecurePass123",
  "name": "John Doe"
}
```

**Response: 201 Created**
```json
{
  "id": 1,
  "email": "user@example.com",
  "name": "John Doe",
  "created_at": "2024-01-15T10:30:00Z"
}
```

**Errors:**
- 400: Invalid input / Password too weak
- 409: Email already registered

---

### POST /auth/login

Authenticate and receive tokens.

**Request:**
```json
{
  "email": "user@example.com",
  "password": "SecurePass123"
}
```

**Response: 200 OK**
```json
{
  "access_token": "eyJ...",
  "refresh_token": "eyJ...",
  "token_type": "bearer",
  "expires_in": 900
}
```

**Errors:**
- 401: Invalid credentials

---

### POST /auth/refresh

Get new access token using refresh token.

**Request:**
```json
{
  "refresh_token": "eyJ..."
}
```

**Response: 200 OK**
```json
{
  "access_token": "eyJ...",
  "token_type": "bearer",
  "expires_in": 900
}
```

---

### POST /auth/logout

Invalidate refresh token.

**Request:**
```json
{
  "refresh_token": "eyJ..."
}
```

**Response: 204 No Content**

---

### GET /auth/me

Get current user info.

**Response: 200 OK**
```json
{
  "id": 1,
  "email": "user@example.com",
  "name": "John Doe",
  "created_at": "2024-01-15T10:30:00Z"
}
```

---

## Todo Endpoints

### GET /todos

List todos for current user.

**Query Parameters:**
| Parameter | Type | Description |
|-----------|------|-------------|
| status | string | Filter: pending, completed, archived |
| priority | string | Filter: low, medium, high, critical |
| category | string | Filter by category name |
| search | string | Search in title and description |
| due_before | date | Filter by due date |
| due_after | date | Filter by due date |
| sort | string | Sort: created, due, priority (default: created) |
| order | string | Order: asc, desc (default: desc) |
| limit | int | Pagination limit (default: 20, max: 100) |
| offset | int | Pagination offset (default: 0) |

**Response: 200 OK**
```json
{
  "items": [
    {
      "id": 1,
      "title": "Complete project",
      "description": "Finish the todo app",
      "status": "pending",
      "priority": "high",
      "due_date": "2024-01-20T00:00:00Z",
      "categories": ["work", "urgent"],
      "created_at": "2024-01-15T10:30:00Z",
      "updated_at": null,
      "completed_at": null
    }
  ],
  "total": 42,
  "limit": 20,
  "offset": 0
}
```

---

### POST /todos

Create a new todo.

**Request:**
```json
{
  "title": "Complete project",
  "description": "Finish the todo app",
  "priority": "high",
  "due_date": "2024-01-20",
  "categories": ["work", "urgent"]
}
```

**Response: 201 Created**
```json
{
  "id": 1,
  "title": "Complete project",
  "description": "Finish the todo app",
  "status": "pending",
  "priority": "high",
  "due_date": "2024-01-20T00:00:00Z",
  "categories": ["work", "urgent"],
  "created_at": "2024-01-15T10:30:00Z",
  "updated_at": null,
  "completed_at": null
}
```

**Errors:**
- 400: Invalid input
- 422: Validation error

---

### GET /todos/{id}

Get a specific todo.

**Response: 200 OK**
```json
{
  "id": 1,
  "title": "Complete project",
  "description": "Finish the todo app",
  "status": "pending",
  "priority": "high",
  "due_date": "2024-01-20T00:00:00Z",
  "categories": ["work", "urgent"],
  "created_at": "2024-01-15T10:30:00Z",
  "updated_at": null,
  "completed_at": null
}
```

**Errors:**
- 404: Todo not found

---

### PUT /todos/{id}

Update a todo (full update).

**Request:**
```json
{
  "title": "Updated title",
  "description": "Updated description",
  "priority": "medium",
  "due_date": "2024-01-25",
  "categories": ["work"]
}
```

**Response: 200 OK**
```json
{
  "id": 1,
  "title": "Updated title",
  ...
  "updated_at": "2024-01-16T08:00:00Z"
}
```

---

### PATCH /todos/{id}

Partial update a todo.

**Request:**
```json
{
  "priority": "critical"
}
```

**Response: 200 OK**
```json
{
  "id": 1,
  "priority": "critical",
  ...
  "updated_at": "2024-01-16T08:00:00Z"
}
```

---

### DELETE /todos/{id}

Delete a todo.

**Response: 204 No Content**

**Errors:**
- 404: Todo not found

---

### POST /todos/{id}/complete

Mark todo as completed.

**Response: 200 OK**
```json
{
  "id": 1,
  "status": "completed",
  "completed_at": "2024-01-16T08:00:00Z",
  ...
}
```

---

### POST /todos/{id}/uncomplete

Mark todo as pending.

**Response: 200 OK**
```json
{
  "id": 1,
  "status": "pending",
  "completed_at": null,
  ...
}
```

---

### POST /todos/bulk/complete

Complete multiple todos.

**Request:**
```json
{
  "ids": [1, 2, 3]
}
```

**Response: 200 OK**
```json
{
  "completed": 3,
  "failed": []
}
```

---

### POST /todos/bulk/delete

Delete multiple todos.

**Request:**
```json
{
  "ids": [1, 2, 3]
}
```

**Response: 200 OK**
```json
{
  "deleted": 3,
  "failed": []
}
```

---

## Category Endpoints

### GET /categories

List all categories for current user.

**Response: 200 OK**
```json
{
  "items": [
    {
      "id": 1,
      "name": "work",
      "color": "#3b82f6",
      "todo_count": 5
    }
  ]
}
```

---

### POST /categories

Create a new category.

**Request:**
```json
{
  "name": "personal",
  "color": "#10b981"
}
```

**Response: 201 Created**
```json
{
  "id": 2,
  "name": "personal",
  "color": "#10b981",
  "todo_count": 0
}
```

---

### PUT /categories/{id}

Update a category.

**Request:**
```json
{
  "name": "personal-updated",
  "color": "#8b5cf6"
}
```

**Response: 200 OK**

---

### DELETE /categories/{id}

Delete a category.

**Query Parameters:**
| Parameter | Type | Description |
|-----------|------|-------------|
| cascade | bool | Remove from all todos (default: false) |

**Response: 204 No Content**

**Errors:**
- 400: Category in use (if cascade=false)

---

## Statistics Endpoints

### GET /stats

Get todo statistics for current user.

**Response: 200 OK**
```json
{
  "total": 42,
  "pending": 30,
  "completed": 10,
  "archived": 2,
  "overdue": 5,
  "by_priority": {
    "low": 10,
    "medium": 20,
    "high": 8,
    "critical": 4
  },
  "by_category": {
    "work": 25,
    "personal": 12,
    "urgent": 5
  },
  "completion_rate": 0.25,
  "completed_this_week": 7,
  "created_this_week": 12
}
```

---

## Common Error Responses

### 400 Bad Request
```json
{
  "detail": "Invalid request body",
  "code": "BAD_REQUEST"
}
```

### 401 Unauthorized
```json
{
  "detail": "Invalid or expired token",
  "code": "UNAUTHORIZED"
}
```

### 403 Forbidden
```json
{
  "detail": "Access denied",
  "code": "FORBIDDEN"
}
```

### 404 Not Found
```json
{
  "detail": "Resource not found",
  "code": "NOT_FOUND"
}
```

### 422 Validation Error
```json
{
  "detail": "Validation error",
  "code": "VALIDATION_ERROR",
  "errors": [
    {
      "field": "title",
      "message": "Title is required"
    }
  ]
}
```

### 429 Too Many Requests
```json
{
  "detail": "Rate limit exceeded",
  "code": "RATE_LIMITED",
  "retry_after": 60
}
```

### 500 Internal Server Error
```json
{
  "detail": "Internal server error",
  "code": "INTERNAL_ERROR"
}
```
