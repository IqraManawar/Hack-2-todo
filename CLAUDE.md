# Claude Code Instructions

## Project Overview

This is the "Evolution of Todo" hackathon project - a spec-driven development project transforming a simple console app into a cloud-native AI-powered distributed system.

## Current Phase: Phase 1 - In-Memory Console Application

### Objective
Build a Python command-line todo application with in-memory storage that demonstrates all 5 basic CRUD operations.

### Technology Stack
- Python 3.13+
- UV package manager
- No external dependencies for Phase 1

## Development Approach

### Spec-Driven Development
1. **Read specifications first** - All specs are in `/specs/phase-1-console/`
2. **Generate code from specs** - Use the detailed specs to generate implementation
3. **Iterate on specs if needed** - If code doesn't meet requirements, refine specs first

### Key Specification Files

| File | Purpose |
|------|---------|
| `overview.md` | Project goals and structure |
| `requirements.md` | Functional and non-functional requirements |
| `architecture.md` | Module structure and design patterns |
| `data-models.md` | Task dataclass and storage model |
| `cli-interface.md` | Menu system and user interactions |
| `acceptance.md` | Checklist of acceptance criteria |

## Project Structure

```
/
├── specs/phase-1-console/    # Specifications (READ FIRST)
├── src/
│   ├── __init__.py           # Package marker
│   ├── main.py               # Entry point
│   ├── models.py             # Task dataclass
│   ├── storage.py            # In-memory storage
│   └── ui.py                 # Menu and handlers
├── pyproject.toml            # UV configuration
├── README.md                 # Setup instructions
├── CLAUDE.md                 # This file
└── CONSTITUTION.md           # Project principles
```

## Implementation Guidelines

### 1. Start with Entry Point
```bash
# The application should run with:
uv run python src/main.py
```

### 2. Follow Module Responsibilities

**main.py**
- Minimal entry point
- Import and call `run_app()` from ui

**models.py**
- Task dataclass with all fields
- Type hints required

**storage.py**
- TaskStorage class with CRUD methods
- Dictionary-based storage
- Auto-incrementing ID

**ui.py**
- Menu display and routing
- Input validation
- User feedback messages

### 3. Code Quality Requirements
- Type hints on all functions
- Docstrings on modules and public functions
- PEP 8 formatting
- No unused imports

## Features to Implement

### 1. Add Task
- Prompt for title (required, 1-200 chars)
- Prompt for description (optional, max 1000 chars)
- Assign unique ID and timestamp
- Display confirmation

### 2. View Task List
- Display all tasks with formatting
- Show ID, title, description, status, created time
- Handle empty state

### 3. Update Task
- Show task list for selection
- Allow editing title/description
- Keep current value if Enter pressed
- Update timestamp

### 4. Delete Task
- Show task list for selection
- Confirm before deletion
- Remove from storage

### 5. Mark Complete/Incomplete
- Show task list for selection
- Toggle completion status
- Update completion timestamp

### 6. Exit
- Display goodbye message
- Exit cleanly

## Menu Format

```
╔════════════════════════════════╗
║       TODO APPLICATION         ║
╠════════════════════════════════╣
║  1. Add Task                   ║
║  2. View Task List             ║
║  3. Update Task                ║
║  4. Delete Task                ║
║  5. Mark Complete/Incomplete   ║
║  6. Exit                       ║
╚════════════════════════════════╝
Enter your choice (1-6):
```

## Validation Rules

| Field | Rule |
|-------|------|
| Title | Required, 1-200 characters, no whitespace-only |
| Description | Optional, max 1000 characters |
| Menu choice | Integer 1-6 |
| Task ID | Must exist in storage |
| Delete confirm | Must be 'y' or 'Y' |

## Error Messages

| Situation | Message |
|-----------|---------|
| Empty title | "Title cannot be empty." |
| Title too long | "Title cannot exceed 200 characters." |
| Description too long | "Description cannot exceed 1000 characters." |
| Invalid menu choice | "Invalid choice. Please enter a number between 1 and 6." |
| Task not found | "Task #[ID] not found." |
| No tasks | "No tasks found. Add a task to get started!" |

## Running the Application

```bash
# Initialize UV project (if needed)
uv init

# Run the application
uv run python src/main.py
```

## Testing Checklist

Before considering Phase 1 complete:

1. [ ] Application starts without errors
2. [ ] Menu displays correctly
3. [ ] Add Task works with validation
4. [ ] View Task List shows correct format
5. [ ] Update Task preserves data correctly
6. [ ] Delete Task requires confirmation
7. [ ] Mark Complete toggles status
8. [ ] Exit closes cleanly
9. [ ] All edge cases handled (empty list, invalid ID, etc.)
10. [ ] No crashes on any input

## Next Phase

After Phase 1 is complete, proceed to Phase 2: Web Application
- FastAPI backend
- React frontend
- PostgreSQL database
- JWT authentication
