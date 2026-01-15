"""FastAPI application entry point."""

from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config import settings
from app.db.session import init_db
from app.api.v1 import auth, tasks


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application lifespan handler for startup/shutdown."""
    # Startup: Initialize database tables
    init_db()
    yield
    # Shutdown: Cleanup if needed


app = FastAPI(
    title="Todo API",
    description="Phase II Todo Application REST API",
    version="2.0.0",
    lifespan=lifespan,
)

# Configure CORS - filter out duplicates and empty values
origins = list(set(filter(None, [
    settings.FRONTEND_URL,
    "http://localhost:3000" if settings.DEBUG else None,
])))

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "PATCH", "DELETE", "OPTIONS"],
    allow_headers=["Authorization", "Content-Type"],
)

# Include API routers
app.include_router(auth.router, prefix="/api")
app.include_router(tasks.router, prefix="/api")


@app.get("/")
async def root():
    """Root endpoint."""
    return {"message": "Todo API v2.0.0", "docs": "/docs"}


@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {"status": "healthy"}
