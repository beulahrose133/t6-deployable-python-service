"""Database operations: create, read (search/filter/paginate), update, delete."""
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy import func, select
from sqlalchemy.orm import Session
from .. import models, schemas
from ..database import get_db

router = APIRouter(prefix="/tasks", tags=["Tasks"])


@router.post("", response_model=schemas.TaskOut, status_code=201)
def create_task(data: schemas.TaskCreate, db: Session = Depends(get_db)):
    task = models.Task(**data.model_dump())
    db.add(task); db.commit(); db.refresh(task)
    return task


@router.get("", response_model=list[schemas.TaskOut])
def list_tasks(q: str | None = Query(None, description="search in title"),
               status: str | None = None, assignee: str | None = None,
               limit: int = Query(20, ge=1, le=100), offset: int = Query(0, ge=0),
               db: Session = Depends(get_db)):
    stmt = select(models.Task).order_by(models.Task.id)
    if q:
        stmt = stmt.where(models.Task.title.ilike(f"%{q}%"))
    if status:
        stmt = stmt.where(models.Task.status == status)
    if assignee:
        stmt = stmt.where(models.Task.assignee == assignee)
    return db.scalars(stmt.limit(limit).offset(offset)).all()


@router.get("/stats")
def stats(db: Session = Depends(get_db)):
    """Aggregate query: number of tasks per status."""
    rows = db.execute(select(models.Task.status, func.count()).group_by(models.Task.status)).all()
    return {status: count for status, count in rows}


@router.get("/{task_id}", response_model=schemas.TaskOut)
def get_task(task_id: int, db: Session = Depends(get_db)):
    task = db.get(models.Task, task_id)
    if not task:
        raise HTTPException(404, "Task not found")
    return task


@router.patch("/{task_id}", response_model=schemas.TaskOut)
def update_task(task_id: int, data: schemas.TaskUpdate, db: Session = Depends(get_db)):
    task = db.get(models.Task, task_id)
    if not task:
        raise HTTPException(404, "Task not found")
    for k, v in data.model_dump(exclude_unset=True).items():
        setattr(task, k, v)
    db.commit(); db.refresh(task)
    return task


@router.delete("/{task_id}", status_code=204)
def delete_task(task_id: int, db: Session = Depends(get_db)):
    task = db.get(models.Task, task_id)
    if not task:
        raise HTTPException(404, "Task not found")
    db.delete(task); db.commit()
