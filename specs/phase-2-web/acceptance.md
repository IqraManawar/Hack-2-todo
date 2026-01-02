# Phase 2: Web Application - Acceptance Criteria

## AC-1: Authentication

### AC-1.1: Registration
- [ ] User can register with valid email, password, and name
- [ ] Password validation enforces complexity rules
- [ ] Duplicate email shows appropriate error
- [ ] Successful registration returns user data (no password)

### AC-1.2: Login
- [ ] Valid credentials return access and refresh tokens
- [ ] Invalid credentials return 401 error
- [ ] Tokens have correct expiration times
- [ ] Access token works for protected endpoints

### AC-1.3: Token Management
- [ ] Refresh token endpoint returns new access token
- [ ] Expired refresh token returns 401
- [ ] Logout invalidates refresh token
- [ ] Revoked refresh token cannot be used

### AC-1.4: Protected Routes
- [ ] Endpoints without token return 401
- [ ] Endpoints with invalid token return 401
- [ ] Endpoints with expired token return 401

## AC-2: Todo API

### AC-2.1: Create Todo
- [ ] POST /todos creates new todo
- [ ] Todo is associated with authenticated user
- [ ] All optional fields work correctly
- [ ] Invalid input returns 422 with field errors
- [ ] Created todo is returned with ID

### AC-2.2: List Todos
- [ ] GET /todos returns only user's todos
- [ ] Pagination works (limit/offset)
- [ ] Status filter works
- [ ] Priority filter works
- [ ] Category filter works
- [ ] Search works on title and description
- [ ] Sorting works (created, due, priority)
- [ ] Order (asc/desc) works

### AC-2.3: Get/Update/Delete Todo
- [ ] GET /todos/{id} returns todo details
- [ ] Cannot access other user's todos (404)
- [ ] PUT updates all fields
- [ ] PATCH updates only specified fields
- [ ] DELETE removes todo
- [ ] updated_at is set on updates

### AC-2.4: Complete/Uncomplete
- [ ] POST /todos/{id}/complete marks as completed
- [ ] completed_at timestamp is set
- [ ] POST /todos/{id}/uncomplete marks as pending
- [ ] completed_at is cleared

### AC-2.5: Bulk Operations
- [ ] Bulk complete works for multiple IDs
- [ ] Bulk delete works for multiple IDs
- [ ] Only user's todos are affected
- [ ] Invalid IDs are reported in response

## AC-3: Category API

### AC-3.1: Category CRUD
- [ ] List returns user's categories with todo counts
- [ ] Create adds new category
- [ ] Update changes name/color
- [ ] Delete removes category
- [ ] Cannot create duplicate category names

### AC-3.2: Category-Todo Relationship
- [ ] Assigning category to todo works
- [ ] Multiple categories per todo works
- [ ] Deleting category removes from todos

## AC-4: Statistics API

### AC-4.1: User Statistics
- [ ] Returns accurate total count
- [ ] Returns accurate status breakdown
- [ ] Returns accurate priority breakdown
- [ ] Returns accurate category breakdown
- [ ] Returns completion rate
- [ ] Returns overdue count

## AC-5: Frontend - Authentication

### AC-5.1: Login Page
- [ ] Login form with email and password
- [ ] Form validation on submit
- [ ] Error messages for invalid credentials
- [ ] Redirect to dashboard on success
- [ ] Link to registration page

### AC-5.2: Registration Page
- [ ] Registration form with all fields
- [ ] Password confirmation field
- [ ] Form validation with error messages
- [ ] Success message and redirect to login
- [ ] Link to login page

### AC-5.3: Auth State
- [ ] User stays logged in on refresh (token persistence)
- [ ] Logout clears tokens and redirects
- [ ] Protected routes redirect to login

## AC-6: Frontend - Todo Management

### AC-6.1: Todo List
- [ ] Displays todos in list format
- [ ] Shows status, priority, due date, title
- [ ] Color-coded priorities
- [ ] Overdue items highlighted
- [ ] Empty state message when no todos

### AC-6.2: Filtering and Sorting
- [ ] Status filter dropdown works
- [ ] Priority filter dropdown works
- [ ] Category filter works
- [ ] Search input filters in real-time
- [ ] Sort controls work

### AC-6.3: Todo Actions
- [ ] Complete/uncomplete with single click
- [ ] Delete with confirmation
- [ ] Edit opens form/modal
- [ ] Quick actions are intuitive

### AC-6.4: Create/Edit Form
- [ ] All fields present and functional
- [ ] Date picker for due date
- [ ] Priority selector
- [ ] Category multi-select
- [ ] Form validation
- [ ] Submit creates/updates todo

### AC-6.5: Dashboard
- [ ] Shows statistics summary
- [ ] Shows recent todos
- [ ] Shows overdue todos (if any)
- [ ] Quick add todo button

## AC-7: Non-Functional

### AC-7.1: Performance
- [ ] API responses <200ms (local)
- [ ] Frontend loads <2s
- [ ] No UI jank during interactions

### AC-7.2: Responsiveness
- [ ] Works on mobile (320px)
- [ ] Works on tablet (768px)
- [ ] Works on desktop (1024px+)
- [ ] Touch-friendly interactions

### AC-7.3: Accessibility
- [ ] All forms have labels
- [ ] Keyboard navigation works
- [ ] Focus indicators visible
- [ ] Error messages associated with fields

### AC-7.4: Security
- [ ] Passwords are hashed
- [ ] JWT tokens have short expiry
- [ ] CORS is configured correctly
- [ ] No sensitive data in frontend logs

## AC-8: Docker Setup

### AC-8.1: Docker Compose
- [ ] `docker compose up` starts all services
- [ ] Backend is accessible at localhost:8000
- [ ] Frontend is accessible at localhost:3000
- [ ] Database persists between restarts
- [ ] Hot reload works in development

## Test Scenarios

### Scenario 1: New User Workflow
```
1. User visits /register
2. Fills form and submits
3. Redirected to /login
4. Logs in with credentials
5. Redirected to /dashboard
6. Creates first todo
7. Views todo in list
8. Marks todo as complete
9. Sees stats update
```

### Scenario 2: Returning User
```
1. User visits site (has token)
2. Automatically logged in
3. Sees previous todos
4. Filters by priority
5. Edits a todo
6. Logs out
7. Cannot access /todos
```

### Scenario 3: Multi-Device
```
1. User logs in on device A
2. Creates todo
3. User logs in on device B
4. Sees the same todo
5. Completes todo on device B
6. Device A refreshes, sees completed
```

## Definition of Done

Phase 2 is complete when:

1. All acceptance criteria above are met
2. API documentation (Swagger) is accessible
3. Docker Compose setup works out of the box
4. Unit test coverage >70%
5. Integration tests for critical paths
6. No critical security vulnerabilities
7. Mobile-responsive design verified
8. Ready for containerization (Phase 4)
