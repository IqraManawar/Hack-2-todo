<<<<<<< HEAD
# Evolution of Todo - Hackathon II

A spec-driven development project transforming a simple console todo app into a cloud-native AI-powered distributed system.

## Project Overview

This project demonstrates AI-native, spec-driven development using Claude Code and Spec-Kit Plus. All implementation is generated from specifications - no manual coding.

## 5-Phase Evolution

| Phase | Name | Description | Status |
|-------|------|-------------|--------|
| 1 | Console App | In-memory Python CLI todo application | **Current** |
| 2 | Web App | FastAPI backend + React frontend | Not Started |
| 3 | AI Chatbot | MCP tools + natural language interface | Not Started |
| 4 | Kubernetes | Local Minikube deployment | Not Started |
| 5 | Cloud-Native | DigitalOcean K8s + event-driven patterns | Not Started |

## Quick Start (Phase 1)

### Prerequisites

- Python 3.13+
- [UV package manager](https://github.com/astral-sh/uv)

### Installation

```bash
# Clone the repository
git clone <repository-url>
cd todo-app

# Initialize UV project (if needed)
uv init

# Run the application
uv run python src/main.py
```

### Usage

The application presents a menu with 6 options:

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
```

### Features

| Feature | Description |
|---------|-------------|
| **Add Task** | Create a new task with title and optional description |
| **View Task List** | Display all tasks with status indicators |
| **Update Task** | Modify existing task title or description |
| **Delete Task** | Remove a task with confirmation |
| **Mark Complete** | Toggle task completion status |

## Project Structure

```
.
├── README.md                 # This file
├── CLAUDE.md                 # Claude Code instructions
├── CONSTITUTION.md           # Project principles
├── pyproject.toml           # UV/Python configuration
├── specs/                    # Specifications
│   ├── phase-1-console/     # Phase 1 specs
│   ├── phase-2-web/         # Phase 2 specs
│   ├── phase-3-ai-chatbot/  # Phase 3 specs
│   ├── phase-4-kubernetes/  # Phase 4 specs
│   └── phase-5-cloud-native/ # Phase 5 specs
└── src/                      # Source code
    ├── __init__.py
    ├── main.py              # Entry point
    ├── models.py            # Task data model
    ├── storage.py           # In-memory storage
    └── ui.py                # Menu and handlers
```

## Development Principles

1. **Spec-First**: Write specifications before any implementation
2. **AI-Generated**: All code produced by Claude Code from specs
3. **Progressive**: Each phase builds on the previous
4. **Production-Ready**: Cloud-native best practices throughout

## Technology Stack

### Phase 1: Console (Current)
- Python 3.13+
- UV package manager
- In-memory storage

### Phase 2: Web
- FastAPI (backend)
- React + TypeScript (frontend)
- PostgreSQL
- JWT authentication

### Phase 3: AI Chatbot
- Claude API integration
- MCP (Model Context Protocol) tools
- Natural language todo management

### Phase 4: Kubernetes
- Docker containerization
- Minikube local cluster
- Helm charts

### Phase 5: Cloud-Native
- DigitalOcean Kubernetes
- Event-driven architecture (NATS)
- Observability stack (Prometheus, Grafana)

## Specifications

All specifications are in the `/specs` directory. Each phase has:

- `overview.md` - Phase objectives and goals
- `requirements.md` - Functional and non-functional requirements
- `architecture.md` - System design and structure
- `data-models.md` - Data structures and schemas
- `acceptance.md` - Acceptance criteria checklist

## Contributing

This is a hackathon project using spec-driven development. To contribute:

1. Review existing specifications
2. Propose changes to specs via pull request
3. Generate implementation from approved specs

## License

MIT
=======
# Hack-2-todo
>>>>>>> 3b6ca91d72dc033c8e3c882283037caf336824d7
