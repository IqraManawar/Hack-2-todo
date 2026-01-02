# Phase 3: AI Chatbot - Architecture

## System Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                      Frontend (React)                            │
│  ┌─────────────────────────────────────────────────────────────┐│
│  │                    Chat Interface                            ││
│  │  ┌──────────────┐  ┌──────────────┐  ┌──────────────────┐  ││
│  │  │ MessageList  │  │  ChatInput   │  │  QuickActions    │  ││
│  │  └──────────────┘  └──────────────┘  └──────────────────┘  ││
│  └─────────────────────────────────────────────────────────────┘│
└────────────────────────────┬────────────────────────────────────┘
                             │ WebSocket / HTTP
                             ▼
┌─────────────────────────────────────────────────────────────────┐
│                      Backend (FastAPI)                           │
│  ┌─────────────────────────────────────────────────────────────┐│
│  │                   Chat Router (/api/chat)                    ││
│  │  POST /messages     GET /history     DELETE /history        ││
│  └──────────────────────────┬──────────────────────────────────┘│
│                             │                                    │
│  ┌──────────────────────────┴──────────────────────────────────┐│
│  │                   ChatService                                ││
│  │  - processMessage()                                          ││
│  │  - buildContext()                                            ││
│  │  - handleToolCalls()                                         ││
│  └──────────────────────────┬──────────────────────────────────┘│
│                             │                                    │
│  ┌──────────────────────────┴──────────────────────────────────┐│
│  │                   Claude API Client                          ││
│  │  - sendMessage()                                             ││
│  │  - handleStreaming()                                         ││
│  │  - parseToolUse()                                            ││
│  └──────────────────────────┬──────────────────────────────────┘│
│                             │                                    │
│  ┌──────────────────────────┴──────────────────────────────────┐│
│  │                   MCP Tool Registry                          ││
│  │  ┌─────────────┐ ┌─────────────┐ ┌─────────────┐            ││
│  │  │ create_todo │ │ list_todos  │ │ update_todo │  ...       ││
│  │  └─────────────┘ └─────────────┘ └─────────────┘            ││
│  └──────────────────────────┬──────────────────────────────────┘│
│                             │                                    │
│  ┌──────────────────────────┴──────────────────────────────────┐│
│  │              Existing Services (Phase 2)                     ││
│  │  TodoService    CategoryService    StatsService              ││
│  └─────────────────────────────────────────────────────────────┘│
└─────────────────────────────────────────────────────────────────┘
                             │
                             ▼
┌─────────────────────────────────────────────────────────────────┐
│                      Claude API                                  │
│  ┌─────────────────────────────────────────────────────────────┐│
│  │  Claude 3 Sonnet / Haiku                                    ││
│  │  - Tool use capability                                       ││
│  │  - Conversation context                                      ││
│  └─────────────────────────────────────────────────────────────┘│
└─────────────────────────────────────────────────────────────────┘
```

## Directory Structure

```
src/chatbot/
├── __init__.py
├── config.py                    # Chatbot configuration
├── api/
│   ├── __init__.py
│   ├── router.py               # Chat API endpoints
│   └── schemas.py              # Request/response schemas
├── services/
│   ├── __init__.py
│   ├── chat_service.py         # Main chat orchestration
│   ├── claude_client.py        # Claude API wrapper
│   └── context_manager.py      # Conversation context
├── tools/
│   ├── __init__.py
│   ├── registry.py             # Tool registration
│   ├── base.py                 # Base tool class
│   ├── todo_tools.py           # Todo-related tools
│   ├── category_tools.py       # Category tools
│   └── stats_tools.py          # Statistics tools
├── prompts/
│   ├── __init__.py
│   └── system_prompts.py       # System prompt templates
└── models/
    ├── __init__.py
    └── conversation.py         # Conversation models

src/frontend/src/
├── components/
│   └── chat/
│       ├── ChatWidget.tsx      # Main chat container
│       ├── MessageList.tsx     # Message display
│       ├── ChatInput.tsx       # Input field
│       ├── Message.tsx         # Single message
│       ├── TodoResult.tsx      # Todo display in chat
│       └── QuickActions.tsx    # Suggested actions
├── hooks/
│   └── useChat.ts              # Chat state management
└── api/
    └── chat.ts                 # Chat API calls
```

## MCP Tool Architecture

### Tool Definition Schema

```python
from pydantic import BaseModel
from typing import Any, Dict, List, Optional

class ToolParameter(BaseModel):
    name: str
    type: str
    description: str
    required: bool = False
    enum: Optional[List[str]] = None

class ToolDefinition(BaseModel):
    name: str
    description: str
    parameters: List[ToolParameter]

class ToolResult(BaseModel):
    success: bool
    data: Optional[Any] = None
    error: Optional[str] = None
    message: str
```

### Tool Implementation Pattern

```python
from abc import ABC, abstractmethod

class BaseTool(ABC):
    name: str
    description: str

    @abstractmethod
    def get_definition(self) -> ToolDefinition:
        """Return MCP-compatible tool definition"""
        pass

    @abstractmethod
    async def execute(self, params: Dict, user_id: int) -> ToolResult:
        """Execute the tool with given parameters"""
        pass
```

## Conversation Flow

```
┌──────────────┐
│ User Message │
└──────┬───────┘
       │
       ▼
┌──────────────────┐
│ Load Conversation│
│    Context       │
└──────┬───────────┘
       │
       ▼
┌──────────────────┐
│ Build System     │
│   Prompt         │
└──────┬───────────┘
       │
       ▼
┌──────────────────┐     ┌──────────────────┐
│ Send to Claude   │────>│  Tool Use?       │
└──────────────────┘     └──────┬───────────┘
                                │
              ┌─────────────────┼─────────────────┐
              │ Yes             │                 │ No
              ▼                 │                 ▼
┌──────────────────┐           │     ┌──────────────────┐
│ Execute Tool(s)  │           │     │ Return Text      │
└──────┬───────────┘           │     │   Response       │
       │                       │     └──────────────────┘
       ▼                       │
┌──────────────────┐           │
│ Send Tool Result │           │
│  Back to Claude  │───────────┘
└──────────────────┘
```

## Claude API Integration

### Message Structure

```python
# System message with tools
system_prompt = """
You are a helpful todo assistant. You help users manage their tasks
through natural conversation. Use the provided tools to perform
operations on the user's todos.

Guidelines:
- Be concise but friendly
- Confirm destructive actions before proceeding
- Suggest improvements when appropriate
- Format todo information clearly
"""

# Messages format
messages = [
    {"role": "user", "content": "Add buy groceries to my list"},
    {"role": "assistant", "content": "...", "tool_use": {...}},
    {"role": "user", "content": "tool_result", "tool_result": {...}},
    {"role": "assistant", "content": "I've added 'buy groceries' to your list!"}
]
```

### Tool Use Format

```python
# Claude API tool definition
tools = [
    {
        "name": "create_todo",
        "description": "Create a new todo item for the user",
        "input_schema": {
            "type": "object",
            "properties": {
                "title": {
                    "type": "string",
                    "description": "The title of the todo"
                },
                "priority": {
                    "type": "string",
                    "enum": ["low", "medium", "high", "critical"],
                    "description": "Priority level"
                },
                "due_date": {
                    "type": "string",
                    "description": "Due date in ISO format"
                },
                "categories": {
                    "type": "array",
                    "items": {"type": "string"},
                    "description": "Category names"
                }
            },
            "required": ["title"]
        }
    }
]
```

## Database Schema Extensions

### conversations Table

```sql
CREATE TABLE conversations (
    id SERIAL PRIMARY KEY,
    user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    created_at TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE,
    metadata JSONB
);
```

### messages Table

```sql
CREATE TABLE messages (
    id SERIAL PRIMARY KEY,
    conversation_id INTEGER NOT NULL REFERENCES conversations(id) ON DELETE CASCADE,
    role VARCHAR(20) NOT NULL,  -- 'user', 'assistant', 'tool'
    content TEXT,
    tool_use JSONB,             -- Tool call details
    tool_result JSONB,          -- Tool execution result
    created_at TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_messages_conversation ON messages(conversation_id);
```

## Error Handling

| Error Type | Handling |
|------------|----------|
| Claude API error | Retry with backoff, fallback message |
| Tool execution error | Return error to Claude, ask for retry |
| Rate limit | Queue requests, inform user of delay |
| Invalid input | Ask for clarification |
| Authentication | Redirect to login |
