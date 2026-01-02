# Phase 2: Web Application - Requirements

## Functional Requirements

### FR-1: User Authentication

#### FR-1.1: Registration
- Users can register with email and password
- Email must be unique
- Password must meet complexity requirements (8+ chars, mixed case, number)
- Email verification (optional for hackathon)

#### FR-1.2: Login
- Users can login with email and password
- Returns JWT access token and refresh token
- Access token expires in 15 minutes
- Refresh token expires in 7 days

#### FR-1.3: Token Management
- Refresh token endpoint to get new access token
- Logout invalidates refresh token
- Token stored securely in httpOnly cookies or localStorage

#### FR-1.4: Password Management
- Users can change their password
- Password reset via email (optional)

### FR-2: Todo API

#### FR-2.1: Create Todo
- POST /api/todos
- Requires authentication
- Associates todo with current user
- Validates all input fields
- Returns created todo with ID

#### FR-2.2: List Todos
- GET /api/todos
- Returns only current user's todos
- Supports pagination (limit, offset)
- Supports filtering (status, priority, category)
- Supports sorting (created, due, priority)
- Supports search query

#### FR-2.3: Get Todo
- GET /api/todos/{id}
- Returns 404 if not found or not owned by user
- Returns full todo details

#### FR-2.4: Update Todo
- PUT /api/todos/{id}
- Partial updates supported (PATCH)
- Validates ownership
- Updates modified timestamp

#### FR-2.5: Delete Todo
- DELETE /api/todos/{id}
- Validates ownership
- Returns 204 No Content on success

#### FR-2.6: Bulk Operations
- POST /api/todos/bulk/complete
- POST /api/todos/bulk/delete
- Accept array of IDs
- Validate ownership for all

### FR-3: Category API

#### FR-3.1: Category CRUD
- CRUD operations for categories
- Categories are user-scoped
- Cannot delete category in use (or cascade option)

### FR-4: Statistics API

#### FR-4.1: User Statistics
- GET /api/stats
- Returns todo statistics for current user
- Same data as Phase 1 stats command

### FR-5: Frontend Features

#### FR-5.1: Authentication UI
- Login page
- Registration page
- Logout functionality
- Protected routes

#### FR-5.2: Todo List View
- Display todos in list or card view
- Filter sidebar/dropdown
- Sort controls
- Search bar
- Pagination or infinite scroll

#### FR-5.3: Todo Detail View
- View full todo details
- Edit inline or in modal
- Delete with confirmation

#### FR-5.4: Create/Edit Todo
- Form with validation
- Date picker for due date
- Priority selector
- Category multi-select

#### FR-5.5: Dashboard
- Overview statistics
- Recent todos
- Overdue todos alert
- Quick actions

## Non-Functional Requirements

### NFR-1: Performance
- API response time <200ms (p95)
- Frontend initial load <2s
- Smooth UI interactions (60fps)

### NFR-2: Security
- JWT tokens properly secured
- CORS configured correctly
- SQL injection prevention (parameterized queries)
- XSS prevention (React escaping + CSP)
- Rate limiting on auth endpoints

### NFR-3: Scalability
- Stateless API design
- Database connection pooling
- Ready for horizontal scaling

### NFR-4: Accessibility
- Semantic HTML
- ARIA labels where needed
- Keyboard navigation
- Color contrast compliance

### NFR-5: Responsiveness
- Mobile-first design
- Works on screens 320px to 4K
- Touch-friendly interactions

### NFR-6: Developer Experience
- OpenAPI/Swagger documentation
- Hot reload in development
- Clear error messages
- Logging for debugging
