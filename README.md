# Evolution of Todo - Hackathon II

A spec-driven development project transforming a simple console todo app into a cloud-native AI-powered distributed system.

## Project Overview

This project demonstrates AI-native, spec-driven development using Claude Code and Spec-Kit Plus. All implementation is generated from specifications - no manual coding.

## 5-Phase Evolution

| Phase | Name | Description | Status |
|-------|------|-------------|--------|
| 1 | Console App | In-memory Python CLI todo application | Completed |
| 2 | Web App | FastAPI + Next.js full-stack application | **Current** |
| 3 | AI Chatbot | MCP tools + natural language interface | Not Started |
| 4 | Kubernetes | Local Minikube deployment | Not Started |
| 5 | Cloud-Native | DigitalOcean K8s + event-driven patterns | Not Started |

## Features (Phase 2)

- **User Authentication**: Secure signup/login with JWT tokens and bcrypt password hashing
- **Task Management**: Full CRUD operations for tasks with title, description, and completion status
- **User Isolation**: Each user's tasks are private and secure
- **Responsive Design**: Mobile-first UI that works on all screen sizes
- **Real-time Updates**: Optimistic UI updates for instant feedback
- **Form Validation**: Client and server-side validation
- **Toast Notifications**: User feedback for all actions
- **Error Handling**: Graceful error recovery with error boundaries
- **Accessibility**: ARIA labels, keyboard navigation, and focus management

## Quick Start (Phase 2)

### Prerequisites

- Python 3.11+
- Node.js 20+
- Docker & Docker Compose (for local development)
- Neon PostgreSQL account (for production)

### Local Development with Docker

```bash
# Clone the repository
git clone <repository-url>
cd todo-app

# Start all services
docker compose up

# Access the application:
# - Frontend: http://localhost:3000
# - Backend API: http://localhost:8000
# - API Docs: http://localhost:8000/docs
```

### Manual Development Setup

#### Backend (FastAPI)

```bash
cd backend

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Create .env file (from project root)
cp ../.env.example .env
# Edit .env with your settings (defaults work for local dev)

# Run the server
uvicorn app.main:app --reload
```

#### Frontend (Next.js)

```bash
cd frontend

# Install dependencies
npm install

# Create .env.local file
echo "NEXT_PUBLIC_API_URL=http://localhost:8000" > .env.local

# Run the development server
npm run dev
```

### Usage

1. Visit http://localhost:3000
2. Create an account or log in
3. Start managing your tasks!

## Project Structure

```
.
├── README.md                 # This file
├── CLAUDE.md                 # Claude Code instructions
├── CONSTITUTION.md           # Project principles
├── docker-compose.yml        # Local development setup
├── backend/                  # FastAPI application
│   ├── app/
│   │   ├── main.py          # FastAPI entry point
│   │   ├── config.py        # Settings
│   │   ├── api/             # API routes
│   │   ├── core/            # Security utilities
│   │   ├── db/              # Database session
│   │   ├── models/          # SQLModel models
│   │   └── schemas/         # Pydantic schemas
│   ├── requirements.txt
│   └── Dockerfile
├── frontend/                 # Next.js application
│   ├── app/                 # App Router pages
│   ├── components/          # React components
│   ├── hooks/               # Custom hooks
│   ├── lib/                 # Utilities
│   ├── types/               # TypeScript types
│   └── Dockerfile
└── specs/                    # Specifications
    ├── phase-1-console/
    ├── phase-2-web/
    ├── phase-3-ai-chatbot/
    ├── phase-4-kubernetes/
    └── phase-5-cloud-native/
```

## Technology Stack

### Phase 2: Web Application (Current)

| Layer | Technology |
|-------|------------|
| Frontend | Next.js 14, TypeScript, Tailwind CSS |
| Backend | FastAPI, SQLModel, Python 3.11+ |
| Database | PostgreSQL (Neon serverless) |
| Auth | JWT with bcrypt password hashing |
| Deployment | Vercel (frontend), Railway (backend) |

### API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | /api/auth/signup | Register new user |
| POST | /api/auth/login | Login and get JWT |
| GET | /api/auth/me | Get current user |
| GET | /api/tasks | List user's tasks |
| POST | /api/tasks | Create task |
| GET | /api/tasks/{id} | Get task |
| PUT | /api/tasks/{id} | Update task |
| DELETE | /api/tasks/{id} | Delete task |
| PATCH | /api/tasks/{id}/complete | Toggle completion |

## Deployment

### Frontend (Vercel)

1. Import repository to Vercel
2. Set root directory to `frontend/`
3. Add environment variable:
   - `NEXT_PUBLIC_API_URL`: Your backend URL

### Backend (Railway)

1. Create new project in Railway
2. Connect GitHub repository
3. Set root directory to `backend/`
4. Add environment variables:
   - `DATABASE_URL`: Neon PostgreSQL connection string
   - `JWT_SECRET`: Secure random string
   - `FRONTEND_URL`: Your Vercel frontend URL

### Database (Neon)

1. Create account at neon.tech
2. Create new project
3. Copy connection string for Railway

## Development Principles

1. **Spec-First**: Write specifications before any implementation
2. **AI-Generated**: All code produced by Claude Code from specs
3. **Progressive**: Each phase builds on the previous
4. **Production-Ready**: Cloud-native best practices throughout

## Specifications

All specifications are in the `/specs` directory. Each phase has:

- `overview.md` - Phase objectives and goals
- `requirements.md` - Functional and non-functional requirements
- `architecture.md` - System design and structure
- `data-models.md` - Data structures and schemas
- `acceptance.md` - Acceptance criteria checklist
- `PLAN.md` - Implementation plan
- `TASKS.md` - Task tracking

## License

MIT
