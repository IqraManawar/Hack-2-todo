"""Task API endpoints."""

from datetime import datetime
from typing import Optional
from uuid import UUID

from fastapi import APIRouter, HTTPException, status, Query
from sqlmodel import select

from app.api.deps import DatabaseSession, CurrentUser
from app.models.task import Task
from app.schemas.task import TaskCreate, TaskUpdate, TaskResponse, TaskListResponse

router = APIRouter(prefix="/tasks", tags=["tasks"])


@router.get("", response_model=TaskListResponse)
async def list_tasks(
    db: DatabaseSession,
    current_user: CurrentUser,
    status_filter: Optional[str] = Query(
        default=None,
        alias="status",
        description="Filter by status: all, pending, completed",
    ),
) -> TaskListResponse:
    """
    List all tasks for the authenticated user.

    Optionally filter by completion status.
    """
    query = select(Task).where(Task.user_id == current_user.id)

    # Apply status filter
    if status_filter == "pending":
        query = query.where(Task.is_completed == False)
    elif status_filter == "completed":
        query = query.where(Task.is_completed == True)
    # "all" or None returns everything

    # Order by created_at descending (newest first)
    query = query.order_by(Task.created_at.desc())

    tasks = db.exec(query).all()

    return TaskListResponse(
        tasks=[TaskResponse.model_validate(task) for task in tasks],
        total=len(tasks),
    )


@router.post("", response_model=TaskResponse, status_code=status.HTTP_201_CREATED)
async def create_task(
    data: TaskCreate,
    db: DatabaseSession,
    current_user: CurrentUser,
) -> TaskResponse:
    """
    Create a new task for the authenticated user.
    """
    task = Task(
        user_id=current_user.id,
        title=data.title,
        description=data.description,
    )
    db.add(task)
    db.commit()
    db.refresh(task)

    return TaskResponse.model_validate(task)


@router.get("/{task_id}", response_model=TaskResponse)
async def get_task(
    task_id: UUID,
    db: DatabaseSession,
    current_user: CurrentUser,
) -> TaskResponse:
    """
    Get a specific task by ID.

    Returns 404 if task not found or not owned by user.
    """
    task = db.exec(
        select(Task).where(Task.id == task_id).where(Task.user_id == current_user.id)
    ).first()

    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found",
        )

    return TaskResponse.model_validate(task)


@router.put("/{task_id}", response_model=TaskResponse)
async def update_task(
    task_id: UUID,
    data: TaskUpdate,
    db: DatabaseSession,
    current_user: CurrentUser,
) -> TaskResponse:
    """
    Update an existing task.

    Returns 404 if task not found or not owned by user.
    """
    task = db.exec(
        select(Task).where(Task.id == task_id).where(Task.user_id == current_user.id)
    ).first()

    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found",
        )

    # Update only provided fields
    if data.title is not None:
        task.title = data.title
    if data.description is not None:
        task.description = data.description

    task.updated_at = datetime.utcnow()

    db.add(task)
    db.commit()
    db.refresh(task)

    return TaskResponse.model_validate(task)


@router.delete("/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_task(
    task_id: UUID,
    db: DatabaseSession,
    current_user: CurrentUser,
) -> None:
    """
    Delete a task.

    Returns 404 if task not found or not owned by user.
    """
    task = db.exec(
        select(Task).where(Task.id == task_id).where(Task.user_id == current_user.id)
    ).first()

    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found",
        )

    db.delete(task)
    db.commit()


@router.patch("/{task_id}/complete", response_model=TaskResponse)
async def toggle_task_completion(
    task_id: UUID,
    db: DatabaseSession,
    current_user: CurrentUser,
) -> TaskResponse:
    """
    Toggle task completion status.

    If pending, marks as completed. If completed, marks as pending.
    """
    task = db.exec(
        select(Task).where(Task.id == task_id).where(Task.user_id == current_user.id)
    ).first()

    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found",
        )

    # Toggle completion status
    task.is_completed = not task.is_completed
    task.updated_at = datetime.utcnow()

    if task.is_completed:
        task.completed_at = datetime.utcnow()
    else:
        task.completed_at = None

    db.add(task)
    db.commit()
    db.refresh(task)

    return TaskResponse.model_validate(task)
