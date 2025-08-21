from __future__ import annotations
from typing import Optional
from datetime import date
from .models import Task
from .repository import TaskRepository

class ValidationError(Exception):
    pass

class TaskService:
    def __init__(self, repo: TaskRepository) -> None:
        self.repo = repo

    async def list_tasks(self) -> list[Task]:
        return await self.repo.list_tasks()

    async def get_task(self, task_id: int) -> Optional[Task]:
        return await self.repo.get_task(task_id)

    async def create_task(self, title: str, description: Optional[str], due_date_str: Optional[str]) -> int:
        title = (title or "").strip()
        if not title:
            raise ValidationError("Title is required.")
        due = None
        if due_date_str:
            due = date.fromisoformat(due_date_str)
        task = Task(id=None, title=title, description=(description or "").strip() or None, due_date=due, completed=False)
        return await self.repo.add_task(task)

    async def update_task(self, task_id: int, title: str, description: Optional[str], due_date_str: Optional[str], completed: bool) -> bool:
        title = (title or "").strip()
        if not title:
            raise ValidationError("Title is required.")
        due = None
        if due_date_str:
            due = date.fromisoformat(due_date_str)
        task = Task(id=task_id, title=title, description=(description or "").strip() or None, due_date=due, completed=completed)
        return await self.repo.update_task(task)

    async def toggle_complete(self, task_id: int) -> bool:
        return await self.repo.toggle_complete(task_id)

    async def delete_task(self, task_id: int) -> bool:
        return await self.repo.delete_task(task_id)