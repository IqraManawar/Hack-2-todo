# Phase 3: AI Chatbot - MCP Tool Definitions

## Tool Registry

### create_todo

Creates a new todo item.

```json
{
  "name": "create_todo",
  "description": "Create a new todo item for the user. Use this when the user wants to add a task, reminder, or item to their todo list.",
  "input_schema": {
    "type": "object",
    "properties": {
      "title": {
        "type": "string",
        "description": "The title or name of the todo item. Should be a clear, actionable description."
      },
      "description": {
        "type": "string",
        "description": "Optional longer description with additional details about the todo."
      },
      "priority": {
        "type": "string",
        "enum": ["low", "medium", "high", "critical"],
        "description": "Priority level. Use 'critical' for urgent items, 'high' for important items, 'medium' (default) for normal items, 'low' for non-urgent items."
      },
      "due_date": {
        "type": "string",
        "description": "Due date in ISO 8601 format (YYYY-MM-DD or YYYY-MM-DDTHH:MM:SS). Parse natural language dates before calling."
      },
      "categories": {
        "type": "array",
        "items": {"type": "string"},
        "description": "List of category names to assign. Categories are created if they don't exist."
      }
    },
    "required": ["title"]
  }
}
```

**Example Usage:**
- User: "Add buy milk to my list"
- Tool call: `create_todo(title="Buy milk")`

- User: "Remind me to call mom tomorrow, it's important"
- Tool call: `create_todo(title="Call mom", priority="high", due_date="2024-01-16")`

---

### list_todos

Retrieves todos with optional filtering.

```json
{
  "name": "list_todos",
  "description": "List the user's todo items with optional filtering. Use this to show todos, find specific items, or answer questions about the user's tasks.",
  "input_schema": {
    "type": "object",
    "properties": {
      "status": {
        "type": "string",
        "enum": ["pending", "completed", "archived", "all"],
        "description": "Filter by status. Default is 'pending' to show active todos."
      },
      "priority": {
        "type": "string",
        "enum": ["low", "medium", "high", "critical"],
        "description": "Filter by priority level."
      },
      "category": {
        "type": "string",
        "description": "Filter by category name."
      },
      "search": {
        "type": "string",
        "description": "Search term to match in title or description."
      },
      "due_before": {
        "type": "string",
        "description": "Show todos due before this date (ISO 8601)."
      },
      "due_after": {
        "type": "string",
        "description": "Show todos due after this date (ISO 8601)."
      },
      "limit": {
        "type": "integer",
        "description": "Maximum number of todos to return. Default 10, max 50."
      },
      "sort": {
        "type": "string",
        "enum": ["created", "due", "priority"],
        "description": "Sort order. Default is 'created' (newest first)."
      }
    }
  }
}
```

**Example Usage:**
- User: "Show my todos"
- Tool call: `list_todos()`

- User: "What high priority tasks do I have for this week?"
- Tool call: `list_todos(priority="high", due_before="2024-01-21")`

---

### get_todo

Get details of a specific todo.

```json
{
  "name": "get_todo",
  "description": "Get full details of a specific todo by its ID. Use this when the user asks about a particular todo.",
  "input_schema": {
    "type": "object",
    "properties": {
      "todo_id": {
        "type": "integer",
        "description": "The ID of the todo to retrieve."
      }
    },
    "required": ["todo_id"]
  }
}
```

---

### update_todo

Update an existing todo.

```json
{
  "name": "update_todo",
  "description": "Update properties of an existing todo. Use this when the user wants to change, modify, or edit a todo item.",
  "input_schema": {
    "type": "object",
    "properties": {
      "todo_id": {
        "type": "integer",
        "description": "The ID of the todo to update."
      },
      "title": {
        "type": "string",
        "description": "New title for the todo."
      },
      "description": {
        "type": "string",
        "description": "New description for the todo."
      },
      "priority": {
        "type": "string",
        "enum": ["low", "medium", "high", "critical"],
        "description": "New priority level."
      },
      "due_date": {
        "type": "string",
        "description": "New due date in ISO 8601 format. Use null to clear."
      },
      "categories": {
        "type": "array",
        "items": {"type": "string"},
        "description": "New list of categories (replaces existing)."
      }
    },
    "required": ["todo_id"]
  }
}
```

**Example Usage:**
- User: "Change the priority of todo 5 to critical"
- Tool call: `update_todo(todo_id=5, priority="critical")`

---

### complete_todo

Mark a todo as completed.

```json
{
  "name": "complete_todo",
  "description": "Mark one or more todos as completed. Use this when the user indicates they've finished a task.",
  "input_schema": {
    "type": "object",
    "properties": {
      "todo_ids": {
        "type": "array",
        "items": {"type": "integer"},
        "description": "List of todo IDs to mark as completed."
      }
    },
    "required": ["todo_ids"]
  }
}
```

**Example Usage:**
- User: "I finished buying groceries"
- Tool call: First `list_todos(search="groceries")`, then `complete_todo(todo_ids=[3])`

---

### uncomplete_todo

Mark a completed todo as pending again.

```json
{
  "name": "uncomplete_todo",
  "description": "Mark a completed todo as pending again. Use this when the user wants to reopen or undo completion.",
  "input_schema": {
    "type": "object",
    "properties": {
      "todo_ids": {
        "type": "array",
        "items": {"type": "integer"},
        "description": "List of todo IDs to mark as pending."
      }
    },
    "required": ["todo_ids"]
  }
}
```

---

### delete_todo

Delete a todo.

```json
{
  "name": "delete_todo",
  "description": "Permanently delete one or more todos. IMPORTANT: Always confirm with the user before deleting.",
  "input_schema": {
    "type": "object",
    "properties": {
      "todo_ids": {
        "type": "array",
        "items": {"type": "integer"},
        "description": "List of todo IDs to delete."
      },
      "confirmed": {
        "type": "boolean",
        "description": "Must be true to proceed with deletion. Ask for confirmation if false."
      }
    },
    "required": ["todo_ids", "confirmed"]
  }
}
```

---

### get_stats

Get todo statistics.

```json
{
  "name": "get_stats",
  "description": "Get statistics about the user's todos. Use this when the user asks about their productivity, progress, or wants an overview.",
  "input_schema": {
    "type": "object",
    "properties": {}
  }
}
```

**Example Usage:**
- User: "How am I doing with my tasks?"
- Tool call: `get_stats()`

---

### list_categories

List all categories.

```json
{
  "name": "list_categories",
  "description": "List all categories the user has created, with todo counts.",
  "input_schema": {
    "type": "object",
    "properties": {}
  }
}
```

---

### manage_category

Create, update, or delete a category.

```json
{
  "name": "manage_category",
  "description": "Create, update, or delete a category.",
  "input_schema": {
    "type": "object",
    "properties": {
      "action": {
        "type": "string",
        "enum": ["create", "update", "delete"],
        "description": "The action to perform."
      },
      "name": {
        "type": "string",
        "description": "Category name (required for create, identifies category for update/delete)."
      },
      "new_name": {
        "type": "string",
        "description": "New name for the category (update only)."
      },
      "color": {
        "type": "string",
        "description": "Hex color code for the category."
      }
    },
    "required": ["action", "name"]
  }
}
```

---

## Tool Chaining Examples

### Complex Query

**User:** "Complete all my grocery shopping todos"

**Tool Chain:**
1. `list_todos(search="grocery", category="shopping", status="pending")`
2. Extract IDs from results
3. `complete_todo(todo_ids=[1, 4, 7])`

### Context-Aware Update

**User:** "Move that to tomorrow"

**Context:** Previous message referenced todo #5

**Tool Chain:**
1. Use context to identify todo #5
2. `update_todo(todo_id=5, due_date="2024-01-17")`

### Smart Creation

**User:** "Remind me to submit the report by Friday for work"

**Tool Chain:**
1. Parse "Friday" to date
2. `create_todo(title="Submit the report", due_date="2024-01-19", categories=["work"], priority="medium")`

---

## Error Responses

### Todo Not Found
```json
{
  "success": false,
  "error": "TODO_NOT_FOUND",
  "message": "Could not find a todo with ID 99."
}
```

### Permission Denied
```json
{
  "success": false,
  "error": "PERMISSION_DENIED",
  "message": "You don't have access to this todo."
}
```

### Validation Error
```json
{
  "success": false,
  "error": "VALIDATION_ERROR",
  "message": "Title cannot be empty."
}
```
