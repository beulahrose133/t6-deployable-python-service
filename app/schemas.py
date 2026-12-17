"""Pydantic schemas = request validation + OpenAPI documentation (T2)."""
from datetime import datetime
from typing import Literal
from pydantic import BaseModel, ConfigDict, Field


class ORM(BaseModel):
    model_config = ConfigDict(from_attributes=True)


class TaskCreate(BaseModel):
    title: str = Field(min_length=3, max_length=120, examples=["Prepare weekly report"])
    description: str = Field(default="", max_length=2000)
    status: Literal["todo", "in_progress", "done"] = "todo"
    assignee: str | None = Field(default=None, max_length=80)


class TaskUpdate(BaseModel):
    title: str | None = Field(default=None, min_length=3, max_length=120)
    description: str | None = Field(default=None, max_length=2000)
    status: Literal["todo", "in_progress", "done"] | None = None
    assignee: str | None = Field(default=None, max_length=80)


class TaskOut(ORM, TaskCreate):
    id: int
    created_at: datetime
